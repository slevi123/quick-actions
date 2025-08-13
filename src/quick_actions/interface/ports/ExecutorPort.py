from abc import ABC, abstractmethod
from typing import Callable, Optional, Self
from quick_actions.interface.ports.PortBase import PortBase
from quick_actions.config.types.ActionConfig import ActionConfig


class ExecutorPort(PortBase, ABC, port=True):
    @abstractmethod
    def execute(action: ActionConfig, run_shenanigan: Callable):
        pass
