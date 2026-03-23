from abc import ABC, abstractmethod


class BaseReport(ABC):

    @abstractmethod
    def generate(self, data: dict[str, list[dict[str, str]]]) -> list[dict]:
        pass
