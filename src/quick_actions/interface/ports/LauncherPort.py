from abc import ABC, abstractmethod
from typing import List, Dict, Optional, Type, Self

from quick_actions.config.types.ActionConfig import ActionConfig
from quick_actions.interface.ports.PortBase import PortBase


class LauncherPort(PortBase["LauncherPort"], ABC, port=True):
    @abstractmethod
    def main_menu(self, actions: List[ActionConfig]) -> Optional[ActionConfig]:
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
        show_error(title, message)
