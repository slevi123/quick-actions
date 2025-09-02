from typing import List, Callable, Dict, Optional, Tuple

from quick_actions.config.ConfigProvider import config
from quick_actions.config.types.ActionConfig import ActionConfig
from quick_actions.interface.container.PersistanceContainer import PersistanceContainer
from quick_actions.interface.container.StatisticsContainer import StatisticsContainer
from quick_actions.interface.model.MainMenuResult import MainMenuResult
from quick_actions.interface import (
    LauncherContainer,
    # OrdererContainer,
    ExecutorContainer,
    ShenaniganContainer,
    ArgumentProviderContainer,
)


class Runner:
    def __init__(self):
        self.launcher = LauncherContainer.get_configured()
        self.executor = ExecutorContainer.get_configured()

    def __enter__(self):
        print("entered")
        PersistanceContainer.init()
        return self

    def __exit__(self, type, value, traceback):
        print("exited")
        PersistanceContainer.close()


    def run_id(
        self,
        action_id: str,
        # , arguments: Dict
    ):
        action = config.actions[action_id]
        # FIXME: handle not found
        self.run(action)

    def run(
        self,
        selected_action: Optional[ActionConfig] = None,
        args: Optional[Dict[str, str]] = None,
    ):
        actions = config.actions
        use_shenanigan = ShenaniganContainer.dispatch

        if args is None:
            args = {}

        if selected_action is None:
            main_menu_result = self.__main_menu(tuple(config.actions.values()))
            StatisticsContainer.post_menu(main_menu_result)
            if main_menu_result is None:
                print("User cancelled in menu")  # TODO: handle user cancel
                return 1
            selected_action = main_menu_result.action
            args = args | main_menu_result.args

        args = self.__collect_arguments(selected_action, args, use_shenanigan)

        output = self.__execute_action(selected_action, args, use_shenanigan)

        # FIXME: handle typing.Optional returns

        selected_output = self.__show_output(output)
        ShenaniganContainer.post_output(selected_output)
        if selected_output is not None and selected_action.copy:
            self.launcher.copy(selected_output)


    def __main_menu(self, actions: Tuple[ActionConfig, ...]) -> Optional[MainMenuResult]:
        return self.launcher.main_menu(actions)

    def __collect_arguments(
        self, action: ActionConfig, args: Dict[str, str], use_shenanigan: Callable
    ):
        return ArgumentProviderContainer.collect_arguments(action, use_shenanigan, args)

    def __execute_action(
        self,
        action: ActionConfig,
        args: Dict[str, str],
        use_shenanigan: Callable,
    ):
        # TODO: Choose executor based on:
        # 1. action scope option
        # 2. DEFAULT_EXECUTOR from config
        # 3. fallback: first executor
        return self.executor.execute(action, args, use_shenanigan)

    def __show_output(self, output: str) -> Optional[str]:
        return self.launcher.show_output(output)
