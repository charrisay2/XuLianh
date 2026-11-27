# -*- coding: utf-8 -*-
"""
config.py - Cấu hình chung cho đề tài
"Xây dựng chương trình nhận diện trái cây bằng mạng CNN".
Tất cả siêu tham số và đường dẫn đều được tập trung tại đây.
"""
import os

# ------------------------------------------------------------------
# Đường dẫn dự án (tự động tính từ vị trí file này)
# ------------------------------------------------------------------
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(PROJECT_ROOT, "data")
DATA_RAW = os.path.join(DATA_DIR, "raw")            # ảnh thô thu thập được
DATA_PROCESSED = os.path.join(DATA_DIR, "processed")  # train/validation/test
DATA_SAMPLES = os.path.join(DATA_DIR, "samples")    # vài ảnh mẫu để test
MODELS_DIR = os.path.join(PROJECT_ROOT, "models")
RESULTS_DIR = os.path.join(PROJECT_ROOT, "results")

for d in (DATA_RAW, DATA_PROCESSED, DATA_SAMPLES, MODELS_DIR, RESULTS_DIR):
    os.makedirs(d, exist_ok=True)

# ------------------------------------------------------------------
# Các lớp trái cây cần nhận diện
# ------------------------------------------------------------------
CLASSES = ["Apple", "Banana", "Orange", "Mango", "Lemon"]
NUM_CLASSES = len(CLASSES)

# ------------------------------------------------------------------
# Tham số ảnh
# ------------------------------------------------------------------
IMG_SIZE = 100                      # ảnh đầu vào IMG_SIZE x IMG_SIZE x 3
IMAGE_SIZE_TUPLE = (IMG_SIZE, IMG_SIZE)

# ------------------------------------------------------------------
# Tham số huấn luyện
# ------------------------------------------------------------------
BATCH_SIZE = 32
EPOCHS = 30
LEARNING_RATE = 1e-3
SEED = 42

# Tỷ lệ chia tập dữ liệu (train / validation / test)
TRAIN_RATIO = 0.70
VAL_RATIO = 0.15
TEST_RATIO = 0.15

# ------------------------------------------------------------------
# Thu thập dữ liệu (Wikimedia Commons)
# ------------------------------------------------------------------
DATASET_SIZE_PER_CLASS = 600        # số ảnh tối đa mỗi lớp khi tự động thu thập

# ------------------------------------------------------------------
# Đường dẫn mô hình & kết quả
# ------------------------------------------------------------------
MODEL_PATH = os.path.join(MODELS_DIR, "fruit_cnn_model.keras")
CLASS_NAMES_PATH = os.path.join(MODELS_DIR, "class_names.json")
HISTORY_CSV = os.path.join(RESULTS_DIR, "training_history.csv")
TRAINING_CURVES_PNG = os.path.join(RESULTS_DIR, "training_curves.png")
CONFUSION_MATRIX_PNG = os.path.join(RESULTS_DIR, "confusion_matrix.png")
METRICS_TXT = os.path.join(RESULTS_DIR, "metrics.txt")
