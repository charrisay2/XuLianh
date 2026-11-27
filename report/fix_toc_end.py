# -*- coding: utf-8 -*-
"""fix_toc_end.py - Go bo doan trong rong con lai sau khi Word cap nhat muc luc.

Word ket thuc truong TOC bang mot doan rong chua fldChar 'end'. Doan nay
nam ngay truoc tieu de ke tiep; neu tieu de do co page-break-before thi
no tao ra mot trang trong. Script chuyen run chua fldChar 'end' vao doan
truoc (dong muc luc cuoi) roi xoa doan rong.
"""
import sys

from docx import Document
from docx.oxml.ns import qn

HEAD = "DANH MỤC BẢNG VÀ HÌNH VẼ"


def _text(el):
    return "".join(n.text or "" for n in el.iter(qn("w:t")))


def fix(path):
    d = Document(path)
    body = d.element.body
    els = list(body)

    # Tim tieu de danh muc
    idx = None
    for i, e in enumerate(els):
        if e.tag == qn("w:p") and _text(e).strip() == HEAD:
            idx = i
            break
    if idx is None:
        return "khong tim thay tieu de"

    removed = 0
    j = idx - 1
    while j >= 0:
        e = els[j]
        if e.tag != qn("w:p"):
            break
        has_fld = e.find(".//" + qn("w:fldChar")) is not None
        if _text(e).strip() or not has_fld:
            break
        # Doan rong chua fldChar -> chuyen run sang doan truoc roi xoa
        prev = els[j - 1]
        for r in list(e.findall(qn("w:r"))):
            e.remove(r)
            prev.append(r)
        body.remove(e)
        removed += 1
        j -= 1

    d.save(path)
    return f"da xoa {removed} doan rong"


if __name__ == "__main__":
    p = sys.argv[1] if len(sys.argv) > 1 else \
        r"C:\Users\Lenovo\WorkBuddy AI\Xulianh\Tieu_luan_Nhan_dien_trai_cay_CNN.docx"
    print(fix(p))
