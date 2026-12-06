# === Stage 43: Сохранение в файл ===
# Project: BookSwap
import json
import os
import tempfile


def atomic_write_json(path, data):
    directory = os.path.dirname(os.path.abspath(path))
    file_name = os.path.basename(path)
    fd, tmp_path = tempfile.mkstemp(
        prefix=".", suffix=".tmp", dir=directory
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp_file:
            json.dump(data, tmp_file, ensure_ascii=False, indent=2)
            tmp_file.flush()
            os.fsync(tmp_file.fileno())
        os.replace(tmp_path, path)
    except Exception:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
        raise


def load_json(path, default):
    try:
        with open(path, "r", encoding="utf-8") as json_file:
            return json.load(json_file)
    except (FileNotFoundError, json.JSONDecodeError):
        return default
