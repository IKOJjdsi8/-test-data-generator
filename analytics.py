from pathlib import Path


def analyze_csv(csv_path: str | Path, report_path: str | Path = "reports/analysis_report.txt") -> str:
    """Анализирует CSV-файл через Pandas и сохраняет отчёт."""
    try:
        import pandas as pd
    except ImportError as error:
        raise ImportError("Для аналитики установите pandas: pip install pandas") from error

    df = pd.read_csv(csv_path)
    df["email_domain"] = df["email"].astype(str).str.split("@").str[-1]
    df["registration_month"] = pd.to_datetime(df["registration_date"]).dt.to_period("M").astype(str)

    lines = []
    lines.append("АНАЛИТИЧЕСКИЙ ОТЧЁТ")
    lines.append("=" * 40)
    lines.append(f"Количество записей: {len(df)}")
    lines.append(f"Количество столбцов: {len(df.columns)}")
    lines.append("")
    lines.append("Первые 5 строк:")
    lines.append(str(df.head()))
    lines.append("")
    lines.append("Пропуски по столбцам:")
    lines.append(str(df.isna().sum()))
    lines.append("")
    lines.append(f"Количество уникальных email: {df['email'].nunique()}")
    lines.append("")
    lines.append("Распределение по городам:")
    lines.append(str(df["city"].value_counts()))
    lines.append("")
    lines.append("Распределение email-доменов:")
    lines.append(str(df["email_domain"].value_counts()))
    lines.append("")
    lines.append("Распределение по месяцам регистрации:")
    lines.append(str(df["registration_month"].value_counts().sort_index()))

    result = "\n".join(lines)
    Path(report_path).parent.mkdir(parents=True, exist_ok=True)
    Path(report_path).write_text(result, encoding="utf-8")
    return result


def create_charts(csv_path: str | Path, charts_dir: str | Path = "charts") -> list[str]:
    """Создаёт графики по CSV-файлу."""
    try:
        import pandas as pd
        import matplotlib.pyplot as plt
    except ImportError as error:
        raise ImportError("Для графиков установите pandas и matplotlib") from error

    charts_dir = Path(charts_dir)
    charts_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(csv_path)
    df["email_domain"] = df["email"].astype(str).str.split("@").str[-1]
    df["registration_month"] = pd.to_datetime(df["registration_date"]).dt.to_period("M").astype(str)

    paths = []

    city_chart = charts_dir / "records_by_city.png"
    plt.figure(figsize=(8, 5))
    df["city"].value_counts().plot(kind="bar")
    plt.title("Количество записей по городам")
    plt.xlabel("Город")
    plt.ylabel("Количество")
    plt.tight_layout()
    plt.savefig(city_chart)
    plt.close()
    paths.append(str(city_chart))

    domain_chart = charts_dir / "email_domains.png"
    plt.figure(figsize=(8, 5))
    df["email_domain"].value_counts().plot(kind="bar")
    plt.title("Распределение email-доменов")
    plt.xlabel("Домен")
    plt.ylabel("Количество")
    plt.tight_layout()
    plt.savefig(domain_chart)
    plt.close()
    paths.append(str(domain_chart))

    month_chart = charts_dir / "registration_months.png"
    plt.figure(figsize=(9, 5))
    df["registration_month"].value_counts().sort_index().plot(kind="line", marker="o")
    plt.title("Распределение записей по месяцам регистрации")
    plt.xlabel("Месяц")
    plt.ylabel("Количество")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(month_chart)
    plt.close()
    paths.append(str(month_chart))

    return paths
