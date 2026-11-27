# -*- coding: utf-8 -*-
"""
inspect_cnn.py - "Mo xe" mo hinh CNN da huan luyen.

Muc dich (phuc vu bao cao / giai thich):
  1. In bang tung lop: ten, loai, shape dau ra, so tham so, thong ke activation.
  2. Kiem chung bang tay phep tich chap: tu tinh 1 o cua conv1 bang numpy
     roi so sanh voi gia tri Keras tra ve (chung minh cong thuc).
  3. Kiem chung MaxPooling va Dense tuong tu.
  4. Xuat anh feature map that cua conv1 / conv2 + 32 kernel hoc duoc.
  5. Uoc luong so phep nhan (MACs) cho 1 anh.

Cach chay:
    python src/inspect_cnn.py
    python src/inspect_cnn.py --image data/samples/Lemon/Lemon_r_3_100.jpg
"""
import os
import sys
import glob
import argparse

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import cv2
import tensorflow as tf
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import config

OUT_PNG = os.path.join(config.RESULTS_DIR, "cnn_feature_maps.png")
OUT_TXT = os.path.join(config.RESULTS_DIR, "cnn_layers.txt")


# ----------------------------------------------------------------------
# 1. Nap mo hinh va chay tung lop
# ----------------------------------------------------------------------
def load_model():
    if not os.path.exists(config.MODEL_PATH):
        raise SystemExit("Khong thay mo hinh. Hay chay train.py truoc.")
    return tf.keras.models.load_model(config.MODEL_PATH)


def prepare(image_path):
    """Doc anh va tien xu ly DUNG nhu app.py (khong chia 255 o day,
    vi viec chia 255 nam trong lop Rescaling cua mo hinh)."""
    img = cv2.imread(image_path)
    if img is None:
        raise SystemExit("Khong doc duoc anh: " + image_path)
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    x = cv2.resize(rgb, config.IMAGE_SIZE_TUPLE).astype("float32")[None]
    return rgb, x


def run_all_layers(model, x):
    """Chay tuan tu tung lop, giong het cach Sequential.forward hoat dong.

    Voi moi lop: h = layer(h)  ->  luu lai dau ra de phan tich.
    """
    h = x
    acts = {}
    for layer in model.layers:
        h = layer(h, training=False)
        acts[layer.name] = np.array(h)
    return acts


def layer_report(model, acts):
    """Bang thong ke tung lop."""
    lines = []
    lines.append("=" * 92)
    lines.append("BANG TUNG LOP CUA MO HINH (FruitCNN)")
    lines.append("=" * 92)
    lines.append(f"{'#':<3}{'ten lop':<20}{'loai':<20}{'shape dau ra':<20}"
                 f"{'tham so':>10}{'min':>10}{'max':>9}{'% > 0':>8}")
    lines.append("-" * 92)
    total = 0
    for i, layer in enumerate(model.layers):
        a = acts[layer.name]
        per_img = a[0]
        n_par = layer.count_params()
        total += n_par
        nz = 100.0 * float(np.mean(per_img > 0))
        lines.append(
            f"{i:<3}{layer.name:<20}{layer.__class__.__name__:<20}"
            f"{str(tuple(per_img.shape)):<20}{n_par:>10}"
            f"{float(per_img.min()):>10.4f}{float(per_img.max()):>9.4f}{nz:>7.1f}%")
    lines.append("-" * 92)
    lines.append(f"TONG THAM SO: {total:,}")
    return "\n".join(lines)


