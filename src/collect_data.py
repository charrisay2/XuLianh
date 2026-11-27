# -*- coding: utf-8 -*-
"""
collect_data.py - Tự động tải bộ dữ liệu ảnh trái cây (5 lớp) từ HuggingFace:
    Schram03/fruits  (https://huggingface.co/datasets/Schram03/fruits)

Bộ dữ liệu gồm ảnh thật, nền trắng, kích thước 100x100, mỗi lớp ~600 ảnh.
Sau khi chạy, ảnh được lưu vào: data/raw/<TenTraiCay>/<ten>.jpg

Nếu đã có bộ dữ liệu riêng, bỏ qua bước này và đưa ảnh vào
data/raw/<TenTraiCay>/ theo đúng tên lớp trong config.CLASSES.
"""
import os
import sys
import re
import time
import random
import concurrent.futures as cf
from io import BytesIO

import requests
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

DATASET_ID = "Schram03/fruits"
HF_TREE = f"https://huggingface.co/api/datasets/{DATASET_ID}/tree/main"
HF_RESOLVE = f"https://huggingface.co/datasets/{DATASET_ID}/resolve/main"

HEADERS = {
    "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                   "AppleWebKit/537.36 (KHTML, like Gecko) "
                   "Chrome/120.0 Safari/537.36")
}

# Tên thư mục lớp trong bộ dữ liệu HuggingFace
FOLDER_MAP = {
    "Apple": "Apple",
    "Banana": "Banana",
    "Orange": "Orange",
    "Mango": "Mango",
    "Lemon": "Lemon",
}

VALID_EXT = (".jpg", ".jpeg", ".png")


def list_class_files(folder, limit=1000):
    """Liệt kê đường dẫn các file ảnh trong một thư mục lớp (có phân trang)."""
    url = f"{HF_TREE}/{folder}"
    out, cursor = [], None
    while True:
        params = {"limit": 1000}
        if cursor:
            params["cursor"] = cursor
        try:
            r = requests.get(url, params=params, headers=HEADERS, timeout=40)
        except Exception:
            break
        if r.status_code != 200:
            break
        for it in r.json():
            if it.get("type") == "file" and it.get("path", "").lower().endswith(VALID_EXT):
                out.append(it["path"])
        link = r.headers.get("Link") or r.headers.get("link")
        if link and 'rel="next"' in link:
            m = re.search(r"[?&]cursor=([^&>]+)", link)
            cursor = m.group(1) if m else None
            if not cursor:
                break
        else:
            break
        if len(out) >= limit:
            break
    return out[:limit]


def download_one(args):
    rel_path, cls, out_dir = args
    name = os.path.basename(rel_path)
    out = os.path.join(out_dir, f"{cls}_{name}")
    if os.path.exists(out):
        return out
    url = f"{HF_RESOLVE}/{rel_path}"
    for _ in range(3):
        try:
            r = requests.get(url, headers=HEADERS, timeout=60)
            if r.status_code != 200:
                time.sleep(0.5)
                continue
            img = Image.open(BytesIO(r.content)).convert("RGB")
            img.save(out, "JPEG", quality=92)
            return out
        except Exception:
            time.sleep(0.5)
    return None


def collect():
    for cls in config.CLASSES:
        folder = FOLDER_MAP.get(cls, cls)
        out_dir = os.path.join(config.DATA_RAW, cls)
        os.makedirs(out_dir, exist_ok=True)

        print(f"[{cls}] Liet ke file trong '{folder}' ...")
        files = list_class_files(folder, limit=1000)
        random.seed(config.SEED)
        random.shuffle(files)
        files = files[:config.DATASET_SIZE_PER_CLASS]

        print(f"[{cls}] Tai {len(files)} anh ...")
        tasks = [(f, cls, out_dir) for f in files]
        count = 0
        with cf.ThreadPoolExecutor(max_workers=12) as ex:
            for res in ex.map(download_one, tasks):
                if res:
                    count += 1
        print(f"[{cls}] Da tai {count} anh.")


if __name__ == "__main__":
    collect()
    print("Hoan tat. Anh nam trong:", config.DATA_RAW)
