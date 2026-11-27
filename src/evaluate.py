# -*- coding: utf-8 -*-
"""
evaluate.py - Đánh giá mô hình trên tập kiểm thử (Test set).
Các chỉ số: Accuracy, Precision, Recall, F1-score, Confusion Matrix,
và đồ thị quá trình huấn luyện (Accuracy/Loss theo epoch).
"""
import os
import sys
import numpy as np
import tensorflow as tf

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config
from utils import (save_confusion_matrix, save_classification_report,
                   plot_training_curves)


def evaluate():
    test_dir = os.path.join(config.DATA_PROCESSED, "test")
    test_ds = tf.keras.utils.image_dataset_from_directory(
        test_dir, image_size=config.IMAGE_SIZE_TUPLE, batch_size=config.BATCH_SIZE,
        label_mode="int", shuffle=False)

    # Thứ tự lớp do Keras gán (alphabet) - dùng đúng để gán nhãn báo cáo.
    class_names = list(test_ds.class_names)

    model = tf.keras.models.load_model(config.MODEL_PATH)

    y_true, y_pred = [], []
    for x, y in test_ds:
        preds = model.predict(x, verbose=0)
        y_pred.extend(np.argmax(preds, axis=1).tolist())
        y_true.extend(y.numpy().tolist())
    y_true = np.array(y_true)
    y_pred = np.array(y_pred)

    acc = float((y_true == y_pred).mean())
    cm = save_confusion_matrix(y_true, y_pred, class_names, config.CONFUSION_MATRIX_PNG)
    report = save_classification_report(y_true, y_pred, class_names, config.METRICS_TXT)
    with open(config.METRICS_TXT, "a", encoding="utf-8") as f:
        f.write(f"\nOverall Accuracy: {acc:.4f}\n")

    if os.path.exists(config.HISTORY_CSV):
        plot_training_curves(config.HISTORY_CSV, config.TRAINING_CURVES_PNG)

    print(f"Accuracy tong the: {acc:.4f}")
    print("\n" + report)
    print("Da luu:")
    print(" - Ma tran nham lan :", config.CONFUSION_MATRIX_PNG)
    print(" - Bao cao chi tiet :", config.METRICS_TXT)
    if os.path.exists(config.HISTORY_CSV):
        print(" - Do thi huan luyen :", config.TRAINING_CURVES_PNG)
    return acc, cm


if __name__ == "__main__":
    evaluate()
