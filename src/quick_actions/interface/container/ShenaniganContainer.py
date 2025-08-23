from typing import Callable, Dict, List, Optional, Tuple, Type

from quick_actions.interface.container.ContainerBase import ContainerBase
from quick_actions.interface.ports.ShenaniganPort import ShenaniganPort


class ShenaniganContainer(ContainerBase[ShenaniganPort]):
    PREFIXES: List[str] = []

    @classmethod
    def register_adapter(cls, key_id: str, clazz: Type[ShenaniganPort]):
        if clazz.SHENANIGAN_PREFIX in cls.PREFIXES:
            raise RuntimeError("Duplicate SHENANIGAN_PREFIX! Reach out to shenanigan maintainers to avoid collisions!")
            # FIXME SHENANIGEN_PREFIX collision error
        super().register_adapter(key_id, clazz)
        cls.PREFIXES.append(clazz.SHENANIGAN_PREFIX)

    @classmethod
    def registered_commands(cls) -> Tuple[str]:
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
            print(command, "^^^^", implementation.SHENANIGAN_PREFIX)
            if command.startswith(implementation.SHENANIGAN_PREFIX):
                unprefixed_command = command.removeprefix(implementation.SHENANIGAN_PREFIX + "-")
                if unprefixed_command not in implementation.register_commands():
                    raise RuntimeError(f"Invalid shenanigan command: {command}, not registered by {implementation.SHENANIGAN_PREFIX}") 
                    # FIXME handle unkown shenanigen command

                return implementation.use(unprefixed_command, use_shenanigan, *args, **kwargs)
            
        raise RuntimeError(f"Invalid shenanigan command: {command}, unkown adapter")

    @classmethod
    def post_output(cls, selected_output: Optional[str]):
        for implementation in cls.adapters():
            implementation.post_output_hook(selected_output)