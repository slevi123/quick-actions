from abc import ABC, abstractmethod
from typing import Dict, Any

from quick_actions.config.types.ActionConfig import ActionConfig


class StatisticsPort(ABC):
    @abstractmethod
    def handle(self, event, event_details: Dict[str, Any]):
        pass
