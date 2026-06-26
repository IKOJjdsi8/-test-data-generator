import re
from datetime import datetime

EMAIL_PATTERN = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
PHONE_PATTERN = re.compile(r"^\+7-\d{3}-\d{3}-\d{2}-\d{2}$")
REQUIRED_FIELDS = [
    "id", "first_name", "last_name", "email", "phone", "city", "address", "registration_date"
]


def validate_email(email: str) -> bool:
    """Проверяет email."""
    return isinstance(email, str) and bool(EMAIL_PATTERN.match(email.strip()))


def validate_phone(phone: str) -> bool:
    """Проверяет телефон."""
    return isinstance(phone, str) and bool(PHONE_PATTERN.match(phone.strip()))


def validate_date(value: str) -> bool:
    """Проверяет дату в формате YYYY-MM-DD."""
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return True
    except (TypeError, ValueError):
        return False


def validate_record(record: dict) -> tuple[bool, list[str]]:
    """Проверяет одну запись и возвращает список ошибок."""
    errors: list[str] = []

    for field in REQUIRED_FIELDS:
        if field not in record or record[field] in (None, ""):
            errors.append(f"Не заполнено поле: {field}")

    if not validate_email(record.get("email", "")):
        errors.append("Некорректный email")

    if not validate_phone(record.get("phone", "")):
        errors.append("Некорректный телефон")

    if not validate_date(record.get("registration_date", "")):
        errors.append("Некорректная дата регистрации")

    return len(errors) == 0, errors


def validate_records(records: list[dict]) -> dict:
    """Проверяет список записей и формирует отчёт."""
    report = {"total": len(records), "valid": 0, "invalid": 0, "errors": []}

    for index, record in enumerate(records, start=1):
        is_valid, errors = validate_record(record)
        if is_valid:
            report["valid"] += 1
        else:
            report["invalid"] += 1
            report["errors"].append({"row": index, "errors": errors})

    return report
