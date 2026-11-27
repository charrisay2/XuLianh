# XÂY DỰNG CHƯƠNG TRÌNH NHẬN DIỆN TRÁI CÂY BẰNG MẠNG CNN

Đề tài: Xây dựng chương trình nhận diện và phân loại các loại trái cây (Apple,
Banana, Orange, Mango, Lemon) từ hình ảnh bằng mạng nơ-ron tích chập (CNN),
kèm nhận diện theo thời gian thực qua camera laptop.

---

## 1. Công nghệ sử dụng
- Ngôn ngữ: **Python**
- Deep Learning: **TensorFlow / Keras**
- Xử lý ảnh: **OpenCV**, **Pillow**
- Tính toán: **NumPy**
- Đánh giá: **Scikit-learn**, **Matplotlib**
- Giao diện: **Tkinter** (có sẵn trong Python, không cần cài thêm)
- Thiết bị: camera tích hợp laptop

## 2. Cài đặt
```bash
# (Khuyên dùng) tạo môi trường ảo
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

pip install -r requirements.txt
```

## 3. Cấu trúc dự án
```
fruit_cnn/
├── app.py                 # ⭐ ỨNG DỤNG GIAO DIỆN ĐẦY ĐỦ (chạy file này)
├── config.py              # Siêu tham số & đường dẫn (tập trung)
├── requirements.txt
├── src/
│   ├── collect_data.py    # Tải bộ dữ liệu ảnh từ HuggingFace (tùy chọn)
│   ├── prepare_data.py    # Chia train/validation/test, tạo ảnh mẫu
│   ├── model.py           # Kiến trúc CNN + Data Augmentation
│   ├── train.py           # Huấn luyện mô hình
│   ├── evaluate.py        # Đánh giá: Accuracy, Precision, Recall, F1, Confusion Matrix
│   ├── realtime_detect.py # Giao diện Tkinter + camera thời gian thực
│   ├── predict_image.py   # Nhận diện ảnh đơn lẻ (test không cần camera)
│   └── visualize_predictions.py # Tạo lưới ảnh minh họa kết quả dự đoán
├── data/
│   ├── raw/<Lop>/         # Ảnh thô
│   ├── processed/{train,validation,test}/<Lop>/
│   └── samples/<Lop>/     # Ảnh mẫu test nhanh
├── models/                # Mô hình đã huấn luyện (.keras)
└── results/               # Đồ thị, ma trận nhầm lẫn, báo cáo
```

## 4. Hướng dẫn chạy (theo thứ tự)

### Bước 1 — Dữ liệu (chọn 1 trong 2)
**Cách A (tự động):** tải bộ dữ liệu ảnh trái cây `Schram03/fruits` từ
HuggingFace (5 lớp, ~600 ảnh/lớp, 100×100).
```bash
python src/collect_data.py
```
**Cách B (dùng bộ dữ liệu của bạn):** copy ảnh vào `data/raw/<TênLớp>/`
(theo đúng tên trong `config.CLASSES`: Apple, Banana, Orange, Mango, Lemon).

### Bước 2 — Tiền xử lý & chia tập
```bash
python src/prepare_data.py
```
Thực hiện: resize, chuẩn hóa kích thước, chia train (70%) / validation (15%) /
test (15%), tạo ảnh mẫu.

### Bước 3 — Huấn luyện mô hình
```bash
python src/train.py
```
Mô hình tốt nhất được lưu tại `models/fruit_cnn_model.keras`, lịch sử huấn luyện
tại `results/training_history.csv`.

### Bước 4 — Đánh giá
```bash
python src/evaluate.py
```
Xuất ra: `results/confusion_matrix.png`, `results/metrics.txt`
(Precision/Recall/F1 theo lớp + Accuracy tổng thể), và
`results/training_curves.png` (Accuracy/Loss theo epoch).

### Bước 5 — Chạy ứng dụng giao diện (khuyến nghị)
```bash
python app.py
```
Mở cửa sổ ứng dụng đầy đủ với các nút **Tải ảnh lên / Bật camera / Dừng / Xóa / Thoát**,
hiển thị ảnh, tên trái cây, **độ tin cậy (%)** và **Top-3 dự đoán** (biểu đồ cột).

### Bước 6 — (Tùy chọn) Nhận diện realtime dạng cửa sổ tối giản
```bash
python src/realtime_detect.py
```
Bản gọn nhẹ: nhận diện camera realtime, nhấn `q` để thoát (hoặc GUI Tkinter nếu có).

### (Tùy chọn) Nhận diện ảnh đơn lẻ nhanh
```bash
python src/predict_image.py --image duong_dan.jpg
python src/predict_image.py --folder data/samples
```

## 5. Kiến trúc mô hình (theo đề xuất)
```
Ảnh đầu vào → Rescaling → Conv(32)→ReLU→MaxPool →
Conv(64)→ReLU→MaxPool → Flatten → Dense(128)→Dropout → Dense(5)→Softmax
```
- **Convolutional Layer:** trích xuất đặc trưng (màu sắc, hình dạng, kết cấu).
- **ReLU:** tạo tính phi tuyến.
- **Max Pooling:** giảm kích thước, giữ thông tin quan trọng.
- **Flatten + Dense + Softmax:** phân loại và tính xác suất từng lớp.

**Data Augmentation:** xoay, lật ngang, đổi độ sáng/tương phản để tăng tính
đa dạng và giảm overfitting.

## 6. Chỉ số đánh giá
- **Accuracy:** độ chính xác tổng thể.
- **Precision / Recall / F1-score:** đánh giá từng lớp (macro & weighted).
- **Confusion Matrix:** quan sát mẫu đúng/sai giữa các lớp.
- Theo dõi **Accuracy/Loss** trên train & validation để phát hiện overfitting.

## 7. Kết quả đã đạt được
Chi tiết đầy đủ xem `results/RESULTS.md`. Tóm tắt:
- Dữ liệu: 5 lớp, **2.933 ảnh** (train 2.052 / validation 439 / test 442).
- Huấn luyện: early stopping tại epoch 9, **validation accuracy 99.77%**.
- Kiểm thử: **Accuracy = 100%** (442/442); Precision/Recall/F1 = 1.0000 mọi lớp.
- Sản phẩm: `models/fruit_cnn_model.keras`, `results/confusion_matrix.png`,
  `results/training_curves.png`, `results/metrics.txt`,
  `results/sample_predictions.png`.

## 8. Lưu ý
- Nếu chạy trên máy không có GPU, huấn luyện vẫn hoạt động (chậm hơn).
- Lần đầu `import tensorflow` có thể in cảnh báo oneDNN — bình thường.
- Để tăng độ chính xác, có thể tăng `DATASET_SIZE_PER_CLASS`, `EPOCHS` trong
  `config.py`, hoặc dùng bộ dữ liệu lớn hơn (ví dụ Fruits-360).
