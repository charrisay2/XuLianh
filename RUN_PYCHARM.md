# HƯỚNG DẪN CHẠY DỰ ÁN BẰNG PYCHARM

## 0. Chạy nhanh ứng dụng (khuyến nghị)

Mở file **`app.py`** ở thư mục gốc dự án → chuột phải → **Run 'app'**.
Cửa sổ ứng dụng hiện ra: bấm **Tải ảnh lên** để chọn ảnh và nhận diện,
hoặc **Bật camera** để nhận diện trực tiếp.

## 1. Mở dự án

PyCharm → **File → Open** → chọn thư mục **`fruit_cnn`** (thư mục có chứa `config.py`).

## 2. Chọn môi trường Python (interpreter)

**Settings** (Ctrl+Alt+S) → **Project: fruit_cnn → Python Interpreter**
→ **Add Interpreter → Add Local Interpreter → Existing**
→ chọn file:

```
C:\Users\Lenovo\WorkBuddy AI\Xulianh\fruit_cnn\.venv\Scripts\python.exe
```

> Môi trường `.venv` này đã cài sẵn TensorFlow, OpenCV, scikit-learn... và có **Tkinter**
> nên giao diện đồ họa chạy đầy đủ.

Nếu máy bạn chưa có `.venv`, mở **Terminal** trong PyCharm (Alt+F12) và chạy:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## 3. Chạy chương trình

**Cách nhanh:** mở file cần chạy (ví dụ `src/realtime_detect.py`) → chuột phải →
**Run 'realtime_detect'** (Ctrl+Shift+F10).

**Cách chuẩn (nên dùng):** **Run → Edit Configurations → + → Python**, rồi điền:

- **Script path:** `...\fruit_cnn\src\realtime_detect.py`
- **Working directory:** `...\fruit_cnn`
- **Python interpreter:** chọn `.venv`

### Thứ tự chạy nếu muốn làm lại từ đầu

1. `src/collect_data.py` — tải dữ liệu
2. `src/prepare_data.py` — chia train/validation/test
3. `src/train.py` — huấn luyện mô hình
4. `src/evaluate.py` — đánh giá, xuất báo cáo
5. `src/realtime_detect.py` — nhận diện realtime qua camera

> Dự án **đã có sẵn dữ liệu và mô hình đã huấn luyện**, nên bạn có thể chạy ngay
> `src/evaluate.py` hoặc `src/realtime_detect.py` mà không cần train lại.

## 4. Nhận diện một ảnh (không cần camera)

**Run → Edit Configurations** → chọn script `src/predict_image.py` →
ô **Script parameters (Parameters)** nhập:

```
--image data/samples/Apple/Apple_r_104_100.jpg
```

→ **Run**. Kết quả in ra tên lớp + độ tin cậy + top-3.

## 5. Lưu ý quan trọng

- **Camera:** vào **Windows Settings → Privacy & security → Camera** và bật quyền cho
  PyCharm (hoặc cho Desktop apps). Đóng các app khác đang dùng camera (Zoom, Teams...).
- **Giao diện:** nếu môi trường thiếu Tkinter, chương trình tự chuyển sang **cửa sổ OpenCV**
  (vẫn nhận diện realtime, nhấn `q` để thoát). Với `.venv` ở trên (Python 3.12) thì có
  Tkinter đầy đủ như đề tài.
- **Lần chạy đầu** TensorFlow hơi chậm và in vài cảnh báo (oneDNN, GPU) — bình thường.

## 6. Lỗi thường gặp

| Lỗi                             | Nguyên nhân / Cách xử lý                                                                             |
| ------------------------------- | ---------------------------------------------------------------------------------------------------- |
| `No module named tensorflow`    | Chưa chọn đúng interpreter `.venv` (làm lại bước 2).                                                 |
| `Chua tim thay mo hinh`         | Chưa có `models/fruit_cnn_model.keras` → chạy `src/train.py`.                                        |
| Không mở được camera            | Cấp quyền camera; đóng app khác đang dùng webcam.                                                    |
| `Unresolved reference 'config'` | Chọn **Mark as Sources Root** cho thư mục `fruit_cnn`, hoặc bỏ qua (vẫn chạy được vì có `sys.path`). |
