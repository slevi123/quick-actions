from abc import ABC, abstractmethod
from typing import Literal, Optional, Tuple, Callable, Any

from quick_actions.interface.model.MainMenuResult import MainMenuResult
from quick_actions.interface.ports.PortBase import PortBase


class ShenaniganPort(PortBase, ABC):
    SHENANIGAN_PREFIX = "unkown"

    @classmethod
    def prefix_shenanigen_command(cls, command: str) -> str:
        return "-".join((cls.SHENANIGAN_PREFIX, command))

    @classmethod
    @abstractmethod
    def register_commands(cls) -> Tuple[str, ...]:
        pass

    @abstractmethod
    def use(self, command: str, use_shenanigan: Callable, *args, **kwargs) -> Any:
        pass

    # def post_menu_hook(self, main_menu_result: Optional[MainMenuResult]):
    #     pass

    def post_output_hook(self, selected_output: Optional[str]):
        pass
