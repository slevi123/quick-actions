from abc import ABC, abstractmethod
from typing import List, Dict, Optional, Type, Self

from quick_actions.config.types.ActionConfig import ActionConfig
from quick_actions.interface.ports.PortBase import PortBase
from quick_actions.interface.model.MainMenuResult import MainMenuResult


class LauncherPort(PortBase["LauncherPort"], ABC, port=True):
    @abstractmethod
    def main_menu(self) -> Optional[MainMenuResult]:
        # TODO: consider if action should be provided as parameter or config as init param
        pass

    @abstractmethod
    def ask(self, prompt: str) -> Optional[str]:
        pass

    @abstractmethod
    def show_output(self, output: str) -> Optional[str]:
        pass

    @abstractmethod
    def show_error(self, title: str, message: str = "") -> bool:
        pass

    def show_warning(self, title: str, message: str = "") -> bool:
        return self.show_error(title, message)
