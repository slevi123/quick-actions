from abc import ABC, abstractmethod
from typing import Dict, Any, Optional

from quick_actions.config.types.ActionConfig import ActionConfig
from quick_actions.interface.model.MainMenuResult import MainMenuResult
from quick_actions.interface.ports.PortBase import PortBase


class StatisticsPort(PortBase, ABC):
    # @abstractmethod
    # def handle(self, event, event_details: Dict[str, Any]):
    #     pass

    @abstractmethod
    def post_menu_hook(self, main_menu_result: Optional[MainMenuResult]):
        pass

