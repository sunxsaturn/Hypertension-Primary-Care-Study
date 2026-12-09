from __future__ import annotations
import sys
import unittest
from pathlib import Path
import pandas as pd
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from analysis.analyze_c5_income import MEDIAN,MEAN,POP,build_panel,describe,complete_case_panel


class C5AnalysisTests(unittest.TestCase):
    def setUp(self):
        counts={"Ótimo":3,"Bom":2,"Suficiente":1,"Regular":0}
        rows=[]
        for code in ("1100015","1100023"):
            for category,n in counts.items():
                rows.append({"municipality_ibge_code":code,"municipality_name":f"Municipality {code}",
                    "uf":"RO","region":"Norte","quadrimester":"2025Q1","team_type":"eSF",
                    "classification":category,"team_count":n})
        self.c5=pd.DataFrame(rows)
        self.cov=pd.DataFrame([{"municipality_ibge_code":"1100015",
            "municipality_name":"Municipality 1100015","uf":"RO","region":"Norte",
            POP:10000,MEDIAN:900.0,MEAN:1200.0}])

    def test_explicit_zero_categories_and_grouped_counts(self):
        panel=build_panel(self.c5,self.cov)
        first=panel.loc[panel.municipality_ibge_code=="1100015"].iloc[0]
        self.assertEqual(int(first.n_teams),6)
        self.assertEqual(int(first.n_otimo),3)
        self.assertEqual(int(first.n_regular),0)
        self.assertAlmostEqual(float(first.proportion_optimo),.5)

    def test_post_census_municipality_is_not_imputed(self):
        panel=build_panel(self.c5,self.cov)
        second=panel.loc[panel.municipality_ibge_code=="1100023"].iloc[0]
        self.assertFalse(bool(second.has_2022_covariates))
        self.assertTrue(pd.isna(second[MEDIAN]))
        eligible=complete_case_panel(panel,MEDIAN)
        self.assertEqual(set(eligible.municipality_ibge_code),{"1100015"})

    def test_descriptive_table_counts_every_team(self):
        summary=describe(build_panel(self.c5,self.cov)).iloc[0]
        self.assertEqual(int(summary.n_teams),12)
        self.assertEqual(int(summary.n_otimo),6)
        self.assertAlmostEqual(float(summary.pct_otimo),50)

    def test_missing_category_fails_validation(self):
        incomplete=self.c5.drop(self.c5.index[
            (self.c5.municipality_ibge_code=="1100015")&
            (self.c5.classification=="Regular")][0])
        with self.assertRaises(RuntimeError):
            build_panel(incomplete,self.cov)


if __name__=="__main__":
    unittest.main()
