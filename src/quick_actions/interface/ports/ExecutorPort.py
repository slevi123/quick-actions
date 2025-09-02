from abc import ABC, abstractmethod
from typing import Callable, Optional, Self, Dict
from quick_actions.config.types.ActionConfig import ActionConfig
from quick_actions.interface.ports.PortBase import EmptySchema, PortBase


class ExecutorPort(PortBase[EmptySchema], ABC):
    config_class = EmptySchema

    @abstractmethod
    def execute(
        self, action: ActionConfig, args: Dict[str, str], use_shenanigan: Callable
    ) -> str:
        pass
