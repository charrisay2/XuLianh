# -*- coding: utf-8 -*-
"""
docx_kit.py - Bo cong cu tao bao cao Word theo dung dinh dang mau
cua Hoc vien Hang khong Viet Nam (Times New Roman 13, gian dong 1.5,
le trai 3cm / phai 2cm / tren 2cm / duoi 2cm, chu thich hinh - bang).

Dung lai file mau lam khuon (styles, kho giay, le) roi xoa phan than,
sau do ghi lai noi dung moi -> giu duoc dung dinh dang cua truong.
"""
import os
import re

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import (WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING,
                            WD_TAB_ALIGNMENT, WD_TAB_LEADER)
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

FONT = "Times New Roman"


def _set_run_font(run, size=13, bold=False, italic=False, color=None):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color is not None:
        run.font.color.rgb = color
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(attr), FONT)


def _add_rich_text(paragraph, text, size=13, bold=False, italic=False):
    """Ho tro **dam** va *nghieng* trong chuoi."""
    tokens = re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", text)
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**"):
            r = paragraph.add_run(tok[2:-2])
            _set_run_font(r, size, True, italic)
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            r = paragraph.add_run(tok[1:-1])
            _set_run_font(r, size, bold, True)
        else:
            r = paragraph.add_run(tok)
            _set_run_font(r, size, bold, italic)


def _shade(cell, hex_color):
    tcpr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tcpr.append(shd)


def _repeat_header(row):
    trpr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    trpr.append(el)


def _no_split(row):
    """Khong cho mot dong cua bang bi cat doi giua hai trang."""
    trpr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:cantSplit")
    el.set(qn("w:val"), "true")
    trpr.append(el)


