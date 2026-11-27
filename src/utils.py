# -*- coding: utf-8 -*-
"""
utils.py - Các hàm hỗ trợ: vẽ ma trận nhầm lẫn, báo cáo phân loại,
và đồ thị quá trình huấn luyện.
"""
import os
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")  # chạy không cần GUI
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, classification_report


def save_confusion_matrix(y_true, y_pred, classes, save_path):
    """Vẽ và lưu ma trận nhầm lẫn (Confusion Matrix)."""
    cm = confusion_matrix(y_true, y_pred)
    fig, ax = plt.subplots(figsize=(8, 6))
    im = ax.imshow(cm, cmap="Blues")
    ax.set_title("Ma tran nham lan (Confusion Matrix)")
    ax.set_xlabel("Du doan")
    ax.set_ylabel("Thuc te")
    ax.set_xticks(range(len(classes)))
    ax.set_xticklabels(classes, rotation=45, ha="right")
    ax.set_yticks(range(len(classes)))
    ax.set_yticklabels(classes)
    thresh = cm.max() / 2.0 if cm.max() > 0 else 0
    for i in range(len(classes)):
        for j in range(len(classes)):
            ax.text(j, i, format(cm[i, j], "d"),
                    ha="center", va="center",
                    color="white" if cm[i, j] > thresh else "black")
    fig.colorbar(im, ax=ax)
    fig.tight_layout()
    fig.savefig(save_path, dpi=120)
    plt.close(fig)
    return cm


def save_classification_report(y_true, y_pred, classes, save_path):
    """Lưu báo cáo Precision / Recall / F1-score (tổng quát và từng lớp)."""
    report = classification_report(y_true, y_pred,
                                   target_names=classes, digits=4)
    with open(save_path, "w", encoding="utf-8") as f:
        f.write(report)
    return report


def plot_training_curves(history_csv, save_path):
    """Vẽ đồ thị Accuracy và Loss của tập train / validation theo epoch."""
    epochs, acc, loss, val_acc, val_loss = [], [], [], [], []
    with open(history_csv, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            epochs.append(int(row["epoch"]))
            acc.append(float(row["accuracy"]))
            loss.append(float(row["loss"]))
            val_acc.append(float(row["val_accuracy"]))
            val_loss.append(float(row["val_loss"]))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
    ax1.plot(epochs, acc, label="Train")
    ax1.plot(epochs, val_acc, label="Validation")
    ax1.set_title("Do chinh xac (Accuracy)")
    ax1.set_xlabel("Epoch")
    ax1.set_ylabel("Accuracy")
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    ax2.plot(epochs, loss, label="Train")
    ax2.plot(epochs, val_loss, label="Validation")
    ax2.set_title("Ham mat mat (Loss)")
    ax2.set_xlabel("Epoch")
    ax2.set_ylabel("Loss")
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    fig.tight_layout()
    fig.savefig(save_path, dpi=120)
    plt.close(fig)
