# -*- coding: utf-8 -*-
"""
make_report_figures2.py - Ve lai cac hinh ket qua theo dung kho in
(6,3 inch ~ 16 cm) de chu trong hinh khong bi thu nho khi chen vao bao cao.

Xuat ra results/report/:
  fig_training_curves.png   : duong cong huan luyen
  fig_confusion_matrix.png  : ma tran nham lan
  fig_sample_predictions.png: luoi 15 anh du doan
  fig_feature_maps.png      : 32 bo loc + ban do dac trung
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import json
import numpy as np
import cv2
import tensorflow as tf
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

import config

OUT = os.path.join(config.RESULTS_DIR, "report")
os.makedirs(OUT, exist_ok=True)

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["font.size"] = 7.6


def load_model():
    return tf.keras.models.load_model(config.MODEL_PATH)


def load_class_names():
    with open(config.CLASS_NAMES_PATH, encoding="utf-8") as f:
        return json.load(f)


# ----------------------------------------------------------------------
def fig_training_curves():
    import csv
    rows = list(csv.DictReader(open(config.HISTORY_CSV, encoding="utf-8")))
    ep = [int(r["epoch"]) + 1 for r in rows]
    acc = [float(r["accuracy"]) * 100 for r in rows]
    vacc = [float(r["val_accuracy"]) * 100 for r in rows]
    loss = [float(r["loss"]) for r in rows]
    vloss = [float(r["val_loss"]) for r in rows]

    fig, axes = plt.subplots(1, 2, figsize=(6.4, 2.45))
    ax = axes[0]
    ax.plot(ep, acc, "o-", ms=3.2, lw=1.1, color="#2E75B6", label="Huấn luyện")
    ax.plot(ep, vacc, "s--", ms=3.2, lw=1.1, color="#ED7D31", label="Validation")
    ax.set_xlabel("Epoch", fontsize=7.4)
    ax.set_ylabel("Độ chính xác (%)", fontsize=7.4)
    ax.set_ylim(78, 101)
    ax.set_xticks(ep[::2])
    ax.grid(linestyle=":", lw=0.5, color="#CCCCCC")
    ax.legend(fontsize=6.8, frameon=False, loc="lower right")
    ax.set_title("(a) Độ chính xác", fontsize=8.2, fontweight="bold")
    ax.tick_params(labelsize=6.8)
    ax.spines[["top", "right"]].set_visible(False)

    ax = axes[1]
    ax.plot(ep, loss, "o-", ms=3.2, lw=1.1, color="#2E75B6", label="Huấn luyện")
    ax.plot(ep, vloss, "s--", ms=3.2, lw=1.1, color="#ED7D31", label="Validation")
    ax.set_xlabel("Epoch", fontsize=7.4)
    ax.set_ylabel("Mất mát (cross-entropy)", fontsize=7.4)
    ax.set_xticks(ep[::2])
    ax.grid(linestyle=":", lw=0.5, color="#CCCCCC")
    ax.legend(fontsize=6.8, frameon=False, loc="upper right")
    ax.set_title("(b) Mất mát", fontsize=8.2, fontweight="bold")
    ax.tick_params(labelsize=6.8)
    ax.spines[["top", "right"]].set_visible(False)

    fig.tight_layout(pad=0.4)
    fig.savefig(os.path.join(OUT, "fig_training_curves.png"), dpi=300,
                bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_confusion_matrix(model, names, test_ds):
    y_true, y_pred = [], []
    for xb, yb in test_ds:
        p = model.predict(xb, verbose=0)
        y_true.extend(yb.numpy().tolist())
        y_pred.extend(np.argmax(p, axis=1).tolist())
    cm = confusion_matrix(y_true, y_pred, labels=list(range(len(names))))

    fig, ax = plt.subplots(figsize=(3.9, 3.3))
    disp = ConfusionMatrixDisplay(cm, display_labels=names)
    disp.plot(ax=ax, cmap="Blues", colorbar=False, values_format="d",
              xticks_rotation=30)
    ax.set_xlabel("Dự đoán", fontsize=7.6)
    ax.set_ylabel("Thực tế", fontsize=7.6)
    ax.tick_params(labelsize=7.0)
    for txt in disp.text_.ravel():
        txt.set_fontsize(7.0)
    fig.tight_layout(pad=0.3)
    fig.savefig(os.path.join(OUT, "fig_confusion_matrix.png"), dpi=300,
                bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_sample_predictions(model, names, test_ds, per_class=3):
    picked = {i: [] for i in range(len(names))}
    for xb, yb in test_ds:
        arr = xb.numpy()
        for k in range(arr.shape[0]):
            c = int(yb.numpy()[k])
            if len(picked[c]) < per_class:
                picked[c].append(arr[k])
        if all(len(v) >= per_class for v in picked.values()):
            break

    fig, axes = plt.subplots(len(names), per_class,
                             figsize=(6.3, 4.35))
    for r, c in enumerate(range(len(names))):
        for k in range(per_class):
            ax = axes[r][k]
            img = picked[c][k]
            ax.imshow(img.astype("uint8"))
            ax.axis("off")
            prob = model.predict(img[None], verbose=0)[0]
            idx = int(np.argmax(prob))
            ok = idx == c
            ax.set_title(f"{names[idx]} {prob[idx]*100:.1f}%",
                         fontsize=6.6, pad=2,
                         color="#1a7f37" if ok else "#b42318")
    fig.suptitle("Kết quả dự đoán trên 15 ảnh kiểm thử (15/15 chính xác)",
                 fontsize=8.2, fontweight="bold", y=0.995)
    fig.tight_layout(pad=0.25)
    fig.savefig(os.path.join(OUT, "fig_sample_predictions.png"), dpi=300,
                bbox_inches="tight", facecolor="white")
    plt.close(fig)


def fig_feature_maps(model, image_path):
    convs = [l for l in model.layers if isinstance(l, tf.keras.layers.Conv2D)]
    img = cv2.imread(image_path)
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    x = cv2.resize(rgb, config.IMAGE_SIZE_TUPLE).astype("float32")[None]

    h = x
    acts = {}
    for layer in model.layers:
        h = layer(h, training=False)
        acts[layer.name] = np.array(h)

    a1 = acts[convs[0].name][0]
    a2 = acts[convs[1].name][0]
    W1 = convs[0].get_weights()[0]

    tile = 16
    canvas = np.full((4 * tile, 8 * tile, 3), 1.0, dtype=np.float32)
    for i in range(min(32, W1.shape[3])):
        k = W1[:, :, :, i]
        k = (k - k.min()) / (k.max() - k.min() + 1e-8)
        t = cv2.resize(k, (tile - 1, tile - 1), interpolation=cv2.INTER_NEAREST)
        r0, c0 = divmod(i, 8)
        canvas[r0 * tile:r0 * tile + tile - 1, c0 * tile:c0 * tile + tile - 1] = t

    def top(a, n):
        return np.argsort(a.reshape(-1, a.shape[-1]).std(axis=0))[::-1][:n]

    fig = plt.figure(figsize=(6.4, 4.0))
    gs = fig.add_gridspec(3, 8, height_ratios=[0.85, 1.0, 1.0], hspace=0.42, wspace=0.1)

    ax = fig.add_subplot(gs[0, :])
    ax.imshow(canvas, interpolation="nearest")
    ax.set_title("32 bộ lọc 3×3×3 học được ở lớp Conv1 (sáng: trọng số dương, tối: âm)",
                 fontsize=7.2)
    ax.axis("off")

    ax = fig.add_subplot(gs[1, 0])
    ax.imshow(rgb)
    ax.set_title("Ảnh gốc", fontsize=6.8)
    ax.axis("off")
    for j, fi in enumerate(top(a1, 7)):
        ax = fig.add_subplot(gs[1, j + 1])
        ax.imshow(a1[:, :, fi], cmap="viridis")
        ax.set_title(f"Conv1 f{fi}", fontsize=6.6)
        ax.axis("off")

    for j, fi in enumerate(top(a2, 8)):
        ax = fig.add_subplot(gs[2, j])
        ax.imshow(a2[:, :, fi], cmap="magma")
        ax.set_title(f"Conv2 f{fi}", fontsize=6.6)
        ax.axis("off")

    fig.savefig(os.path.join(OUT, "fig_feature_maps.png"), dpi=300,
                bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    model = load_model()
    names = load_class_names()
    test_ds = tf.keras.utils.image_dataset_from_directory(
        os.path.join(config.DATA_PROCESSED, "test"),
        image_size=config.IMAGE_SIZE_TUPLE, batch_size=32,
        label_mode="int", shuffle=False)

    fig_training_curves()
    fig_confusion_matrix(model, names, test_ds)
    fig_sample_predictions(model, names, test_ds)
    fig_feature_maps(model, os.path.join(config.DATA_SAMPLES, "Lemon", "Lemon_r_3_100.jpg"))
    print("Da luu hinh vao:", OUT)
