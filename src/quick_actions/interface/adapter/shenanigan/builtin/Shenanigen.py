from typing import Tuple, Literal, get_args, Callable, Any

from quick_actions.interface.container.LauncherContainer import LauncherContainer
from quick_actions.interface.container.PersistanceContainer import PersistanceContainer
from quick_actions.interface.ports.ShenaniganPort import ShenaniganPort

Command = Literal["ask", "save", "load"]


class Shenanigan(ShenaniganPort):
    SHENANIGAN_PREFIX = "builtin"

    @classmethod
    def register_commands(cls) -> Tuple[Command, ...]:
        return get_args(Command)

    def use(self, command: str, use_shenanigan: Callable, *args, **kwargs) -> Any:
        match command:
            case "ask":
                return LauncherContainer.get_configured().ask(*args, **kwargs)
            case "save":
                return PersistanceContainer.get_configured().save(*args, **kwargs)
            case "get":
                return PersistanceContainer.get_configured().get(*args, **kwargs)
            case _:
                raise RuntimeError(
                    f"Command {command} not found!"
                )  # FIXME: handle not found shenanigan command
