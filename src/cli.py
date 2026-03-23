import argparse

from src.reports import list_reports


def create_parser():
    parser = argparse.ArgumentParser(
        description="Генерация отчётов по экономическим данным"
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Один или несколько CSV-файлов для обработки",
    )
    parser.add_argument(
        "--report",
        nargs="+",
        required=True,
        choices=list_reports(),
        help="Отчёты для генерации",
    )
    return parser


def parse_arguments():
    parser = create_parser()
    return parser.parse_args()


def validate_arguments(args: argparse.Namespace) -> None:
    if not args.files:
        raise ValueError("Необходимо указать хотя бы один файл")

    if not args.report:
        raise ValueError("Необходимо указать тип отчета")
