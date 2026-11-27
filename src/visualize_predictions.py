# -*- coding: utf-8 -*-
"""
visualize_predictions.py - Tạo ảnh minh họa kết quả nhận diện trên tập kiểm thử
(lưới ảnh kèm tên lớp dự đoán và độ tin cậy). Lưu vào results/sample_predictions.png
"""
import os
import sys
import json
import random

import numpy as np
import cv2
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import tensorflow as tf

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config


def load_class_names():
    if os.path.exists(config.CLASS_NAMES_PATH):
        with open(config.CLASS_NAMES_PATH, encoding="utf-8") as f:
            return json.load(f)
    return list(config.CLASSES)


def main():
    model = tf.keras.models.load_model(config.MODEL_PATH)
    names = load_class_names()
    test_dir = os.path.join(config.DATA_PROCESSED, "test")

    per_class = 3
    samples = []
    for ci, cls in enumerate(names):
        d = os.path.join(test_dir, cls)
        if not os.path.isdir(d):
            continue
        files = [f for f in os.listdir(d) if f.lower().endswith((".jpg", ".jpeg", ".png"))]
        random.seed(config.SEED)
        random.shuffle(files)
        for f in files[:per_class]:
            samples.append((os.path.join(d, f), ci))
    random.seed(0)
    random.shuffle(samples)

    n = len(samples)
    cols = 5
    rows = (n + cols - 1) // cols
    fig, axes = plt.subplots(rows, cols, figsize=(cols * 2.6, rows * 2.9))
    axes = np.array(axes).flatten()

    correct = 0
    for i, (path, true_idx) in enumerate(samples):
        img = cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)
        x = cv2.resize(img, config.IMAGE_SIZE_TUPLE).astype("float32")[None]
        pred = model.predict(x, verbose=0)[0]
        pi = int(np.argmax(pred))
        conf = float(pred[pi])
        ok = (pi == true_idx)
        correct += int(ok)
        ax = axes[i]
        ax.imshow(img)
        ax.axis("off")
        ax.set_title(f"Du doan: {names[pi]}\n({conf*100:.1f}%)", fontsize=9,
                     color=("green" if ok else "red"))

    for j in range(n, len(axes)):
        axes[j].axis("off")

    fig.suptitle("Minh hoa ket qua nhan dien tren tap kiem thu", fontsize=13)
    fig.tight_layout()
    out = os.path.join(config.RESULTS_DIR, "sample_predictions.png")
    fig.savefig(out, dpi=120)
    plt.close(fig)
    print(f"Da luu: {out} | dung {correct}/{n}")


if __name__ == "__main__":
    main()
