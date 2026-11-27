# -*- coding: utf-8 -*-
"""
realtime_detect.py - Chương trình nhận diện trái cây theo thời gian thực
bằng camera laptop.

- Ưu tiên giao diện Tkinter (nút bấm, mở ảnh, hiển thị tên + độ tin cậy).
- Nếu máy không có Tkinter (một số bản Python tối giản), tự động chuyển sang
  cửa sổ OpenCV (nhấn 'q' để thoát) - vẫn nhận diện theo thời gian thực.
"""
import os
import sys
import json

import numpy as np
import cv2
import tensorflow as tf

try:
    import tkinter as tk
    from tkinter import filedialog, messagebox
    HAS_TK = True
except Exception:
    HAS_TK = False

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

DISPLAY_W, DISPLAY_H = 640, 480


def load_model():
    if not os.path.exists(config.MODEL_PATH):
        raise FileNotFoundError(
            "Chua tim thay mo hinh. Hay chay train.py de huan luyen truoc.")
    return tf.keras.models.load_model(config.MODEL_PATH)


def load_class_names():
    if os.path.exists(config.CLASS_NAMES_PATH):
        with open(config.CLASS_NAMES_PATH, encoding="utf-8") as f:
            return json.load(f)
    return list(config.CLASSES)


def predict_frame(model, class_names, frame_bgr):
    rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
    x = cv2.resize(rgb, config.IMAGE_SIZE_TUPLE).astype("float32")[None]
    preds = model.predict(x, verbose=0)[0]
    idx = int(np.argmax(preds))
    return class_names[idx], float(preds[idx])


# =====================================================================
# Giao diện Tkinter
# =====================================================================
class FruitDetectorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Nhan dien trai cay bang CNN")
        self.root.geometry("720x720")
        self.root.resizable(False, False)

        self.model = load_model()
        self.class_names = load_class_names()
        self.cap = None
        self.running = False
        self.photo = None
        self._build_ui()

    def _build_ui(self):
        tk.Label(self.root, text="CHUONG TRINH NHAN DIEN TRAI CAY (CNN)",
                 font=("Arial", 16, "bold")).pack(pady=10)
        self.video_label = tk.Label(self.root, bg="black",
                                    width=DISPLAY_W, height=DISPLAY_H)
        self.video_label.pack(pady=5)
        self.result_label = tk.Label(
            self.root, text="Chua co du doan",
            font=("Arial", 18, "bold"), fg="#1a7a1a")
        self.result_label.pack(pady=8)

        f = tk.Frame(self.root)
        f.pack(pady=10)
        tk.Button(f, text="Bat dau camera", width=16, height=2,
                  command=self.start_camera).grid(row=0, column=0, padx=5)
        tk.Button(f, text="Dung lai", width=16, height=2,
                  command=self.stop_camera).grid(row=0, column=1, padx=5)
        tk.Button(f, text="Mo anh", width=16, height=2,
                  command=self.open_image).grid(row=0, column=2, padx=5)
        tk.Button(f, text="Thoat", width=16, height=2,
                  command=self.quit_app).grid(row=0, column=3, padx=5)
        self.root.protocol("WM_DELETE_WINDOW", self.quit_app)

    def _update_frame(self):
        if not self.running or self.cap is None:
            return
        ret, frame = self.cap.read()
        if ret:
            name, conf = predict_frame(self.model, self.class_names, frame)
            self._draw_and_show(frame, name, conf)
        self.root.after(30, self._update_frame)

    def _draw_and_show(self, frame_bgr, name, conf):
        label = f"{name}: {conf*100:.1f}%"
        cv2.rectangle(frame_bgr, (8, 8), (320, 50), (0, 0, 0), -1)
        cv2.putText(frame_bgr, label, (16, 38),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2)
        from PIL import Image, ImageTk
        rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
        pil = Image.fromarray(rgb).resize((DISPLAY_W, DISPLAY_H))
        self.photo = ImageTk.PhotoImage(image=pil)
        self.video_label.config(image=self.photo)
        self.result_label.config(
            text=f"Ket qua: {name}  (Do tin cay: {conf*100:.1f}%)")

    def start_camera(self):
        if self.cap is None:
            self.cap = cv2.VideoCapture(0)
            if not self.cap.isOpened():
                messagebox.showerror("Loi", "Khong the mo camera.")
                self.cap = None
                return
        self.running = True
        self.root.after(30, self._update_frame)

    def stop_camera(self):
        self.running = False

    def open_image(self):
        path = filedialog.askopenfilename(
            title="Chon anh trai cay",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")])
        if not path:
            return
        img = cv2.imread(path)
        if img is None:
            messagebox.showerror("Loi", "Khong the doc anh nay.")
            return
        name, conf = predict_frame(self.model, self.class_names, img)
        self._draw_and_show(img, name, conf)

    def quit_app(self):
        self.running = False
        if self.cap is not None:
            self.cap.release()
        self.root.destroy()


# =====================================================================
# Chế độ cửa sổ OpenCV (fallback khi không có Tkinter)
# =====================================================================
def run_opencv_mode():
    model = load_model()
    names = load_class_names()
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Khong mo duoc camera. Kiem tra thiet bi hoac quyen truy cap.")
        return
    print("Nhan 'q' tren cua so de thoat.")
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        name, conf = predict_frame(model, names, frame)
        label = f"{name}: {conf*100:.1f}%"
        cv2.rectangle(frame, (8, 8), (320, 50), (0, 0, 0), -1)
        cv2.putText(frame, label, (16, 38),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2)
        cv2.imshow("Nhan dien trai cay (CNN)", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    cap.release()
    cv2.destroyAllWindows()


def main():
    if HAS_TK:
        try:
            root = tk.Tk()
            FruitDetectorApp(root)
            root.mainloop()
            return
        except Exception as e:
            print("Khong khoi tao duoc Tkinter:", e)
            print("Chuyen sang che do cua so OpenCV ...")
    run_opencv_mode()


if __name__ == "__main__":
    main()
