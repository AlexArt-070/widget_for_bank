import json
from pathlib import Path
from typing import Any


def read_json_file(file_path: str | Path) -> list[dict[str, Any]]:
    """
    Читает JSON-файл и возвращает список словарей с данными о транзакциях.

    Если файл не найден, пустой или содержит не список — возвращает пустой список.
    """

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

    if not isinstance(data, list):
        return []

    return data
