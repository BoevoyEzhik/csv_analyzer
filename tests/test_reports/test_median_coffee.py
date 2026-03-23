import pytest

from src.reports import MedianCoffeReport


@pytest.fixture
def report():
    return MedianCoffeReport()


@pytest.fixture
def sample_data():
    return {
        "Иванов": [
            {"coffee_spent": "100", "date": "2024-01-01"},
            {"coffee_spent": "200", "date": "2024-01-02"},
            {"coffee_spent": "300", "date": "2024-01-03"},
        ],
        "Петрова": [
            {"coffee_spent": "150", "date": "2024-01-01"},
            {"coffee_spent": "250", "date": "2024-01-02"},
        ],
        "Сидоров": [
            {"coffee_spent": "50", "date": "2024-01-01"},
        ],
    }


def test_generate_returns_list_of_dicts(report, sample_data):
    result = report.generate(sample_data)

    assert isinstance(result, list)
    assert all(isinstance(item, dict) for item in result)


def test_generate_calculates_median_correctly(report, sample_data):
    result = report.generate(sample_data)

    expected = [
        {"student": "Иванов", "median-coffee": 200},
        {"student": "Петрова", "median-coffee": 200},
        {"student": "Сидоров", "median-coffee": 50},
    ]

    assert result == expected


def test_generate_returns_sorted_descending_by_median(report, sample_data):
    result = report.generate(sample_data)

    medians = [item["median-coffee"] for item in result]
    assert medians == sorted(medians, reverse=True)


def test_generate_handles_single_value(report):
    data = {
        "Иванов": [{"coffee_spent": "100"}],
    }

    result = report.generate(data)

    assert len(result) == 1
    assert result[0]["student"] == "Иванов"
    assert result[0]["median-coffee"] == 100


def test_generate_handles_multiple_students(report, sample_data):
    result = report.generate(sample_data)

    assert len(result) == 3
    students = [item["student"] for item in result]
    assert "Иванов" in students
    assert "Петрова" in students
    assert "Сидоров" in students


def test_generate_converts_strings_to_ints(report):
    data = {
        "Иванов": [
            {"coffee_spent": "50"},
            {"coffee_spent": "100"},
        ],
    }

    result = report.generate(data)

    assert isinstance(result[0]["median-coffee"], (int, float))
    assert result[0]["median-coffee"] == 75


def test_generate_with_even_number_of_values(report):
    data = {
        "Иванов": [
            {"coffee_spent": "100"},
            {"coffee_spent": "200"},
            {"coffee_spent": "300"},
            {"coffee_spent": "400"},
        ],
    }

    result = report.generate(data)

    assert result[0]["median-coffee"] == 250


def test_generate_with_odd_number_of_values(report):
    data = {
        "Иванов": [
            {"coffee_spent": "100"},
            {"coffee_spent": "200"},
            {"coffee_spent": "300"},
        ],
    }

    result = report.generate(data)

    assert result[0]["median-coffee"] == 200
