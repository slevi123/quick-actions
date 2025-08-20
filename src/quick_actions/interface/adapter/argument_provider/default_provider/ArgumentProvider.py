from typing import Callable, Dict, Tuple

from quick_actions.config.types.ActionConfig import ActionConfig
from quick_actions.interface.ports.ArgumentProviderPort import ArgumentProviderPort


class ArgumentProvider(ArgumentProviderPort, key_id="default-argument-provider"):
    def register_arguments(self) -> Tuple[str, ...]:
        return ("ARG", "ARG_*")

    def provide(
        self,
        action: ActionConfig,
        to_match: Tuple[str, ...],
        args: Dict[str, str],
        use_shenanigan: Callable,
    ) -> Dict[str, str]:

        if ("ARG" in to_match) and ("ARG" not in args.keys()):
            args["ARG"] = use_shenanigan("builtin-ask", "Please Provide Argument")
        for key in to_match:
            if key.startswith("ARG_") and key not in args.keys():
                suffix = key.removeprefix("ARG_")
                # TODO: consider matching more strictly (ensure digits after ARG_)
                args[key] = use_shenanigan(
                    f"builtin-ask", "Please Provide {suffix}-th Argument"
                )

        return args
