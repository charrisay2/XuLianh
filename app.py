# -*- coding: utf-8 -*-
"""
app.py - ỨNG DỤNG NHẬN DIỆN TRÁI CÂY (giao diện đồ họa đầy đủ).

Chạy file này là mở cửa sổ ứng dụng:
    python app.py
Tính năng:
- "Tải ảnh lên": chọn ảnh từ máy tính -> nhận diện ngay.
- "Bật camera": nhận diện trực tiếp qua webcam theo thời gian thực.
- Hiển thị tên trái cây, độ tin cậy (%) và Top-3 dự đoán (biểu đồ cột).
"""
import os
import sys
import json
import queue
import threading

import numpy as np
import cv2
import tensorflow as tf

# --- Kiểm tra Tkinter (giao diện) ---
try:
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk
    from PIL import Image, ImageTk
except Exception:
    print("Khong the khoi tao giao dien Tkinter tren may nay.")
    print("Neu dung moi truong thieu tkinter, hay chay: python src/realtime_detect.py")
    raise SystemExit(1)

# Giúp giao diện sắc nét trên màn hình có tỉ lệ hiển thị cao (Windows)
try:
    import ctypes
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "src"))
import config

PREVIEW_W, PREVIEW_H = 520, 520
CAM_INTERVAL_MS = 60

# Màu hiển thị cho từng lớp
CLASS_COLORS = {
    "Apple": "#e74c3c",
    "Banana": "#f1c40f",
    "Orange": "#e67e22",
    "Mango": "#d35400",
    "Lemon": "#27ae60",
}


def load_class_names():
    if os.path.exists(config.CLASS_NAMES_PATH):
        with open(config.CLASS_NAMES_PATH, encoding="utf-8") as f:
            return json.load(f)
    return list(config.CLASSES)


class FruitApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Nhận diện trái cây bằng CNN")
        self.root.geometry("980x730")
        self.root.minsize(900, 690)
        self.root.configure(bg="#f4f6f8")

        self.class_names = load_class_names()
        self.model = None
        self.cap = None
        self.running = False
        self.photo = None

        self._build_ui()
        self._set_controls("disabled")
        self.status.config(text="Đang tải mô hình, vui lòng chờ...")
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        # Tải mô hình ở luồng nền, giao tiếp qua queue (an toàn với Tkinter)
        self.model_queue = queue.Queue()
        threading.Thread(target=self._model_worker, daemon=True).start()
        self.root.after(100, self._poll_model_queue)

    # ------------------------------------------------------------------
    # Tải mô hình (chạy nền để giao diện không bị treo)
    # ------------------------------------------------------------------
    def _model_worker(self):
        """Chạy ở luồng nền: chỉ tải mô hình và đẩy kết quả vào queue."""
        try:
            if not os.path.exists(config.MODEL_PATH):
                raise FileNotFoundError(
                    "Không tìm thấy models/fruit_cnn_model.keras. Hãy chạy train.py trước.")
            model = tf.keras.models.load_model(config.MODEL_PATH)
            self.model_queue.put(("ok", model))
        except Exception as e:
            self.model_queue.put(("err", e))

    def _poll_model_queue(self):
        """Chạy ở luồng chính: kiểm tra queue và cập nhật giao diện."""
        try:
            status, payload = self.model_queue.get_nowait()
        except queue.Empty:
            self.root.after(200, self._poll_model_queue)
            return
        if status == "ok":
            self._on_model_loaded(payload)
        else:
            self._on_model_error(payload)

    def _on_model_loaded(self, model):
        self.model = model
        self._set_controls("normal")
        self.status.config(text="Sẵn sàng. Bấm 'Tải ảnh lên' hoặc 'Bật camera'.")

    def _on_model_error(self, err):
        messagebox.showerror("Lỗi tải mô hình", str(err))
        self.status.config(text="Không tải được mô hình.")

    # ------------------------------------------------------------------
    # Giao diện
    # ------------------------------------------------------------------
    def _build_ui(self):
        header = tk.Frame(self.root, bg="#1f6feb", height=64)
        header.pack(fill="x")
        tk.Label(header, text="NHẬN DIỆN TRÁI CÂY BẰNG MẠNG CNN",
                 bg="#1f6feb", fg="white",
                 font=("Segoe UI", 18, "bold")).pack(pady=14)

        body = tk.Frame(self.root, bg="#f4f6f8")
        body.pack(fill="both", expand=True, padx=16, pady=12)

        # --- Bên trái: khung ảnh ---
        left = tk.Frame(body, bg="#f4f6f8")
        left.pack(side="left", fill="both", expand=True)

        self.preview_wrap = tk.Frame(left, width=PREVIEW_W, height=PREVIEW_H, bg="#111111")
        self.preview_wrap.pack()
        self.preview_wrap.pack_propagate(False)
        self.preview = tk.Label(
            self.preview_wrap, bg="#111111", fg="#9aa0a6",
            text="Chưa có ảnh\n\nBấm 'Tải ảnh lên' để chọn ảnh\nhoặc 'Bật camera' để nhận diện trực tiếp",
            font=("Segoe UI", 12), justify="center")
        self.preview.pack(fill="both", expand=True)

        # --- Bên phải: kết quả ---
        right = tk.Frame(body, bg="white", width=340,
                         highlightbackground="#dde1e6", highlightthickness=1)
        right.pack(side="right", fill="y", padx=(14, 0))
        right.pack_propagate(False)

        tk.Label(right, text="KẾT QUẢ NHẬN DIỆN", bg="white", fg="#333333",
                 font=("Segoe UI", 12, "bold")).pack(pady=(18, 4))
        self.result_name = tk.Label(right, text="--", bg="white", fg="#1f6feb",
                                    font=("Segoe UI", 28, "bold"))
        self.result_name.pack(pady=(2, 0))
        self.result_conf = tk.Label(right, text="Độ tin cậy: --", bg="white",
                                    fg="#555555", font=("Segoe UI", 12))
        self.result_conf.pack(pady=(0, 8))

        tk.Frame(right, bg="#eeeeee", height=1).pack(fill="x", padx=16, pady=6)
        tk.Label(right, text="Top 3 dự đoán", bg="white", fg="#333333",
                 font=("Segoe UI", 11, "bold")).pack(anchor="w", padx=16)
        self.bar_canvas = tk.Canvas(right, bg="white", width=300, height=150,
                                    highlightthickness=0)
        self.bar_canvas.pack(padx=16, pady=8)

        self.status = tk.Label(right, text="", bg="white", fg="#888888",
                               font=("Segoe UI", 10), wraplength=300, justify="left")
        self.status.pack(side="bottom", pady=12, padx=16, anchor="w")

        # --- Thanh nút ---
        bar = tk.Frame(self.root, bg="#f4f6f8")
        bar.pack(fill="x", pady=10)
        self.btn_upload = ttk.Button(bar, text="Tải ảnh lên", command=self.upload_image)
        self.btn_cam = ttk.Button(bar, text="Bật camera", command=self.start_camera)
        self.btn_stop = ttk.Button(bar, text="Dừng", command=self.stop_camera)
        self.btn_clear = ttk.Button(bar, text="Xóa", command=self.clear)
        self.btn_quit = ttk.Button(bar, text="Thoát", command=self.on_close)
        for b in (self.btn_upload, self.btn_cam, self.btn_stop,
                  self.btn_clear, self.btn_quit):
            b.pack(side="left", padx=8, ipadx=10, ipady=5)

    def _set_controls(self, state):
        for b in (self.btn_upload, self.btn_cam, self.btn_stop, self.btn_clear):
            b.config(state=state)

    # ------------------------------------------------------------------
    # Suy luận
    # ------------------------------------------------------------------
    def _predict(self, frame_bgr):
        rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
        x = cv2.resize(rgb, config.IMAGE_SIZE_TUPLE).astype("float32")[None]
        preds = self.model.predict(x, verbose=0)[0]
        order = np.argsort(preds)[::-1][:3]
        return [(self.class_names[i], float(preds[i])) for i in order]

    def _show_image(self, frame_bgr):
        h, w = frame_bgr.shape[:2]
        scale = min(PREVIEW_W / w, PREVIEW_H / h)
        nw, nh = max(1, int(w * scale)), max(1, int(h * scale))
        rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
        pil = Image.fromarray(rgb).resize((nw, nh))
        self.photo = ImageTk.PhotoImage(pil)
        self.preview.config(image=self.photo, text="")

    def _update_result(self, top3):
        name, conf = top3[0]
        self.result_name.config(text=name, fg=CLASS_COLORS.get(name, "#1f6feb"))
        self.result_conf.config(text=f"Độ tin cậy: {conf * 100:.1f}%")
        self._draw_bars(top3)

    def _draw_bars(self, top3):
        c = self.bar_canvas
        c.delete("all")
        bar_x, maxw = 92, 135
        for i, (name, p) in enumerate(top3):
            y = 8 + i * 46
            c.create_text(2, y + 9, text=name, anchor="w",
                          font=("Segoe UI", 10, "bold"), fill="#333333")
            c.create_rectangle(bar_x, y, bar_x + maxw, y + 18,
                               fill="#e9edf2", outline="")
            w = max(1, int(p * maxw))
            c.create_rectangle(bar_x, y, bar_x + w, y + 18,
                               fill=CLASS_COLORS.get(name, "#1f6feb"), outline="")
            c.create_text(bar_x + maxw + 6, y + 9, text=f"{p * 100:.1f}%",
                          anchor="w", font=("Segoe UI", 9), fill="#555555")

    # ------------------------------------------------------------------
    # Thao tác nút
    # ------------------------------------------------------------------
    def upload_image(self):
        if self.model is None:
            return
        path = filedialog.askopenfilename(
            title="Chọn ảnh trái cây",
            filetypes=[("Ảnh", "*.jpg *.jpeg *.png *.bmp *.webp"), ("Tất cả", "*.*")])
        if not path:
            return
        img = cv2.imread(path)
        if img is None:
            messagebox.showerror("Lỗi", "Không đọc được ảnh này.")
            return
        self.stop_camera()
        self._show_image(img)
        self._update_result(self._predict(img))
        self.status.config(text=f"Đã nhận diện ảnh: {os.path.basename(path)}")

    def start_camera(self):
        if self.model is None or self.running:
            return
        if self.cap is None:
            self.cap = cv2.VideoCapture(0)
            if not self.cap.isOpened():
                messagebox.showerror(
                    "Lỗi camera",
                    "Không mở được camera.\nKiểm tra quyền truy cập webcam và đóng ứng dụng khác đang dùng camera.")
                self.cap = None
                return
        self.running = True
        self.status.config(text="Camera đang chạy... bấm 'Dừng' để tắt.")
        self._loop()

    def _loop(self):
        if not self.running or self.cap is None:
            return
        ret, frame = self.cap.read()
        if ret:
            self._show_image(frame)
            self._update_result(self._predict(frame))
        self.root.after(CAM_INTERVAL_MS, self._loop)

    def stop_camera(self):
        self.running = False

    def clear(self):
        self.stop_camera()
        self.photo = None
        self.preview.config(image="", text="Chưa có ảnh\n\nBấm 'Tải ảnh lên' để chọn ảnh\nhoặc 'Bật camera' để nhận diện trực tiếp")
        self.result_name.config(text="--", fg="#1f6feb")
        self.result_conf.config(text="Độ tin cậy: --")
        self.bar_canvas.delete("all")
        self.status.config(text="Sẵn sàng. Bấm 'Tải ảnh lên' hoặc 'Bật camera'.")

    def on_close(self):
        self.running = False
        if self.cap is not None:
            self.cap.release()
        self.root.destroy()


def main():
    root = tk.Tk()
    FruitApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
