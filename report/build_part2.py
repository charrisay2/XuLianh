# -*- coding: utf-8 -*-
"""Noi dung phan 2: chuong 3, ket luan, tai lieu tham khao, phu luc."""
REP = "C:/Users/Lenovo/WorkBuddy AI/Xulianh/fruit_cnn/results/report"
RES = "C:/Users/Lenovo/WorkBuddy AI/Xulianh/fruit_cnn/results"


def chapter3(b):
    b.h1("CHƯƠNG 3. PHÂN TÍCH HỆ THỐNG VÀ XÂY DỰNG SẢN PHẨM")
    b.p("Chương này trình bày toàn bộ quá trình biến yêu cầu bài toán thành một sản phẩm phần mềm chạy "
        "được. Nội dung được tổ chức theo đúng trình tự thực hiện: phân tích yêu cầu, thiết kế kiến trúc và "
        "các luồng xử lý, xây dựng bộ dữ liệu, huấn luyện mô hình, đánh giá kết quả, xây dựng giao diện và "
        "cuối cùng là đo hiệu năng thực tế. Trọng tâm của chương là mục 3.2, nơi phân tích chi tiết cách dữ "
        "liệu di chuyển qua hệ thống, vì đây là phần thể hiện rõ nhất mối liên hệ giữa lý thuyết ở Chương 2 "
        "và sản phẩm thực tế.")

    b.h2("3.1. Phân tích yêu cầu hệ thống")
    b.h3("3.1.1. Yêu cầu chức năng")
    b.p("Từ mục tiêu của đề tài, hệ thống cần thực hiện sáu nhóm chức năng được liệt kê trong Bảng 3.1. Mỗi "
        "yêu cầu được gắn mã định danh để thuận tiện truy vết khi kiểm thử.")
    b.table("3", "Các yêu cầu chức năng của hệ thống",
            ["Mã", "Tên chức năng", "Mô tả", "Độ ưu tiên"],
            [["FR1", "Tải ảnh lên", "Người dùng chọn một tệp ảnh từ máy tính (jpg, jpeg, png, bmp, webp)", "Cao"],
             ["FR2", "Nhận diện ảnh", "Dự đoán loại trái cây trong ảnh và trả về 5 xác suất lớp", "Cao"],
             ["FR3", "Hiển thị kết quả", "Hiện tên lớp, độ tin cậy phần trăm và ba dự đoán cao nhất", "Cao"],
             ["FR4", "Nhận diện camera", "Đọc khung hình từ webcam và nhận diện liên tục theo thời gian thực", "Cao"],
             ["FR5", "Dừng và xóa", "Tắt camera, xóa kết quả và ảnh đang hiển thị để bắt đầu phiên mới", "Trung bình"],
             ["FR6", "Xử lý lỗi", "Thông báo khi thiếu mô hình, ảnh hỏng hoặc không mở được camera", "Trung bình"]],
            widths_cm=[1.5, 3.4, 9.4, 2.3], align_cols=["center", "left", "left", "center"])
    b.h3("3.1.2. Yêu cầu phi chức năng")
    b.p("Bên cạnh chức năng, hệ thống phải đáp ứng các ràng buộc về chất lượng vận hành. Về hiệu năng, thời "
        "gian phản hồi cho một ảnh phải dưới 100 mili-giây để người dùng không cảm thấy chờ đợi, và luồng "
        "camera phải duy trì được ít nhất 10 khung hình mỗi giây trên CPU thông thường. Về tính khả dụng, "
        "giao diện phải không bị treo trong suốt quá trình nạp mô hình – giai đoạn vốn mất vài giây đầu "
        "tiên – và mọi trạng thái lỗi đều phải có thông báo rõ ràng bằng tiếng Việt.")
    b.p("Về khả năng bảo trì, các tham số phải được tập trung tại một tệp cấu hình duy nhất để khi cần thay "
        "đổi kích thước ảnh hay số lớp không phải sửa nhiều nơi. Về khả năng mở rộng, phần suy luận phải "
        "tách khỏi phần giao diện để có thể thay mô hình mà không ảnh hưởng đến phần hiển thị. Về môi "
        "trường, chương trình phải chạy được trên Windows với Python 3.12 mà không yêu cầu GPU.")
    b.h3("3.1.3. Tác nhân và ca sử dụng")
    b.p("Hệ thống có một tác nhân chính là người dùng cuối, tương tác qua năm nút bấm trên giao diện. Hai "
        "hệ thống ngoài được sử dụng là hệ thống tệp của máy tính (để đọc ảnh) và webcam (để lấy khung "
        "hình). Ba ca sử dụng chính tương ứng với ba mục đích sử dụng: nhận diện một ảnh có sẵn, nhận diện "
        "trực tiếp qua camera, và xóa kết quả để thực hiện lượt nhận diện mới.")

    b.h2("3.2. Kiến trúc tổng thể và các luồng xử lý của sản phẩm")
    b.h3("3.2.1. Kiến trúc phân tầng")
    b.p("Chương trình được tổ chức thành bốn tầng độc lập, mỗi tầng chỉ giao tiếp với tầng liền kề. Cách tổ "
        "chức này giúp việc thay đổi một tầng không kéo theo thay đổi ở các tầng khác.")
    b.bullet("**Tầng giao diện (Presentation):** gồm các thành phần Tkinter như khung ảnh, nhãn kết quả, "
             "canvas vẽ biểu đồ cột và năm nút bấm. Tầng này không chứa bất kỳ phép tính nào liên quan đến "
             "mô hình; nó chỉ hiển thị dữ liệu nhận được và chuyển sự kiện người dùng xuống tầng điều khiển.")
    b.bullet("**Tầng điều khiển (Application):** lớp FruitApp đóng vai trò trung tâm, quản lý trạng thái "
             "của ứng dụng (đã nạp mô hình hay chưa, camera đang chạy hay đã dừng), điều phối luồng xử lý "
             "và quyết định khi nào gọi tầng suy luận.")
    b.bullet("**Tầng suy luận (Inference):** gồm mô hình Keras đã huấn luyện và hàm dự đoán. Tầng này nhận "
             "một ảnh, thực hiện tiền xử lý và trả về danh sách các cặp (tên lớp, xác suất).")
    b.bullet("**Tầng dữ liệu và cấu hình (Data & Config):** gồm tệp mô hình, tệp thứ tự lớp, và tệp cấu "
             "hình chứa kích thước ảnh, đường dẫn và các siêu tham số.")
    b.p("Sơ đồ luồng xử lý tổng thể của sản phẩm được trình bày ở Hình 3.1. Năm trạm trong sơ đồ tương ứng "
        "với năm bước mà mỗi ảnh phải đi qua, từ nguồn ảnh cho đến khi kết quả hiện trên màn hình.")
    b.fig(REP + "/fig_luong_he_thong.png", "3",
          "Luồng xử lý tổng thể của sản phẩm từ nguồn ảnh đến giao diện hiển thị", 15.5)

    b.h3("3.2.2. Luồng khởi động ứng dụng")
    b.p("Luồng khởi động là phần dễ bị bỏ qua nhưng lại quyết định cảm nhận đầu tiên của người dùng. Trình "
        "tự thực hiện như sau:")
    b.numbered(1, "Hàm main() tạo cửa sổ gốc bằng tk.Tk() và khởi tạo đối tượng FruitApp.")
    b.numbered(2, "Hàm dựng của FruitApp thiết lập tiêu đề, kích thước 980 × 730 điểm ảnh, dựng toàn bộ "
                  "giao diện và đặt các nút điều khiển ở trạng thái vô hiệu hóa.")
    b.numbered(3, "Chương trình đọc tệp class_names.json để lấy thứ tự lớp, sau đó tạo một luồng nền "
                  "(thread) chịu trách nhiệm nạp mô hình từ đĩa.")
    b.numbered(4, "Trong khi luồng nền đang nạp mô hình, luồng chính lập tức gọi root.after(100, ...) để "
                  "bắt đầu kiểm tra hộp thư (queue) mỗi 200 mili-giây một lần.")
    b.numbered(5, "Khi luồng nền nạp xong, nó đặt một thông điệp vào queue. Lần kiểm tra kế tiếp của luồng "
                  "chính nhận được thông điệp này và bật các nút điều khiển, đổi dòng trạng thái thành "
                  "“Sẵn sàng”.")
    b.p("Việc tách riêng luồng nạp mô hình không phải là phức tạp hóa không cần thiết. Nạp một mô hình "
        "Keras mất khoảng vài giây; nếu thực hiện trên luồng chính, toàn bộ cửa sổ sẽ bị treo và hệ điều "
        "hành có thể hiển thị thông báo “Not Responding”, gây ấn tượng rất xấu. Tuy nhiên, Tkinter không an "
        "toàn khi bị truy cập từ nhiều luồng: mọi thao tác lên thành phần giao diện bắt buộc phải thực hiện "
        "trên luồng chính. Vì vậy chương trình sử dụng mô hình “sản xuất – tiêu thụ” (producer–consumer): "
        "luồng nền chỉ đẩy kết quả vào queue, luồng chính là nơi duy nhất chạm vào giao diện. Đây là chi "
        "tiết đã được sửa trong quá trình phát triển, sau khi phiên bản đầu tiên gọi trực tiếp hàm cập nhật "
        "giao diện từ luồng nền và gây lỗi khi chạy thử.")

    b.h3("3.2.3. Luồng nhận diện ảnh tĩnh")
    b.p("Đây là luồng được sử dụng nhiều nhất và cũng là luồng thể hiện rõ nhất toàn bộ chuỗi biến đổi dữ "
        "liệu. Khi người dùng nhấn nút “Tải ảnh lên”, trình tự xử lý gồm bảy bước:")
    b.numbered(1, "**Chọn tệp.** Hàm upload_image() mở hộp thoại chọn tệp với bộ lọc chỉ cho phép các định "
                  "dạng ảnh thông dụng (jpg, jpeg, png, bmp, webp). Nếu người dùng bấm hủy, hàm kết thúc mà "
                  "không thay đổi gì trên giao diện.")
    b.numbered(2, "**Đọc ảnh.** cv2.imread() đọc tệp thành một mảng NumPy kiểu uint8 có kích thước H × W × 3 "
                  "theo thứ tự kênh BGR. Nếu tệp bị hỏng hoặc không phải ảnh, hàm trả về None và chương "
                  "trình hiển thị hộp thoại lỗi thay vì tiếp tục xử lý.")
    b.numbered(3, "**Dừng camera.** Nếu camera đang chạy, chương trình đặt cờ dừng trước khi hiển thị ảnh "
                  "mới. Bước này tránh tình trạng hai nguồn ảnh cùng ghi vào một khung hiển thị, gây nhấp "
                  "nháy và kết quả không ổn định.")
    b.numbered(4, "**Hiển thị ảnh xem trước.** Ảnh được thu nhỏ theo tỉ lệ đồng nhất để vừa khung 520 × 520 "
                  "điểm ảnh: hệ số co được tính bằng min(520/w, 520/h) để không làm méo hình. Sau đó ảnh "
                  "được chuyển từ BGR sang RGB, đóng gói thành đối tượng ảnh của Pillow và chuyển thành "
                  "ImageTk để gán vào nhãn hiển thị.")
    b.numbered(5, "**Tiền xử lý cho mô hình.** Đây là bước khác với bước 4: ảnh được chuyển sang RGB, co về "
                  "đúng 100 × 100, ép kiểu sang float32 và thêm một chiều ở đầu để tạo tensor có kích thước "
                  "(1, 100, 100, 3). Chiều thứ nhất là chiều lô (batch); mô hình luôn nhận một lô ảnh, ở đây "
                  "lô chỉ có một phần tử.")
    b.numbered(6, "**Suy luận.** Mô hình thực hiện lan truyền xuôi: lớp Rescaling chia mỗi điểm ảnh cho 255, "
                  "hai khối tích chập – gộp trích đặc trưng, lớp Flatten duỗi thành 40.000 số, lớp Dense 128 "
                  "tổng hợp và lớp Softmax cho ra 5 xác suất. Kết quả trả về có kích thước (1, 5); chương "
                  "trình lấy phần tử đầu tiên để được vector 5 chiều.")
    b.numbered(7, "**Trình bày kết quả.** Hàm argsort sắp xếp giảm dần 5 xác suất và lấy ba giá trị đầu. "
                  "Tên lớp đứng đầu được hiển thị cỡ chữ lớn với màu riêng của lớp đó; độ tin cậy được in "
                  "theo định dạng một chữ số thập phân; ba thanh ngang trên canvas thể hiện tỉ lệ của ba dự "
                  "đoán cao nhất.")
    b.p("Toàn bộ bảy bước trên mất khoảng 65 đến 70 mili-giây, trong đó bước tiền xử lý chỉ chiếm 0,24 "
        "mili-giây còn lại là thời gian suy luận. Nói cách khác, gần như toàn bộ độ trễ đến từ phép tính "
        "của mạng nơ-ron chứ không phải từ việc đọc hay hiển thị ảnh.")

    b.h3("3.2.4. Luồng nhận diện qua camera")
    b.p("Luồng camera khác luồng ảnh tĩnh ở chỗ nó là một vòng lặp liên tục thay vì một lần thực hiện. Khi "
        "người dùng nhấn “Bật camera”, chương trình mở thiết bị bằng cv2.VideoCapture(0) – tham số 0 chỉ "
        "camera mặc định của máy. Nếu thiết bị không mở được, thường do ứng dụng khác đang chiếm camera "
        "hoặc quyền truy cập bị chặn, chương trình hiển thị hướng dẫn cụ thể thay vì im lặng thất bại.")
    b.p("Sau khi mở thành công, biến trạng thái running được bật và hàm _loop() được gọi. Mỗi vòng lặp thực "
        "hiện ba việc: đọc một khung hình bằng cap.read(), hiển thị khung hình đó lên giao diện, và gọi suy "
        "luận để cập nhật kết quả. Cuối vòng lặp, chương trình gọi root.after(60, _loop) để hẹn lần chạy "
        "kế tiếp sau 60 mili-giây.")
    b.p("Cách dùng root.after thay cho vòng lặp while có ý nghĩa quan trọng: nó trả quyền điều khiển về "
        "cho bộ xử lý sự kiện của Tkinter sau mỗi khung hình, nhờ đó cửa sổ vẫn phản hồi được các thao tác "
        "khác như bấm nút Dừng hay kéo cửa sổ. Nếu dùng while, giao diện sẽ đóng băng hoàn toàn.")
    b.p("Về nhịp độ, giá trị 60 mili-giây tương đương trần lý thuyết khoảng 16,7 khung hình mỗi giây. Tuy "
        "nhiên thời gian suy luận thực đo là khoảng 69,5 mili-giây, lớn hơn 60 mili-giây, nên nhịp thực tế "
        "bị chi phối bởi phép tính của mô hình và đạt khoảng 13 đến 14 khung hình mỗi giây. Đây là điểm "
        "nghẽn chính của luồng camera và cũng là giới hạn cần cải thiện nếu muốn hình ảnh mượt hơn.")
    b.p("Một đặc điểm cần phân tích là suy luận được thực hiện trên luồng chính, không phải luồng nền. Điều "
        "này đơn giản hóa việc lập trình vì không cần khóa đồng bộ, nhưng đổi lại giao diện có thể giật nhẹ "
        "khi mô hình đang tính. Hai hướng khắc phục khả thi là đưa suy luận sang luồng riêng và truyền kết "
        "quả về qua queue (giống cách nạp mô hình), hoặc chỉ suy luận trên mỗi hai đến ba khung hình trong "
        "khi vẫn hiển thị đủ khung hình lấy từ camera.")

    b.h3("3.2.5. Luồng dữ liệu bên trong mô hình")
    b.p("Bên trong mô hình, dữ liệu trải qua một chuỗi biến đổi về cả kích thước lẫn ý nghĩa. Bảng 3.2 "
        "trình bày trạng thái dữ liệu tại từng lớp, kèm số tham số học được và thống kê giá trị thực đo "
        "trên một ảnh quả chanh.")
    b.table("3", "Trạng thái dữ liệu và số tham số qua từng lớp của mô hình",
            ["Lớp", "Kích thước đầu ra", "Số tham số", "Giá trị lớn nhất", "% giá trị dương"],
            [["Rescaling (chia 255)", "100 × 100 × 3", "0", "1,0000", "100,0%"],
             ["Conv2D 3×3, 32 bộ lọc", "100 × 100 × 32", "896", "0,7165", "48,5%"],
             ["MaxPooling 2×2", "50 × 50 × 32", "0", "0,7165", "52,4%"],
             ["Conv2D 3×3, 64 bộ lọc", "50 × 50 × 64", "18.496", "0,5235", "18,5%"],
             ["MaxPooling 2×2", "25 × 25 × 64", "0", "0,5235", "22,6%"],
             ["Flatten", "40.000", "0", "0,5235", "22,6%"],
             ["Dense 128 + ReLU", "128", "5.120.128", "10,5193", "21,1%"],
             ["Dropout 0,5", "128", "0", "10,5193", "21,1%"],
             ["Dense 5 + Softmax", "5", "645", "1,0000", "100,0%"]],
            widths_cm=[4.6, 3.6, 2.8, 3.0, 2.6],
            align_cols=["left", "center", "right", "center", "center"])
    b.p("Ba quan sát rút ra từ bảng này có ý nghĩa giải thích quan trọng. Thứ nhất, kích thước không gian "
        "giảm dần theo cấp số nhân (100 → 50 → 25) trong khi số kênh tăng dần (3 → 32 → 64): mô hình đánh "
        "đổi độ phân giải không gian để lấy độ phong phú về ngữ nghĩa, đúng triết lý của mạng tích chập. "
        "Thứ hai, tỉ lệ giá trị dương giảm từ 48,5% xuống 18,5% cho thấy biểu diễn ngày càng thưa và chọn "
        "lọc. Thứ ba, số tham số tập trung gần như toàn bộ ở lớp Dense, khẳng định vai trò quyết định của "
        "lớp này trong việc phân loại.")
    b.p("Đáng chú ý là giá trị lớn nhất của lớp MaxPooling trùng khớp hoàn toàn với lớp tích chập đứng "
        "trước nó. Đây không phải ngẫu nhiên: phép gộp cực đại chỉ chọn lại một phần tử đã có, không tạo "
        "ra giá trị mới. Chi tiết này được dùng làm một trong các phép kiểm chứng tính đúng đắn của mô "
        "hình trong phần phụ lục.")

    b.h3("3.2.6. Luồng huấn luyện ngoại tuyến")
    b.p("Khác với hai luồng trên chạy khi người dùng thao tác, luồng huấn luyện là quá trình ngoại tuyến "
        "chỉ thực hiện một lần để tạo ra tệp mô hình. Trình tự gồm năm bước nối tiếp, mỗi bước là một "
        "chương trình độc lập có thể chạy lại riêng khi cần.")
    b.numbered(1, "**Thu thập dữ liệu** (collect_data.py): tải ảnh của năm lớp từ bộ dữ liệu công khai, kiểm "
                  "tra từng tệp có đọc được bằng thư viện ảnh hay không, lưu vào thư mục data/raw.")
    b.numbered(2, "**Chuẩn bị dữ liệu** (prepare_data.py): chia mỗi lớp theo tỉ lệ 70/15/15 thành ba tập, "
                  "sao chép ảnh vào thư mục tương ứng và trích ra một số ảnh mẫu để kiểm thử nhanh.")
    b.numbered(3, "**Huấn luyện** (train.py): nạp dữ liệu theo lô 32 ảnh, áp dụng tăng cường dữ liệu cho "
                  "tập huấn luyện, huấn luyện tối đa 30 epoch với ba cơ chế điều khiển, lưu mô hình tốt "
                  "nhất và ghi lịch sử huấn luyện ra tệp CSV.")
    b.numbered(4, "**Đánh giá** (evaluate.py): nạp lại mô hình đã lưu, dự đoán toàn bộ tập kiểm thử, tính "
                  "các độ đo và xuất báo cáo cùng ma trận nhầm lẫn.")
    b.numbered(5, "**Đóng gói** (app.py): nạp mô hình cùng tệp thứ tự lớp để phục vụ suy luận trong ứng "
                  "dụng giao diện.")
    b.p("Điểm nối quan trọng giữa bước 3 và bước 5 là tệp class_names.json. Tệp này ghi lại thứ tự lớp do "
        "Keras gán khi nạp dữ liệu, và mọi thành phần suy luận đều đọc thứ tự từ tệp này thay vì dùng danh "
        "sách lớp viết tay. Chi tiết này xuất phát từ một lỗi thực tế đã gặp: Keras sắp xếp tên thư mục "
        "theo bảng chữ cái nên thứ tự là Apple, Banana, Lemon, Mango, Orange, trong khi danh sách trong tệp "
        "cấu hình là Apple, Banana, Orange, Mango, Lemon. Hai thứ tự khác nhau khiến chỉ số 2 và 4 bị hoán "
        "đổi, làm kết quả của Cam và Chanh bị tráo cho nhau. Lỗi này không gây thông báo nào và chỉ được "
        "phát hiện khi kiểm tra thủ công từng ảnh mẫu.")

    b.h3("3.2.7. Cơ chế đồng bộ và xử lý lỗi")
    b.p("Vì ứng dụng có hai nguồn sự kiện bất đồng bộ (luồng nền nạp mô hình và vòng lặp camera), việc quản "
        "lý trạng thái phải rõ ràng. Ba biến trạng thái được dùng: model (None nếu chưa nạp xong), cap (đối "
        "tượng camera, None nếu chưa mở) và running (cờ cho biết vòng lặp camera đang chạy). Mọi nút bấm "
        "đều kiểm tra trạng thái trước khi hành động, nhờ đó tránh được các tình huống như bấm “Bật camera” "
        "khi mô hình chưa sẵn sàng hay bấm hai lần liên tiếp gây mở hai vòng lặp song song.")
    b.p("Các tình huống lỗi được xử lý theo nguyên tắc: lỗi ở đâu thì thông báo ở đó, và luôn để ứng dụng "
        "ở trạng thái sử dụng được. Nếu thiếu tệp mô hình, luồng nền gửi lỗi về và chương trình hiển thị "
        "hộp thoại nhắc người dùng chạy bước huấn luyện trước. Nếu ảnh không đọc được, chương trình báo lỗi "
        "và giữ nguyên kết quả cũ. Nếu camera không mở được, chương trình hướng dẫn kiểm tra quyền truy cập "
        "và đóng các ứng dụng đang dùng camera. Cuối cùng, khi đóng cửa sổ, sự kiện WM_DELETE_WINDOW được "
        "bắt để giải phóng camera trước khi hủy cửa sổ, tránh tình trạng thiết bị bị chiếm giữ sau khi "
        "chương trình đã thoát.")

    b.h2("3.3. Xây dựng bộ dữ liệu")
    b.h3("3.3.1. Nguồn dữ liệu")
    b.p("Bộ dữ liệu được sử dụng là Schram03/fruits, một bộ dữ liệu công khai trên Hugging Face gồm ảnh "
        "chụp trái cây trên nền trắng, mỗi ảnh có kích thước 100 × 100 điểm ảnh. Bộ dữ liệu này có ưu điểm "
        "là đúng năm lớp cần thiết, khối lượng vừa phải (khoảng 14 MB cho toàn bộ), và ảnh đã được tách nền "
        "nên nhiễu nền không lấn át tín hiệu cần học. Sau khi tải và kiểm tra, tổng số ảnh thu được là "
        "2.933, phân bố theo lớp như sau: Táo 601, Chuối 600, Chanh 600, Cam 600 và Xoài 532 ảnh.")
    b.p("Việc chọn một bộ dữ liệu nền trắng là quyết định có đánh đổi. Về mặt thuận lợi, nó cho phép mô "
        "hình đạt độ chính xác rất cao và giúp quá trình huấn luyện diễn ra nhanh trên CPU. Về mặt hạn chế, "
        "nó khiến bài toán trở nên dễ hơn thực tế, vì trong điều kiện thật, trái cây thường nằm trên nhiều "
        "loại nền khác nhau và chịu ánh sáng phức tạp. Hệ quả này được phân tích kỹ ở mục 3.5.4 và được "
        "xem là hạn chế chính của sản phẩm.")
    b.h3("3.3.2. Tiền xử lý và phân chia dữ liệu")
    b.p("Dữ liệu được chia theo tỉ lệ 70% huấn luyện, 15% validation và 15% kiểm thử, thực hiện độc lập cho "
        "từng lớp để bảo đảm cả ba tập đều có đủ năm lớp với tỉ lệ tương đương. Cách chia này quan trọng vì "
        "nếu chia ngẫu nhiên trên toàn bộ dữ liệu mà một lớp có ít ảnh, có thể xảy ra trường hợp tập kiểm "
        "thử không có mẫu nào của lớp đó, khiến đánh giá bị sai lệch.")
    b.p("Kết quả phân chia được trình bày trong Bảng 3.3 và minh họa ở Hình 3.2. Tổng cộng có 2.052 ảnh "
        "huấn luyện, 439 ảnh validation và 442 ảnh kiểm thử.")
    b.table("3", "Phân bố số ảnh theo lớp và theo tập dữ liệu",
            ["Lớp", "Huấn luyện", "Validation", "Kiểm thử", "Tổng"],
            [["Apple (Táo)", "420", "90", "91", "601"],
             ["Banana (Chuối)", "420", "90", "90", "600"],
             ["Lemon (Chanh)", "420", "90", "90", "600"],
             ["Mango (Xoài)", "372", "79", "81", "532"],
             ["Orange (Cam)", "420", "90", "90", "600"],
             ["**Tổng**", "**2.052**", "**439**", "**442**", "**2.933**"]],
            widths_cm=[4.4, 3.2, 3.0, 2.8, 2.6],
            align_cols=["left", "center", "center", "center", "center"])
    b.fig(REP + "/fig_phan_bo_du_lieu.png", "3",
          "Phân bố số ảnh của từng lớp theo ba tập dữ liệu", 13.5)
    b.p("Có thể thấy dữ liệu ở mức gần cân bằng nhưng không hoàn toàn: lớp Xoài có ít hơn các lớp khác "
        "khoảng 11% số ảnh. Mức chênh lệch này chưa đủ lớn để gây thiên lệch nghiêm trọng, và trên thực tế "
        "mô hình vẫn đạt độ chính xác tuyệt đối cho lớp này. Tuy nhiên, nếu mở rộng sang hàng chục lớp, "
        "việc cân bằng lại số mẫu hoặc dùng trọng số lớp sẽ là bước cần thiết.")

    b.h2("3.4. Xây dựng và huấn luyện mô hình")
    b.h3("3.4.1. Kiến trúc mô hình")
    b.p("Mô hình được xây dựng theo kiến trúc tuần tự với chín lớp, bám sát sơ đồ đề xuất trong thuyết "
        "minh: hai khối tích chập – gộp để trích đặc trưng, sau đó là phần phân loại gồm lớp duỗi phẳng, "
        "một lớp kết nối đầy đủ 128 nơ-ron, một lớp Dropout và lớp đầu ra 5 nơ-ron. Bảng 3.4 tóm tắt cấu "
        "hình huấn luyện, còn chi tiết từng lớp đã được trình bày ở Bảng 3.2.")
    b.table("3", "Cấu hình huấn luyện của mô hình",
            ["Thành phần", "Giá trị", "Ghi chú"],
            [["Kích thước ảnh đầu vào", "100 × 100 × 3", "Đúng kích thước gốc của bộ dữ liệu"],
             ["Số lớp đầu ra", "5", "Apple, Banana, Lemon, Mango, Orange"],
             ["Hàm mất mát", "sparse categorical cross-entropy", "Nhãn là số nguyên, không cần one-hot"],
             ["Thuật toán tối ưu", "Adam", "Tốc độ học ban đầu 0,001"],
             ["Kích thước lô", "32", "65 lô cho mỗi epoch"],
             ["Số epoch tối đa", "30", "Thực tế dừng sớm ở epoch thứ 9"],
             ["EarlyStopping", "patience = 6, theo dõi val_loss", "Khôi phục trọng số tốt nhất"],
             ["ReduceLROnPlateau", "factor = 0,5, patience = 3", "Giảm tốc độ học khi bão hòa"],
             ["Tổng số tham số", "5.140.165", "Khoảng 20,6 MB khi lưu dạng float32"]],
            widths_cm=[4.6, 5.6, 6.4], align_cols=["left", "left", "left"])

    b.h3("3.4.2. Diễn biến quá trình huấn luyện")
    b.p("Quá trình huấn luyện diễn ra nhanh hơn dự kiến, khoảng 12 giây mỗi epoch trên CPU. Hình 3.3 biểu "
        "diễn độ chính xác và mất mát trên hai tập huấn luyện và validation qua từng epoch.")
    b.fig(REP + "/fig_training_curves.png", "3",
          "Đường cong huấn luyện: độ chính xác và mất mát trên tập huấn luyện và validation", 15.5)
    b.p("Ở epoch đầu tiên, độ chính xác huấn luyện chỉ đạt 82,46% trong khi độ chính xác validation đã là "
        "99,09%. Sự chênh lệch ngược đời này – validation cao hơn huấn luyện – được giải thích bởi hai yếu "
        "tố: thứ nhất, tập huấn luyện được áp dụng tăng cường dữ liệu với ảnh bị xoay, lật và đổi sáng nên "
        "khó hơn tập validation vốn giữ nguyên; thứ hai, độ chính xác huấn luyện được đo trong lúc mô hình "
        "vẫn đang cập nhật trọng số, còn validation được đo sau khi kết thúc epoch.")
    b.p("Từ epoch thứ hai trở đi, độ chính xác validation đạt 99,77% và giữ nguyên đến cuối. Độ chính xác "
        "huấn luyện tiếp tục tăng đều: 97,61% ở epoch 2, 99,22% ở epoch 4, 99,95% ở epoch 8. Mất mát huấn "
        "luyện giảm từ 0,4605 xuống 0,0024, trong khi mất mát validation đạt giá trị thấp nhất 0,0089 ở "
        "epoch 3 rồi dao động nhẹ quanh 0,015 đến 0,021.")
    b.p("Cơ chế ReduceLROnPlateau can thiệp ở epoch 7 khi giảm tốc độ học từ 0,001 xuống 0,0005, và "
        "EarlyStopping dừng huấn luyện sau epoch thứ 9 vì đã 6 epoch liên tiếp mất mát validation không cải "
        "thiện. Bộ trọng số được khôi phục là bộ tốt nhất theo dõi trên val_accuracy. Việc dừng sớm ở epoch "
        "9 thay vì chạy đủ 30 epoch giúp tiết kiệm khoảng 70% thời gian huấn luyện mà không mất mát chất "
        "lượng, đồng thời tránh được nguy cơ quá khớp.")
    b.p("Về hiện tượng quá khớp, khoảng cách giữa độ chính xác huấn luyện và validation ở cuối quá trình "
        "là rất nhỏ (99,95% so với 99,77%). Đây là dấu hiệu tốt, cho thấy mô hình không học thuộc dữ liệu. "
        "Nguyên nhân của sự cân bằng này là sự kết hợp của ba yếu tố: Dropout 0,5 ở lớp Dense, tăng cường "
        "dữ liệu ở tập huấn luyện, và số tham số của phần tích chập được giữ ở mức rất nhỏ nhờ chia sẻ "
        "trọng số.")

    b.h2("3.5. Đánh giá kết quả")
    b.h3("3.5.1. Kết quả trên tập kiểm thử")
    b.p("Tập kiểm thử gồm 442 ảnh chưa từng được sử dụng trong bất kỳ giai đoạn nào của quá trình huấn "
        "luyện. Kết quả đánh giá được trình bày trong Bảng 3.5.")
    b.table("3", "Kết quả đánh giá trên tập kiểm thử (442 ảnh)",
            ["Lớp", "Precision", "Recall", "F1-score", "Số mẫu"],
            [["Apple", "1,0000", "1,0000", "1,0000", "91"],
             ["Banana", "1,0000", "1,0000", "1,0000", "90"],
             ["Lemon", "1,0000", "1,0000", "1,0000", "90"],
             ["Mango", "1,0000", "1,0000", "1,0000", "81"],
             ["Orange", "1,0000", "1,0000", "1,0000", "90"],
             ["**Độ chính xác tổng thể**", "", "", "**1,0000**", "**442**"],
             ["**Trung bình macro**", "**1,0000**", "**1,0000**", "**1,0000**", "**442**"]],
            widths_cm=[5.4, 2.9, 2.9, 2.9, 2.5],
            align_cols=["left", "center", "center", "center", "center"])
    b.p("Mô hình phân loại đúng toàn bộ 442 ảnh, đạt độ chính xác 100%. Cả năm lớp đều đạt Precision, "
        "Recall và F1-score bằng 1,0000, nghĩa là không có mẫu nào bị bỏ sót và không có mẫu nào bị nhận "
        "nhầm sang lớp khác. Trên tập validation, độ chính xác là 99,77%, tương đương 438 trên 439 ảnh "
        "đúng – tức chỉ có duy nhất một ảnh bị phân loại sai trong toàn bộ quá trình kiểm thử.")
    b.h3("3.5.2. Ma trận nhầm lẫn")
    b.p("Hình 3.4 là ma trận nhầm lẫn 5 × 5 trên tập kiểm thử. Toàn bộ các ô nằm ngoài đường chéo chính "
        "đều bằng 0, còn các ô trên đường chéo chứa đúng số mẫu của từng lớp (91, 90, 90, 81, 90). Đây là "
        "dạng ma trận lý tưởng: mô hình không có xu hướng nhầm lẫn có hệ thống giữa bất kỳ cặp lớp nào.")
    b.fig(REP + "/fig_confusion_matrix.png", "3",
          "Ma trận nhầm lẫn của mô hình trên tập kiểm thử", 9.2)
    b.p("Kết quả này đáng chú ý vì ba lớp Cam, Xoài và Chanh có màu sắc và hình dáng khá gần nhau. Việc "
        "phân biệt tuyệt đối giữa chúng cho thấy mô hình đã học được sự kết hợp của nhiều đặc trưng – không "
        "chỉ màu sắc mà còn cả sắc độ, độ bóng và tỉ lệ hình dạng – chứ không dựa vào một dấu hiệu đơn lẻ.")
    b.h3("3.5.3. Minh họa dự đoán trên ảnh cụ thể")
    b.p("Hình 3.5 minh họa kết quả dự đoán trên 15 ảnh lấy từ tập kiểm thử, mỗi lớp ba ảnh. Trên mỗi ảnh có "
        "ghi nhãn dự đoán và độ tin cậy tương ứng. Cả 15 trường hợp đều được nhận diện đúng, với độ tin cậy "
        "thường trên 99,9%.")
    b.fig(REP + "/fig_sample_predictions.png", "3",
          "Minh họa kết quả dự đoán trên 15 ảnh kiểm thử (15/15 chính xác)", 14.5)
    b.p("Một quan sát thú vị là độ tin cậy thường rất cao, gần như tuyệt đối, chứ không chỉ ở mức 70 hay "
        "80%. Với một mô hình phân loại, độ tin cậy cao trên mọi mẫu là dấu hiệu cho thấy các lớp trong "
        "không gian đặc trưng tách biệt rõ ràng. Tuy nhiên, điều này cũng có mặt trái: khi đưa vào một ảnh "
        "hoàn toàn không thuộc năm lớp (ví dụ một chiếc bút), mô hình vẫn có thể trả về một nhãn với độ tin "
        "cậy cao, vì nó chưa từng được dạy rằng “không biết” là một khả năng.")
    b.h3("3.5.4. Phân tích bên trong mô hình")
    b.p("Để hiểu vì sao mô hình đạt kết quả cao, đề tài thực hiện phân tích trực tiếp các bộ lọc đã học và "
        "phản ứng của chúng trên ảnh thật. Hình 3.6 trình bày 32 bộ lọc 3 × 3 × 3 của lớp tích chập thứ "
        "nhất (mỗi ô vuông nhỏ là một bộ lọc, sáng là trọng số dương, tối là trọng số âm), cùng bảy bản đồ "
        "đặc trưng phản ứng mạnh nhất của lớp thứ nhất và tám bản đồ của lớp thứ hai.")
    b.fig(REP + "/fig_feature_maps.png", "3",
          "Bên trong mô hình: các bộ lọc học được và bản đồ đặc trưng tương ứng trên ảnh quả chanh", 15.5)
    b.p("Kết quả phân tích cho thấy một điều khác với kỳ vọng thông thường. Trong nhiều tài liệu, các bộ "
        "lọc của lớp tích chập đầu tiên được mô tả là học các cạnh và đường nét ở nhiều hướng khác nhau. Ở "
        "mô hình này, các bản đồ đặc trưng của lớp thứ nhất lại thể hiện rõ hình bóng của quả trên nền: bộ "
        "lọc phản ứng mạnh trong vùng quả và yếu ở vùng nền trắng. Các bản đồ của lớp thứ hai tiếp tục làm "
        "nổi bật đường viền và vùng sáng ở rìa quả.")
    b.p("Có thể giải thích hiện tượng này như sau: với bộ dữ liệu nền trắng đồng nhất, tín hiệu mạnh nhất "
        "để phân biệt các lớp chính là sự tương phản giữa khối màu của quả và nền. Mô hình chỉ cần học đặc "
        "trưng “tách vật thể khỏi nền” là đã đủ phân loại chính xác, nên nó không cần phát triển các bộ lọc "
        "tinh vi để bắt vân bề mặt. Nói cách khác, mô hình đã chọn giải pháp đơn giản nhất đủ để đạt mất "
        "mát thấp – đúng bản chất của quá trình tối ưu hóa.")
    b.p("Phát hiện này có hệ quả thực tiễn quan trọng: nó giải thích vì sao độ chính xác 100% trên tập "
        "kiểm thử không đồng nghĩa với việc mô hình sẽ hoạt động tốt với ảnh chụp bằng camera trong điều "
        "kiện thật. Khi nền không còn đồng nhất, đặc trưng mà mô hình dựa vào bị nhiễu, và độ chính xác sẽ "
        "giảm. Đây là lý do phần hạn chế của báo cáo nhấn mạnh sự cần thiết của một bộ kiểm thử khó hơn, "
        "được thu thập trong điều kiện thực địa.")

    b.h2("3.6. Xây dựng giao diện sản phẩm")
    b.h3("3.6.1. Thiết kế tổng thể")
    b.p("Giao diện được xây dựng bằng Tkinter theo bố cục hai cột với thanh tiêu đề phía trên và thanh nút "
        "phía dưới. Cột bên trái chiếm phần lớn diện tích, chứa khung hiển thị ảnh kích thước 520 × 520 "
        "trên nền tối để ảnh nổi bật. Cột bên phải rộng 340 điểm ảnh, chứa ba khối thông tin xếp dọc: tên "
        "lớp dự đoán với cỡ chữ lớn và màu riêng của từng lớp, dòng độ tin cậy, và biểu đồ ba thanh ngang "
        "thể hiện ba dự đoán cao nhất. Dòng trạng thái ở cuối cột phải cho biết chương trình đang làm gì.")
    b.fig(RES + "/ui_preview.png", "3",
          "Giao diện ứng dụng sau khi nhận diện một ảnh quả chanh (độ tin cậy 100%)", 12.5)
    b.p("Mỗi lớp trái cây được gán một màu riêng (Táo đỏ, Chuối vàng, Cam cam, Xoài nâu cam, Chanh xanh "
        "lá). Màu này được dùng nhất quán ở tên lớp và ở thanh biểu đồ, tạo ra sự liên kết thị giác giúp "
        "người dùng nhận ra kết quả nhanh hơn. Việc gán màu theo lớp còn có tác dụng phụ tích cực: nếu kết "
        "quả sai, người dùng nhận ra ngay vì màu không khớp với loại trái cây đang nhìn thấy.")
    b.h3("3.6.2. Chức năng tải ảnh lên")
    b.p("Đây là chức năng chính, cho phép nhận diện mà không cần camera. Khi nhấn nút, hộp thoại chọn tệp "
        "mở ra với bộ lọc định dạng ảnh. Sau khi chọn, ảnh được hiển thị ngay ở khung bên trái và kết quả "
        "xuất hiện ở cột bên phải trong cùng một thao tác, không cần bấm thêm nút nào. Dòng trạng thái ghi "
        "lại tên tệp vừa nhận diện để người dùng đối chiếu khi làm việc với nhiều ảnh liên tiếp.")
    b.h3("3.6.3. Chức năng camera")
    b.p("Khi nhấn “Bật camera”, chương trình mở webcam và bắt đầu hiển thị hình ảnh trực tiếp, đồng thời "
        "cập nhật kết quả nhận diện liên tục. Khung hình được hiển thị với tỉ lệ đồng nhất nên không bị méo "
        "dù webcam có độ phân giải khác nhau. Kết quả trên panel bên phải thay đổi theo từng khung hình, "
        "cho phép người dùng đưa các loại trái cây khác nhau vào khung và quan sát mô hình phản ứng ngay "
        "lập tức. Nút “Dừng” đặt cờ dừng và vòng lặp kết thúc ở lần lặp kế tiếp.")
    b.h3("3.6.4. Chức năng xóa và thoát")
    b.p("Nút “Xóa” đưa ứng dụng về trạng thái ban đầu: tắt camera nếu đang chạy, xóa ảnh đang hiển thị, "
        "đặt lại tên lớp và độ tin cậy về dấu gạch, xóa toàn bộ thanh biểu đồ. Chức năng này hữu ích khi "
        "người dùng muốn thực hiện một lượt nhận diện mới mà không bị ảnh cũ gây nhầm lẫn. Nút “Thoát” giải "
        "phóng camera rồi đóng cửa sổ, bảo đảm thiết bị không bị chiếm giữ sau khi chương trình kết thúc.")
    b.h3("3.6.5. Cấu trúc mã nguồn")
    b.p("Mã nguồn được chia thành các mô-đun độc lập theo trách nhiệm, trình bày trong Bảng 3.6. Cách chia "
        "này cho phép chạy riêng từng khâu của quy trình và dễ dàng thay thế khi cần.")
    b.table("3", "Cấu trúc các tệp mã nguồn của dự án",
            ["Tệp", "Chức năng chính"],
            [["config.py", "Tập trung toàn bộ siêu tham số, đường dẫn và danh sách lớp"],
             ["app.py", "Ứng dụng giao diện hoàn chỉnh: tải ảnh, camera, hiển thị kết quả"],
             ["src/collect_data.py", "Tải bộ dữ liệu ảnh từ kho dữ liệu công khai"],
             ["src/prepare_data.py", "Chia dữ liệu thành ba tập và tạo ảnh mẫu"],
             ["src/model.py", "Định nghĩa kiến trúc CNN và các phép tăng cường dữ liệu"],
             ["src/train.py", "Huấn luyện mô hình với các callback điều khiển"],
             ["src/evaluate.py", "Tính các độ đo và xuất báo cáo đánh giá"],
             ["src/predict_image.py", "Nhận diện một ảnh hoặc một thư mục ảnh từ dòng lệnh"],
             ["src/realtime_detect.py", "Phiên bản giao diện nhẹ, có phương án dự phòng OpenCV"],
             ["src/inspect_cnn.py", "Phân tích bên trong mô hình: thống kê từng lớp, kiểm chứng phép tính"],
             ["src/visualize_predictions.py", "Tạo ảnh lưới minh họa kết quả dự đoán"]],
            widths_cm=[5.0, 11.2], align_cols=["left", "left"])

    b.h2("3.7. Đánh giá hiệu năng thực tế")
    b.p("Hiệu năng được đo trực tiếp trên máy tính cá nhân dùng CPU, không tăng tốc bằng GPU. Về khối "
        "lượng tính toán, mỗi ảnh cần 59.840.640 phép nhân–cộng, phân bố như trong Bảng 3.7. Đáng chú ý là "
        "lớp tích chập thứ hai chiếm tới 77% khối lượng tính toán dù chỉ có 18.496 tham số, vì nó phải xử "
        "lý 64 kênh trên 2.500 vị trí không gian.")
    b.table("3", "Khối lượng tính toán của từng lớp cho một ảnh 100 × 100",
            ["Lớp", "Phép tính", "Số MACs", "Tỉ lệ"],
            [["Conv2D thứ nhất", "3 × 3, 3 → 32 kênh, đầu ra 100 × 100", "8.640.000", "14,4%"],
             ["Conv2D thứ hai", "3 × 3, 32 → 64 kênh, đầu ra 50 × 50", "46.080.000", "77,0%"],
             ["Dense 128", "40.000 → 128", "5.120.000", "8,6%"],
             ["Dense 5", "128 → 5", "640", "0,001%"],
             ["**Tổng**", "", "**59.840.640**", "**100%**"]],
            widths_cm=[4.4, 7.2, 3.0, 2.2],
            align_cols=["left", "left", "right", "center"])
    b.p("Về thời gian, phép suy luận một ảnh mất trung bình 69,5 mili-giây (trung vị 65,9; nhanh nhất 60,0; "
        "chậm nhất 104,7 mili-giây, đo trên 60 lần chạy liên tiếp). Phần tiền xử lý ảnh chỉ mất 0,24 "
        "mili-giây, tức chưa đến 0,5% tổng thời gian. Như vậy độ trễ gần như hoàn toàn đến từ phép tính "
        "của mạng nơ-ron, và việc tối ưu phần đọc ảnh sẽ không mang lại cải thiện đáng kể.")
    b.p("Với luồng camera, nhịp hẹn 60 mili-giây cho trần lý thuyết 16,7 khung hình mỗi giây, nhưng do suy "
        "luận mất khoảng 69,5 mili-giây nên nhịp thực tế đạt khoảng 13 đến 14 khung hình mỗi giây. Mức này "
        "đủ để quan sát kết quả thay đổi theo thời gian thực nhưng chưa đủ mượt như video 30 khung hình mỗi "
        "giây. Về bộ nhớ, mô hình với 5.140.165 tham số kiểu float32 chiếm khoảng 20,6 MB, hoàn toàn phù "
        "hợp với máy tính cá nhân thông thường.")
    b.p("Ba hướng tối ưu có thể áp dụng nếu cần tăng tốc: (1) chuyển mô hình sang định dạng TensorFlow Lite "
        "hoặc ONNX để giảm chi phí gọi hàm và tối ưu phép tính; (2) chỉ suy luận trên mỗi hai đến ba khung "
        "hình trong khi vẫn hiển thị đủ khung hình từ camera; (3) thay kiến trúc bằng một mô hình nhẹ hơn "
        "như MobileNetV2 với học chuyển giao, vốn chỉ cần khoảng một phần mười khối lượng tính toán để đạt "
        "độ chính xác tương đương trên bài toán này.")

    b.h2("3.8. Hạn chế của sản phẩm")
    b.p("Bên cạnh những kết quả đạt được, sản phẩm còn một số hạn chế cần được nhận diện rõ ràng:")
    b.bullet("**Chỉ phân loại toàn ảnh, không định vị.** Mỗi ảnh chỉ nhận được một nhãn duy nhất. Nếu trong "
             "khung hình có ba loại trái cây, mô hình sẽ cố gắng chọn một lớp đại diện chứ không chỉ ra "
             "được từng quả ở vị trí nào.")
    b.bullet("**Không có khả năng từ chối.** Mô hình luôn trả về một trong năm lớp, kể cả khi ảnh đầu vào "
             "không phải trái cây. Thiếu một ngưỡng tin cậy và một lớp “không xác định” khiến kết quả có "
             "thể gây hiểu nhầm trong tình huống ngoài phạm vi huấn luyện.")
    b.bullet("**Phụ thuộc vào đặc điểm bộ dữ liệu.** Như phân tích ở mục 3.5.4, mô hình học chủ yếu đặc "
             "trưng tách vật thể khỏi nền trắng. Với ảnh chụp trên nền gỗ, nền vải hay trong điều kiện ánh "
             "sáng yếu, độ chính xác nhiều khả năng sẽ giảm đáng kể so với con số 100% trên tập kiểm thử.")
    b.bullet("**Số lớp còn ít.** Năm lớp đủ để minh họa quy trình nhưng chưa đủ cho một ứng dụng thực tế, "
             "vốn cần phân biệt hàng chục đến hàng trăm loại trái cây.")
    b.bullet("**Chưa lượng hóa và chưa tối ưu cho thiết bị yếu.** Mô hình hiện chạy ở dạng đầy đủ trên CPU; "
             "chưa có phiên bản rút gọn cho điện thoại hay thiết bị nhúng.")
    b.bullet("**Chưa có công cụ giải thích trong ứng dụng.** Khả năng phân tích bên trong mô hình hiện được "
             "thực hiện bằng một script riêng, chưa được tích hợp vào giao diện để người dùng cuối quan sát "
             "vùng ảnh mà mô hình dựa vào khi quyết định.")


