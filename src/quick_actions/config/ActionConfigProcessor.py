from benedict import benedict
from queue import Queue
from typing import Dict
import typer

from quick_actions import constants


class ActionConfigProcessor:
    def __init__(self):
        self.prefixed_envs = {}
        self.display_prefixes = {}
        self.actions = {}

    def is_action_candidate(self, candidate):
        # print(candidate)
        if (not isinstance(candidate, dict)) or candidate.get("label") is None:
            return False
        if candidate.get(constants.EXEC_PREFIX) == None:
            # TODO: use proper warning log
            print(f"[WARNING]: Action '{candidate["label"]}' has no command")
        return True

    def process_prefix_scope(self, prefix: str, subactions: Dict):
        for prefix_scope_option_candidate in constants.PREFIX_SCOPES:
            if subactions.get(prefix_scope_option_candidate):
                print(prefix_scope_option_candidate)
                match prefix_scope_option_candidate:
                    case "env":
                        self.prefixed_envs[prefix] = subactions[
                            prefix_scope_option_candidate
                        ]
                    case "display_prefix":
                        self.display_prefixes[prefix] = subactions[
                            prefix_scope_option_candidate
                        ]
                del subactions[prefix_scope_option_candidate]

    def concat_display_prefixes(self):
        # concat with display prefixes
        for prefix, dprefix in self.display_prefixes.items():
            for action in self.actions.values():
                if action["id"].startswith(prefix):
                    action["label"] = dprefix + action["label"]

    def load(self, actions: Dict):
        queue = Queue()
        queue.put(("", actions))
        flattened = {}

        # envs = {}
        # display_prefixes = {}
        while not queue.empty():
            # extract env vars
            prefix, subactions = queue.get()
            self.process_prefix_scope(prefix, subactions)

            for name, candidate in subactions.items():
                if prefix:
                    new_prefix = f"{prefix}.{name}"
                else:
                    new_prefix = name
                if self.is_action_candidate(candidate):
                    flattened[new_prefix] = {"id": new_prefix, **candidate}

                elif isinstance(candidate, dict):
                    queue.put((new_prefix, candidate))
                else:
                    # TODO: custom exceptions
                    print("Unkown action")
                    typer.Exit(1)

        self.actions = flattened
        self.concat_display_prefixes()
