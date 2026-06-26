from pathlib import Path

from analytics import analyze_csv, create_charts
from generator import generate_records
from ml_model import train_quality_classifier
from storage import save_text_report, save_to_csv, save_to_json
from validators import validate_records


def run_demo() -> None:
    """Автоматический запуск проекта для демонстрации."""
    data_dir = Path("data")
    reports_dir = Path("reports")
    charts_dir = Path("charts")

    csv_path = data_dir / "generated_records.csv"
    json_path = data_dir / "generated_records.json"
    validation_path = reports_dir / "validation_report.txt"
    analysis_path = reports_dir / "analysis_report.txt"
    ml_path = reports_dir / "ml_report.txt"

    records = generate_records(100)

    save_to_csv(records, csv_path)
    save_to_json(records, json_path)

    validation = validate_records(records)
    save_text_report(str(validation), validation_path)

    analyze_csv(csv_path, analysis_path)
    create_charts(csv_path, charts_dir)
    train_quality_classifier(records, ml_path)

    print("Демонстрационный запуск завершён")
    print(f"CSV: {csv_path}")
    print(f"JSON: {json_path}")
    print(f"Отчёт валидации: {validation_path}")
    print(f"Аналитический отчёт: {analysis_path}")
    print(f"ML-отчёт: {ml_path}")
    print(f"Графики: {charts_dir}")


if __name__ == "__main__":
    run_demo()
