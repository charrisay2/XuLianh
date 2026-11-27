# -*- coding: utf-8 -*-
"""Noi dung phan 1: bia, danh muc, mo dau, chuong 1, chuong 2."""
from docx.shared import Pt, Cm

REP = "C:/Users/Lenovo/WorkBuddy AI/Xulianh/fruit_cnn/results/report"


def cover(b):
    for txt, sz, bold in [
        ("BỘ GIÁO DỤC VÀ ĐÀO TẠO", 13, False),
        ("HỌC VIỆN HÀNG KHÔNG VIỆT NAM", 14, True),
        ("KHOA CÔNG NGHỆ THÔNG TIN", 13, True),
    ]:
        b.p(txt, indent=False, align="center", size=sz, bold=bold, space_after=2)
    b.blank(12)
    b.blank(12)
    b.p("BÁO CÁO TIỂU LUẬN MÔN HỌC", indent=False, align="center", size=14, bold=True, space_after=4)
    b.p("XỬ LÝ ẢNH VÀ THỊ GIÁC MÁY TÍNH", indent=False, align="center", size=16, bold=True, space_after=10)
    b.blank(12)
    b.p("ĐỀ TÀI:", indent=False, align="center", size=14, bold=True, space_after=6)
    b.p("XÂY DỰNG CHƯƠNG TRÌNH NHẬN DIỆN TRÁI CÂY",
        indent=False, align="center", size=18, bold=True, space_after=2)
    b.p("BẰNG MẠNG CNN", indent=False, align="center", size=18, bold=True, space_after=18)
    b.blank(12)
    b.blank(12)
    b.p("Giảng viên hướng dẫn: ......................................",
        indent=False, align="center", size=13, space_after=6)
    b.p("Sinh viên thực hiện: ..........................................",
        indent=False, align="center", size=13, space_after=6)
    b.p("Lớp: ..............................  MSSV: ......................",
        indent=False, align="center", size=13, space_after=6)
    b.blank(12)
    b.blank(12)
    b.p("Thành phố Hồ Chí Minh, tháng 11 năm 2026",
        indent=False, align="center", size=13, bold=True)


def abbreviations(b):
    b.h1("DANH MỤC CÁC KÝ HIỆU, CHỮ VIẾT TẮT")
    rows = [
        ["CNN", "Convolutional Neural Network", "Mạng nơ-ron tích chập"],
        ["ANN", "Artificial Neural Network", "Mạng nơ-ron nhân tạo"],
        ["ReLU", "Rectified Linear Unit", "Hàm kích hoạt chỉnh lưu"],
        ["RGB", "Red – Green – Blue", "Không gian màu ba kênh"],
        ["BGR", "Blue – Green – Red", "Thứ tự kênh màu mặc định của OpenCV"],
        ["MACs", "Multiply–Accumulate operations", "Số phép nhân–cộng (đơn vị đo khối lượng tính toán)"],
        ["GUI", "Graphical User Interface", "Giao diện đồ họa người dùng"],
        ["FPS", "Frames Per Second", "Số khung hình xử lý được mỗi giây"],
        ["API", "Application Programming Interface", "Giao diện lập trình ứng dụng"],
    ]
    b.table("", "Danh mục các ký hiệu và chữ viết tắt dùng trong báo cáo",
            ["Ký hiệu, chữ viết tắt", "Chữ viết đầy đủ (tiếng Anh)", "Nghĩa tiếng Việt"],
            rows, widths_cm=[3.2, 6.4, 7.0], align_cols=["center", "left", "left"])


MEMBERS = [
    ("1", "Nguyễn Phú Quốc", "2431540075", "24ĐHTT02", "Nhóm trưởng"),
    ("2", "Phạm Đăng Khoa", "2431540076", "24ĐHTT02", "Thành viên"),
    ("3", "Phan Thị Hải Yến", "2431540288", "24ĐHTT05", "Thành viên"),
    ("4", "Đoàn Thiên Thiên Khánh", "2431540014", "24ĐHTT01", "Thành viên"),
]


