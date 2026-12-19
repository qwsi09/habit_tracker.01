
import json
from pathlib import Path


def load_data(file_name):
    """Загрузить привычки из JSON."""
    file_path = Path(file_name)

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data


def save_data(file_name, habits):
    """Сохранить привычки в JSON."""
    if not isinstance(habits, list):
        raise ValueError("Данные должны быть списком")

    file_path = Path(file_name)

    file_path.parent.mkdir(parents=True, exist_ok=True)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(habits, file, ensure_ascii=False, indent=4)
