from abc import ABC, abstractmethod
from typing import List, Dict, Optional, Tuple, Type, Self, TypeVar

from pydantic import BaseModel

from quick_actions.config.types.ActionConfig import ActionConfig
from quick_actions.interface.model.MainMenuResult import MainMenuResult
from quick_actions.interface.ports.PortBase import EmptySchema, PortBase


ConfigSchema = TypeVar("ConfigSchema", bound=BaseModel)

class LauncherPort(PortBase[ConfigSchema], ABC):
    config_class = EmptySchema

    @abstractmethod
    def main_menu(self, actions: Tuple[ActionConfig, ...]) -> Optional[MainMenuResult]:
        # TODO: consider if action should be provided as parameter or config as init param
        pass

    @abstractmethod
    def ask(self, prompt: str) -> Optional[str]:
        pass

    @abstractmethod
    def show_output(self, output: str) -> Optional[str]:
        pass

    @abstractmethod
    def copy(self, to_copy: str):
        pass

    @abstractmethod
    def show_error(self, title: str, message: str = "") -> bool:
        pass

    def show_warning(self, title: str, message: str = "") -> bool:
        return self.show_error(title, message)
