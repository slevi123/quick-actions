from abc import ABC, abstractmethod
from typing import Callable, Optional, Self, Dict
from quick_actions.interface.ports.PortBase import PortBase
from quick_actions.config.types.ActionConfig import ActionConfig


class ExecutorPort(PortBase["ExecutorPort"], ABC, port=True):
    @abstractmethod
    def execute(
        self, action: ActionConfig, args: Dict[str, str], use_shenanigan: Callable
    ) -> str:
        pass
