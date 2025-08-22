from typing import List

from quick_actions.config.types.ActionConfig import ActionConfig
from quick_actions.interface.ports.OrdererPort import OrdererPort


class FrecencyOrderer(OrdererPort):
    def sort(self, actions: List[ActionConfig]) -> List[ActionConfig]:
        return actions
