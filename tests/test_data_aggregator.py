from unittest.mock import mock_open, patch

import pytest

from src.data_aggregator import DataAggregator


@pytest.fixture
def aggregator():
    return DataAggregator()


def test_get_data_returns_empty_dict_when_no_data(aggregator):
    data = aggregator.get_data()
    assert data == {}
    assert isinstance(data, dict)


def test_get_data_returns_dict_with_data_after_adding(aggregator):
    aggregator._data["Иванов"].append({"subject": "Математика", "grade": "5"})
    aggregator._data["Петрова"].append({"subject": "Физика", "grade": "4"})

    data = aggregator.get_data()

    assert data == {
        "Иванов": [{"subject": "Математика", "grade": "5"}],
        "Петрова": [{"subject": "Физика", "grade": "4"}],
    }


def test_get_data_returns_reference_to_internal_data(aggregator):
    aggregator._data["Иванов"].append({"subject": "Математика", "grade": "5"})

    data = aggregator.get_data()
    data["Иванов"].append({"subject": "Физика", "grade": "4"})

    original_data = aggregator.get_data()
    assert len(original_data["Иванов"]) == 2
    assert len(data["Иванов"]) == 2


def test_read_single_file_groups_rows_by_student(aggregator):
    mock_csv_data = [
        {"student": "Иванов", "subject": "Математика", "grade": "5"},
        {"student": "Иванов", "subject": "Физика", "grade": "4"},
        {"student": "Петрова", "subject": "Химия", "grade": "5"},
    ]

    with patch("builtins.open", mock_open()):
        with patch("csv.DictReader") as mock_reader:
            mock_reader.return_value = mock_csv_data
            aggregator._read_single_file("test.csv")

    data = aggregator.get_data()
    assert len(data["Иванов"]) == 2
    assert len(data["Петрова"]) == 1
    assert data["Иванов"][0]["subject"] == "Математика"
    assert data["Иванов"][1]["subject"] == "Физика"
    assert data["Петрова"][0]["subject"] == "Химия"


def test_read_single_file_removes_student_field_from_row(aggregator):
    mock_csv_data = [
        {
            "student": "Иванов",
            "subject": "Математика",
            "grade": "5",
            "date": "2024-01-15",
        },
    ]

    with patch("builtins.open", mock_open()):
        with patch("csv.DictReader") as mock_reader:
            mock_reader.return_value = mock_csv_data
            aggregator._read_single_file("test.csv")

    data = aggregator.get_data()
    assert "student" not in data["Иванов"][0]
    assert "subject" in data["Иванов"][0]
    assert "grade" in data["Иванов"][0]
    assert "date" in data["Иванов"][0]


def test_read_all_files_processes_multiple_files_successfully(aggregator):
    with patch("builtins.open", mock_open()):
        with patch("csv.DictReader") as mock_reader:
            mock_reader.side_effect = [
                [{"student": "Иванов", "subject": "Математика", "grade": "5"}],
                [{"student": "Иванов", "subject": "Физика", "grade": "4"}],
            ]
            aggregator.read_all_files(["file1.csv", "file2.csv"])

    data = aggregator.get_data()
    assert len(data["Иванов"]) == 2
    assert data["Иванов"][0]["subject"] == "Математика"
    assert data["Иванов"][1]["subject"] == "Физика"


def test_read_all_files_processes_single_file_successfully(aggregator):
    with patch("builtins.open", mock_open()):
        with patch("csv.DictReader") as mock_reader:
            mock_reader.return_value = [
                {"student": "Иванов", "subject": "Математика", "grade": "5"},
                {"student": "Петрова", "subject": "Физика", "grade": "4"},
            ]
            aggregator.read_all_files(["file1.csv"])

    data = aggregator.get_data()
    assert len(data) == 2
    assert len(data["Иванов"]) == 1
    assert len(data["Петрова"]) == 1


def test_read_all_files_raises_error_when_file_not_found(aggregator):
    with patch("builtins.open", mock_open()) as mock_file:
        mock_file.side_effect = FileNotFoundError()

        with pytest.raises(FileNotFoundError) as exc_info:
            aggregator.read_all_files(["nonexistent.csv"])

        assert "Файл не найден: nonexistent.csv" in str(exc_info.value)


def test_read_all_files_raises_error_when_permission_denied(aggregator):
    with patch("builtins.open", mock_open()) as mock_file:
        mock_file.side_effect = PermissionError("Access denied")

        with pytest.raises(ValueError) as exc_info:
            aggregator.read_all_files(["protected.csv"])

        assert "Ошибка при чтении файла protected.csv: Access denied" in str(
            exc_info.value
        )
