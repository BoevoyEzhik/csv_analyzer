from .base import BaseReport
from .median_coffe import MedianCoffeReport

REPORTS = {
    "median-coffee": MedianCoffeReport,
}


def create_report(name: str) -> BaseReport:
    report_class = REPORTS.get(name)
    if not report_class:
        available = ", ".join(REPORTS.keys())
        raise ValueError(f"Неизвестный отчёт '{name}'. Доступны: {available}")
    return report_class()


def list_reports() -> list[str]:
    return list(REPORTS.keys())
