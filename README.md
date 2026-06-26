# Генератор тестовых данных

Учебный проект по кейсу 3: программа на Python генерирует случайные тестовые данные и сохраняет их в файлы.

## Что генерируется

Для каждой записи создаются:

- id;
- имя;
- фамилия;
- email;
- телефон;
- адрес;
- дата регистрации.

Email формируется на основе имени и фамилии, например: `anna.ivanova@example.com`.

## Структура проекта

```text
main.py          — запуск через консольное меню
demo_run.py      — быстрый демонстрационный запуск
generator.py     — генерация имён, email, телефонов, адресов и дат
validators.py    — проверка email, телефона, даты и обязательных полей
storage.py       — сохранение данных в CSV и JSON
analytics.py     — анализ CSV через Pandas и графики
ml_model.py      — учебный ML-блок для проверки качества записей
tests/           — тесты валидации
requirements.txt — список библиотек
```

## Установка

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Запуск через меню

```bash
python main.py
```

## Быстрый запуск для демонстрации

```bash
python demo_run.py
```

После запуска появляются файлы:

```text
data/generated_records.csv
data/generated_records.json
reports/validation_report.txt
reports/analysis_report.txt
reports/ml_report.txt
charts/records_by_city.png
charts/email_domains.png
charts/registration_months.png
```

## Использование ИИ

Примеры использования ИИ описаны в файле `AI_PROMPTS.md`. ИИ применялся как помощник для структуры проекта, функций валидации, сохранения файлов, анализа и подготовки документации.
