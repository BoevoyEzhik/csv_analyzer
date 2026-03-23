import csv
from collections import defaultdict
from typing import DefaultDict, Iterator


class DataAggregator:
    def __init__(self):
        self._data: DefaultDict[str, list[dict[str, str]]] = defaultdict(list)

    def read_all_files(self, file_paths: list[str]):
        for file_path in file_paths:
            try:
                self._read_single_file(file_path)
            except FileNotFoundError:
                raise FileNotFoundError(f"Файл не найден: {file_path}")
            except Exception as e:
                raise ValueError(f"Ошибка при чтении файла {file_path}: {e}")

    def _read_single_file(self, file_path: str) -> None:
        with open(file_path, "r", encoding="utf-8") as f:
            reader: Iterator[dict[str, str]] = csv.DictReader(f)

            for row in reader:
                student = row.pop("student")
                self._data[student].append(row)

    def get_data(self) -> dict[str, list[dict[str, str]]]:
        return dict(self._data)
