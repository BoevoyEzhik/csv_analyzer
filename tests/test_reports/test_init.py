import pytest

from src.reports import create_report, list_reports
from src.reports.median_coffe import MedianCoffeReport


def test_list_reports_returns_all_available_reports():
    reports = list_reports()

    assert isinstance(reports, list)
    assert "median-coffee" in reports
    assert len(reports) == 1


def test_create_report_returns_correct_report_for_median_coffee():
    report = create_report("median-coffee")

    assert isinstance(report, MedianCoffeReport)


def test_create_report_raises_error_for_unknown_report():
    with pytest.raises(ValueError) as exc_info:
        create_report("unknown_report")

    assert "Неизвестный отчёт 'unknown_report'" in str(exc_info.value)
    assert "median-coffee" in str(exc_info.value)


def test_create_report_error_shows_available_reports():
    with pytest.raises(ValueError) as exc_info:
        create_report("invalid")

    assert "Доступны: median-coffee" in str(exc_info.value)


def test_create_report_returns_instance_not_class():
    report = create_report("median-coffee")

    assert not isinstance(report, type)
    assert hasattr(report, "generate")


def test_list_reports_matches_reports_dict_keys():
    from src.reports import REPORTS

    reports = list_reports()

    assert reports == list(REPORTS.keys())