class Builder:
    def __init__(self, template_path, out_path):
        self.doc = Document(template_path)
        self.out_path = out_path
        body = self.doc.element.body
        for child in list(body):
            if child.tag == qn("w:sectPr"):
                continue
            body.remove(child)
        # mac dinh toan van ban: Times New Roman 13
        style = self.doc.styles["Normal"]
        style.font.name = FONT
        style.font.size = Pt(13)
        rpr = style.element.get_or_add_rPr()
        rfonts = rpr.find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts")
            rpr.append(rfonts)
        for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rfonts.set(qn(attr), FONT)
        self._ensure_heading3()
        self.fig_no = {}
        self.tab_no = {}
        self.fig_list = []   # [(nhan, chu thich)] theo dung thu tu xuat hien
        self.tab_list = []

    def _ensure_heading3(self):
        """Mau cua truong chi co Heading 1/2 -> tao Heading 3 (co outline level 3)."""
        names = [s.name for s in self.doc.styles]
        if "Heading 3" in names:
            return
        st = self.doc.styles.add_style("Heading 3", WD_STYLE_TYPE.PARAGRAPH)
        st.base_style = self.doc.styles["Heading 2"]
        st.font.name = FONT
        st.font.size = Pt(13)
        st.font.bold = True
        st.font.italic = True
        ppr = st.element.get_or_add_pPr()
        ol = OxmlElement("w:outlineLvl")
        ol.set(qn("w:val"), "2")
        ppr.append(ol)

    # ------------------------------------------------------------------
    # Tieu de
    # ------------------------------------------------------------------
    def h1(self, text, page_break=True, size=16):
        p = self.doc.add_paragraph(style="Heading 1")
        pf = p.paragraph_format
        pf.page_break_before = page_break
        pf.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf.space_before = Pt(6)
        pf.space_after = Pt(14)
        pf.first_line_indent = Cm(0)
        pf.line_spacing = 1.3
        _add_rich_text(p, text, size=size, bold=True, italic=False)
        for r in p.runs:
            r.font.color.rgb = RGBColor(0, 0, 0)
        return p

    def h2(self, text, size=14):
        p = self.doc.add_paragraph(style="Heading 2")
        pf = p.paragraph_format
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.space_before = Pt(12)
        pf.space_after = Pt(6)
        pf.first_line_indent = Cm(0)
        pf.line_spacing = 1.3
        _add_rich_text(p, text, size=size, bold=True)
        for r in p.runs:
            r.font.color.rgb = RGBColor(0, 0, 0)
        return p

    def h3(self, text, size=13):
        p = self.doc.add_paragraph(style="Heading 3")
        pf = p.paragraph_format
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.space_before = Pt(10)
        pf.space_after = Pt(4)
        pf.first_line_indent = Cm(0)
        pf.line_spacing = 1.3
        _add_rich_text(p, text, size=size, bold=True, italic=True)
        for r in p.runs:
            r.font.color.rgb = RGBColor(0, 0, 0)
        return p

    # ------------------------------------------------------------------
    # Doan van
    # ------------------------------------------------------------------
    def p(self, text, indent=True, align="justify", size=13,
          space_before=0, space_after=6, line=1.5, italic=False, bold=False):
        p = self.doc.add_paragraph()
        pf = p.paragraph_format
        pf.alignment = {"justify": WD_ALIGN_PARAGRAPH.JUSTIFY,
                        "center": WD_ALIGN_PARAGRAPH.CENTER,
                        "left": WD_ALIGN_PARAGRAPH.LEFT,
                        "right": WD_ALIGN_PARAGRAPH.RIGHT}[align]
        pf.first_line_indent = Cm(1.0) if indent else Cm(0)
        pf.space_before = Pt(space_before)
        pf.space_after = Pt(space_after)
        pf.line_spacing = line
        _add_rich_text(p, text, size=size, bold=bold, italic=italic)
        return p

    def bullet(self, text, size=13, dash="–"):
        p = self.doc.add_paragraph()
        pf = p.paragraph_format
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        pf.left_indent = Cm(1.0)
        pf.first_line_indent = Cm(-0.5)
        pf.space_after = Pt(4)
        pf.line_spacing = 1.5
        _add_rich_text(p, f"{dash} {text}", size=size)
        return p

    def numbered(self, idx, text, size=13):
        p = self.doc.add_paragraph()
        pf = p.paragraph_format
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        pf.left_indent = Cm(1.0)
        pf.first_line_indent = Cm(-0.5)
        pf.space_after = Pt(4)
        pf.line_spacing = 1.5
        _add_rich_text(p, f"{idx}. {text}", size=size)
        return p

    def blank(self, size=13):
        p = self.doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run("")
        _set_run_font(r, size)
        return p

    def code(self, lines, size=10.5, font="Consolas"):
        for ln in lines:
            p = self.doc.add_paragraph()
            pf = p.paragraph_format
            pf.first_line_indent = Cm(0)
            pf.left_indent = Cm(0.5)
            pf.space_before = Pt(0)
            pf.space_after = Pt(0)
            pf.line_spacing = 1.0
            r = p.add_run(ln)
            r.font.name = font
            r.font.size = Pt(size)
            rpr = r._element.get_or_add_rPr()
            rf = rpr.find(qn("w:rFonts"))
            if rf is None:
                rf = OxmlElement("w:rFonts")
                rpr.append(rf)
            for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
                rf.set(qn(a), font)

    def page_break(self):
        p = self.doc.add_paragraph()
        p.add_run().add_break(WD_BREAK.PAGE)

    # ------------------------------------------------------------------
    # Hinh anh
    # ------------------------------------------------------------------
    def fig(self, path, chapter, caption, width_cm=15.0, space_before=6):
        p = self.doc.add_paragraph()
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.keep_with_next = True
        p.add_run().add_picture(path, width=Cm(width_cm))

        n = self.fig_no.get(chapter, 0) + 1
        self.fig_no[chapter] = n
        c = self.doc.add_paragraph()
        c.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        c.paragraph_format.space_before = Pt(2)
        c.paragraph_format.space_after = Pt(12)
        c.paragraph_format.first_line_indent = Cm(0)
        c.paragraph_format.line_spacing = 1.15
        r = c.add_run(f"Hình {chapter}.{n}. {caption}")
        _set_run_font(r, 12, italic=True)
        self.fig_list.append((f"Hình {chapter}.{n}", caption))
        return f"Hình {chapter}.{n}"

    # ------------------------------------------------------------------
    # Bang
    # ------------------------------------------------------------------
    def table(self, chapter, caption, headers, rows, widths_cm=None,
              font_size=11.5, align_cols=None, header_fill="D9E2F3"):
        c = self.doc.add_paragraph()
        c.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        c.paragraph_format.space_before = Pt(10)
        c.paragraph_format.space_after = Pt(4)
        c.paragraph_format.first_line_indent = Cm(0)
        c.paragraph_format.keep_with_next = True
        n = self.tab_no.get(chapter, 0) + 1
        self.tab_no[chapter] = n
        label = f"Bảng {chapter}.{n}. {caption}" if chapter else caption
        r = c.add_run(label)
        _set_run_font(r, 12, bold=True)
        if chapter:
            self.tab_list.append((f"Bảng {chapter}.{n}", caption))

        t = self.doc.add_table(rows=1, cols=len(headers))
        t.style = "Table Grid"
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False

        hdr = t.rows[0]
        _repeat_header(hdr)
        for i, h in enumerate(headers):
            cell = hdr.cells[i]
            cell.text = ""
            p = cell.paragraphs[0]
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.0
            _add_rich_text(p, h, size=font_size, bold=True)
            _shade(cell, header_fill)

        for row in rows:
            cells = t.add_row().cells
            _no_split(t.rows[-1])
            for i, val in enumerate(row):
                cell = cells[i]
                cell.text = ""
                al = "left"
                if align_cols and i < len(align_cols):
                    al = align_cols[i]
                # Cho phep xuong dong trong o bang bang ky tu \n
                for k, part in enumerate(str(val).split("\n")):
                    p = cell.paragraphs[0] if k == 0 else cell.add_paragraph()
                    p.paragraph_format.alignment = {"left": WD_ALIGN_PARAGRAPH.LEFT,
                                                    "center": WD_ALIGN_PARAGRAPH.CENTER,
                                                    "right": WD_ALIGN_PARAGRAPH.RIGHT}[al]
                    p.paragraph_format.space_before = Pt(2)
                    p.paragraph_format.space_after = Pt(2)
                    p.paragraph_format.line_spacing = 1.0
                    _add_rich_text(p, part, size=font_size)

        if widths_cm:
            for row in t.rows:
                for i, w in enumerate(widths_cm):
                    if i < len(row.cells):
                        row.cells[i].width = Cm(w)

        sp = self.doc.add_paragraph()
        sp.paragraph_format.space_after = Pt(8)
        sp.paragraph_format.line_spacing = 1.0
        _set_run_font(sp.add_run(""), 6)
        return f"Bảng {chapter}.{n}"

    # ------------------------------------------------------------------
    # Muc luc / chan trang
    # ------------------------------------------------------------------
    def toc(self, levels="1-2"):
        p = self.doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run()
        _set_run_font(r, 13)

        fld_begin = OxmlElement("w:fldChar")
        fld_begin.set(qn("w:fldCharType"), "begin")
        instr = OxmlElement("w:instrText")
        instr.set(qn("xml:space"), "preserve")
        instr.text = f'TOC \\o "{levels}" \\h \\z \\u'
        fld_sep = OxmlElement("w:fldChar")
        fld_sep.set(qn("w:fldCharType"), "separate")
        txt = OxmlElement("w:t")
        txt.text = "Mục lục sẽ hiển thị sau khi cập nhật trường (Ctrl+A rồi F9)."
        fld_end = OxmlElement("w:fldChar")
        fld_end.set(qn("w:fldCharType"), "end")
        for el in (fld_begin, instr, fld_sep, txt, fld_end):
            r._r.append(el)

    def toc_entry(self, label, caption, page, width_cm=15.5):
        """Mot dong trong danh muc hinh ve / bang: nhan + chu thich + so trang."""
        p = self.doc.add_paragraph()
        pf = p.paragraph_format
        pf.first_line_indent = Cm(0)
        pf.left_indent = Cm(0)
        pf.space_before = Pt(0)
        pf.space_after = Pt(3)
        pf.line_spacing = 1.15
        pf.tab_stops.add_tab_stop(Cm(width_cm), WD_TAB_ALIGNMENT.RIGHT,
                                  WD_TAB_LEADER.DOTS)
        r = p.add_run(f"{label}. {caption}")
        _set_run_font(r, 12)
        r2 = p.add_run("\t" + str(page))
        _set_run_font(r2, 12)
        return p

    def page_numbers(self):
        for section in self.doc.sections:
            footer = section.footer
            para = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            para.paragraph_format.first_line_indent = Cm(0)
            fld = OxmlElement("w:fldSimple")
            fld.set(qn("w:instr"), "PAGE")
            r = OxmlElement("w:r")
            rpr = OxmlElement("w:rPr")
            rfonts = OxmlElement("w:rFonts")
            for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
                rfonts.set(qn(attr), FONT)
            sz = OxmlElement("w:sz")
            sz.set(qn("w:val"), "24")
            rpr.append(rfonts)
            rpr.append(sz)
            r.append(rpr)
            t = OxmlElement("w:t")
            t.text = "1"
            r.append(t)
            fld.append(r)
            para._p.append(fld)

    def save(self):
        self.page_numbers()
        os.makedirs(os.path.dirname(self.out_path), exist_ok=True)
        self.doc.save(self.out_path)
        return self.out_path
