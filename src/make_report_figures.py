# -*- coding: utf-8 -*-
"""
make_report_figures.py - Ve cac hinh minh hoa cho bao cao tieu luan.

Hinh duoc thiet ke theo dung kho in (~15,5 cm = 6,1 inch) de chu
khong bi thu nho khi chen vao trang A4/Letter.

Xuat ra results/report/:
  - fig_kien_truc_cnn.png   : kien truc mang CNN theo tung khoi
  - fig_luong_he_thong.png  : luong xu ly tong the cua san pham
  - fig_phan_bo_du_lieu.png : phan bo so anh theo lop va tap
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

import config

OUT = os.path.join(config.RESULTS_DIR, "report")
os.makedirs(OUT, exist_ok=True)

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False

C_IO = "#6B6B6B"
C_CONV = "#2E75B6"
C_POOL = "#ED7D31"
C_DENSE = "#7030A0"
C_OUT = "#C00000"


def box(ax, x, y, w, h, title, sub, color, fs=8.0):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.015,rounding_size=0.05",
                                linewidth=0.8, edgecolor=color, facecolor=color + "1F"))
    ax.text(x + w / 2, y + h * 0.64, title, ha="center", va="center",
            fontsize=fs, fontweight="bold", color=color)
    ax.text(x + w / 2, y + h * 0.26, sub, ha="center", va="center",
            fontsize=fs - 0.9, color="#333333")


def arrow(ax, x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                                 mutation_scale=7, linewidth=0.7,
                                 color="#555555", shrinkA=0, shrinkB=0))


# ----------------------------------------------------------------------
def fig_architecture():
    W, H = 6.6, 3.15
    fig, ax = plt.subplots(figsize=(W, H))
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")

    row1 = [
        ("Ảnh vào", "100×100×3", C_IO),
        ("Conv + ReLU", "32 lọc 3×3", C_CONV),
        ("MaxPool", "50×50×32", C_POOL),
        ("Conv + ReLU", "64 lọc 3×3", C_CONV),
        ("MaxPool", "25×25×64", C_POOL),
    ]
    row2 = [
        ("Flatten", "40.000 số", C_POOL),
        ("Dense + ReLU", "128 nơ-ron", C_DENSE),
        ("Dropout 0,5", "khi huấn luyện", C_DENSE),
        ("Dense", "5 logits", C_DENSE),
        ("Softmax", "5 xác suất", C_OUT),
    ]
    w, gap = 1.18, 0.12
    x0 = (W - (5 * w + 4 * gap)) / 2
    y1, y2, h = 1.92, 0.72, 0.62

    for i, (t, s, c) in enumerate(row1):
        x = x0 + i * (w + gap)
        box(ax, x, y1, w, h, t, s, c)
        if i:
            arrow(ax, x - gap + 0.005, y1 + h / 2, x - 0.005, y1 + h / 2)

    for i, (t, s, c) in enumerate(row2):
        x = x0 + i * (w + gap)
        box(ax, x, y2, w, h, t, s, c)
        if i:
            arrow(ax, x - gap + 0.005, y2 + h / 2, x - 0.005, y2 + h / 2)

    xr = x0 + 4 * (w + gap) + w / 2
    xl = x0 + w / 2
    arrow(ax, xr, y1 - 0.02, xr, 1.58)
    ax.plot([xr, xl], [1.58, 1.58], color="#555555", lw=0.7)
    arrow(ax, xl, 1.58, xl, y2 + h + 0.02)

    ax.text(W / 2, H - 0.18, "Kiến trúc mạng CNN của hệ thống (FruitCNN)",
            ha="center", va="center", fontsize=8.8, fontweight="bold", color="#222222")
    ax.text(W / 2, 0.28, "5.140.165 tham số  ·  ~59,8 triệu phép nhân cho mỗi ảnh 100×100",
            ha="center", va="center", fontsize=7.2, color="#555555")
    fig.savefig(os.path.join(OUT, "fig_kien_truc_cnn.png"), dpi=300,
                bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ----------------------------------------------------------------------
def fig_system_flow():
    W, H = 6.6, 2.75
    fig, ax = plt.subplots(figsize=(W, H))
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")

    stages = [
        ("1. Nguồn ảnh", "Camera\nhoặc tệp ảnh", C_IO),
        ("2. Tiền xử lý", "BGR→RGB\n100×100\nfloat32", C_CONV),
        ("3. Suy luận", "CNN đã\nhuấn luyện", C_DENSE),
        ("4. Hậu xử lý", "softmax\nargmax, top-3", C_POOL),
        ("5. Giao diện", "tên lớp\n+ độ tin cậy", C_OUT),
    ]
    w, gap, h = 1.20, 0.11, 0.98
    x0 = (W - (5 * w + 4 * gap)) / 2
    y = 1.32
    for i, (t, s, c) in enumerate(stages):
        x = x0 + i * (w + gap)
        box(ax, x, y, w, h, t, s, c, fs=7.5)
        if i:
            arrow(ax, x - gap + 0.005, y + h / 2, x - 0.005, y + h / 2)

    ax.text(W / 2, H - 0.18, "Luồng xử lý tổng thể của sản phẩm",
            ha="center", va="center", fontsize=8.8, fontweight="bold", color="#222222")

    ax.add_patch(FancyBboxPatch((x0, 0.42), 5 * w + 4 * gap, 0.66,
                                boxstyle="round,pad=0.015,rounding_size=0.06",
                                linewidth=0.7, edgecolor="#AAAAAA", facecolor="#F4F4F4"))
    ax.text(x0 + 0.08, 0.92, "Nạp một lần khi khởi động:",
            fontsize=7.2, fontweight="bold", color="#333333")
    ax.text(x0 + 0.08, 0.64,
            "fruit_cnn_model.keras  ·  class_names.json  ·  config.py",
            fontsize=6.8, color="#444444")
    ax.text(W / 2, 0.16, "Mỗi ảnh đi trọn 5 bước trong khoảng 70 mili-giây",
            ha="center", va="center", fontsize=6.9, color="#666666")
    fig.savefig(os.path.join(OUT, "fig_luong_he_thong.png"), dpi=300,
                bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ----------------------------------------------------------------------
def fig_data_distribution():
    classes = ["Apple", "Banana", "Lemon", "Mango", "Orange"]
    counts = {
        "Huấn luyện (2.052)": [420, 420, 420, 372, 420],
        "Validation (439)": [90, 90, 90, 79, 90],
        "Kiểm thử (442)": [91, 90, 90, 81, 90],
    }
    colors = ["#2E75B6", "#ED7D31", "#70AD47"]

    x = np.arange(len(classes))
    w = 0.26
    fig, ax = plt.subplots(figsize=(6.3, 2.9))
    for i, (name, vals) in enumerate(counts.items()):
        pos = x + (i - 1) * w
        bars = ax.bar(pos, vals, w, label=name, color=colors[i],
                      edgecolor="white", linewidth=0.5)
        for b, v in zip(bars, vals):
            ax.text(b.get_x() + b.get_width() / 2, v + 8, str(v),
                    ha="center", va="bottom", fontsize=6.6, color="#333333")

    ax.set_xticks(x)
    ax.set_xticklabels(classes, fontsize=7.6)
    ax.set_ylabel("Số ảnh", fontsize=7.6)
    ax.set_ylim(0, 490)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", linestyle=":", linewidth=0.5, color="#CCCCCC")
    ax.set_axisbelow(True)
    ax.legend(fontsize=7.0, frameon=False, ncol=3, loc="upper center",
              bbox_to_anchor=(0.5, 1.14), handlelength=1.2, columnspacing=1.2)
    ax.tick_params(axis="both", labelsize=7.2)
    fig.savefig(os.path.join(OUT, "fig_phan_bo_du_lieu.png"), dpi=300,
                bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    fig_architecture()
    fig_system_flow()
    fig_data_distribution()
    print("Da luu hinh vao:", OUT)
    for f in sorted(os.listdir(OUT)):
        print("  ", f)