# ----------------------------------------------------------------------
# 2. Kiem chung phep tich chap bang tay
# ----------------------------------------------------------------------
def verify_convolution(model, x, acts):
    conv1 = [l for l in model.layers if isinstance(l, tf.keras.layers.Conv2D)][0]
    W, b = conv1.get_weights()                    # W: (3,3,3,32), b: (32,)
    conv_out = acts[conv1.name][0]                # (100,100,32)

    # padding="same" voi kernel 3x3 => pad 1 pixel.
    # Chon o giua anh (noi co trai cay) va bo loc phan ung manh nhat tai do,
    # de vi du mang tinh minh hoa (khong roi vao nen trang).
    r, c = 50, 50
    k = int(np.argmax(conv_out[r, c, :]))
    patch = (x[0, r - 1:r + 2, c - 1:c + 2, :] / 255.0)   # 3x3x3, da rescale
    kern = W[:, :, :, k]                                  # 3x3x3

    partial = [float(np.sum(patch[:, :, ch] * kern[:, :, ch])) for ch in range(3)]
    pre = sum(partial) + float(b[k])
    post = max(0.0, pre)
    keras_val = float(conv_out[r, c, k])

    lines = []
    lines.append("")
    lines.append("=" * 92)
    lines.append(f"KIEM CHUNG PHEP TICH CHAP BANG TAY (conv2d, bo loc so {k}, o ra ({r},{c}))")
    lines.append("=" * 92)
    for ch, name in enumerate(["R", "G", "B"]):
        p = patch[:, :, ch]
        w = kern[:, :, ch]
        lines.append(f"  Kenh {name} - 9 pixel (da chia 255):")
        for row in p:
            lines.append("      " + "  ".join(f"{v:6.4f}" for v in row))
        lines.append(f"  Kenh {name} - 9 trong so hoc duoc:")
        for row in w:
            lines.append("      " + "  ".join(f"{v:6.4f}" for v in row))
        lines.append(f"  -> tong nhan tung phan tu (kenh {name}) = {partial[ch]:+.6f}")
        lines.append("")
    lines.append(f"  Cong 3 kenh          : {sum(partial):+.6f}")
    lines.append(f"  Cong bias b[{k}]        : {float(b[k]):+.6f}")
    lines.append(f"  Tong truoc ReLU (z)  : {pre:+.6f}")
    lines.append(f"  Sau ReLU max(0, z)   : {post:.6f}")
    lines.append(f"  Keras tra ve         : {keras_val:.6f}")
    lines.append(f"  Sai lech             : {abs(post - keras_val):.3e}  "
                 f"{'-> KHOP' if abs(post - keras_val) < 1e-5 else '-> LECH!'}")
    return "\n".join(lines), dict(patch_R=patch[:, :, 0].tolist(),
                                  kern_R=kern[:, :, 0].tolist(),
                                  partial=partial, bias=float(b[k]),
                                  pre=pre, post=post, keras=keras_val)


def verify_pool_and_dense(model, acts):
    pools = [l for l in model.layers if isinstance(l, tf.keras.layers.MaxPooling2D)]
    convs = [l for l in model.layers if isinstance(l, tf.keras.layers.Conv2D)]
    denses = [l for l in model.layers if isinstance(l, tf.keras.layers.Dense)]

    c1 = acts[convs[0].name][0]
    p1 = acts[pools[0].name][0]
    manual = float(np.max(c1[0:2, 0:2, 0]))
    ok_pool = abs(manual - float(p1[0, 0, 0])) < 1e-6

    flat = acts[[l for l in model.layers
                 if isinstance(l, tf.keras.layers.Flatten)][0].name][0]
    Wd, bd = denses[0].get_weights()
    j = 0
    z = float(np.dot(flat, Wd[:, j]) + bd[j])
    keras_d = float(acts[denses[0].name][0][j])

    lines = ["", "=" * 92, "KIEM CHUNG MAXPOOLING VA DENSE", "=" * 92]
    lines.append(f"  MaxPool o (0,0) kenh 0: max(conv1[0:2,0:2,0]) = {manual:.6f} | "
                 f"Keras = {float(p1[0,0,0]):.6f} -> {'KHOP' if ok_pool else 'LECH'}")
    lines.append(f"  Dense 128, noron 0    : dot(40000, W[:,0]) + b = {z:+.6f} | "
                 f"Keras = {keras_d:+.6f} -> "
                 f"{'KHOP' if abs(z - keras_d) < 1e-4 else 'LECH'}")
    lines.append(f"  Tong so phep nhan de tinh 1 noron Dense: 40.000")
    return "\n".join(lines)


# ----------------------------------------------------------------------
# 3. Uoc luong khoi luong tinh toan
# ----------------------------------------------------------------------
def macs_report(model, x, acts):
    lines = ["", "=" * 92, "KHOI LUONG TINH TOAN CHO 1 ANH (MACs ~ so phep nhan-cong)", "=" * 92]
    total = 0
    for layer in model.layers:
        out = acts[layer.name].shape
        if isinstance(layer, tf.keras.layers.Conv2D):
            kh, kw, cin, cout = layer.get_weights()[0].shape
            h, w = int(out[1]), int(out[2])
            m = h * w * cout * kh * kw * cin
            total += m
            lines.append(f"  {layer.name:<20} Conv {kh}x{kw}, {cin}->{cout} kenh, "
                         f"ra {h}x{w}  => {m:,}")
        elif isinstance(layer, tf.keras.layers.Dense):
            din, dout = layer.get_weights()[0].shape
            m = din * dout
            total += m
            lines.append(f"  {layer.name:<20} Dense {din}->{dout} => {m:,}")
    lines.append("-" * 92)
    lines.append(f"  TONG: {total:,} MACs  (xap xi {total/1e6:.1f} trieu phep nhan moi anh)")
    return "\n".join(lines), total


