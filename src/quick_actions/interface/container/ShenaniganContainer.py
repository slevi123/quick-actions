from typing import Callable, Dict, Optional, Tuple

from quick_actions.interface.container.ContainerBase import ContainerBase
from quick_actions.interface.ports.ShenaniganPort import ShenaniganPort


class ShenaniganContainer(ContainerBase[ShenaniganPort]):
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
