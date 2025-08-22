from abc import ABC, abstractmethod, abstractclassmethod
from typing import Literal, Tuple, Callable, Any


class ShenaniganPort(ABC):
    SHENANIGEN_PREFIX = "unkown"

    @classmethod
    def prefix_shenanigen_command(cls, command: str) -> str:
        return "-".join((cls.SHENANIGEN_PREFIX, command))

    
    @classmethod
    @abstractmethod
    def register_commands(cls) -> Tuple[str, ...]:
        pass

    @abstractmethod
    def use(self, command: str, use_shenanigan: Callable, *args, **kwargs) -> Any:
        pass

    def post_output_hook(self):
        pass

