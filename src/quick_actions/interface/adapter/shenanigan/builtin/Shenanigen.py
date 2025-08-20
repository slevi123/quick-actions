from typing import Tuple, Literal, get_args, Callable, Any

from quick_actions.interface.ports.ShenaniganPort import ShenaniganPort
from quick_actions.interface.ports.LauncherPort import LauncherPort

Command = Literal["ask"]


class Shenanigan(ShenaniganPort, key_id="builtin"):
    SHENANIGEN_PREFIX = "builtin"

    @classmethod
    def register_commands(cls) -> Tuple[Command, ...]:
        return get_args(Command)

    def use(self, command: str, use_shenanigan: Callable, *args, **kwargs) -> Any:
        ask_command = self.prefix_shenanigen_command("ask")
        match command:
            case ask_command:
                return LauncherPort.get_configured().ask(*args, **kwargs)
