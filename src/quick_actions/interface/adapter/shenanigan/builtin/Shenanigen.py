from typing import Tuple, Literal, get_args, Callable

from quick_actions.interface.ports.ShenaniganPort import ShenaniganPort

Commands = Literal["a", "b"]

class Shenanigan(ShenaniganPort, key_id = "builtin"):
    SHENANIGEN_PREFIX = "builtin"

    @classmethod
    def register_commands(self) -> Commands:
        return get_args(Commands)

    def use(self, command: str, use_shenanigan: Callable, args = None, kwargs = None):
        print(command, "shen")

