# -*- coding: utf-8 -*-
"""
predict_image.py - Nhận diện một hoặc nhiều ảnh đơn lẻ bằng mô hình đã huấn luyện.
Dùng để kiểm tra nhanh mà không cần camera.

Cách dùng:
  python src/predict_image.py --image duong_dan_anh.jpg
  python src/predict_image.py --folder data/samples
"""
import os
import sys
import json
import argparse
import numpy as np
import cv2
import tensorflow as tf

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config


def load_model():
    if not os.path.exists(config.MODEL_PATH):
        raise FileNotFoundError(
            "Chua tim thay mo hinh. Hay chay train.py de huan luyen truoc.")
    return tf.keras.models.load_model(config.MODEL_PATH)


def load_class_names():
    """Đọc thứ tự lớp đã lưu khi huấn luyện (khớp chỉ số đầu ra của mô hình)."""
    if os.path.exists(config.CLASS_NAMES_PATH):
        with open(config.CLASS_NAMES_PATH, encoding="utf-8") as f:
            return json.load(f)
    return list(config.CLASSES)


def predict_one(model, path, class_names):
    img = cv2.imread(path)
    if img is None:
        return None, None, None
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    x = cv2.resize(rgb, config.IMAGE_SIZE_TUPLE).astype("float32")
    x = np.expand_dims(x, axis=0)
    preds = model.predict(x, verbose=0)[0]
    idx = int(np.argmax(preds))
    top3 = np.argsort(preds)[::-1][:3]
    return class_names[idx], float(preds[idx]), [(class_names[i], float(preds[i])) for i in top3]


def main():
    parser = argparse.ArgumentParser(description="Nhan dien trai cay tren anh")
    parser.add_argument("--image", help="Duong dan den mot anh")
    parser.add_argument("--folder", help="Thu muc chua cac anh can du doan")
    args = parser.parse_args()

    model = load_model()
    class_names = load_class_names()
    targets = []
    if args.image:
        targets.append(args.image)
    elif args.folder:
        for root, _, files in os.walk(args.folder):
            for f in files:
                if f.lower().endswith((".jpg", ".jpeg", ".png", ".bmp")):
                    targets.append(os.path.join(root, f))
    else:
        print("Hay truyen --image <file> hoac --folder <dir>")
        return

    if not targets:
        print("Khong tim thay anh nao trong:", args.image or args.folder)
        return

    for path in targets:
        name, conf, top3 = predict_one(model, path, class_names)
        if name is None:
            print(f"[!] Khong the doc: {path}")
            continue
        print(f"{os.path.basename(path):30s} -> {name:8s} ({conf*100:5.1f}%)  | top3: " +
              ", ".join(f"{n} {c*100:.1f}%" for n, c in top3))


if __name__ == "__main__":
    main()
