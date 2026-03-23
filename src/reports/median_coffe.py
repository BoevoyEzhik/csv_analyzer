import statistics

from src.reports.base import BaseReport


class MedianCoffeReport(BaseReport):
    def generate(
        self, data: dict[str, list[dict[str, str]]]
    ) -> list[dict[str, str | float]]:

        result: list[dict[str, str | float]] = []

        for student, records in data.items():
            coffee_prices = sorted(int(item["coffee_spent"]) for item in records)

            result.append(
                {
                    "student": student,
                    "median-coffee": statistics.median(coffee_prices),
                }
            )

        result.sort(key=lambda x: x["median-coffee"], reverse=True)

        return result
