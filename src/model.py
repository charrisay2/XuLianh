# -*- coding: utf-8 -*-
"""
model.py - Định nghĩa kiến trúc mạng CNN theo đề xuất.
Quy trình: Anh dau vao -> Convolution -> ReLU -> Max Pooling ->
           Convolution -> ReLU -> Max Pooling -> Flatten ->
           Dense -> Softmax -> Ket qua nhan dien.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import tensorflow as tf
from tensorflow.keras import layers, models
import config


def build_data_augmentation():
    """Tăng cường dữ liệu (Data Augmentation): xoay, lật, đổi độ sáng/tương phản."""
    return tf.keras.Sequential([
        layers.RandomRotation(0.15),
        layers.RandomFlip("horizontal"),
        layers.RandomBrightness(0.15),
        layers.RandomContrast(0.15),
    ], name="data_augmentation")


def build_cnn(input_shape=(config.IMG_SIZE, config.IMG_SIZE, 3),
              num_classes=config.NUM_CLASSES):
    """
    Xây dựng mô hình CNN phân loại trái cây.
    - Rescaling: chuẩn hóa giá trị pixel về [0,1]
    - 2 khối tích chập (Conv + ReLU + MaxPooling)
    - Flatten + Dense + Dropout + Softmax
    """
    model = models.Sequential(name="FruitCNN")

    # Chuẩn hóa pixel
    model.add(layers.Rescaling(1.0 / 255, input_shape=input_shape))

    # Khối tích chập 1
    model.add(layers.Conv2D(32, (3, 3), padding="same", activation="relu"))
    model.add(layers.MaxPooling2D((2, 2)))

    # Khối tích chập 2
    model.add(layers.Conv2D(64, (3, 3), padding="same", activation="relu"))
    model.add(layers.MaxPooling2D((2, 2)))

    # Làm phẳng đặc trưng
    model.add(layers.Flatten())

    # Lớp kết nối đầy đủ (Fully Connected)
    model.add(layers.Dense(128, activation="relu"))
    model.add(layers.Dropout(0.5))
    model.add(layers.Dense(num_classes, activation="softmax"))

    return model


if __name__ == "__main__":
    m = build_cnn()
    m.summary()