# ----------------------------------------------------------------------
# 4. Anh feature map + kernel
# ----------------------------------------------------------------------
def save_figure(rgb, acts, model, image_path):
    convs = [l for l in model.layers if isinstance(l, tf.keras.layers.Conv2D)]
    a1 = acts[convs[0].name][0]      # (100,100,32)
    a2 = acts[convs[1].name][0]      # (50,50,64)
    W1 = convs[0].get_weights()[0]   # (3,3,3,32)

    # 32 kernel cua conv1 -> 1 tam anh 4x8
    tile = 26
    canvas = np.full((4 * tile, 8 * tile, 3), 1.0, dtype=np.float32)
    for i in range(min(32, W1.shape[3])):
        k = W1[:, :, :, i]
        k = (k - k.min()) / (k.max() - k.min() + 1e-8)
        t = cv2.resize(k, (tile - 2, tile - 2), interpolation=cv2.INTER_NEAREST)
        r0, c0 = divmod(i, 8)
        canvas[r0 * tile + 1:r0 * tile + tile - 1,
               c0 * tile + 1:c0 * tile + tile - 1] = t

    # Chon cac bo loc "phan ung manh" theo do lech chuan
    def top_filters(a, n):
        idx = np.argsort(a.reshape(-1, a.shape[-1]).std(axis=0))[::-1]
        return idx[:n]

    idx1 = top_filters(a1, 7)
    idx2 = top_filters(a2, 8)

    fig = plt.figure(figsize=(15.5, 8.6))
    gs = fig.add_gridspec(3, 8, height_ratios=[1.0, 1.15, 1.15],
                          hspace=0.38, wspace=0.12)

    ax = fig.add_subplot(gs[0, :])
    ax.imshow(canvas, interpolation="nearest")
    ax.set_title("32 bo loc 3x3x3 hoc duoc o lop Conv1 (moi o = 1 bo loc, "
                 "sang = trong so duong, toi = trong so am)", fontsize=10)
    ax.axis("off")

    ax = fig.add_subplot(gs[1, 0])
    ax.imshow(rgb)
    ax.set_title("Anh goc\n100x100x3", fontsize=9)
    ax.axis("off")
    for j, fi in enumerate(idx1):
        ax = fig.add_subplot(gs[1, j + 1])
        ax.imshow(a1[:, :, fi], cmap="viridis")
        ax.set_title(f"Conv1 f{fi}\nmax {a1[:,:,fi].max():.2f}", fontsize=9)
        ax.axis("off")

    for j, fi in enumerate(idx2):
        ax = fig.add_subplot(gs[2, j])
        ax.imshow(a2[:, :, fi], cmap="magma")
        ax.set_title(f"Conv2 f{fi}\nmax {a2[:,:,fi].max():.2f}", fontsize=9)
        ax.axis("off")

    fig.suptitle("Ben trong CNN: moi o la mot bo loc da hoc duoc gi, "
                 "va no phan ung o dau trong anh", fontsize=12, y=0.985)
    fig.savefig(OUT_PNG, dpi=120, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return OUT_PNG


# ----------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--image", default=None)
    args = ap.parse_args()

    path = args.image
    if path is None:
        cands = sorted(glob.glob(os.path.join(config.DATA_SAMPLES, "*", "*.jpg")))
        if not cands:
            raise SystemExit("Khong co anh mau trong data/samples.")
        path = [c for c in cands if "Lemon" in c][0] if any("Lemon" in c for c in cands) else cands[0]

    model = load_model()
    rgb, x = prepare(path)
    acts = run_all_layers(model, x)

    print("Anh kiem tra:", os.path.relpath(path, config.PROJECT_ROOT))
    print(f"Tensor dau vao: shape={x.shape}, min={x.min():.0f}, max={x.max():.0f}")

    rep = [f"ANH KIEM TRA: {os.path.relpath(path, config.PROJECT_ROOT)}",
           f"Tensor dau vao: shape={x.shape}, gia tri {x.min():.0f}..{x.max():.0f}", ""]
    rep.append(layer_report(model, acts))
    txt_conv, conv_nums = verify_convolution(model, x, acts)
    rep.append(txt_conv)
    rep.append(verify_pool_and_dense(model, acts))
    txt_macs, total_macs = macs_report(model, x, acts)
    rep.append(txt_macs)

    png = save_figure(rgb, acts, model, path)
    rep.append("")
    rep.append("Anh minh hoa: " + os.path.relpath(png, config.PROJECT_ROOT))

    text = "\n".join(rep)
    with open(OUT_TXT, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)
    print("\nDa luu bao cao:", os.path.relpath(OUT_TXT, config.PROJECT_ROOT))
    print("Da luu anh   :", os.path.relpath(png, config.PROJECT_ROOT))


if __name__ == "__main__":
    main()
