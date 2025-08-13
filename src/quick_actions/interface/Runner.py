from typing import List

from quick_actions.config.ConfigProvider import config
from quick_actions.config.types.ActionConfig import ActionConfig
from quick_actions.interface import (
    LauncherContainer,
    OrdererContainer,
    ExecutorContainer,
    ShenaniganContainer,
)


class Runner:
    def run(self):
        actions = config.actions
        selected_action = self.__main_menu(actions.values())
        self.__execute_action(selected_action)

    def __main_menu(self, actions: List[ActionConfig]) -> str:
        # TODO: launcher resolving
        # idea:
        #   1. CLI argument
        #   2. DEFAULT - from config
        #   3. fallback: first launcher
        launcher: LauncherPort = LauncherContainer.get_adapter(
            "menu-launcher", default="first"
        )
        return launcher.main_menu(actions)

    def __execute_action(self, action: ActionConfig):
        executor = ExecutorContainer.get_adapter("local-executor", default="first")
        executor.execute(action, None)
