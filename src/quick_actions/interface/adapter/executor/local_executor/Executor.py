from typing import Callable, Dict

from quick_actions.interface.ports.ExecutorPort import ExecutorPort
from quick_actions.config.types.ActionConfig import ActionConfig
from quick_actions.utility.CommandRunner import CommandRunner


class Executor(ExecutorPort, key_id="local-executor"):
    def execute(
        self, action: ActionConfig, args: Dict[str, str], use_shenanigan: Callable
    ) -> str:
        # use_shenanigan("show")
        envs = {**action.envs, **args}
        command_runner = CommandRunner(
            command=action.exec, cwd=action.parent_dir, envs=envs
        )
        return command_runner.output
