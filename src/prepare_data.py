# -*- coding: utf-8 -*-
"""
prepare_data.py - Chia dữ liệu thành 3 tập (train / validation / test),
sao chép vào data/processed/ và tạo vài ảnh mẫu để kiểm thử nhanh.

Tập huấn luyện (Training): huấn luyện mô hình.
Tập validation: theo dõi và điều chỉnh trong lúc huấn luyện.
Tập kiểm thử (Test): đánh giá khả năng nhận diện trên dữ liệu chưa dùng.
"""
import os
import sys
import random
import shutil

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config


def prepare():
    random.seed(config.SEED)
    summary = []
    for cls in config.CLASSES:
        src = os.path.join(config.DATA_RAW, cls)
        if not os.path.isdir(src):
            print(f"CANH BAO: thieu thu muc {src}. Hay chay collect_data.py truoc.")
            continue
        imgs = [f for f in os.listdir(src) if f.lower().endswith((".jpg", ".jpeg", ".png"))]
        if not imgs:
            print(f"CANH BAO: thu muc {src} khong co anh nao.")
            continue
        random.shuffle(imgs)
        n = len(imgs)
        n_train = int(n * config.TRAIN_RATIO)
        n_val = int(n * config.VAL_RATIO)
        train_imgs = imgs[:n_train]
        val_imgs = imgs[n_train:n_train + n_val]
        test_imgs = imgs[n_train + n_val:]

        for split, subset in (("train", train_imgs),
                              ("validation", val_imgs),
                              ("test", test_imgs)):
            dst = os.path.join(config.DATA_PROCESSED, split, cls)
            os.makedirs(dst, exist_ok=True)
            for f in subset:
                shutil.copy(os.path.join(src, f), os.path.join(dst, f))

        # Ảnh mẫu để test nhanh (không cần camera)
        sample_dst = os.path.join(config.DATA_SAMPLES, cls)
        os.makedirs(sample_dst, exist_ok=True)
        for f in imgs[:5]:
            shutil.copy(os.path.join(src, f), os.path.join(sample_dst, f))

        summary.append((cls, n, len(train_imgs), len(val_imgs), len(test_imgs)))

    print("\n=== TOM TAT DU LIEU ===")
    for cls, n, tr, v, te in summary:
        print(f"{cls:8s} tong={n:4d}  train={tr:4d}  val={v:4d}  test={te:4d}")


if __name__ == "__main__":
    prepare()
