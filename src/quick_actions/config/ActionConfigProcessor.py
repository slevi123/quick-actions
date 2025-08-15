from benedict import benedict
from queue import Queue
from typing import Dict
import typer

from quick_actions.constants import PREFIX_SCOPES, EXEC_PREFIX
from quick_actions.config.types.ActionConfig import ActionConfig


ACTION_SCOPES = ActionConfig.model_fields.keys()


class ActionConfigProcessor:
    def __init__(self):
        self.prefixed_envs = {}
        self.display_prefixes = {}

        # FIXME:: check id collisions
        self.actions = {}

    @classmethod
    def is_action_candidate(cls, candidate):
        # print(candidate)
        if (not isinstance(candidate, dict)) or candidate.get("label") is None:
            return False
        # if candidate.get(EXEC_PREFIX) == None:
        # TODO: use proper warning log elsewhere
        # print(f"[WARNING]: Action '{candidate["label"]}' has no command")
        return True
    
    def process_prefix_scope(self, prefix: str, subactions: Dict):
        for prefix_scope_option_candidate in PREFIX_SCOPES:
            if subactions.get(prefix_scope_option_candidate):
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


    def repush_not_action_scope(self, queue: Queue, prefix, subactions: Dict):
        for nested_action_candidate_key, action_candidate in subactions.items():
            if nested_action_candidate_key not in (
                *PREFIX_SCOPES,
                *ACTION_SCOPES,
            ):
                new_prefix = f"{prefix}.{nested_action_candidate_key}"
                queue.put((new_prefix, action_candidate))
    
    def collect_envs(self):
        for action in self.actions.values():
            print(self.prefixed_envs, "......")
            for prefix, envs in self.prefixed_envs.items():
                if action["id"].startswith(prefix):
                    # FIXME: this could be a big problem in future
                    action["envs"] = envs
                    # action["envs"] = {**action["envs"], **envs}

    def load(self, actions: Dict):
        queue = Queue()
        for prefix, action_candidate in actions.items():
            queue.put((prefix, action_candidate))
        flattened = {}

        while not queue.empty():
            prefix, subactions = queue.get()

            self.process_prefix_scope(prefix, subactions)
            self.repush_not_action_scope(queue, prefix, subactions)

            for name, candidate in subactions.items():
                new_prefix = f"{prefix}.{name}" if prefix else name

                if self.is_action_candidate(candidate):
                    flattened[new_prefix] = {"id": new_prefix, **candidate}

                elif isinstance(candidate, dict):
                    queue.put((new_prefix, candidate))
                elif name not in ACTION_SCOPES:
                    # FIXME: handle unkown options at leafs
                    print(f"Unkown option: {prefix}:{name} with value: {candidate}-.-")
                    typer.Exit(1)

        self.actions = flattened
        self.concat_display_prefixes()
        self.collect_envs()
