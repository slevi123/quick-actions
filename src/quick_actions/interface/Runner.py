from typing import List, Callable, Dict

from quick_actions.config.ConfigProvider import config
from quick_actions.config.types.ActionConfig import ActionConfig
from quick_actions.interface import (
    LauncherContainer,
    OrdererContainer,
    ExecutorContainer,
    ShenaniganContainer,
)


class Runner:
    def __init__(self):
        # TODO: launcher resolving
        # idea:
        #   1. CLI argument
        #   2. DEFAULT - from config
        #   3. fallback: first launcher
        self.launcher = LauncherContainer.get_adapter("menu-launcher", default="first")
        self.executor = ExecutorContainer.get_adapter("local-executor", default="first")

    
    def run_id(self, action_id: str
    # , arguments: Dict
    ):
        action = config.actions[action_id]
        # FIXME: handle not found
        self.run(action)

    def run(self, selected_action: str = None):
        actions = config.actions
        use_shenanigan = ShenaniganContainer.dispatch

        if selected_action is None:
            selected_action = self.__main_menu(actions.values())

        args = self.__collect_arguments(selected_action)
        output = self.__execute_action(selected_action, args, use_shenanigan)

        # FIXME: handle optionals

        self.__show_output(output)

    def __main_menu(self, actions: List[ActionConfig]) -> str:
        return self.launcher.main_menu(actions)
        
    def __collect_arguments(self, action: ActionConfig) -> Dict[str, str]:
        match action.ask_arg:
            case bool():
                if action.ask_arg:
                    value = self.launcher.ask("Please Provide Argument") # TODO: magic literal
                    return {"ARG": value}
                else:
                    return {}
            case int():
                return {f"ARG{i}": self.launcher.ask(f"Please Provide {i}-th Argument") for i in range(action.ask_arg)}
            case list():
                return {name: self.launcher.ask(f"Please Provide {name}") for name in range(action.ask_arg)}
            case _:
                # TODO: handle error and log
                raise RuntimeError("Not known use_arg type")

    def __execute_action(self, action: ActionConfig, args:Dict[str, str], use_shenanigan: Callable,):
        # TODO: Choose executor based on:
        # 1. action scope option
        # 2. DEFAULT_EXECUTOR from config
        # 3. fallback: first executor
        return self.executor.execute(action, args, use_shenanigan)

    def __show_output(self, output: str):
        return self.launcher.show_output(output)
