from unittest.mock import MagicMock, patch

import pytest

from main import generate_reports, load_data


@pytest.fixture
def sample_data():
    return {
        "Иванов": [{"coffee_spent": "100", "subject": "math"}],
        "Петрова": [{"coffee_spent": "200", "subject": "physics"}],
    }


def test_load_data_success():
    mock_files = ["file1.csv"]
    mock_data = {"Иванов": [{"coffee_spent": "100"}]}

    with patch("main.DataAggregator") as MockAggregator:
        mock_aggregator = MagicMock()
        mock_aggregator.get_data.return_value = mock_data
        MockAggregator.return_value = mock_aggregator

        result = load_data(mock_files)

        mock_aggregator.read_all_files.assert_called_once_with(file_paths=mock_files)
        assert result == mock_data


def test_load_data_returns_none_on_exception(capsys):
    with patch("main.DataAggregator") as MockAggregator:
        mock_aggregator = MagicMock()
        mock_aggregator.read_all_files.side_effect = Exception("File error")
        MockAggregator.return_value = mock_aggregator

        result = load_data(["file.csv"])

        assert result is None
        captured = capsys.readouterr()
        assert "Ошибка при чтении файлов:" in captured.out


def test_load_data_returns_none_when_data_empty(capsys):
    with patch("main.DataAggregator") as MockAggregator:
        mock_aggregator = MagicMock()
        mock_aggregator.get_data.return_value = {}
        MockAggregator.return_value = mock_aggregator

        result = load_data(["empty.csv"])

        assert result is None
        captured = capsys.readouterr()
        assert "Нет данных для обработки." in captured.out


def test_generate_reports_success(sample_data):
    mock_report_data = [{"student": "Иванов", "median-coffee": 100}]

    with patch("main.create_report") as mock_create_report:
        with patch("main.tabulate") as mock_tabulate:
            mock_report = MagicMock()
            mock_report.generate.return_value = mock_report_data
            mock_create_report.return_value = mock_report

            generate_reports(sample_data, ["median-coffee"])

            mock_create_report.assert_called_once_with("median-coffee")
            mock_report.generate.assert_called_once_with(sample_data)
            mock_tabulate.assert_called_once()


def test_generate_reports_handles_report_error(capsys, sample_data):
    with patch("main.create_report") as mock_create_report:
        mock_create_report.side_effect = ValueError("Unknown report")

        generate_reports(sample_data, ["invalid_report"])

        captured = capsys.readouterr()
        assert (
            "Ошибка при генерации отчёта invalid_report: Unknown report" in captured.out
        )


def test_generate_reports_continues_on_error(capsys, sample_data):
    mock_report_data = [{"student": "Иванов", "median-coffee": 100}]

    with patch("main.create_report") as mock_create_report:
        with patch("main.tabulate") as mock_tabulate:
            mock_report = MagicMock()
            mock_report.generate.return_value = mock_report_data

            mock_create_report.side_effect = [
                ValueError("First report error"),
                mock_report,
            ]

            generate_reports(sample_data, ["report1", "report2"])

            captured = capsys.readouterr()
            assert (
                "Ошибка при генерации отчёта report1: First report error"
                in captured.out
            )
            assert "Отчёт: report2" in captured.out
            mock_tabulate.assert_called_once()
