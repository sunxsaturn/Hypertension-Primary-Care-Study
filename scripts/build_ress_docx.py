#!/usr/bin/env python3
"""Build a blinded RESS manuscript DOCX from the canonical Markdown source.

The script intentionally rejects author-identifying metadata in the blinded file
and checks the RESS Original Article limits before writing the Word document.
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "manuscript/pt-BR/artigo-RESS-v1.5-submissao-cega.md"
OUTPUT = ROOT / "dist/artigo-RESS-v1.5-submissao-cega.docx"

PII_PATTERNS = [
    r"Maur[ií]cio Nascimento Giamassi",
    r"mauricio\.ngiamassi",
    r"0009-0007-2304-5147",
]


def words(text: str) -> int:
    return len(re.findall(r"\b[\wÀ-ÿ][\wÀ-ÿ'’.-]*\b", text, flags=re.UNICODE))


def set_run_font(run, size: float = 12, bold: bool | None = None, italic: bool | None = None) -> None:
    run.font.name = "Times New Roman"
    run._element.get_or_add_rPr().rFonts.set(qn("w:ascii"), "Times New Roman")
    run._element.get_or_add_rPr().rFonts.set(qn("w:hAnsi"), "Times New Roman")
    run._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), "Times New Roman")
    run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic


def set_cell_shading(cell, fill: str = "EAEAEA") -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), fill)
    tc_pr.append(shading)


def set_cell_margins(cell, top=70, start=70, bottom=70, end=70) -> None:
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for m, v in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{m}"))
        if node is None:
            node = OxmlElement(f"w:{m}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(v))
        node.set(qn("w:type"), "dxa")


def set_repeat_table_header(row) -> None:
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def set_table_borders(table, color="A6A6A6", size="4") -> None:
    tbl = table._tbl
    tbl_pr = tbl.tblPr
    borders = tbl_pr.first_child_found_in("w:tblBorders")
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        tag = f"w:{edge}"
        element = borders.find(qn(tag))
        if element is None:
            element = OxmlElement(tag)
            borders.append(element)
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), size)
        element.set(qn("w:space"), "0")
        element.set(qn("w:color"), color)


def add_hyperlink(paragraph, text: str, url: str) -> None:
    part = paragraph.part
    rid = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), rid)
    run = OxmlElement("w:r")
    r_pr = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "000000")
    r_pr.append(color)
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    r_pr.append(underline)
    run.append(r_pr)
    text_node = OxmlElement("w:t")
    text_node.text = text
    run.append(text_node)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)


def add_inline(paragraph, text: str, size=12, force_bold=False) -> None:
    token = re.compile(r"(\*\*.+?\*\*|\*.+?\*|\[[^\]]+\]\(https?://[^)]+\))")
    pos = 0
    for match in token.finditer(text):
        if match.start() > pos:
            run = paragraph.add_run(text[pos:match.start()])
            set_run_font(run, size=size, bold=force_bold)
        value = match.group(0)
        if value.startswith("**"):
            run = paragraph.add_run(value[2:-2])
            set_run_font(run, size=size, bold=True)
        elif value.startswith("*"):
            run = paragraph.add_run(value[1:-1])
            set_run_font(run, size=size, italic=True, bold=force_bold)
        else:
            label, url = re.match(r"\[([^\]]+)\]\((https?://[^)]+)\)", value).groups()
            add_hyperlink(paragraph, label, url)
        pos = match.end()
    if pos < len(text):
        run = paragraph.add_run(text[pos:])
        set_run_font(run, size=size, bold=force_bold)


def style_paragraph(paragraph, size=12, align=WD_ALIGN_PARAGRAPH.LEFT) -> None:
    paragraph.alignment = align
    paragraph.paragraph_format.space_before = Pt(0)
    paragraph.paragraph_format.space_after = Pt(0)
    paragraph.paragraph_format.line_spacing = 1.0
    for run in paragraph.runs:
        set_run_font(run, size=size)


def add_body_paragraph(doc, text: str, style=None, size=12):
    paragraph = doc.add_paragraph(style=style)
    paragraph.paragraph_format.space_before = Pt(0)
    paragraph.paragraph_format.space_after = Pt(0)
    paragraph.paragraph_format.line_spacing = 1.0
    add_inline(paragraph, text, size=size)
    return paragraph


def parse_table(lines: list[str]) -> list[list[str]]:
    result = []
    for line in lines:
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{3,}:?", c.replace(" ", "")) for c in cells):
            continue
        result.append(cells)
    return result


def add_markdown_table(doc, lines: list[str]) -> None:
    rows = parse_table(lines)
    if not rows:
        return
    cols = max(len(row) for row in rows)
    table = doc.add_table(rows=len(rows), cols=cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    table.style = "Table Grid"
    set_table_borders(table)
    set_repeat_table_header(table.rows[0])
    for i, row in enumerate(rows):
        for j in range(cols):
            cell = table.cell(i, j)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            set_cell_margins(cell)
            value = row[j] if j < len(row) else ""
            cell.text = ""
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if j == 0 else WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            add_inline(p, value, size=8.5 if cols >= 7 else 9)
            if i == 0:
                set_cell_shading(cell)
                for r in p.runs:
                    r.bold = True
            for r in p.runs:
                set_run_font(r, size=8.5 if cols >= 7 else 9, bold=(i == 0))
    # Prevent rows from breaking across pages.
    for row in table.rows:
        tr_pr = row._tr.get_or_add_trPr()
        cant_split = OxmlElement("w:cantSplit")
        tr_pr.append(cant_split)
    doc.add_paragraph()


def add_ethics_box(doc, quote_lines: list[str]) -> None:
    text = " ".join(line.lstrip("> ").strip() for line in quote_lines)
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    cell = table.cell(0, 0)
    set_cell_shading(cell, "F2F2F2")
    set_cell_margins(cell, top=120, start=140, bottom=120, end=140)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    add_inline(p, text, size=10)
    for run in p.runs:
        set_run_font(run, size=10)
    set_table_borders(table, color="B7B7B7", size="6")
    doc.add_paragraph()


def add_page_field(paragraph) -> None:
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run()
    set_run_font(run, size=9)
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    text = OxmlElement("w:t")
    text.text = "1"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.append(begin)
    run._r.append(instr)
    run._r.append(separate)
    run._r.append(text)
    run._r.append(end)


def main() -> None:
    if not SOURCE.exists():
        raise SystemExit(f"Missing manuscript source: {SOURCE}")
    source = SOURCE.read_text(encoding="utf-8")
    for pattern in PII_PATTERNS:
        if re.search(pattern, source, flags=re.IGNORECASE):
            raise SystemExit(f"Blinded manuscript contains identifying information matching: {pattern}")

    intro = source.find("## Introdução")
    references = source.find("## Referências")
    if intro < 0 or references < 0 or references <= intro:
        raise SystemExit("Could not locate Introduction and References sections.")
    abstract_start = source.find("**Resumo**")
    body_word_count = words(source[intro:references])
    abstract_word_count = words(source[abstract_start:intro]) if abstract_start >= 0 else 0
    ref_block = source[references:source.find("## Tabelas", references)]
    ref_count = len(re.findall(r"(?m)^\d+\.\s", ref_block))
    table_count = len(re.findall(r"(?m)^\*\*Tabela \d+\.", source))
    if body_word_count > 3000:
        raise SystemExit(f"RESS main text is over 3,000 words: {body_word_count}")
    if abstract_word_count > 250:
        raise SystemExit(f"Abstract is over 250 words: {abstract_word_count}")
    if ref_count > 30 or table_count > 5:
        raise SystemExit(f"RESS limits exceeded: references={ref_count}; tables={table_count}")

    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(1.5)
    sec.bottom_margin = Cm(1.5)
    sec.left_margin = Cm(1.5)
    sec.right_margin = Cm(1.5)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal._element.rPr.rFonts.set(qn("w:ascii"), "Times New Roman")
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Times New Roman")
    normal.font.size = Pt(12)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(0)
    normal.paragraph_format.line_spacing = 1.0
    for style_name in ("Heading 1", "Heading 2"):
        st = doc.styles[style_name]
        st.font.name = "Times New Roman"
        st._element.rPr.rFonts.set(qn("w:ascii"), "Times New Roman")
        st._element.rPr.rFonts.set(qn("w:hAnsi"), "Times New Roman")
        st.font.size = Pt(12)
        st.font.bold = True
        st.font.color.rgb = None
        st.paragraph_format.space_before = Pt(8 if style_name == "Heading 1" else 4)
        st.paragraph_format.space_after = Pt(2)
        st.paragraph_format.keep_with_next = True
        st.paragraph_format.line_spacing = 1.0

    lines = source.splitlines()
    i = 0
    first_heading = True
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if line.startswith("# "):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_after = Pt(8)
            p.paragraph_format.keep_with_next = True
            add_inline(p, line[2:], size=14, force_bold=True)
            for r in p.runs:
                set_run_font(r, size=14, bold=True)
            i += 1
            continue
        if line.startswith(">"):
            quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip())
                i += 1
            add_ethics_box(doc, quote)
            continue
        if line.startswith("## "):
            title = line[3:].strip()
            p = doc.add_paragraph(style="Heading 1")
            add_inline(p, title, size=12, force_bold=True)
            i += 1
            continue
        if line.startswith("### "):
            title = line[4:].strip()
            p = doc.add_paragraph(style="Heading 2")
            add_inline(p, title, size=12, force_bold=True)
            i += 1
            continue
        if line.startswith("|"):
            table_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i].strip())
                i += 1
            add_markdown_table(doc, table_lines)
            continue
        if line.startswith("- "):
            while i < len(lines) and lines[i].strip().startswith("- "):
                item = lines[i].strip()[2:]
                p = doc.add_paragraph(style="List Bullet")
                p.paragraph_format.left_indent = Cm(0.5)
                p.paragraph_format.first_line_indent = Cm(-0.25)
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.0
                add_inline(p, item, size=12)
                i += 1
            continue
        if re.match(r"^\d+\.\s", line):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.55)
            p.paragraph_format.first_line_indent = Cm(-0.55)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.0
            add_inline(p, line, size=10)
            i += 1
            continue
        # Join wrapped Markdown source lines into a single Word paragraph.
        paragraph_lines = [line]
        i += 1
        while i < len(lines):
            candidate = lines[i].strip()
            if (not candidate or candidate.startswith(("# ", "## ", "### ", ">", "|", "- "))
                or re.match(r"^\d+\.\s", candidate)):
                break
            paragraph_lines.append(candidate)
            i += 1
        text = " ".join(paragraph_lines)
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.0
        add_inline(p, text, size=12)
        if text.startswith("Os dados públicos agregados, as bases derivadas"):
            p.paragraph_format.keep_together = True
        if text.startswith("**Tabela ") or text.startswith("*Fonte:*"):
            p.paragraph_format.keep_with_next = text.startswith("**Tabela ")
            if text.startswith("**Tabela 3."):
                p.paragraph_format.page_break_before = True
            for r in p.runs:
                set_run_font(r, size=10 if text.startswith("*Fonte:*") else 10)

    # Footer page number, no identifying information in document properties.
    for section in doc.sections:
        add_page_field(section.footer.paragraphs[0])
    props = doc.core_properties
    props.title = "Manuscrito cego — Artigo original RESS"
    props.subject = "Estudo ecológico transversal C5/SIAPS"
    props.author = ""
    props.last_modified_by = ""
    props.comments = ""
    props.keywords = "RESS; manuscrito cego; epidemiologia"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUTPUT)
    print(f"Created: {OUTPUT}")
    print(f"Body words (Introduction to References): {body_word_count}")
    print(f"Abstract words: {abstract_word_count}")
    print(f"References: {ref_count}; tables: {table_count}")
    print("PII scan: passed")


if __name__ == "__main__":
    main()
