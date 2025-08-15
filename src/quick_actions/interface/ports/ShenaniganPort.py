from abc import ABC, abstractmethod, abstractclassmethod
from typing import Literal, Tuple, Callable

from quick_actions.interface.ports.PortBase import PortBase


class ShenaniganPort(PortBase["ShenaniganPort"], ABC, port=True):
    
    @classmethod
    def prefix_shenanigen_command(cls, command: str):
        return "-".join((cls.SHENANIGEN_PREFIX, command))   
    
    @classmethod
    def registered_commands(cls):
        commands = tuple()
        for implementation in cls.adapters():
            prefixed_commands = tuple(map(implementation.prefix_shenanigen_command, implementation.register_commands()))
            commands += prefixed_commands

        return commands

    @classmethod
    def dispatch(cls, command: str, args = None, kwargs = None):
        use_shenanigan = cls.dispatch
        for implementation in cls.adapters():
            # FIXME: return the first matching
            return implementation.use(command, use_shenanigan, args, kwargs)

    @abstractclassmethod
    def register_commands(self) -> Tuple[str]:
        pass

    @abstractmethod
    def use(self, command: str, use_shenanigan: Callable, args = None, kwargs = None):
        pass