def assignment(b):
    b.h1("PHÂN CÔNG CÔNG VIỆC NHÓM")

    b.p("Nhóm chia việc theo phân hệ: mỗi người sở hữu một đầu việc xuyên suốt, gắn với sản phẩm "
        "bàn giao trong mã nguồn. Nhóm trưởng đảm nhận phần lõi là thuật toán từng lớp và mã "
        "huấn luyện, kiêm tích hợp và điều phối.")

    b.table("", "Danh sách thành viên của nhóm",
            ["STT", "Họ và tên", "MSSV", "Lớp", "Vai trò"],
            [list(m) for m in MEMBERS],
            widths_cm=[1.2, 5.0, 3.2, 2.6, 3.5],
            align_cols=["center", "left", "center", "center", "center"], font_size=10)

    rows = [
        ["1", "Nguyễn Phú Quốc\n(Nhóm trưởng)",
         "Thiết kế thuật toán từng lớp: tích chập 3×3 (32 và 64 bộ lọc), ReLU, gộp cực đại "
         "2×2, Flatten, dense 128, Dropout 0.5, Softmax 5 lớp — 5.140.165 tham số; viết mã huấn "
         "luyện và bốn callback; chủ biên Chương 2 và 3.",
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

    rows2 = [
        ["1", "Tuần 1–2", "Khảo sát, thu thập dữ liệu, chia ba tập",
         "Phạm Đăng Khoa"],
        ["2", "Tuần 3–4", "Thiết kế thuật toán, huấn luyện, tinh chỉnh",
         "Nguyễn Phú Quốc"],
        ["3", "Tuần 5", "Đánh giá, ma trận nhầm lẫn, bản đồ đặc trưng",
         "Phan Thị Hải Yến"],
        ["4", "Tuần 6–7", "Giao diện, camera thời gian thực",
         "Đoàn Thiên Thiên Khánh"],
        ["5", "Tuần 7–8", "Soạn báo cáo, vẽ hình, dàn slide", "Phan Thị Hải Yến"],
        ["6", "Tuần 8", "Tích hợp, rà soát, chạy thử toàn bộ", "Cả nhóm"],
    ]
    b.table("", "Tiến độ thực hiện theo giai đoạn",
            ["Giai đoạn", "Thời gian", "Nội dung chính", "Phụ trách"],
            rows2, widths_cm=[1.9, 2.2, 7.6, 3.8],
            align_cols=["center", "center", "left", "left"], font_size=10)

def toc(b):
    b.h1("MỤC LỤC")
    b.toc("1-2")

def figtable_lists(b, figpages=None, tabpages=None):
    """Danh muc bang va hinh ve (sinh sau khi da biet du chu thich)."""
    figpages = figpages or {}
    tabpages = tabpages or {}

    b.h1("DANH MỤC BẢNG VÀ HÌNH VẼ")
    for label, cap in b.tab_list:
        b.toc_entry(label, cap, tabpages.get(label, ".."))
    for label, cap in b.fig_list:
        b.toc_entry(label, cap, figpages.get(label, ".."))


def intro(b):
    b.h1("MỞ ĐẦU")
    b.p("Phân loại ảnh là một trong những bài toán nền tảng của thị giác máy tính, đặt nền móng cho "
        "nhiều ứng dụng như nhận dạng khuôn mặt, đọc biển số xe, chẩn đoán hình ảnh y tế hay kiểm tra "
        "chất lượng sản phẩm trên dây chuyền sản xuất. Trong khoảng mười lăm năm trở lại đây, hướng tiếp "
        "cận dựa trên học sâu (deep learning) đã thay thế gần như hoàn toàn các phương pháp trích chọn "
        "đặc trưng thủ công trước đó. Thay vì phải tự thiết kế các bộ mô tả như màu sắc, biên cạnh hay "
        "kết cấu bề mặt, mạng nơ-ron tích chập (Convolutional Neural Network – CNN) học trực tiếp các đặc "
        "trưng có ích từ dữ liệu huấn luyện, nhờ đó đạt độ chính xác cao hơn và thích nghi tốt hơn với "
        "điều kiện chụp ảnh đa dạng.")
    b.p("Nhận diện trái cây là một bài toán phù hợp để tiếp cận CNN ở quy mô của một tiểu luận môn học. "
        "Bài toán có đủ độ phức tạp để thể hiện đầy đủ quy trình của một hệ thống thị giác máy tính hoàn "
        "chỉnh: thu thập và tiền xử lý dữ liệu, thiết kế kiến trúc mạng, huấn luyện, đánh giá định lượng, "
        "và cuối cùng là đóng gói thành một sản phẩm phần mềm có giao diện sử dụng được. Đồng thời, dữ "
        "liệu trái cây có thể thu thập được với khối lượng vừa phải, cho phép huấn luyện và kiểm thử nhiều "
        "lần trên máy tính cá nhân không cần GPU.")
    b.p("Báo cáo này trình bày việc xây dựng chương trình nhận diện năm loại trái cây gồm Táo, Chuối, "
        "Cam, Xoài và Chanh bằng mạng CNN, sử dụng ngôn ngữ Python với TensorFlow/Keras cho phần học sâu, "
        "OpenCV cho phần xử lý ảnh, scikit-learn cho phần đánh giá và Tkinter cho phần giao diện. Sản phẩm "
        "cho phép người dùng tải lên một ảnh bất kỳ hoặc bật camera của máy tính để nhận diện trái cây theo "
        "thời gian thực, hiển thị tên loại trái cây, độ tin cậy và ba dự đoán có xác suất cao nhất.")
    b.p("Kết quả thực nghiệm thu được trên bộ dữ liệu gồm 2.933 ảnh: mô hình có 5.140.165 tham số, đạt độ "
        "chính xác 99,77% trên tập validation và 100% trên tập kiểm thử gồm 442 ảnh độc lập. Toàn bộ quá "
        "trình được thực hiện và kiểm chứng bằng cách chạy thật, các số liệu trong báo cáo đều là kết quả "
        "đo được từ chương trình, không phải số liệu giả định.")
    b.p("Ngoài phần mở đầu và kết luận, báo cáo được tổ chức thành ba chương. Chương 1 trình bày lý do "
        "chọn đề tài, mục tiêu, phạm vi, đối tượng và phương pháp nghiên cứu. Chương 2 hệ thống hóa cơ sở "
        "lý thuyết về ảnh số, mạng nơ-ron tích chập, quá trình huấn luyện và các độ đo đánh giá. Chương 3 "
        "đi vào phân tích hệ thống và xây dựng sản phẩm: từ yêu cầu, kiến trúc, các luồng xử lý chi tiết, "
        "bộ dữ liệu, quá trình huấn luyện, kết quả đánh giá cho đến giao diện và hiệu năng thực tế của "
        "chương trình.")


def chapter1(b):
    b.h1("CHƯƠNG 1. GIỚI THIỆU")

    b.h2("1.1. Lý do chọn đề tài")
    b.p("Trong thực tế, việc phân loại trái cây hiện vẫn được thực hiện chủ yếu bằng sức người: nhân viên "
        "siêu thị phân loại hàng nhập, công nhân nhà máy phân loại theo kích cỡ và màu sắc, người tiêu dùng "
        "tự nhận biết khi mua hàng. Các công việc này lặp đi lặp lại, phụ thuộc vào kinh nghiệm và dễ sai "
        "sót khi khối lượng lớn hoặc khi người làm việc mệt mỏi. Một hệ thống thị giác máy tính có khả năng "
        "nhận diện loại trái cây từ ảnh hoặc từ camera có thể hỗ trợ tự động hóa các khâu này, đồng thời mở "
        "ra các ứng dụng như quầy thanh toán tự động, ứng dụng tra cứu dinh dưỡng, hay trợ lý kiểm kê hàng "
        "hóa.")
    b.p("Về mặt học thuật, bài toán nhận diện trái cây có một số đặc thù khiến nó trở thành lựa chọn phù "
        "hợp cho một tiểu luận về xử lý ảnh. Thứ nhất, các lớp trái cây khác nhau chủ yếu ở ba nhóm đặc "
        "trưng: màu sắc, hình dạng và kết cấu bề mặt – đúng ba loại thông tin mà một mạng tích chập được "
        "thiết kế để khai thác. Thứ hai, trong tập dữ liệu được chọn có ba lớp thuộc họ cam quýt (Cam, "
        "Xoài, Chanh) có màu sắc và hình dáng khá gần nhau, tạo ra một thử thách phân biệt thực sự chứ "
        "không chỉ là bài toán dễ. Thứ ba, dữ liệu ảnh trái cây có sẵn công khai với khối lượng vừa phải, "
        "cho phép sinh viên thực hiện trọn vẹn quy trình từ dữ liệu đến sản phẩm trong phạm vi một môn học.")
    b.p("Xuất phát từ hai lý do trên, đề tài “Xây dựng chương trình nhận diện trái cây bằng mạng CNN” được "
        "lựa chọn. Đề tài không dừng ở việc huấn luyện một mô hình đạt độ chính xác cao, mà hướng tới một "
        "sản phẩm phần mềm hoàn chỉnh: có giao diện, có chức năng tải ảnh, có chức năng camera thời gian "
        "thực, và có đánh giá định lượng đầy đủ để chứng minh chất lượng.")

    b.h2("1.2. Mục tiêu đề tài")
    b.p("Đề tài đặt ra sáu mục tiêu cụ thể, tương ứng với sáu giai đoạn của quy trình phát triển:")
    b.numbered(1, "**Xây dựng bộ dữ liệu hình ảnh** gồm năm loại trái cây (Táo, Chuối, Cam, Xoài, Chanh) "
                  "với khối lượng đủ lớn để huấn luyện và kiểm thử, có phân chia rõ ràng thành ba tập độc lập.")
    b.numbered(2, "**Tiền xử lý hình ảnh** thống nhất: đưa về cùng kích thước, đúng thứ tự kênh màu và "
                  "chuẩn hóa giá trị điểm ảnh trước khi đưa vào mô hình.")
    b.numbered(3, "**Xây dựng và huấn luyện mô hình CNN** theo kiến trúc đề xuất, có sử dụng tăng cường dữ "
                  "liệu và các kỹ thuật điều chỉnh quá trình học để tránh quá khớp.")
    b.numbered(4, "**Đánh giá độ chính xác của mô hình** bằng các độ đo định lượng: Accuracy, Precision, "
                  "Recall, F1-score và ma trận nhầm lẫn, trên tập kiểm thử chưa từng được dùng khi huấn luyện.")
    b.numbered(5, "**Xây dựng chương trình nhận diện theo thời gian thực** sử dụng camera tích hợp của máy "
                  "tính, hiển thị tên loại trái cây và độ tin cậy của kết quả dự đoán.")
    b.numbered(6, "**Xây dựng giao diện đơn giản, dễ sử dụng, trực quan**, cho phép người dùng thao tác chỉ "
                  "với vài nút bấm mà không cần biết gì về mô hình bên dưới.")

    b.h2("1.3. Phạm vi đề tài")
    b.p("Đề tài được giới hạn trong các phạm vi sau. Về dữ liệu, chỉ xét năm lớp trái cây đã nêu; không xét "
        "các loại trái cây khác, không phân biệt giống, xuất xứ, độ chín hay tình trạng hư hỏng. Về đầu vào, "
        "hệ thống nhận ảnh tĩnh từ tệp trên máy tính hoặc khung hình từ một camera duy nhất; mỗi ảnh được "
        "gán đúng một nhãn duy nhất cho toàn bộ khung hình.")
    b.p("Về môi trường thực thi, chương trình chạy trên máy tính cá nhân dùng hệ điều hành Windows, xử lý "
        "bằng CPU, không yêu cầu GPU. Về nội dung học thuật, đề tài tập trung vào mạng tích chập huấn luyện "
        "từ đầu (train from scratch); các kỹ thuật học chuyển giao (transfer learning) với mô hình tiền huấn "
        "luyện được xem là hướng phát triển và không nằm trong phạm vi thực hiện.")
    b.p("Những nội dung không thuộc phạm vi đề tài gồm: phát hiện và định vị nhiều trái cây trong cùng một "
        "khung hình (object detection), phân đoạn ảnh (segmentation), nhận diện trên thiết bị nhúng, và "
        "triển khai thành dịch vụ web nhiều người dùng.")

    b.h2("1.4. Đối tượng nghiên cứu")
    b.p("Đối tượng nghiên cứu của đề tài gồm bốn nhóm:")
    b.bullet("**Dữ liệu:** ảnh số của năm loại trái cây, bao gồm cách biểu diễn, cách chuẩn hóa và cách "
             "phân chia thành các tập huấn luyện, validation và kiểm thử.")
    b.bullet("**Mô hình:** mạng nơ-ron tích chập với các thành phần tích chập, hàm kích hoạt, gộp cực đại, "
             "lớp kết nối đầy đủ và hàm softmax.")
    b.bullet("**Quy trình:** các bước huấn luyện, điều chỉnh siêu tham số, đánh giá và chẩn đoán mô hình.")
    b.bullet("**Sản phẩm:** chương trình máy tính có giao diện, luồng xử lý ảnh tĩnh và luồng xử lý camera "
             "thời gian thực.")

    b.h2("1.5. Phương pháp nghiên cứu")
    b.p("Đề tài sử dụng kết hợp nhiều phương pháp, mỗi phương pháp gắn với một giai đoạn cụ thể:")
    b.bullet("**Phương pháp thu thập dữ liệu:** khai thác bộ dữ liệu ảnh trái cây công khai trên Hugging "
             "Face, kèm theo việc kiểm tra trực quan từng mẫu ảnh để bảo đảm đúng lớp và đúng định dạng.")
    b.bullet("**Phương pháp nghiên cứu lý thuyết:** đọc và tổng hợp tài liệu về mạng tích chập, hàm mất "
             "mát, thuật toán tối ưu và các độ đo đánh giá để lựa chọn kiến trúc phù hợp.")
    b.bullet("**Phương pháp thực nghiệm:** huấn luyện nhiều cấu hình, theo dõi đường cong học tập, từ đó "
             "điều chỉnh siêu tham số dựa trên kết quả đo chứ không dựa trên cảm tính.")
    b.bullet("**Phương pháp đánh giá định lượng:** đo Accuracy, Precision, Recall, F1-score và ma trận "
             "nhầm lẫn trên tập kiểm thử độc lập; đo thời gian suy luận thực tế trên CPU.")
    b.bullet("**Phương pháp phát triển phần mềm:** chia mã nguồn thành các mô-đun độc lập (cấu hình, dữ "
             "liệu, mô hình, huấn luyện, đánh giá, giao diện), kiểm thử từng mô-đun trước khi tích hợp.")

    b.h2("1.6. Bố cục báo cáo")
    b.p("Phần còn lại của báo cáo được tổ chức như sau. Chương 2 trình bày cơ sở lý thuyết: biểu diễn ảnh "
        "số, nguyên lý hoạt động của từng thành phần trong mạng tích chập, quá trình lan truyền ngược và "
        "cập nhật trọng số, kỹ thuật tăng cường dữ liệu, cùng các độ đo dùng để đánh giá mô hình.")
    b.p("Chương 3 là phần trọng tâm của báo cáo, trình bày phân tích hệ thống và xây dựng sản phẩm. Chương "
        "này đi từ phân tích yêu cầu, kiến trúc phân tầng, phân tích chi tiết từng luồng xử lý (khởi động, "
        "nhận diện ảnh tĩnh, nhận diện qua camera, luồng dữ liệu bên trong mô hình, luồng huấn luyện ngoại "
        "tuyến), đến bộ dữ liệu, quá trình huấn luyện, kết quả đánh giá, giao diện sản phẩm và hiệu năng "
        "thực tế.")
    b.p("Phần kết luận tổng hợp những kết quả đã đạt được so với mục tiêu ban đầu, chỉ ra các hạn chế còn "
        "tồn tại và đề xuất hướng phát triển tiếp theo. Sau đó là danh mục tài liệu tham khảo và phần phụ "
        "lục chứa cấu trúc mã nguồn, hướng dẫn cài đặt và kết quả kiểm chứng phép tính.")


def chapter2(b):
    b.h1("CHƯƠNG 2. CƠ SỞ LÝ THUYẾT")
    b.p("Chương này trình bày những kiến thức nền tảng cần thiết để hiểu cách hệ thống hoạt động: ảnh số "
        "được biểu diễn như thế nào, mạng tích chập biến đổi ảnh qua từng lớp ra sao, mô hình học từ dữ liệu "
        "bằng cơ chế nào và được đánh giá bằng những độ đo gì. Các công thức được trình bày ở mức đủ để giải "
        "thích hoạt động của chương trình, không đi sâu vào chứng minh toán học.")

    b.h2("2.1. Ảnh số và các phép biến đổi cơ bản")
    b.h3("2.1.1. Biểu diễn ảnh số")
    b.p("Trong máy tính, một ảnh màu được biểu diễn bằng một mảng ba chiều có kích thước H × W × 3, trong "
        "đó H là số hàng điểm ảnh (chiều cao), W là số cột (chiều rộng) và ba là số kênh màu. Mỗi phần tử "
        "của mảng là một số nguyên không dấu 8 bit trong khoảng 0 đến 255, biểu thị cường độ của kênh màu "
        "tương ứng tại điểm ảnh đó. Với ảnh 100 × 100 như trong đề tài, mảng có 100 × 100 × 3 = 30.000 phần "
        "tử; đây chính là đầu vào dạng số của toàn bộ hệ thống.")
    b.p("Một chi tiết kỹ thuật quan trọng là thứ tự các kênh màu. Thư viện OpenCV, vì lý do lịch sử, đọc ảnh "
        "theo thứ tự BGR (xanh dương – xanh lá – đỏ) trong khi hầu hết thư viện học sâu và công cụ hiển thị "
        "lại dùng RGB. Nếu bỏ qua bước chuyển đổi này, mô hình vẫn nhận một mảng đúng kích thước nhưng các "
        "kênh bị hoán vị, khiến màu sắc sai lệch và độ chính xác giảm mạnh mà không có thông báo lỗi nào. "
        "Đây là lỗi rất phổ biến khi lập trình viên lần đầu kết hợp OpenCV với Keras, và là lý do hệ thống "
        "luôn gọi hàm chuyển đổi BGR sang RGB ngay sau khi đọc ảnh.")
    b.h3("2.1.2. Chuẩn hóa và thay đổi kích thước")
    b.p("Hai phép biến đổi bắt buộc trước khi đưa ảnh vào mạng là thay đổi kích thước và chuẩn hóa giá trị "
        "điểm ảnh. Việc thay đổi kích thước về đúng 100 × 100 xuất phát từ yêu cầu của lớp kết nối đầy đủ: "
        "lớp này nhận một vector có số chiều cố định, nên mọi ảnh đầu vào bắt buộc phải cùng kích thước. "
        "Nếu ảnh gốc có tỉ lệ khác, phép co giãn sẽ làm méo hình dạng; với bài toán phân loại trái cây, "
        "đặc trưng hình dạng vẫn được giữ ở mức tương đối nên cách làm này chấp nhận được.")
    b.p("Việc chuẩn hóa chia mỗi giá trị điểm ảnh cho 255 để đưa dữ liệu về khoảng [0, 1]. Nếu giữ nguyên "
        "thang 0–255, các phép nhân giữa trọng số và đầu vào sẽ tạo ra giá trị rất lớn, khiến quá trình lan "
        "truyền ngược mất ổn định và tốc độ hội tụ chậm. Trong chương trình, phép chia này được thực hiện "
        "bởi lớp Rescaling nằm ngay đầu mô hình, nhờ đó quy tắc chuẩn hóa được gắn liền với mô hình thay vì "
        "phụ thuộc vào việc lập trình viên có nhớ hay không.")

    b.h2("2.2. Mạng nơ-ron tích chập")
    b.p("Mạng nơ-ron tích chập là kiến trúc được thiết kế riêng cho dữ liệu có cấu trúc lưới như ảnh. Khác "
        "với mạng nơ-ron truyền thẳng thông thường vốn nối mọi điểm ảnh với mọi nơ-ron, mạng tích chập khai "
        "thác hai tính chất của ảnh: tính cục bộ (điểm ảnh gần nhau thường liên quan đến nhau) và tính lặp "
        "lại (một đặc trưng như cạnh hay vân bề mặt có thể xuất hiện ở bất kỳ vị trí nào). Kiến trúc của mô "
        "hình trong đề tài được mô tả ở Hình 2.1.")
    b.fig(REP + "/fig_kien_truc_cnn.png", "2",
          "Kiến trúc mạng CNN của hệ thống, đi từ ảnh đầu vào 100×100×3 đến 5 xác suất lớp", 15.5)

    b.h3("2.2.1. Lớp tích chập")
    b.p("Lớp tích chập là thành phần cốt lõi. Nó chứa một tập các bộ lọc (kernel), mỗi bộ lọc là một ma trận "
        "nhỏ – trong đề tài là 3 × 3 × 3, tương ứng 3 × 3 điểm ảnh trên cả ba kênh màu. Mỗi bộ lọc trượt qua "
        "toàn bộ ảnh; tại mỗi vị trí, nó tính tổng của tích từng phần tử giữa vùng ảnh đang xét và trọng số "
        "của bộ lọc, rồi cộng thêm một hệ số lệch (bias). Công thức cho một vị trí (i, j) của bộ lọc k là:")
    b.p("z(i, j, k) = Σ_m Σ_n Σ_c  I(i + m, j + n, c) · W(m, n, c, k)  +  b(k)",
        indent=False, align="center", italic=True, space_before=4, space_after=4)
    b.p("trong đó I là ảnh đầu vào, W là trọng số của bộ lọc, b là hệ số lệch, c là chỉ số kênh màu và m, n "
        "chạy trong phạm vi 0 đến 2. Kết quả của một bộ lọc trên toàn ảnh tạo thành một bản đồ đặc trưng "
        "(feature map). Với 32 bộ lọc, lớp tích chập đầu tiên tạo ra 32 bản đồ xếp chồng, tức đầu ra có "
        "kích thước 100 × 100 × 32.")
    b.p("Hai tham số quan trọng của lớp tích chập là padding và stride. Padding là việc thêm viền giá trị 0 "
        "quanh ảnh để cửa sổ 3 × 3 có thể phủ được cả các điểm ảnh ở sát biên. Trong đề tài, tham số "
        "padding=\"same\" được dùng, nghĩa là thêm một viền rộng một điểm ảnh, nhờ đó kích thước không gian "
        "của đầu ra bằng đúng đầu vào (100 × 100 giữ nguyên sau tích chập). Stride là bước nhảy của bộ lọc; "
        "đề tài dùng stride mặc định bằng 1, tức bộ lọc dịch sang một điểm ảnh sau mỗi lần tính.")
    b.p("Điểm khác biệt căn bản giữa lớp tích chập và lớp kết nối đầy đủ là cơ chế chia sẻ trọng số. Một bộ "
        "lọc 3 × 3 × 3 chỉ có 27 trọng số nhưng được dùng lại ở mọi vị trí trong ảnh, nhờ đó số tham số "
        "không phụ thuộc vào kích thước ảnh. Bảng 2.1 so sánh trực tiếp hai cách thiết kế cho cùng một đầu "
        "ra 32 kênh từ ảnh 100 × 100 × 3.")
    b.table("2", "So sánh số tham số giữa lớp kết nối đầy đủ và lớp tích chập cho cùng đầu ra 32 kênh",
            ["Cách thiết kế", "Công thức tính", "Số tham số"],
            [["Lớp kết nối đầy đủ (Dense)", "30.000 × 32 + 32", "960.032"],
             ["Lớp tích chập 3×3, 32 bộ lọc", "3 × 3 × 3 × 32 + 32", "896"],
             ["Tỉ lệ chênh lệch", "960.032 / 896", "≈ 1.071 lần"]],
            widths_cm=[6.2, 5.4, 4.0], align_cols=["left", "center", "center"])
    b.p("Việc giảm số tham số xuống hơn một nghìn lần không chỉ giúp mô hình nhẹ hơn mà còn là một dạng "
        "điều chuẩn (regularization) tự nhiên: mô hình bị hạn chế năng lực biểu diễn nên khó học thuộc dữ "
        "liệu huấn luyện, nhờ đó có khả năng khái quát hóa tốt hơn.")

    b.h3("2.2.2. Hàm kích hoạt ReLU")
    b.p("Sau mỗi phép tích chập, một hàm kích hoạt phi tuyến được áp dụng để mạng có thể học các quan hệ "
        "phức tạp. Đề tài sử dụng ReLU (Rectified Linear Unit), được định nghĩa đơn giản là ReLU(z) = "
        "max(0, z): giữ nguyên giá trị nếu dương và đưa về 0 nếu âm. So với các hàm kích hoạt cổ điển như "
        "sigmoid hay tanh, ReLU có hai ưu điểm thực tiễn: không bị bão hòa ở miền giá trị lớn nên gradient "
        "không biến mất, và phép tính rất rẻ.")
    b.p("Một hệ quả quan trọng của ReLU là tạo ra tính thưa trong biểu diễn. Khi phân tích thực nghiệm trên "
        "một ảnh quả chanh, chỉ 48,5% giá trị sau lớp tích chập thứ nhất là số dương, và con số này giảm "
        "xuống 18,5% sau lớp tích chập thứ hai. Nói cách khác, với mỗi ảnh cụ thể, phần lớn bộ lọc không "
        "phản ứng và bị đưa về 0; chỉ một nhóm nhỏ bộ lọc được kích hoạt. Chính nhóm bộ lọc được kích hoạt "
        "này tạo thành “chữ ký” đặc trưng của ảnh, và là cơ sở để mô hình phân biệt các lớp.")

    b.h3("2.2.3. Lớp gộp cực đại")
    b.p("Lớp gộp cực đại (MaxPooling) chia bản đồ đặc trưng thành các ô không chồng lấn kích thước 2 × 2 và "
        "giữ lại giá trị lớn nhất trong mỗi ô. Phép toán này không có tham số học được, nhưng mang lại ba "
        "lợi ích: giảm số chiều dữ liệu xuống bốn lần (từ 100 × 100 xuống 50 × 50, rồi 25 × 25), giảm khối "
        "lượng tính toán cho các lớp sau, và tạo ra tính bất biến tương đối với dịch chuyển nhỏ – nếu trái "
        "cây trong ảnh dịch đi một vài điểm ảnh, giá trị lớn nhất trong mỗi ô gần như không đổi.")
    b.p("Việc chọn giá trị lớn nhất thay vì giá trị trung bình là có chủ đích: nó tương đương với việc hỏi "
        "rằng “trong vùng 2 × 2 này, bộ lọc có phát hiện thấy đặc trưng mà nó tìm kiếm hay không”, và chỉ "
        "quan tâm đến mức độ phản ứng mạnh nhất, không quan tâm vị trí chính xác của phản ứng đó.")

    b.h3("2.2.4. Flatten, lớp kết nối đầy đủ và Dropout")
    b.p("Sau hai khối tích chập – gộp, dữ liệu có kích thước 25 × 25 × 64. Lớp Flatten duỗi khối này thành "
        "một vector một chiều gồm 25 × 25 × 64 = 40.000 phần tử để chuyển sang phần phân loại. Từ đây, lớp "
        "kết nối đầy đủ (Dense) với 128 nơ-ron thực hiện phép biến đổi tuyến tính trên toàn bộ vector, đóng "
        "vai trò tổng hợp bằng chứng từ tất cả các đặc trưng đã trích xuất để đưa ra quyết định.")
    b.p("Đây cũng là nơi tập trung phần lớn tham số của mô hình: lớp Dense 128 chiếm 5.120.128 trong tổng "
        "số 5.140.165 tham số, tức 99,6%. Sự mất cân đối này là đặc trưng của các mạng tích chập nhỏ và giải "
        "thích vì sao kỹ thuật điều chuẩn ở lớp này lại quan trọng.")
    b.p("Dropout là kỹ thuật điều chuẩn được áp dụng ngay sau lớp Dense: trong mỗi bước huấn luyện, một tỉ "
        "lệ nơ-ron (ở đây là 50%) bị tắt ngẫu nhiên, buộc mô hình không được phụ thuộc vào bất kỳ nơ-ron "
        "đơn lẻ nào. Cần lưu ý rằng Dropout chỉ hoạt động khi huấn luyện; khi suy luận, toàn bộ 128 nơ-ron "
        "được sử dụng và giá trị được giữ nguyên. Đây là lý do trong bảng thống kê từng lớp, đầu ra của "
        "lớp Dense và lớp Dropout có cùng giá trị lớn nhất.")

    b.h3("2.2.5. Softmax và hàm mất mát")
    b.p("Lớp cuối cùng có 5 nơ-ron, tương ứng 5 lớp trái cây. Đầu ra thô của lớp này là 5 số thực bất kỳ, "
        "chưa thể so sánh trực tiếp. Hàm Softmax biến chúng thành phân phối xác suất theo công thức:")
    b.p("p_i = exp(z_i) / Σ_j exp(z_j)", indent=False, align="center", italic=True, space_before=4, space_after=4)
    b.p("Nhờ hàm mũ, chênh lệch giữa các giá trị được khuếch đại, và nhờ phép chia cho tổng, 5 giá trị đầu "
        "ra luôn nằm trong khoảng (0, 1) và có tổng đúng bằng 1. Kết quả dự đoán cuối cùng là lớp có xác "
        "suất lớn nhất, thu được bằng phép toán lấy chỉ số của giá trị cực đại (argmax).")
    b.p("Trong quá trình huấn luyện, sai số giữa phân phối dự đoán và nhãn đúng được đo bằng hàm "
        "cross-entropy: L = −log(p_y), với p_y là xác suất mô hình gán cho lớp đúng. Nếu mô hình gán xác "
        "suất 1 cho lớp đúng, mất mát bằng 0; nếu gán xác suất rất nhỏ, mất mát tiến tới vô cùng, tạo ra "
        "tín hiệu phạt mạnh. Đây là lý do cross-entropy được ưu dùng cho bài toán phân loại nhiều lớp thay "
        "cho sai số bình phương.")

    b.h2("2.3. Quá trình huấn luyện")
    b.p("Huấn luyện mạng nơ-ron là quá trình đi tìm bộ tham số sao cho hàm mất mát đạt giá trị nhỏ nhất. "
        "Mỗi vòng lặp gồm bốn bước: (1) đưa một lô ảnh qua mạng để có dự đoán – lan truyền xuôi; (2) so sánh "
        "dự đoán với nhãn đúng để tính mất mát; (3) tính gradient của mất mát theo từng tham số bằng quy tắc "
        "chuỗi – lan truyền ngược; (4) dịch chuyển mỗi tham số một bước nhỏ ngược hướng gradient để giảm mất "
        "mát.")
    b.p("Đề tài sử dụng thuật toán tối ưu Adam với tốc độ học ban đầu 0,001. Adam là phương pháp gradient "
        "có thích nghi: nó duy trì trung bình động của gradient (momentum) và trung bình động của bình "
        "phương gradient, từ đó điều chỉnh tốc độ học riêng cho từng tham số. Nhờ vậy quá trình hội tụ ổn "
        "định hơn nhiều so với gradient descent thuần, đặc biệt khi các tham số có độ lớn rất khác nhau – "
        "đúng tình huống của mô hình này khi lớp tích chập chỉ có vài trăm tham số còn lớp Dense có hơn năm "
        "triệu.")
    b.p("Bên cạnh đó, ba cơ chế điều khiển được dùng để tránh huấn luyện quá lâu hoặc quá khớp. Thứ nhất, "
        "EarlyStopping theo dõi mất mát trên tập validation và dừng huấn luyện nếu sau 6 epoch liên tiếp "
        "không cải thiện, đồng thời khôi phục lại bộ trọng số tốt nhất. Thứ hai, ModelCheckpoint lưu mô "
        "hình mỗi khi độ chính xác validation đạt giá trị cao nhất, bảo đảm luôn giữ được phiên bản tốt "
        "nhất trên đĩa. Thứ ba, ReduceLROnPlateau giảm tốc độ học đi một nửa nếu mất mát validation không "
        "giảm sau 3 epoch, giúp mô hình tinh chỉnh ở giai đoạn cuối thay vì dao động quanh điểm tối ưu.")

    b.h2("2.4. Tăng cường dữ liệu")
    b.p("Tăng cường dữ liệu (data augmentation) là kỹ thuật tạo ra các phiên bản biến đổi của ảnh huấn luyện "
        "ngay trong lúc huấn luyện, nhằm tăng tính đa dạng của dữ liệu mà không cần thu thập thêm ảnh. Đề "
        "tài áp dụng bốn phép biến đổi: xoay ngẫu nhiên trong khoảng ±15% vòng (RandomRotation), lật ngang "
        "(RandomFlip), thay đổi độ sáng ngẫu nhiên ±15% (RandomBrightness) và thay đổi độ tương phản ngẫu "
        "nhiên ±15% (RandomContrast).")
    b.p("Về mặt lý thuyết, bốn phép biến đổi này mã hóa bốn giả định về bài toán: nhãn của trái cây không "
        "phụ thuộc vào việc nó bị xoay, bị lật, hay được chụp trong điều kiện sáng tối khác nhau. Việc bắt "
        "mô hình học theo các giả định này giúp nó bỏ qua những chi tiết không liên quan và tập trung vào "
        "đặc trưng bản chất. Điểm cần lưu ý là tăng cường dữ liệu chỉ được áp dụng cho tập huấn luyện; tập "
        "validation và tập kiểm thử phải giữ nguyên để kết quả đánh giá phản ánh đúng năng lực thực tế.")

    b.h2("2.5. Các độ đo đánh giá")
    b.p("Độ chính xác (Accuracy) là tỉ lệ số mẫu được dự đoán đúng trên tổng số mẫu. Chỉ số này dễ hiểu "
        "nhưng có thể gây ấn tượng sai khi dữ liệu mất cân bằng, nên cần đi kèm các độ đo theo từng lớp. "
        "Với một lớp bất kỳ, gọi TP là số mẫu thuộc lớp đó được dự đoán đúng, FP là số mẫu thuộc lớp khác "
        "bị dự đoán nhầm vào lớp này, FN là số mẫu thuộc lớp này bị dự đoán sang lớp khác:")
    b.bullet("**Precision** = TP / (TP + FP): trong số các mẫu được mô hình gán cho lớp này, bao nhiêu phần "
             "trăm thực sự thuộc lớp đó. Precision thấp nghĩa là mô hình hay “nhận vơ”.")
    b.bullet("**Recall** = TP / (TP + FN): trong số các mẫu thực sự thuộc lớp này, mô hình tìm ra được bao "
             "nhiêu phần trăm. Recall thấp nghĩa là mô hình hay “bỏ sót”.")
    b.bullet("**F1-score** = 2 × Precision × Recall / (Precision + Recall): trung bình điều hòa của hai độ "
             "đo trên, dùng khi cần một con số duy nhất cân bằng giữa hai mặt.")
    b.p("Ma trận nhầm lẫn (confusion matrix) là bảng vuông kích thước 5 × 5 trong đề tài, trong đó hàng là "
        "lớp thực tế và cột là lớp dự đoán. Đường chéo chính chứa số mẫu dự đoán đúng; các ô ngoài đường "
        "chéo cho biết mô hình nhầm lớp nào sang lớp nào. Ma trận này có giá trị chẩn đoán cao hơn một con "
        "số accuracy duy nhất, vì nó chỉ ra chính xác cặp lớp nào đang bị lẫn.")
    b.p("Ngoài các độ đo trên, đề tài còn theo dõi đường cong học tập – giá trị accuracy và loss trên tập "
        "huấn luyện và tập validation sau mỗi epoch. Khoảng cách giữa hai đường là dấu hiệu để phát hiện "
        "quá khớp: nếu accuracy huấn luyện tiếp tục tăng trong khi accuracy validation giảm, mô hình đang "
        "học thuộc dữ liệu thay vì học quy luật.")

    b.h2("2.6. Công cụ và thư viện sử dụng")
    b.p("Hệ thống được xây dựng trên ngôn ngữ Python 3.12 với các thư viện sau:")
    b.bullet("**TensorFlow 2.21 / Keras:** xây dựng và huấn luyện mạng nơ-ron. Keras cung cấp giao diện "
             "dạng danh sách lớp (Sequential), phù hợp với kiến trúc tuần tự của đề tài.")
    b.bullet("**OpenCV:** đọc ảnh, chuyển đổi không gian màu, thay đổi kích thước và truy cập webcam.")
    b.bullet("**NumPy:** biểu diễn ảnh dưới dạng mảng nhiều chiều và thực hiện các phép tính vector hóa.")
    b.bullet("**scikit-learn:** tính các độ đo precision, recall, F1 và ma trận nhầm lẫn.")
    b.bullet("**Matplotlib:** vẽ đồ thị đường cong huấn luyện, ma trận nhầm lẫn và các hình minh họa.")
    b.bullet("**Tkinter và Pillow:** xây dựng giao diện đồ họa và hiển thị ảnh trong cửa sổ ứng dụng.")
    b.p("Việc lựa chọn bộ công cụ này xuất phát từ ba lý do: tất cả đều là mã nguồn mở và miễn phí; đều "
        "chạy tốt trên CPU nên không phụ thuộc phần cứng đắt tiền; và đều có tài liệu phong phú, thuận lợi "
        "cho việc học và gỡ lỗi.")
