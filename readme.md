# CSV Analyzer

Инструмент для анализа CSV-файлов и генерации отчетов.

## Установка

### 1. Клонируйте репозиторий:
```bash
git clone https://github.com/BoevoyEzhik/csv_analyzer
cd csv_analyzer
```

### 2. Создайте и активируйте виртуальное окружение:

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows
```

### 3 Установите зависимости:

```bash
pip install -r requirements.txt
```

## Использование

```bash
python -m src.main --files <csv-файлы> --report <тип-отчета>
```


### Аргументы

- **`--files`** (обязательный) — один или несколько CSV-файлов для обработки     
    Пример: `--files data1.csv data2.csv`

- **`--report`** (обязательный) — один или несколько типов отчетов для генерации    
    Пример: `--report median-coffee revenue expenses` 


### Доступные отчеты

| Отчет | Описание |
|:---------|:---------|
| `median-coffee` | Медианные значения расходов на кофе по студентам

### Базовый запуск

```bash
python -m main --files math.csv physics.csv programming.csv --report median-coffee
````

## Структура CSV

```csv
tudent,date,coffee_spent,sleep_hours,study_hours,mood,exam
Алексей Смирнов,2024-06-06,480,4.0,13,устал,Физика
Дарья Петрова,2024-06-06,280,6.5,7,норм,Физика
Иван Кузнецов,2024-06-13,820,1.0,22,легенда,Программирование
```

## Разработка

### Установка dev-зависимостей

```bash
pip install -r requirements-dev.txt
```

### Запуск тестов

```bash
pip pytest tests/
```

### Запуск тестов с coverage

```bash
pytest tests/ --cov=src --cov-report=term-missing
```

### Добавление новых отчетов

#### 1 Создайте класс отчета в папке src/reports/

```python
# src/reports/new_report.py
from src.reports.base import BaseReport


class NewReport(BaseReport):
    def generate(self, data: dict[str, list[dict[str, str]]]) -> list[dict]:
        result = []
        # Ваша логика обработки данных
        return result
```

#### 2 Добавьте новый отчет в src/reports/__init__.py

```python
from .base import BaseReport
from .median_coffe import MedianCoffeReport
from .new_report import NewReport  # Добавьте импорт


REPORTS = {
    "median-coffee": MedianCoffeReport,
    "new-report": NewReport,  # Добавьте регистрацию
}


def create_report(name: str) -> BaseReport:
    report_class = REPORTS.get(name)
    if not report_class:
        available = ", ".join(REPORTS.keys())
        raise ValueError(f"Неизвестный отчёт '{name}'. Доступны: {available}")
    return report_class()


def list_reports() -> list[str]:
    return list(REPORTS.keys())
```

#### 3. Отчет готов к использованию

```bash
python python -m main --files math.csv physics.csv programming.csv --report new-report
```
