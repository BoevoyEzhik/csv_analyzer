from tabulate import tabulate  # type: ignore

from src.cli import parse_arguments, validate_arguments
from src.data_aggregator import DataAggregator
from src.reports import create_report


def load_data(file_paths: list[str]) -> dict | None:
    aggregator = DataAggregator()
    try:
        aggregator.read_all_files(file_paths=file_paths)
        data = aggregator.get_data()
    except Exception as e:
        print(f"Ошибка при чтении файлов: \n{e}")
        return None

    if not data:
        print("Нет данных для обработки.")
        return None

    return data


def generate_reports(data: dict, report_names: list[str]) -> None:
    for report_name in report_names:
        try:
            report = create_report(report_name)
            report_data = report.generate(data)
        except Exception as e:
            print(f"Ошибка при генерации отчёта {report_name}: {e}")
            continue

        print()
        print(f"Отчёт: {report_name}")
        print(
            tabulate(
                report_data,
                headers="keys",
                tablefmt="heavy_outline",
                floatfmt=".2f",
                showindex=range(1, len(report_data) + 1),
            )
        )


def main() -> None:
    args = parse_arguments()
    validate_arguments(args)

    data = load_data(args.files)
    if data is None:
        return

    generate_reports(data, args.report)


if __name__ == "__main__":
    main()
