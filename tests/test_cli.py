import argparse
from unittest.mock import patch

import pytest


@pytest.fixture
def mock_list_reports():
    with patch("src.cli.list_reports") as mock:
        mock.return_value = ["median-coffee", "revenue", "expenses"]
        yield mock


@pytest.fixture
def valid_args():
    args = argparse.Namespace()
    args.files = ["file1.csv", "file2.csv"]
    args.report = ["median-coffee"]
    return args


def test_create_parser_has_report_argument(mock_list_reports):
    from src.cli import create_parser

    parser = create_parser()

    actions = [action for action in parser._actions]
    report_arg = None

    for action in actions:
        if "--report" in action.option_strings:
            report_arg = action
            break

    assert report_arg is not None
    assert report_arg.required is True
    assert report_arg.nargs == "+"
    assert report_arg.choices == ["median-coffee", "revenue", "expenses"]
    mock_list_reports.assert_called_once()


def test_parse_arguments_with_valid_args(mock_list_reports, monkeypatch):
    from src.cli import parse_arguments

    test_args = [
        "--files",
        "file1.csv",
        "file2.csv",
        "--report",
        "median-coffee",
        "revenue",
    ]
    monkeypatch.setattr("sys.argv", ["script.py"] + test_args)

    args = parse_arguments()

    assert args.files == ["file1.csv", "file2.csv"]
    assert args.report == ["median-coffee", "revenue"]


def test_validate_arguments_with_valid_args(valid_args):
    from src.cli import validate_arguments

    validate_arguments(valid_args)


def test_validate_arguments_raises_error_when_files_empty():
    from src.cli import validate_arguments

    args = argparse.Namespace()
    args.files = []
    args.report = ["median-coffee"]

    with pytest.raises(ValueError) as exc_info:
        validate_arguments(args)

    assert str(exc_info.value) == "Необходимо указать хотя бы один файл"


def test_validate_arguments_raises_error_when_report_empty():
    from src.cli import validate_arguments

    args = argparse.Namespace()
    args.files = ["file1.csv"]
    args.report = []

    with pytest.raises(ValueError) as exc_info:
        validate_arguments(args)

    assert str(exc_info.value) == "Необходимо указать тип отчета"
