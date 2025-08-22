from typing import Tuple, Literal, get_args, Callable, Any

from quick_actions.interface.ports.ShenaniganPort import ShenaniganPort
from quick_actions.interface.ports.LauncherPort import LauncherPort

Command = Literal["ask", "save", "load"]


class Shenanigan(ShenaniganPort, key_id="builtin"):
    SHENANIGEN_PREFIX = "builtin"

    @classmethod
    def register_commands(cls) -> Tuple[Command, ...]:
        return get_args(Command)

    def use(self, command: str, use_shenanigan: Callable, *args, **kwargs) -> Any:
        command.removeprefix(self.SHENANIGEN_PREFIX)
        
        match command:
            case "ask":
                return LauncherPort.get_configured().ask(*args, **kwargs)
            case "save":
                return
            case "load": 
                return