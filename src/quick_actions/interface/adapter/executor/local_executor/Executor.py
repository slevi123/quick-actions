from typing import Callable

from quick_actions.interface.ports.ExecutorPort import ExecutorPort
from quick_actions.config.types.ActionConfig import ActionConfig


class Executor(ExecutorPort, key_id="local-executor"):
    def execute(self, action: ActionConfig, run_shenanigan: Callable):
        print(action)