def conclusion(b):
    b.h1("KẾT LUẬN")
    b.p("Đề tài đã hoàn thành đầy đủ sáu mục tiêu đề ra ban đầu, từ việc xây dựng bộ dữ liệu, tiền xử lý, "
        "thiết kế và huấn luyện mô hình, đánh giá định lượng, cho đến xây dựng chương trình nhận diện theo "
        "thời gian thực có giao diện sử dụng được. Khác với nhiều báo cáo chỉ dừng ở mức mô tả thiết kế, "
        "toàn bộ hệ thống trong đề tài này đã được hiện thực và chạy thật, với các số liệu trong báo cáo "
        "đều là kết quả đo được từ chương trình.")
    b.p("**Về kết quả định lượng,** mô hình có 5.140.165 tham số, đạt độ chính xác 99,77% trên tập "
        "validation (438/439 ảnh) và 100% trên tập kiểm thử gồm 442 ảnh độc lập. Cả năm lớp đều đạt "
        "Precision, Recall và F1-score bằng 1,0000; ma trận nhầm lẫn có toàn bộ giá trị ngoài đường chéo "
        "bằng 0. Thời gian suy luận trung bình 69,5 mili-giây mỗi ảnh trên CPU, cho phép luồng camera đạt "
        "khoảng 13 đến 14 khung hình mỗi giây.")
    b.p("**Về sản phẩm,** chương trình cung cấp giao diện đồ họa hoàn chỉnh với năm chức năng: tải ảnh lên, "
        "bật camera, dừng, xóa và thoát. Kết quả hiển thị gồm tên lớp với màu nhận diện riêng, độ tin cậy "
        "theo phần trăm và biểu đồ ba dự đoán cao nhất. Ứng dụng nạp mô hình ở luồng nền nên không bị treo "
        "khi khởi động, và xử lý được các tình huống lỗi thường gặp như thiếu mô hình, ảnh hỏng hay camera "
        "đang bị chiếm dụng.")
    b.p("**Về đóng góp kỹ thuật,** báo cáo đã phân tích chi tiết bảy luồng xử lý của sản phẩm, trong đó "
        "làm rõ đường đi của dữ liệu từ điểm ảnh thô đến xác suất lớp. Đề tài cũng xây dựng được công cụ "
        "kiểm chứng độc lập: tính lại phép tích chập, phép gộp và phép biến đổi của lớp Dense bằng NumPy "
        "rồi so sánh với giá trị Keras trả về, cho kết quả khớp tới sai số 7×10⁻⁹. Việc kiểm chứng này "
        "khẳng định mô hình hoạt động đúng như mô tả lý thuyết, không phải một hộp đen.")
    b.p("**Về bài học rút ra,** hai vấn đề thực tế đáng ghi nhận. Thứ nhất, thứ tự lớp do thư viện gán "
        "theo bảng chữ cái có thể khác thứ tự khai báo trong cấu hình, và nếu không đồng bộ sẽ gây hoán "
        "nhãn mà không có bất kỳ cảnh báo nào – bài học là phải lưu lại thứ tự lớp ngay tại thời điểm huấn "
        "luyện và dùng thống nhất ở mọi nơi. Thứ hai, Tkinter không an toàn khi bị truy cập từ luồng phụ, "
        "nên mọi tương tác giao diện phải được đưa về luồng chính thông qua cơ chế hàng đợi.")
    b.p("**Về hạn chế,** sản phẩm chỉ phân loại một nhãn cho toàn ảnh, không định vị được nhiều trái cây "
        "trong cùng khung hình, không có khả năng từ chối khi ảnh nằm ngoài phạm vi năm lớp, và quan trọng "
        "nhất là độ chính xác cao hiện tại gắn chặt với đặc điểm nền trắng của bộ dữ liệu. Phân tích bản đồ "
        "đặc trưng cho thấy mô hình chủ yếu học đặc trưng tách vật thể khỏi nền, nên khi gặp nền phức tạp "
        "trong điều kiện thực tế, hiệu năng nhiều khả năng sẽ giảm.")
    b.p("**Về hướng phát triển,** có sáu hướng được đề xuất theo thứ tự ưu tiên:")
    b.numbered(1, "Bổ sung bộ kiểm thử thực địa gồm ảnh chụp bằng camera với nhiều loại nền và điều kiện "
                  "ánh sáng khác nhau, để đánh giá trung thực năng lực mô hình và làm cơ sở cho các cải "
                  "tiến tiếp theo.")
    b.numbered(2, "Áp dụng học chuyển giao với các mô hình tiền huấn luyện nhẹ như MobileNetV2 hoặc "
                  "EfficientNet-B0. Cách này thường cho độ chính xác cao hơn trên dữ liệu thực địa với "
                  "khối lượng tính toán nhỏ hơn nhiều.")
    b.numbered(3, "Chuyển từ phân loại ảnh sang phát hiện vật thể bằng các mô hình như YOLO, cho phép "
                  "khoanh vùng và nhận diện nhiều trái cây trong cùng một khung hình.")
    b.numbered(4, "Bổ sung ngưỡng tin cậy và một lớp “không xác định”, để mô hình có thể từ chối trả lời "
                  "khi ảnh không thuộc phạm vi đã học thay vì luôn ép ra một trong năm lớp.")
    b.numbered(5, "Tích hợp bản đồ nhiệt Grad-CAM vào giao diện để người dùng thấy được vùng ảnh mà mô hình "
                  "dựa vào khi quyết định, qua đó tăng tính minh bạch và giúp phát hiện sớm các trường hợp "
                  "mô hình dựa vào nền thay vì dựa vào quả.")
    b.numbered(6, "Lượng hóa mô hình và xuất sang định dạng TensorFlow Lite hoặc ONNX để triển khai trên "
                  "điện thoại và thiết bị nhúng, mở rộng phạm vi ứng dụng của sản phẩm.")
    b.p("Tóm lại, đề tài đã chứng minh rằng với một kiến trúc tích chập gọn nhẹ, một bộ dữ liệu được chuẩn "
        "bị cẩn thận và một quy trình đánh giá nghiêm túc, có thể xây dựng được một hệ thống nhận diện trái "
        "cây hoàn chỉnh, chạy được trên máy tính cá nhân và có giao diện sử dụng thực sự. Những hạn chế còn "
        "lại đều đã được nhận diện và gắn với hướng khắc phục cụ thể, tạo tiền đề cho các phát triển tiếp "
        "theo.")


