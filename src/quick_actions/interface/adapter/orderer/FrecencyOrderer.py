from typing import List

from quick_actions.config.types.ActionConfig import ActionConfig


class FrecencyOrderer:
    def sort(self, actions: List[ActionConfig]) -> List[ActionConfig]:
        return actions