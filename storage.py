import csv
import json
from pathlib import Path

FIELDNAMES = ["id", "first_name", "last_name", "email", "phone", "city", "address", "registration_date"]


def ensure_parent_dir(file_path: str | Path) -> None:
    """Создаёт папку для файла, если её ещё нет."""
    Path(file_path).parent.mkdir(parents=True, exist_ok=True)


def save_to_csv(records: list[dict], file_path: str | Path) -> None:
    """Сохраняет записи в CSV."""
    ensure_parent_dir(file_path)
    with open(file_path, "w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(records)


def save_to_json(records: list[dict], file_path: str | Path) -> None:
    """Сохраняет записи в JSON."""
    ensure_parent_dir(file_path)
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=4)


def save_text_report(text: str, file_path: str | Path) -> None:
    """Сохраняет текстовый отчёт."""
    ensure_parent_dir(file_path)
    Path(file_path).write_text(text, encoding="utf-8")
