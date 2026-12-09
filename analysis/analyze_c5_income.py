#!/usr/bin/env python3
"""Reproducible ecological analysis of public SIAPS C5 and IBGE municipal data."""
from __future__ import annotations

import hashlib
import json
import math
import platform
from datetime import datetime, timezone
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy
from scipy.stats import chi2, norm
import statsmodels
import statsmodels.api as sm
import statsmodels.formula.api as smf

ROOT=Path(__file__).resolve().parents[1]
C5=ROOT/"data/processed/c5_municipio_quadrimestre.csv"
IBGE=ROOT/"data/processed/ibge_municipal_covariates_2022.csv"
MANIFEST=ROOT/"data/metadata/siaps_c5_manifest.json"
RESULTS=ROOT/"results"
FIGURES=ROOT/"figures"
PERIODS=("2025Q1","2025Q2","2025Q3","2026Q1","2026Q2")
TYPES=("eSF","eAP")
CATEGORIES=("Ótimo","Bom","Suficiente","Regular")
COUNTS={"Ótimo":"n_otimo","Bom":"n_bom","Suficiente":"n_suficiente","Regular":"n_regular"}
MEDIAN="median_household_income_pc_2022_brl_nominal"
MEAN="mean_household_income_pc_2022_brl_nominal"
POP="population_resident_2022"
GROUP=["municipality_ibge_code","quadrimester","team_type"]
KEY=GROUP+["classification"]


class AnalysisValidationError(RuntimeError):
    pass


def file_hash(path:Path)->str:
    h=hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda:stream.read(1024*1024),b""):
            h.update(block)
    return h.hexdigest()


def verify_sources()->dict:
    for path in (C5,IBGE,MANIFEST):
        if not path.is_file():
            raise FileNotFoundError(path)
    manifest=json.loads(MANIFEST.read_text(encoding="utf-8"))
    c5_hash=file_hash(C5)
    if c5_hash!=manifest.get("processed_sha256"):
        raise AnalysisValidationError("Processed C5 hash differs from collection manifest.")
    if manifest.get("person_level_data") is not False or manifest.get("team_identifiers_included") is not False:
        raise AnalysisValidationError("Manifest does not confirm public aggregate-only scope.")
    periods=[x.get("quadrimester") for x in manifest.get("periods",[])]
    if tuple(periods)!=PERIODS:
        raise AnalysisValidationError(f"Unexpected periods in SIAPS manifest: {periods}")
    for item in manifest["periods"]:
        if item.get("states_requested")!=27 or item.get("states_responded")!=27:
            raise AnalysisValidationError(f"Incomplete UF coverage: {item.get('quadrimester')}")
    raw=manifest.get("raw_files",[])
    if not raw:
        raise AnalysisValidationError("No raw files listed in SIAPS manifest.")
    for item in raw:
        name=item.get("filename","")
        if not name or Path(name).name!=name:
            raise AnalysisValidationError("Invalid raw filename in manifest.")
        path=ROOT/"data/raw"/name
        if not path.is_file() or file_hash(path)!=item.get("sha256"):
            raise AnalysisValidationError(f"Missing or changed raw SIAPS file: {name}")
        if item.get("bytes") is not None and path.stat().st_size!=int(item["bytes"]):
            raise AnalysisValidationError(f"Raw file size mismatch: {name}")
    return {
        "retrieved_at_utc":manifest.get("retrieved_at_utc"),
        "periods":periods,
        "processed_sha256":c5_hash,
        "ibge_covariates_sha256":file_hash(IBGE),
        "raw_file_count_verified":len(raw),
        "manifest_rows":manifest.get("processed_rows"),
        "person_level_data":False,
        "team_identifiers_included":False
    }


