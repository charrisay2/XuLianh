# -*- coding: utf-8 -*-
"""fill_figpages.py - Do so trang thuc te cho danh muc bang/hinh ve.

Doc captions.json (do build_all.py sinh ra) + PDF da xuat, tim trang xuat
hien tung chu thich, roi ghi figpages.json de lan build sau chen so dung.
"""
import json
import os
import re
import sys

import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
CAPS = os.path.join(HERE, "captions.json")
OUT = os.path.join(HERE, "figpages.json")


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def find_page(texts, label, caption):
    """Tim trang dau tien chua dong chu thich (bo qua trang danh muc)."""
    needle = norm(f"{label}. {caption}")[:60]
    for i, t in enumerate(texts):
        if "DANH MỤC BẢNG" in t or "DANH MỤC HÌNH VẼ" in t:
            continue
        if needle in t:
            return i + 1
    # Du phong: chi khop nhan
    for i, t in enumerate(texts):
        if "DANH MỤC BẢNG" in t or "DANH MỤC HÌNH VẼ" in t:
            continue
        if norm(label) in t:
            return i + 1
    return None


def main(pdf_path):
    with open(CAPS, encoding="utf-8") as f:
        caps = json.load(f)

    doc = pymupdf.open(pdf_path)
    texts = [norm(p.get_text()) for p in doc]

    figs, tabs = {}, {}
    miss = []
    for label, cap in caps["figs"]:
        pg = find_page(texts, label, cap)
        figs[label] = pg if pg else ".."
        if not pg:
            miss.append(("fig", label, cap))
    for label, cap in caps["tabs"]:
        pg = find_page(texts, label, cap)
        tabs[label] = pg if pg else ".."
        if not pg:
            miss.append(("tab", label, cap))

    with open(OUT, "w", encoding="utf-8") as f:
        json.dump({"figs": figs, "tabs": tabs}, f, ensure_ascii=False, indent=1)

    print("figs:", figs)
    print("tabs:", tabs)
    if miss:
        print("KHONG TIM THAY:")
        for m in miss:
            print("  ", m)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else
         r"C:\Users\Lenovo\WorkBuddy AI\Xulianh\_preview_tieuluan.pdf")
