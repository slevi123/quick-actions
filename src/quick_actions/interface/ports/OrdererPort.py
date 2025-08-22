from abc import ABC, abstractmethod
from typing import List, Self

from quick_actions.config.types.ActionConfig import ActionConfig


class OrdererPort(ABC):
    @abstractmethod
    def sort(self, actions: List[ActionConfig]) -> List[ActionConfig]:
        pass