def build_panel(c5:pd.DataFrame,cov:pd.DataFrame)->pd.DataFrame:
    required_c5=set(KEY+["municipality_name","uf","region","team_count"])
    required_cov={"municipality_ibge_code","municipality_name","uf","region",POP,MEDIAN,MEAN}
    if required_c5-set(c5.columns):
        raise AnalysisValidationError(f"Missing C5 columns: {sorted(required_c5-set(c5.columns))}")
    if required_cov-set(cov.columns):
        raise AnalysisValidationError(f"Missing IBGE columns: {sorted(required_cov-set(cov.columns))}")
    c5=c5.copy()
    cov=cov.copy()
    c5["municipality_ibge_code"]=c5["municipality_ibge_code"].astype(str).str.zfill(7)
    cov["municipality_ibge_code"]=cov["municipality_ibge_code"].astype(str).str.zfill(7)
    c5["team_count"]=pd.to_numeric(c5["team_count"],errors="raise")
    if (c5.team_count<0).any() or not np.all(np.isclose(c5.team_count,np.round(c5.team_count))):
        raise AnalysisValidationError("C5 team counts must be non-negative integers.")
    if not set(c5.classification.unique()).issubset(CATEGORIES):
        raise AnalysisValidationError("Unexpected C5 classification.")
    if not set(c5.quadrimester.unique()).issubset(PERIODS) or not set(c5.team_type.unique()).issubset(TYPES):
        raise AnalysisValidationError("Unexpected period or team type.")
    if c5.duplicated(KEY).any():
        raise AnalysisValidationError("Duplicate municipality-period-type-category key.")
    category_sets=c5.groupby(GROUP,dropna=False).classification.agg(set)
    incomplete=category_sets[category_sets.map(lambda x:x!=set(CATEGORIES))]
    if not incomplete.empty:
        raise AnalysisValidationError(f"{len(incomplete)} groups lack one or more C5 categories.")
    if cov.municipality_ibge_code.duplicated().any():
        raise AnalysisValidationError("Duplicate IBGE municipality code.")
    for col in (POP,MEDIAN,MEAN):
        cov[col]=pd.to_numeric(cov[col],errors="coerce")
    if cov[POP].isna().any() or (cov[POP]<=0).any():
        raise AnalysisValidationError("Population must be present and positive.")

    metadata_columns=["municipality_name","uf","region"]
    inconsistent=c5.groupby("municipality_ibge_code")[metadata_columns].nunique().gt(1).any(axis=1)
    if inconsistent.any():
        raise AnalysisValidationError("Municipality name, UF or region changes across C5 rows.")
    municipality_metadata=c5[["municipality_ibge_code",*metadata_columns]].drop_duplicates()
    wide=c5.pivot(index=GROUP,columns="classification",values="team_count").reset_index()
    wide.columns.name=None
    wide=wide.merge(municipality_metadata,on="municipality_ibge_code",how="left",validate="many_to_one")
    for category,name in COUNTS.items():
        if category not in wide.columns:
            raise AnalysisValidationError(f"Missing classification: {category}")
    wide=wide.rename(columns=COUNTS)
    for name in COUNTS.values():
        wide[name]=wide[name].astype("int64")
    count_names=list(COUNTS.values())
    wide["n_teams"]=wide[count_names].sum(axis=1)
    if (wide.n_teams<=0).any():
        raise AnalysisValidationError("A C5 group has zero total classified teams.")
    keep=["municipality_ibge_code","municipality_name","uf","region",POP,MEDIAN,MEAN]
    panel=wide.merge(cov[keep],on="municipality_ibge_code",how="left",validate="many_to_one",
                     suffixes=("_siaps","_ibge"),indicator=True)
    matched=panel._merge.eq("both")
    if (panel.loc[matched,"uf_siaps"].astype(str)!=panel.loc[matched,"uf_ibge"].astype(str)).any():
        raise AnalysisValidationError("SIAPS/IBGE UF mismatch.")
    if (panel.loc[matched,"region_siaps"].astype(str)!=panel.loc[matched,"region_ibge"].astype(str)).any():
        raise AnalysisValidationError("SIAPS/IBGE macroregion mismatch.")
    panel["has_2022_covariates"]=matched
    panel["uf"]=panel.uf_siaps
    panel["region"]=panel.region_siaps
    panel["municipality_name"]=panel.municipality_name_siaps
    panel=panel.drop(columns=["_merge","uf_siaps","uf_ibge","region_siaps","region_ibge",
                              "municipality_name_siaps","municipality_name_ibge"])
    panel["proportion_optimo"]=panel.n_otimo/panel.n_teams
    panel["proportion_regular_suficiente"]=(panel.n_regular+panel.n_suficiente)/panel.n_teams
    return panel


