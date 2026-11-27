# -*- coding: utf-8 -*-
"""
train.py - Huấn luyện mô hình CNN phân loại trái cây.
- Tăng cường dữ liệu (Data Augmentation) chỉ áp dụng cho tập huấn luyện.
- Sử dụng các callback: EarlyStopping, ModelCheckpoint, ReduceLROnPlateau, CSVLogger.
- Lưu mô hình tốt nhất vào config.MODEL_PATH và lịch sử vào config.HISTORY_CSV.
"""
import os
import sys
import json
import tensorflow as tf
from tensorflow.keras import callbacks

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config
from model import build_cnn, build_data_augmentation


def load_datasets():
    train_dir = os.path.join(config.DATA_PROCESSED, "train")
    val_dir = os.path.join(config.DATA_PROCESSED, "validation")
    test_dir = os.path.join(config.DATA_PROCESSED, "test")

    train_ds = tf.keras.utils.image_dataset_from_directory(
        train_dir, image_size=config.IMAGE_SIZE_TUPLE, batch_size=config.BATCH_SIZE,
        label_mode="int", shuffle=True, seed=config.SEED)
    val_ds = tf.keras.utils.image_dataset_from_directory(
        val_dir, image_size=config.IMAGE_SIZE_TUPLE, batch_size=config.BATCH_SIZE,
        label_mode="int", shuffle=False)
    test_ds = tf.keras.utils.image_dataset_from_directory(
        test_dir, image_size=config.IMAGE_SIZE_TUPLE, batch_size=config.BATCH_SIZE,
        label_mode="int", shuffle=False)
    return train_ds, val_ds, test_ds


def train():
    train_ds, val_ds, test_ds = load_datasets()

    # Lưu thứ tự lớp do Keras gán (sắp xếp alphabet) để dùng lại khi suy luận.
    # Điều này đảm bảo chỉ số đầu ra của mô hình luôn khớp đúng tên lớp.
    class_names = list(train_ds.class_names)
    with open(config.CLASS_NAMES_PATH, "w", encoding="utf-8") as f:
        json.dump(class_names, f, ensure_ascii=False, indent=2)
    print("Thu tu lop (class_names):", class_names)

    # Áp dụng Data Augmentation chỉ cho tập huấn luyện
    aug = build_data_augmentation()
    train_ds = train_ds.map(lambda x, y: (aug(x, training=True), y),
                            num_parallel_calls=tf.data.AUTOTUNE)
    AUTOTUNE = tf.data.AUTOTUNE
    train_ds = train_ds.prefetch(AUTOTUNE)
    val_ds = val_ds.prefetch(AUTOTUNE)
    test_ds = test_ds.prefetch(AUTOTUNE)

    model = build_cnn()
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=config.LEARNING_RATE),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"])
    model.summary()

    cb = [
        callbacks.EarlyStopping(monitor="val_loss", patience=6,
                                restore_best_weights=True, verbose=1),
        callbacks.ModelCheckpoint(config.MODEL_PATH, monitor="val_accuracy",
                                  mode="max", save_best_only=True, verbose=1),
        callbacks.ReduceLROnPlateau(monitor="val_loss", factor=0.5,
                                    patience=3, min_lr=1e-6, verbose=1),
        callbacks.CSVLogger(config.HISTORY_CSV, append=False),
    ]

    print("\nBat dau huan luyen ...")
    history = model.fit(train_ds, validation_data=val_ds,
                        epochs=config.EPOCHS, callbacks=cb)
    # Lưu lại mô hình (đã restore trọng số tốt nhất)
    model.save(config.MODEL_PATH)
    print("Da luu mo hinh tai:", config.MODEL_PATH)
    return history, model, test_ds


if __name__ == "__main__":
    train()
