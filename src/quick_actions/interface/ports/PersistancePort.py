from abc import ABC, abstractmethod
from typing import Any


class PersistancePort(ABC):
    @abstractmethod
    def flush_whole_store(self):
        pass

    @abstractmethod
    def load_whole_store(self):
        pass

    @abstractmethod
    def save(self, key: str, obj: Any) -> None:
        pass

    @abstractmethod
    def load(self, key: str) -> Any:
        pass