def complete_case_panel(panel:pd.DataFrame,income_variable:str)->pd.DataFrame:
    return panel.dropna(subset=[income_variable,POP,"region"]).loc[
        lambda frame: frame[POP]>0
    ].copy()


def describe(panel:pd.DataFrame)->pd.DataFrame:
    rows=[]
    for period in PERIODS:
        for team_type in TYPES:
            d=panel[(panel.quadrimester==period)&(panel.team_type==team_type)]
            row={"quadrimester":period,"team_type":team_type,
                 "municipalities_with_c5":int(d.municipality_ibge_code.nunique()),
                 "municipality_type_groups":len(d),
                 "municipalities_with_2022_covariates":int(d.loc[d.has_2022_covariates,"municipality_ibge_code"].nunique())}
            for col in COUNTS.values():
                row[col]=int(d[col].sum())
            row["n_teams"]=int(d.n_teams.sum())
            for col in COUNTS.values():
                row["pct_"+col[2:]]=100*row[col]/row["n_teams"] if row["n_teams"] else math.nan
            rows.append(row)
    return pd.DataFrame(rows)


def fit_models(panel:pd.DataFrame,income:str,label:str)->tuple[pd.DataFrame,pd.DataFrame,dict]:
    unique=panel[["municipality_ibge_code",income]].dropna().drop_duplicates("municipality_ibge_code")
    inc_mean=float(unique[income].mean())
    inc_sd=float(unique[income].std(ddof=1))
    if not np.isfinite(inc_sd) or inc_sd<=0:
        raise AnalysisValidationError(f"Cannot standardize {income}.")
    coef_rows=[]
    effect_rows=[]
    meta={"exposure":label,"income_mean":inc_mean,"income_sd":inc_sd,"models":{}}
    for team_type in TYPES:
        d=complete_case_panel(panel[(panel.team_type==team_type)],income)
        if d.municipality_ibge_code.nunique()<50:
            raise AnalysisValidationError(f"Too few complete cases for {team_type}.")
        d["income_z"]=(d[income]-inc_mean)/inc_sd
        log_pop=np.log(d[POP].astype(float))
        pop_sd=float(log_pop.std(ddof=1))
        if not np.isfinite(pop_sd) or pop_sd<=0:
            raise AnalysisValidationError("Cannot standardize log population.")
        d["population_log_z"]=(log_pop-float(log_pop.mean()))/pop_sd
        d["quadrimester"]=pd.Categorical(d.quadrimester,categories=list(PERIODS),ordered=True)
        d["region"]=d.region.astype("category")
        formula="proportion_optimo ~ income_z * C(quadrimester) + population_log_z + C(region)"
        model=smf.gee(formula,groups="municipality_ibge_code",data=d,
                      family=sm.families.Binomial(),cov_struct=sm.cov_struct.Exchangeable(),
                      weights=d.n_teams.astype(float))
        fit=model.fit(maxiter=100,cov_type="robust")
        params=fit.params
        covmat=np.asarray(fit.cov_params(),dtype=float)
        if not np.isfinite(np.asarray(params,dtype=float)).all() or not np.isfinite(covmat).all():
            raise AnalysisValidationError(f"Non-finite GEE coefficients for {team_type}.")
        ci=np.asarray(fit.conf_int(),dtype=float)
        for i,term in enumerate(params.index):
            coef_rows.append({"exposure":label,"team_type":team_type,"term":term,
                "beta_log_odds":float(params.iloc[i]),"robust_se":float(fit.bse.iloc[i]),
                "p_value":float(fit.pvalues.iloc[i]),"ci95_beta_low":float(ci[i,0]),
                "ci95_beta_high":float(ci[i,1]),"odds_ratio":float(np.exp(params.iloc[i]))})
        names=list(params.index)
        ix=[i for i,n in enumerate(names) if n.startswith("income_z:C(quadrimester)[T.")]
        if len(ix)!=len(PERIODS)-1:
            raise AnalysisValidationError(f"Missing income-period interaction for {team_type}.")
        beta=np.asarray(params.iloc[ix],dtype=float)
        cov_inter=covmat[np.ix_(ix,ix)]
        wald=float(beta.T@np.linalg.pinv(cov_inter)@beta)
        interaction_p=float(chi2.sf(wald,len(ix)))
        for period in PERIODS:
            contrast=np.zeros(len(names))
            contrast[names.index("income_z")]=1
            if period!=PERIODS[0]:
                term=f"income_z:C(quadrimester)[T.{period}]"
                if term not in names:
                    raise AnalysisValidationError(f"Missing contrast term: {term}")
                contrast[names.index(term)]=1
            estimate=float(contrast@np.asarray(params,dtype=float))
            se=float(np.sqrt(max(0.0,contrast@covmat@contrast)))
            z=estimate/se if se>0 else math.nan
            effect_rows.append({"exposure":label,"team_type":team_type,"quadrimester":period,
                "complete_case_municipalities":int(d.municipality_ibge_code.nunique()),
                "municipality_period_observations":len(d),"classified_teams_in_model":int(d.n_teams.sum()),
                "odds_ratio_per_1sd_higher_income":float(np.exp(estimate)),
                "ci95_low":float(np.exp(estimate-1.96*se)),
                "ci95_high":float(np.exp(estimate+1.96*se)),
                "p_value":float(2*norm.sf(abs(z))) if np.isfinite(z) else math.nan,
                "interaction_wald_chi2":wald,"interaction_df":len(ix),
                "interaction_p_value":interaction_p})
        meta["models"][team_type]={"formula":formula,"covariance":"exchangeable",
            "standard_errors":"robust sandwich","complete_case_municipalities":int(d.municipality_ibge_code.nunique()),
            "municipality_period_observations":len(d),"classified_teams":int(d.n_teams.sum()),
            "converged":bool(getattr(fit,"converged",True))}
    return pd.DataFrame(coef_rows),pd.DataFrame(effect_rows),meta


