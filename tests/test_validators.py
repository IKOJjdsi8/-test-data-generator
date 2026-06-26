from validators import validate_email, validate_phone, validate_record


def test_validate_email_correct():
    assert validate_email("anna.ivanova@example.com") is True


def test_validate_email_incorrect():
    assert validate_email("anna.ivanova.example.com") is False


def test_validate_phone_correct():
    assert validate_phone("+7-921-456-78-90") is True


def test_validate_phone_incorrect():
    assert validate_phone("12345") is False


def test_validate_record_correct():
    record = {
        "id": 1,
        "first_name": "Анна",
        "last_name": "Иванова",
        "email": "anna.ivanova@example.com",
        "phone": "+7-921-456-78-90",
        "city": "Вологда",
        "address": "г. Вологда, ул. Ленина, д. 15, кв. 21",
        "registration_date": "2025-04-12",
    }
    is_valid, errors = validate_record(record)
    assert is_valid is True
    assert errors == []
