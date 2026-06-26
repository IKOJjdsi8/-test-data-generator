from datetime import date, timedelta
import random

FIRST_NAMES = [
    "Анна", "Мария", "Екатерина", "Ольга", "Наталья",
    "Иван", "Пётр", "Алексей", "Дмитрий", "Сергей"
]

LAST_NAMES = [
    "Иванова", "Петрова", "Сидорова", "Смирнова", "Кузнецова",
    "Иванов", "Петров", "Сидоров", "Смирнов", "Кузнецов"
]

CITIES = ["Вологда", "Москва", "Санкт-Петербург", "Казань", "Ярославль"]
STREETS = ["Ленина", "Мира", "Советская", "Пушкина", "Гагарина", "Победы"]
EMAIL_DOMAINS = ["example.com", "mail.ru", "yandex.ru", "test.ru"]

TRANSLIT = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "e",
    "ж": "zh", "з": "z", "и": "i", "й": "y", "к": "k", "л": "l", "м": "m",
    "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "х": "h", "ц": "c", "ч": "ch", "ш": "sh", "щ": "sch", "ъ": "",
    "ы": "y", "ь": "", "э": "e", "ю": "yu", "я": "ya"
}


def transliterate(text: str) -> str:
    """Простая транслитерация русских букв для email."""
    return "".join(TRANSLIT.get(char, char) for char in text.lower())


def generate_name() -> tuple[str, str]:
    """Возвращает случайные имя и фамилию."""
    return random.choice(FIRST_NAMES), random.choice(LAST_NAMES)


def generate_email(first_name: str, last_name: str, used_emails: set[str]) -> str:
    """Создаёт email на основе имени и фамилии."""
    name_part = transliterate(first_name)
    surname_part = transliterate(last_name)
    domain = random.choice(EMAIL_DOMAINS)

    email = f"{name_part}.{surname_part}@{domain}"
    counter = 1

    while email in used_emails:
        email = f"{name_part}.{surname_part}{counter}@{domain}"
        counter += 1

    used_emails.add(email)
    return email


def generate_phone() -> str:
    """Создаёт телефон в формате +7-XXX-XXX-XX-XX."""
    return f"+7-{random.randint(900, 999)}-{random.randint(100, 999)}-{random.randint(10, 99)}-{random.randint(10, 99)}"


def generate_address() -> tuple[str, str]:
    """Создаёт город и адрес."""
    city = random.choice(CITIES)
    street = random.choice(STREETS)
    house = random.randint(1, 150)
    flat = random.randint(1, 300)
    address = f"г. {city}, ул. {street}, д. {house}, кв. {flat}"
    return city, address


def generate_registration_date() -> str:
    """Создаёт случайную дату регистрации за последние 3 года."""
    today = date.today()
    start_date = today - timedelta(days=365 * 3)
    registration_date = start_date + timedelta(days=random.randint(0, 365 * 3))
    return registration_date.isoformat()


def generate_record(record_id: int, used_emails: set[str]) -> dict:
    """Создаёт одну тестовую запись."""
    first_name, last_name = generate_name()
    city, address = generate_address()

    return {
        "id": record_id,
        "first_name": first_name,
        "last_name": last_name,
        "email": generate_email(first_name, last_name, used_emails),
        "phone": generate_phone(),
        "city": city,
        "address": address,
        "registration_date": generate_registration_date(),
    }


def generate_records(count: int) -> list[dict]:
    """Создаёт список тестовых записей."""
    if count <= 0:
        raise ValueError("Количество записей должно быть больше 0")

    used_emails: set[str] = set()
    return [generate_record(i, used_emails) for i in range(1, count + 1)]
