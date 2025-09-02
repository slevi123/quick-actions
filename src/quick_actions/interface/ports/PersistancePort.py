from abc import ABC, abstractmethod
from typing import Any, TypeVar

from pydantic import BaseModel

from quick_actions.interface.ports.PortBase import EmptySchema, PortBase

ConfigSchema = TypeVar("ConfigSchema", bound=BaseModel)

class PersistancePort(PortBase[ConfigSchema], ABC):
    config_class = EmptySchema

    def load_hook(self):
        """Intended to be called at program start"""
        pass

    def persist_hook(self):
        """Intended to be called everytime a full flush is needed"""
        pass

    def connect(self):
        """Intended to be called at program start"""
        pass

    def close(self):
        """Intended to be called before program exit"""
        pass

    @abstractmethod
    def save(self, key: str, obj: Any) -> None:
        pass

    @abstractmethod
    def get(self, key: str) -> Any:
        pass