def references(b):
    b.h1("DANH MỤC TÀI LIỆU THAM KHẢO")
    b.p("Tài liệu tham khảo được trình bày theo định dạng IEEE, đánh số theo thứ tự xuất hiện và trích dẫn "
        "trong báo cáo.", indent=False, space_after=10)
    refs = [
        "[1] Y. LeCun, Y. Bengio, and G. Hinton, “Deep learning,” Nature, vol. 521, no. 7553, pp. 436–444, "
        "May 2015.",
        "[2] A. Krizhevsky, I. Sutskever, and G. E. Hinton, “ImageNet classification with deep convolutional "
        "neural networks,” in Advances in Neural Information Processing Systems (NIPS), vol. 25, 2012, "
        "pp. 1097–1105.",
        "[3] K. Simonyan and A. Zisserman, “Very deep convolutional networks for large-scale image "
        "recognition,” in Proc. International Conference on Learning Representations (ICLR), 2015.",
        "[4] K. He, X. Zhang, S. Ren, and J. Sun, “Deep residual learning for image recognition,” in Proc. "
        "IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2016, pp. 770–778.",
        "[5] I. Goodfellow, Y. Bengio, and A. Courville, Deep Learning. Cambridge, MA, USA: MIT Press, 2016.",
        "[6] F. Chollet, Deep Learning with Python, 2nd ed. Shelter Island, NY, USA: Manning Publications, "
        "2021.",
        "[7] D. P. Kingma and J. Ba, “Adam: A method for stochastic optimization,” in Proc. International "
        "Conference on Learning Representations (ICLR), 2015.",
        "[8] N. Srivastava, G. Hinton, A. Krizhevsky, I. Sutskever, and R. Salakhutdinov, “Dropout: A simple "
        "way to prevent neural networks from overfitting,” Journal of Machine Learning Research, vol. 15, "
        "no. 1, pp. 1929–1958, 2014.",
        "[9] G. Bradski, “The OpenCV Library,” Dr. Dobb’s Journal of Software Tools, vol. 25, no. 11, "
        "pp. 120–125, 2000.",
        "[10] F. Pedregosa et al., “Scikit-learn: Machine learning in Python,” Journal of Machine Learning "
        "Research, vol. 12, pp. 2825–2830, 2011.",
        "[11] TensorFlow Developers, “Keras API reference,” TensorFlow documentation, 2024. [Online]. "
        "Available: https://keras.io/api/",
        "[12] Hugging Face, “Schram03/fruits: Fruit image classification dataset,” 2024. [Online]. "
        "Available: https://huggingface.co/datasets/Schram03/fruits",
        "[13] M. Abadi et al., “TensorFlow: A system for large-scale machine learning,” in Proc. 12th "
        "USENIX Symposium on Operating Systems Design and Implementation (OSDI), 2016, pp. 265–283.",
    ]
    for r in refs:
        b.p(r, indent=False, align="justify", space_after=6, line=1.3)


