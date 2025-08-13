from typing import Callable

from quick_actions.interface.ports.ExecutorPort import ExecutorPort
from quick_actions.config.types.ActionConfig import ActionConfig
from quick_actions.utility.CommandRunner import CommandRunner


class Executor(ExecutorPort, key_id="local-executor"):
    def execute(self, action: ActionConfig, run_shenanigan: Callable):
        command_runner = CommandRunner(command=action.exec, cwd=action.parent_dir)
