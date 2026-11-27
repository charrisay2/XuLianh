# -*- coding: utf-8 -*-
"""postprocess_toc.py - Chuan hoa dinh dang muc luc sau khi Word cap nhat field.

Word tao cac style 'toc 1' / 'toc 2' theo bang mau cua theme (xanh/cam).
Script nay ep lai: Times New Roman 13, mau den, khong in dam.
"""
import sys

from docx import Document
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

FONT = "Times New Roman"


def fix(path):
    d = Document(path)
    changed = []
    for name in ("toc 1", "toc 2", "TOC 1", "TOC 2"):
        try:
            st = d.styles[name]
        except KeyError:
            continue
        st.font.name = FONT
        st.font.size = Pt(13)
        st.font.bold = False
        st.font.italic = False
        st.font.color.rgb = RGBColor(0, 0, 0)
        # Nen khoang cach de muc luc gon trong 1 trang
        pf = st.paragraph_format
        pf.space_before = Pt(0)
        pf.space_after = Pt(0)
        pf.line_spacing = 0.96

        rpr = st.element.get_or_add_rPr()
        rf = rpr.find(qn("w:rFonts"))
        if rf is None:
            from docx.oxml import OxmlElement
            rf = OxmlElement("w:rFonts")
            rpr.append(rf)
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rf.set(qn(a), FONT)
        col = rpr.find(qn("w:color"))
        if col is not None:
            for attr in ("w:themeColor", "w:themeTint", "w:themeShade"):
                if col.get(qn(attr)) is not None:
                    del col.attrib[qn(attr)]
        changed.append(name)

    # Xoa dinh dang truc tiep mau tren cac doan muc luc (neu co)
    for p in d.paragraphs:
        if p.style is not None and p.style.name.lower() in ("toc 1", "toc 2"):
            for r in p.runs:
                r.font.color.rgb = RGBColor(0, 0, 0)
                r.bold = False
    d.save(path)
    return changed


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else \
        r"C:\Users\Lenovo\WorkBuddy AI\Xulianh\Tieu_luan_Nhan_dien_trai_cay_CNN.docx"
    print("da sua style:", fix(path))
