from typing import Callable, Dict, Optional, Tuple

from quick_actions.config.types.ActionConfig import ActionConfig
from quick_actions.interface.container.ContainerBase import ContainerBase
from quick_actions.interface.ports.ArgumentProviderPort import ArgumentProviderPort
from quick_actions.utility.WriteOnceDict import WriteOnceDict


class ArgumentProviderContainer(ContainerBase[ArgumentProviderPort]):
    @classmethod
    def available_arguments(cls) -> Tuple[str, ...]:
        # FIXME: handle conflicts
        argument_names = tuple()
        for implementation in cls.adapters():
            argument_names += implementation.register_arguments()
        return argument_names

    @classmethod
    def collect_arguments(
        cls,
        action: ActionConfig,
        use_shenanigan: Callable,
        args: Optional[Dict[str, str]] = None,
    ) -> WriteOnceDict[str, str]:

        # TODO: refactor this logic
        if args is None:
            args = WriteOnceDict()
        else:
            args = WriteOnceDict(args)

        match action.ask_arg:
            case True:
                to_match = ("ARG",)
            case False:
                return args
            case int() as count:
                to_match: Tuple = tuple(f"ARG_{i}" for i in range(1, count + 1))
            case tuple() as t:
                # TODO: consider using positionals somehow
                # if count := t.find("+positionals"): # TODO: magic literal
                # if not isinstance(count, int):
                #     # TODO: handle error and log
                #     raise RuntimeError("+poisionals inside ask_args must be int")
                # to_match = list(t)
                # to_match.remove("+positionals")
                # for i in range(1, count+1):
                #     to_match.append(i)
                # to_match = tuple(to_match)
                to_match = t
            case _:
                raise RuntimeError(
                    "This should not happen"
                )  # TODO: this should not happen

        for implementation in cls.adapters():
            # FIXME check and call only for registered arguments
            args = implementation.provide(action, to_match, args, use_shenanigan)

        return args
