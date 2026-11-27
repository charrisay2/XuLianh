# -*- coding: utf-8 -*-
"""build_assignment.py - Tao file Word phan cong cong viec cua nhom (4 thanh vien)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx_kit import Builder

TEMPLATE = r"C:\Users\Lenovo\Downloads\1741053624.docx"
OUT = r"C:\Users\Lenovo\WorkBuddy AI\Xulianh\Phan_cong_cong_viec_nhom.docx"

MEMBERS = [
    ("1", "Nguyễn Phú Quốc", "2431540075", "24ĐHTT02", "Nhóm trưởng"),
    ("2", "Phạm Đăng Khoa", "2431540076", "24ĐHTT02", "Thành viên"),
    ("3", "Phan Thị Hải Yến", "2431540288", "24ĐHTT05", "Thành viên"),
    ("4", "Đoàn Thiên Thiên Khánh", "2431540014", "24ĐHTT01", "Thành viên"),
]


def main():
    b = Builder(TEMPLATE, OUT)

    b.p("HỌC VIỆN HÀNG KHÔNG VIỆT NAM", indent=False, align="center",
        size=13, bold=True, space_after=2)
    b.p("KHOA CÔNG NGHỆ THÔNG TIN", indent=False, align="center",
        size=13, bold=True, space_after=14)

    b.p("PHÂN CÔNG CÔNG VIỆC NHÓM", indent=False, align="center",
        size=18, bold=True, space_after=8)
    b.p("Môn học: Xử lý ảnh và Thị giác máy tính", indent=False, align="center",
        size=13, space_after=2)
    b.p("Đề tài: Xây dựng chương trình nhận diện trái cây bằng mạng CNN",
        indent=False, align="center", size=13, bold=True, space_after=12)

    b.p("Nhóm gồm bốn thành viên. Việc phân chia tuân theo ba nguyên tắc: mỗi phân hệ có một "
        "người sở hữu xuyên suốt từ thiết kế đến kiểm thử; mỗi đầu việc gắn với một sản phẩm "
        "bàn giao kiểm chứng được trong mã nguồn; nhóm trưởng đảm nhận phần lõi là thuật toán "
        "của từng lớp trong mạng và mã nguồn huấn luyện, đồng thời chịu trách nhiệm tích hợp "
        "và điều phối tiến độ.")

    b.table("", "Danh sách thành viên của nhóm",
            ["STT", "Họ và tên", "MSSV", "Lớp", "Vai trò"],
            [list(m) for m in MEMBERS],
            widths_cm=[1.2, 5.0, 3.2, 2.6, 3.5],
            align_cols=["center", "left", "center", "center", "center"],
            font_size=12)

    rows = [
        ["1", "Nguyễn Phú Quốc\n(Nhóm trưởng)",
         "Thiết kế thuật toán của từng lớp: tích chập 3×3 (32 và 64 bộ lọc), ReLU, gộp cực "
         "đại 2×2, Flatten, kết nối đầy đủ 128 nơ-ron, Dropout 0.5, Softmax 5 lớp — tổng "
         "5.140.165 tham số; viết mã huấn luyện và bốn callback; tích hợp sản phẩm; chủ biên "
         "Chương 2 và 3.",
         "src/model.py\nsrc/train.py\nconfig.py\nmô hình .keras", "35"],
        ["2", "Phạm Đăng Khoa",
         "Thu thập và kiểm tra 2.933 ảnh; loại ảnh lỗi, chuẩn hoá 100×100; chia tập 70/15/15 "
         "(2.052 / 439 / 442 ảnh); tăng cường dữ liệu; quản lý tệp ánh xạ tên lớp.",
         "collect_data.py\nprepare_data.py\nclass_names.json", "22"],
        ["3", "Phan Thị Hải Yến",
         "Đánh giá: accuracy, precision, recall, F1, ma trận nhầm lẫn; phân tích bản đồ đặc "
         "trưng, kiểm chứng bằng NumPy; soạn Chương 1, chuẩn hoá định dạng, dàn slide.",
         "evaluate.py\ninspect_cnn.py\nconfusion_matrix.png", "21"],
        ["4", "Đoàn Thiên Thiên Khánh",
         "Giao diện Tkinter năm chức năng; camera thời gian thực qua hàng đợi an toàn luồng; "
         "hiển thị tên và độ tin cậy; tối ưu ≈70 ms/ảnh; đóng gói, viết README.",
         "app.py\nrealtime_detect.py\nREADME.md", "22"],
    ]
    b.table("", "Phân công nội dung chi tiết (tỉ lệ tính theo phần trăm)",
            ["STT", "Họ và tên", "Nội dung phụ trách", "Sản phẩm bàn giao", "Tỉ lệ"],
            rows, widths_cm=[1.2, 3.2, 7.0, 3.0, 1.1],
            align_cols=["center", "left", "left", "left", "center"], font_size=10)

    b.p("Tiến độ được chia thành sáu giai đoạn trong tám tuần, mỗi giai đoạn kết thúc bằng một "
        "mốc kiểm tra có sản phẩm cụ thể.")

    rows2 = [
        ["1", "Tuần 1–2", "Khảo sát bài toán, thu thập và chuẩn hoá dữ liệu, chia ba tập",
         "Phạm Đăng Khoa"],
        ["2", "Tuần 3–4", "Thiết kế thuật toán từng lớp, huấn luyện và tinh chỉnh siêu tham số",
         "Nguyễn Phú Quốc"],
        ["3", "Tuần 5", "Đánh giá định lượng, ma trận nhầm lẫn, phân tích bản đồ đặc trưng",
         "Phan Thị Hải Yến"],
        ["4", "Tuần 6–7", "Giao diện, camera thời gian thực, tối ưu hiệu năng",
         "Đoàn Thiên Thiên Khánh"],
        ["5", "Tuần 7–8", "Soạn báo cáo, vẽ hình minh hoạ, dàn dựng slide",
         "Phan Thị Hải Yến"],
        ["6", "Tuần 8", "Tích hợp, rà soát chéo và chạy thử toàn bộ quy trình", "Cả nhóm"],
    ]
    b.table("", "Tiến độ thực hiện theo giai đoạn",
            ["Giai đoạn", "Thời gian", "Nội dung chính", "Phụ trách"],
            rows2, widths_cm=[1.9, 2.4, 8.0, 3.2],
            align_cols=["center", "center", "left", "left"], font_size=10)

    b.p("Nhóm họp cuối mỗi tuần: từng thành viên trình bày sản phẩm của mình, nhóm trưởng kiểm "
        "tra tính tương thích giữa các phân hệ và chốt đầu việc tuần kế tiếp. Mã nguồn được "
        "quản lý tập trung nên mọi thay đổi đều truy vết được theo từng thành viên.")

    b.blank(6)
    b.p("Thành phố Hồ Chí Minh, ngày ...... tháng ...... năm 2026",
        indent=False, align="right", size=13, italic=True, space_after=10)
    b.p("Người lập bảng", indent=False, align="right", size=13, bold=True, space_after=2)
    b.p("(Ký và ghi rõ họ tên)", indent=False, align="right", size=12,
        italic=True, space_after=30)
    b.p("Nguyễn Phú Quốc", indent=False, align="right", size=13, bold=True, space_after=0)

    path = b.save()
    print("Da luu:", path)
    print("Kich thuoc: %.0f KB" % (os.path.getsize(path) / 1024))


if __name__ == "__main__":
    main()
