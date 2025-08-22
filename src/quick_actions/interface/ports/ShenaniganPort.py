from abc import ABC, abstractmethod, abstractclassmethod
from typing import Literal, Tuple, Callable, Any

from quick_actions.interface.ports.PortBase import PortBase


class ShenaniganPort(PortBase["ShenaniganPort"], ABC, port=True):
    SHENANIGEN_PREFIX = "unkown"

    @classmethod
    def prefix_shenanigen_command(cls, command: str) -> str:
        return "-".join((cls.SHENANIGEN_PREFIX, command))

    @classmethod
    def registered_commands(cls) -> Tuple[str]:
        # FIXME: handle conflicts
        commands = tuple()
        for implementation in cls.adapters():
            prefixed_commands = tuple(
                map(
                    implementation.prefix_shenanigen_command,
                    implementation.register_commands(),
                )
            )
            commands += prefixed_commands

        return commands

    @classmethod
    def dispatch(cls, command: str, *args, **kwargs):
        use_shenanigan = cls.dispatch
        for implementation in cls.adapters():
            # FIXME: return the first matching
            return implementation.use(command, use_shenanigan, *args, **kwargs)

    @classmethod
    @abstractmethod
    def register_commands(cls) -> Tuple[str, ...]:
        pass

    @abstractmethod
    def use(self, command: str, use_shenanigan: Callable, *args, **kwargs) -> Any:
        pass

    def post_output_hook(self):
        pass

    