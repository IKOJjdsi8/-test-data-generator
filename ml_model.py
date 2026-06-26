from copy import deepcopy
from pathlib import Path
import random

from validators import validate_record


def corrupt_record(record: dict) -> dict:
    """Создаёт испорченную копию записи для учебного ML-примера."""
    corrupted = deepcopy(record)
    error_type = random.choice(["bad_email", "bad_phone", "empty_name", "bad_date"])

    if error_type == "bad_email":
        corrupted["email"] = corrupted["email"].replace("@", "")
    elif error_type == "bad_phone":
        corrupted["phone"] = "12345"
    elif error_type == "empty_name":
        corrupted["first_name"] = ""
    elif error_type == "bad_date":
        corrupted["registration_date"] = "31-12-2025"

    return corrupted


def record_to_features(record: dict) -> dict:
    """Преобразует запись в простые числовые признаки."""
    email = str(record.get("email", ""))
    phone = str(record.get("phone", ""))
    first_name = str(record.get("first_name", ""))
    date_value = str(record.get("registration_date", ""))

    return {
        "email_has_at": int("@" in email),
        "email_has_dot": int("." in email),
        "email_length": len(email),
        "phone_digits_count": sum(char.isdigit() for char in phone),
        "phone_starts_plus7": int(phone.startswith("+7")),
        "first_name_filled": int(len(first_name.strip()) > 0),
        "date_has_dash": int("-" in date_value),
        "date_length": len(date_value),
    }


def build_ml_dataset(records: list[dict], corrupt_rate: float = 0.3):
    """Создаёт учебный датасет из корректных и испорченных записей."""
    import pandas as pd

    rows = []

    for record in records:
        features = record_to_features(record)
        is_valid, _ = validate_record(record)
        features["is_valid"] = int(is_valid)
        rows.append(features)

        if random.random() < corrupt_rate:
            corrupted = corrupt_record(record)
            features = record_to_features(corrupted)
            is_valid, _ = validate_record(corrupted)
            features["is_valid"] = int(is_valid)
            rows.append(features)

    return pd.DataFrame(rows)


def train_quality_classifier(records: list[dict], report_path: str | Path = "reports/ml_report.txt") -> str:
    """Обучает простую модель для классификации корректности записей."""
    try:
        from sklearn.ensemble import RandomForestClassifier
        from sklearn.model_selection import train_test_split
        from sklearn.metrics import accuracy_score, classification_report
    except ImportError as error:
        raise ImportError("Для ML установите scikit-learn") from error

    df = build_ml_dataset(records)
    X = df.drop("is_valid", axis=1)
    y = df["is_valid"]

    X_train, X_valid, y_train, y_valid = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )

    model = RandomForestClassifier(random_state=42, n_estimators=100)
    model.fit(X_train, y_train)

    predictions = model.predict(X_valid)
    accuracy = accuracy_score(y_valid, predictions)

    result = []
    result.append("ML-ОТЧЁТ")
    result.append("=" * 40)
    result.append("Учебная задача: отличить корректные записи от некорректных.")
    result.append(f"Количество строк в ML-датасете: {len(df)}")
    result.append(f"Accuracy: {accuracy:.3f}")
    result.append("")
    result.append("Подробный отчёт:")
    result.append(classification_report(y_valid, predictions, zero_division=0))

    text = "\n".join(result)
    Path(report_path).parent.mkdir(parents=True, exist_ok=True)
    Path(report_path).write_text(text, encoding="utf-8")
    return text
