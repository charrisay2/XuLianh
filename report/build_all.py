# -*- coding: utf-8 -*-
"""build_all.py - Lap rap toan bo bao cao tieu luan thanh mot tep .docx."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx.oxml.ns import qn

from docx_kit import Builder
import build_part1 as p1
import build_part2 as p2

TEMPLATE = r"C:\Users\Lenovo\Downloads\1741053624.docx"
OUT = r"C:\Users\Lenovo\WorkBuddy AI\Xulianh\Tieu_luan_Nhan_dien_trai_cay_CNN.docx"
PAGES_JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "figpages.json")


def _load_pages():
    if os.path.exists(PAGES_JSON):
        with open(PAGES_JSON, encoding="utf-8") as f:
            return json.load(f)
    return {}


def _move_block_after(doc, start_idx, anchor):
    """Chuyen cac phan tu sinh sau cung ve ngay sau 'anchor'."""
    body = doc.element.body
    els = [e for e in list(body)[start_idx:] if e.tag != qn("w:sectPr")]
    cursor = anchor
    for e in els:
        body.remove(e)
        cursor.addnext(e)
        cursor = e
    return els

def main():
    b = Builder(TEMPLATE, OUT)

    p1.cover(b)
    p1.abbreviations(b)
    p1.toc(b)

    # Neo: doan cuoi cua muc luc -> chen danh muc bang/hinh ngay sau do
    anchor = b.doc.element.body.findall(qn("w:p"))[-1]

    p1.intro(b)
    p1.chapter1(b)
    p1.chapter2(b)
    p2.chapter3(b)
    p2.conclusion(b)
    p2.references(b)
    p2.appendix(b)

    # Danh muc bang/hinh phai sinh sau cung (khi da biet du chu thich),
    # roi duoc di chuyen ve vi tri chuan sau Muc luc.
    pages = _load_pages()
    # add_paragraph chen truoc <w:sectPr> cuoi than, nen moc bat dau la
    # vi tri cua sectPr luc nay (khong phai len(body)).
    _body = b.doc.element.body
    _sect = _body.find(qn("w:sectPr"))
    start = list(_body).index(_sect)
    p1.figtable_lists(b, pages.get("figs"), pages.get("tabs"))
    moved = _move_block_after(b.doc, start, anchor)
    print(f"Da chuyen {len(moved)} phan tu danh muc ve sau Muc luc")

    path = b.save()
    size = os.path.getsize(path) / 1024 / 1024
    print(f"Da luu: {path}")
    print(f"Kich thuoc: {size:.2f} MB")
    print(f"Hinh: {b.fig_no}  Bang: {b.tab_no}")
    print(f"So muc hinh: {len(b.fig_list)}  So muc bang: {len(b.tab_list)}")

    # Luu lai danh sach de buoc do so trang su dung
    with open(os.path.join(os.path.dirname(PAGES_JSON), "captions.json"),
              "w", encoding="utf-8") as f:
        json.dump({"figs": b.fig_list, "tabs": b.tab_list}, f,
                  ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