def write_outputs(panel,desc,median_effects,mean_effects,coefficients,provenance,models):
    RESULTS.mkdir(exist_ok=True)
    FIGURES.mkdir(exist_ok=True)
    desc.to_csv(RESULTS/"c5_descriptive_by_period_type.csv",index=False)
    panel.to_csv(RESULTS/"c5_municipality_period_panel.csv",index=False)
    pd.concat([median_effects,mean_effects],ignore_index=True).to_csv(RESULTS/"c5_gee_period_effects.csv",index=False)
    coefficients.to_csv(RESULTS/"c5_gee_model_coefficients.csv",index=False)
    fig,ax=plt.subplots(figsize=(9,5.5))
    for team_type in TYPES:
        d=desc[desc.team_type==team_type]
        ax.plot(d.quadrimester,d.pct_otimo,marker="o",linewidth=2,label=team_type)
    ax.set_title("Proporção de equipes classificadas como Ótimo no C5")
    ax.set_xlabel("Quadrimestre")
    ax.set_ylabel("Equipes Ótimo (%)")
    ax.set_ylim(0,100)
    ax.grid(True,alpha=.25)
    ax.legend(title="Tipo de equipe")
    fig.tight_layout()
    fig.savefig(FIGURES/"c5_share_otimo_by_period.png",dpi=180)
    plt.close(fig)

    lines=["# Resultados automatizados — rascunho de trabalho","",
        f"Execução UTC: {datetime.now(timezone.utc).isoformat()}","",
        "O C5 representa classificações de equipes baseadas em práticas assistenciais registradas. "
        "Não mede controle pressórico individual, prevalência ou desfechos clínicos. "
        "As análises são ecológicas e não permitem inferência causal ou individual.","",
        "## Descrição por período e tipo de equipe","",
        "| Período | Tipo | Municípios | Equipes | Ótimo, n (%) | Bom, n (%) | Suficiente, n (%) | Regular, n (%) |",
        "|---|---|---:|---:|---:|---:|---:|---:|"]
    for _,r in desc.iterrows():
        lines.append(f"| {r.quadrimester} | {r.team_type} | {int(r.municipalities_with_c5)} | "
            f"{int(r.n_teams):,} | {int(r.n_otimo):,} ({r.pct_otimo:.2f}%) | "
            f"{int(r.n_bom):,} ({r.pct_bom:.2f}%) | {int(r.n_suficiente):,} ({r.pct_suficiente:.2f}%) | "
            f"{int(r.n_regular):,} ({r.pct_regular:.2f}%) |")
    lines.extend(["","## Associação entre renda municipal e classificação Ótimo","",
        "GEE binomial separado por tipo, município como cluster, correlação de trabalho exchangeable, "
        "erros-padrão robustos, ajuste por quadrimestre, macrorregião e log da população de 2022. "
        "OR por 1 DP maior de rendimento; associações ecológicas, não causais.","",
        "| Exposição | Tipo | Período | OR | IC95% | p | p interação |",
        "|---|---|---|---:|---:|---:|---:|"])
    for label,df in (("Mediano",median_effects),("Médio (sensibilidade)",mean_effects)):
        for _,r in df.iterrows():
            lines.append(f"| {label} | {r.team_type} | {r.quadrimester} | "
                f"{r.odds_ratio_per_1sd_higher_income:.3f} | {r.ci95_low:.3f}–{r.ci95_high:.3f} | "
                f"{r.p_value:.4g} | {r.interaction_p_value:.4g} |")
    lines.extend(["","## Proveniência","",
        f"- Coleta SIAPS: {provenance.get('retrieved_at_utc')}.",
        f"- Extratos brutos gzip conferidos por SHA-256: {provenance['raw_file_count_verified']}.",
        f"- Grupos município × quadrimestre × tipo: {len(panel):,}.",
        f"- Grupos sem covariáveis Censo 2022: {int((~panel.has_2022_covariates).sum())}.",
        "- Municípios criados após o Censo não recebem renda ou população imputadas.",
        "",
        "Saída automatizada para revisão científica do único autor. O protocolo 0.4 é posterior à coleta; "
        "as análises são exploratórias, não pré-registradas prospectivamente."])
    (RESULTS/"c5_preliminary_results.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    analysis_manifest={"generated_at_utc":datetime.now(timezone.utc).isoformat(),
        "source_provenance":provenance,"panel_rows":int(len(panel)),
        "municipalities":int(panel.municipality_ibge_code.nunique()),
        "groups_missing_2022_covariates":int((~panel.has_2022_covariates).sum()),
        "periods":list(PERIODS),"team_types_separate":list(TYPES),
        "primary_outcome":"proportion of C5 classified teams in Ótimo",
        "primary_exposure":MEDIAN,"sensitivity_exposure":MEAN,
        "model":"binomial GEE; municipality cluster; exchangeable; robust sandwich",
        "median_models":models["median"],"mean_sensitivity_models":models["mean"],
        "software":{"python":platform.python_version(),"pandas":pd.__version__,
            "numpy":np.__version__,"scipy":scipy.__version__,
            "statsmodels":statsmodels.__version__,"matplotlib":matplotlib.__version__},
        "interpretation":"aggregate team classifications only; no individual clinical outcomes; not causal"}
    (RESULTS/"c5_analysis_manifest.json").write_text(json.dumps(analysis_manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")


def main()->int:
    provenance=verify_sources()
    c5=pd.read_csv(C5,dtype={"municipality_ibge_code":str})
    cov=pd.read_csv(IBGE,dtype={"municipality_ibge_code":str})
    if len(c5)!=provenance.get("manifest_rows"):
        raise AnalysisValidationError("C5 row count differs from manifest.")
    if set(c5.quadrimester.unique())!=set(PERIODS) or set(c5.team_type.unique())!=set(TYPES):
        raise AnalysisValidationError("C5 processed data do not contain all expected periods/types.")
    panel=build_panel(c5,cov)
    desc=describe(panel)
    median_coefs,median_effects,median_meta=fit_models(panel,MEDIAN,"rendimento mediano")
    mean_coefs,mean_effects,mean_meta=fit_models(panel,MEAN,"rendimento médio")
    write_outputs(panel,desc,median_effects,mean_effects,
        pd.concat([median_coefs,mean_coefs],ignore_index=True),
        provenance,{"median":median_meta,"mean":mean_meta})
    print(json.dumps({"status":"analysis_complete","panel_rows":len(panel),
        "municipalities":int(panel.municipality_ibge_code.nunique()),
        "groups_missing_2022_covariates":int((~panel.has_2022_covariates).sum()),
        "descriptive_rows":len(desc),"period_effect_rows":len(median_effects)+len(mean_effects)},
        ensure_ascii=False))
    return 0


if __name__=="__main__":
    raise SystemExit(main())