def appendix(b):
    b.h1("PHỤ LỤC")
    b.h3("Phụ lục A. Cấu trúc thư mục dự án")
    b.p("Toàn bộ mã nguồn, dữ liệu và kết quả được tổ chức như sau:", indent=False, space_after=6)
    b.code([
        "fruit_cnn/",
        "├── config.py                 # siêu tham số, đường dẫn, danh sách lớp",
        "├── app.py                    # ứng dụng giao diện (điểm chạy chính)",
        "├── requirements.txt          # danh sách thư viện cần cài",
        "├── README.md                 # hướng dẫn sử dụng",
        "├── src/",
        "│   ├── collect_data.py       # tải dữ liệu ảnh",
        "│   ├── prepare_data.py       # chia train / validation / test",
        "│   ├── model.py              # kiến trúc CNN + tăng cường dữ liệu",
        "│   ├── train.py              # huấn luyện mô hình",
        "│   ├── evaluate.py           # đánh giá và xuất báo cáo",
        "│   ├── predict_image.py      # nhận diện ảnh từ dòng lệnh",
        "│   ├── realtime_detect.py    # giao diện nhẹ + camera",
        "│   ├── inspect_cnn.py        # phân tích bên trong mô hình",
        "│   ├── visualize_predictions.py",
        "│   └── make_report_figures.py",
        "├── models/",
        "│   ├── fruit_cnn_model.keras # mô hình đã huấn luyện",
        "│   └── class_names.json      # thứ tự lớp do Keras gán",
        "├── data/",
        "│   ├── raw/                  # ảnh gốc theo từng lớp",
        "│   ├── processed/            # train / validation / test",
        "│   └── samples/              # ảnh mẫu để kiểm thử nhanh",
        "└── results/",
        "    ├── metrics.txt           # báo cáo precision / recall / F1",
        "    ├── confusion_matrix.png  # ma trận nhầm lẫn",
        "    ├── training_curves.png   # đường cong huấn luyện",
        "    ├── sample_predictions.png",
        "    ├── cnn_feature_maps.png  # bản đồ đặc trưng",
        "    └── report/               # các hình vẽ dùng trong báo cáo",
    ], size=10)

    b.h3("Phụ lục B. Hướng dẫn cài đặt và chạy chương trình")
    b.p("Chương trình yêu cầu Python 3.12 trở lên. Trình tự cài đặt và chạy như sau:", indent=False)
    b.code([
        "# 1. Cài đặt thư viện",
        "pip install -r requirements.txt",
        "",
        "# 2. (Tùy chọn) Tải lại dữ liệu và huấn luyện từ đầu",
        "python src/collect_data.py",
        "python src/prepare_data.py",
        "python src/train.py",
        "python src/evaluate.py",
        "",
        "# 3. Chạy ứng dụng giao diện",
        "python app.py",
        "",
        "# 4. Nhận diện một ảnh từ dòng lệnh",
        "python src/predict_image.py --image data/samples/Lemon/Lemon_r_3_100.jpg",
        "",
        "# 5. Phân tích bên trong mô hình",
        "python src/inspect_cnn.py",
    ], size=10)
    b.p("Lưu ý: mô hình đã được huấn luyện sẵn và lưu trong thư mục models, nên bước 2 có thể bỏ qua nếu "
        "chỉ muốn chạy thử ứng dụng.", indent=False, space_before=6)

    b.h3("Phụ lục C. Kết quả kiểm chứng phép tính của mô hình")
    b.p("Để khẳng định mô hình hoạt động đúng như mô tả lý thuyết, phép tích chập tại một vị trí được tính "
        "lại thủ công bằng NumPy rồi so sánh với giá trị do Keras trả về. Ví dụ dưới đây lấy bộ lọc số 23 "
        "tại vị trí (50, 50) của ảnh quả chanh:")
    b.code([
        "Kênh R: 9 điểm ảnh (đã chia 255)      Kênh R: 9 trọng số học được",
        "  0.9216  0.9059  0.9059               0.0820 -0.0942 -0.0814",
        "  0.9255  0.8941  0.8863               0.0533  0.1037 -0.0741",
        "  0.9216  0.8941  0.8824               0.1114  0.0715  0.0804",
        "",
        "Tổng tích kênh R        = +0.230454",
        "Tổng tích kênh G        = +0.122428",
        "Tổng tích kênh B        = +0.041663",
        "Cộng ba kênh            = +0.394545",
        "Cộng bias b[23]         = -0.024913",
        "z trước ReLU            = +0.369632",
        "Sau ReLU max(0, z)      =  0.369632",
        "Keras trả về            =  0.369632",
        "Sai lệch                =  7.451e-09   -> KHỚP",
    ], size=9.5)
    b.p("Các phép kiểm chứng tương tự cũng được thực hiện cho lớp gộp cực đại (giá trị lớn nhất trong ô "
        "2 × 2 khớp tuyệt đối) và cho lớp Dense (tích vô hướng của 40.000 đặc trưng với vector trọng số "
        "khớp tới sai số 10⁻⁴). Kết quả này cho thấy toàn bộ hoạt động của mạng có thể được giải thích và "
        "tái lập hoàn toàn bằng các phép tính số học cơ bản.", indent=True)
