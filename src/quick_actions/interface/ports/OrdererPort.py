from abc import ABC, abstractmethod
from typing import List, Self

from quick_actions.config.types.ActionConfig import ActionConfig
from quick_actions.interface.ports.PortBase import PortBase


class OrdererPort(PortBase["OrdererPort"], ABC, port=True):
    @abstractmethod
    def sort(self, actions: List[ActionConfig]) -> List[ActionConfig]:
        pass
