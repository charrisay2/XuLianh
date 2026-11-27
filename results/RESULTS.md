# KẾT QUẢ THỰC HIỆN ĐỀ TÀI

**Đề tài:** Xây dựng chương trình nhận diện trái cây bằng mạng CNN
**Môn học:** Xử lý ảnh và Thị giác máy tính

---

## 1. Tổng quan
Đã xây dựng hoàn chỉnh chương trình nhận diện 5 loại trái cây
(**Apple, Banana, Orange, Mango, Lemon**) bằng mạng nơ-ron tích chập (CNN),
bao gồm: thu thập dữ liệu → tiền xử lý → huấn luyện → đánh giá → nhận diện
thời gian thực qua camera với giao diện đồ họa.

## 2. Dữ liệu huấn luyện
- **Nguồn:** bộ dữ liệu `Schram03/fruits` (HuggingFace), ảnh thật, nền trắng, 100×100.
- **Tiền xử lý:** resize về 100×100, chuẩn hóa pixel về [0,1] (lớp `Rescaling`),
  tăng cường dữ liệu (xoay, lật ngang, đổi độ sáng/tương phản).
- **Chia tập:** 70% train / 15% validation / 15% test.

| Lớp | Tổng | Train | Validation | Test |
|-----|-----:|------:|-----------:|-----:|
| Apple  | 601 | 420 | 90 | 91 |
| Banana | 600 | 420 | 90 | 90 |
| Orange | 600 | 420 | 90 | 90 |
| Mango  | 532 | 372 | 79 | 81 |
| Lemon  | 600 | 420 | 90 | 90 |
| **Tổng** | **2933** | **2052** | **439** | **442** |

## 3. Kiến trúc mô hình & siêu tham số
```
Ảnh 100×100×3 → Rescaling(1/255)
→ Conv2D(32, 3×3) + ReLU → MaxPool(2×2)
→ Conv2D(64, 3×3) + ReLU → MaxPool(2×2)
→ Flatten → Dense(128) + ReLU → Dropout(0.5)
→ Dense(5) + Softmax
```
- Tổng tham số: **5.140.165** (~19.6 MB)
- Optimizer: Adam (lr = 1e-3, giảm một nửa khi val_loss không cải thiện)
- Batch size: 32 · Loss: sparse categorical cross-entropy
- Callbacks: EarlyStopping (patience 6), ModelCheckpoint, ReduceLROnPlateau

## 4. Kết quả huấn luyện
- Huấn luyện dừng sớm tại **epoch 9** (early stopping), khôi phục trọng số tốt nhất.
- **Validation accuracy tốt nhất: 99.77%**, validation loss: **0.0089**.
- Đồ thị Accuracy/Loss: `results/training_curves.png`.

## 5. Đánh giá trên tập kiểm thử (442 ảnh)
| Lớp | Precision | Recall | F1-score | Support |
|-----|----------:|-------:|---------:|--------:|
| Apple  | 1.0000 | 1.0000 | 1.0000 | 91 |
| Banana | 1.0000 | 1.0000 | 1.0000 | 90 |
| Lemon  | 1.0000 | 1.0000 | 1.0000 | 90 |
| Mango  | 1.0000 | 1.0000 | 1.0000 | 81 |
| Orange | 1.0000 | 1.0000 | 1.0000 | 90 |
| **Macro avg** | **1.0000** | **1.0000** | **1.0000** | 442 |
| **Accuracy tổng thể** | | | **1.0000 (100%)** | 442 |

- Ma trận nhầm lẫn: `results/confusion_matrix.png` (đường chéo hoàn hảo).
- Minh họa dự đoán: `results/sample_predictions.png`.

> **Nhận xét:** Độ chính xác 100% trên tập test do bộ dữ liệu có nền trắng đồng
> nhất và các lớp rất khác biệt về màu sắc/hình dạng. Đây là kết quả thực tế của
> mô hình trên phân phối dữ liệu này; với ảnh camera thực tế (nền, ánh sáng đa dạng)
> độ chính xác có thể thấp hơn và cần bổ sung dữ liệu thực địa (xem mục 8).

## 6. Sản phẩm bàn giao
| Tệp | Mô tả |
|-----|-------|
| `models/fruit_cnn_model.keras` | Mô hình CNN đã huấn luyện |
| `models/class_names.json` | Thứ tự lớp khớp chỉ số đầu ra mô hình |
| `results/metrics.txt` | Báo cáo Precision/Recall/F1 + Accuracy |
| `results/confusion_matrix.png` | Ma trận nhầm lẫn |
| `results/training_curves.png` | Đồ thị Accuracy/Loss train & validation |
| `results/training_history.csv` | Lịch sử huấn luyện từng epoch |
| `results/sample_predictions.png` | Lưới ảnh minh họa dự đoán |

## 7. Cách chạy chương trình
```bash
pip install -r requirements.txt
python src/collect_data.py       # tải dữ liệu (hoặc tự đưa ảnh vào data/raw)
python src/prepare_data.py       # chia train/val/test
python src/train.py              # huấn luyện
python src/evaluate.py           # đánh giá + xuất báo cáo
python src/realtime_detect.py    # nhận diện thời gian thực qua camera (GUI)
python src/predict_image.py --image anh.jpg   # nhận diện 1 ảnh
```

## 8. Hạn chế & hướng phát triển
- Bộ dữ liệu nền trắng, kích thước nhỏ (100×100) → mô hình học tốt trên dữ liệu
  tương tự nhưng có thể giảm độ chính xác với ảnh camera nền phức tạp.
- Hướng khắc phục: bổ sung ảnh thực địa đa dạng nền/ánh sáng; tăng cường dữ liệu
  mạnh hơn; thử transfer learning (MobileNetV2) hoặc mở rộng số lớp.
- Có thể mở rộng giao diện bằng Streamlit để chạy trên web.
