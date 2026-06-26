from pathlib import Path

from analytics import analyze_csv, create_charts
from generator import generate_records
from ml_model import train_quality_classifier
from storage import save_text_report, save_to_csv, save_to_json
from validators import validate_records

DATA_DIR = Path("data")
REPORTS_DIR = Path("reports")
CHARTS_DIR = Path("charts")
CSV_PATH = DATA_DIR / "generated_records.csv"
JSON_PATH = DATA_DIR / "generated_records.json"
VALIDATION_REPORT_PATH = REPORTS_DIR / "validation_report.txt"
ANALYSIS_REPORT_PATH = REPORTS_DIR / "analysis_report.txt"
ML_REPORT_PATH = REPORTS_DIR / "ml_report.txt"


def show_menu() -> None:
    print("\nГенератор тестовых данных")
    print("1 — Сгенерировать данные")
    print("2 — Показать первые записи")
    print("3 — Сохранить данные в CSV и JSON")
    print("4 — Проверить данные")
    print("5 — Выполнить анализ CSV")
    print("6 — Построить графики")
    print("7 — Запустить учебный ML-блок")
    print("0 — Выход")


def ask_count() -> int:
    while True:
        try:
            count = int(input("Введите количество записей: "))
            if count <= 0:
                print("Количество должно быть больше 0")
                continue
            return count
        except ValueError:
            print("Введите целое число")


def main() -> None:
    records = []

    while True:
        show_menu()
        choice = input("Выберите пункт меню: ").strip()

        if choice == "1":
            records = generate_records(ask_count())
            print(f"Сгенерировано записей: {len(records)}")

        elif choice == "2":
            if not records:
                print("Сначала сгенерируйте данные")
                continue
            for record in records[:5]:
                print(record)

        elif choice == "3":
            if not records:
                print("Сначала сгенерируйте данные")
                continue
            save_to_csv(records, CSV_PATH)
            save_to_json(records, JSON_PATH)
            print(f"Данные сохранены: {CSV_PATH}, {JSON_PATH}")

        elif choice == "4":
            if not records:
                print("Сначала сгенерируйте данные")
                continue
            report = validate_records(records)
            text = str(report)
            save_text_report(text, VALIDATION_REPORT_PATH)
            print(text)
            print(f"Отчёт сохранён: {VALIDATION_REPORT_PATH}")

        elif choice == "5":
            if not CSV_PATH.exists():
                print("Сначала сохраните данные в CSV")
                continue
            report = analyze_csv(CSV_PATH, ANALYSIS_REPORT_PATH)
            print(report)

        elif choice == "6":
            if not CSV_PATH.exists():
                print("Сначала сохраните данные в CSV")
                continue
            paths = create_charts(CSV_PATH, CHARTS_DIR)
            print("Графики сохранены:")
            for path in paths:
                print(path)

        elif choice == "7":
            if not records:
                print("Сначала сгенерируйте данные")
                continue
            report = train_quality_classifier(records, ML_REPORT_PATH)
            print(report)

        elif choice == "0":
            print("Завершение работы")
            break

        else:
            print("Такого пункта меню нет")


if __name__ == "__main__":
    main()
