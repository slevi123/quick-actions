from typing import Dict, List, Optional, Tuple, Type

from pydantic import BaseModel

from quick_actions.interface.adapter.launcher.menu_launcher.CopyAgent import CopyAgent
from quick_actions.interface.adapter.launcher.menu_launcher.config.MenuLauncherConfig import MenuLauncherConfig
from quick_actions.interface.ports.LauncherPort import LauncherPort
from quick_actions.config.types.ActionConfig import ActionConfig
from quick_actions.interface.model.MainMenuResult import MainMenuResult

from quick_actions.interface.adapter.launcher.menu_launcher.MenuInvoker import (
    MenuInvoker,
)
from quick_actions.interface.adapter.launcher.menu_launcher.Formatter import Formatter
from quick_actions.utility.functions import find_first


class Launcher(LauncherPort[MenuLauncherConfig]):
    config_class = MenuLauncherConfig

    def __init__(self, adapter_config):
        super().__init__(adapter_config)
        self.menu_invoker = MenuInvoker(self.config)

    def get_config_schema(self):
        return MenuLauncherConfig

    def main_menu(self, actions: Tuple[ActionConfig, ...]) -> Optional[MainMenuResult]:
        formatter = Formatter(self.config)

        action_lookup = {
            formatter.format_action(action): action
            for action in actions
        }
        action_representations = tuple(
            map(formatter.format_action, actions)
        )

        chosen_representation: Optional[str] = self.menu_invoker.execute(
            action_representations
        )

        if chosen_representation is None:
            return None

        prefix_result = self.__search_for_prefix(chosen_representation, actions)
        if prefix_result:
            return prefix_result

        chosen_action = action_lookup.get(chosen_representation)

        if chosen_action is None:
            raise RuntimeError("This should not happen")  # FIXME: handle error

        return MainMenuResult(chosen_action)

    def __search_for_prefix(self, term: str, actions: Tuple[ActionConfig, ...]) -> Optional[MainMenuResult]:
        for action in actions:
            if action.prefix is not None and term.startswith(action.prefix):
                # FIXME: action prefix priorities instead of random
                arg = term.removeprefix(action.prefix)
                return MainMenuResult(action, {"arg": arg})
        return None

    def ask(self, prompt: str) -> Optional[str]:
        return self.menu_invoker.execute(tuple(), prompt)
    
    def copy(self, to_copy: str):
        CopyAgent(self.config).copy(to_copy)

    def show_output(self, output: str) -> Optional[str]:
        lines = output.strip().split("\n")
        return self.menu_invoker.execute(tuple(lines), "output")  # TODO: magic literal

    def show_error(self, title: str, message: str = "") -> bool:
        return False

    def show_warning(self, title: str, message: str = "") -> bool:
        return self.show_error(title, message)
