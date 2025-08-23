from typing import List, Optional

from quick_actions.interface.adapter.launcher.menu_launcher.CopyAgent import CopyAgent
from quick_actions.interface.ports.LauncherPort import LauncherPort
from quick_actions.config.types.ActionConfig import ActionConfig
from quick_actions.interface.model.MainMenuResult import MainMenuResult

from quick_actions.interface.adapter.launcher.menu_launcher.MenuInvoker import (
    MenuInvoker,
)
from quick_actions.interface.adapter.launcher.menu_launcher.Formatter import Formatter
from quick_actions.config.ConfigProvider import config
from quick_actions.utility.functions import find_first


class Launcher(LauncherPort):
    def __init__(self):
        self.menu_invoker = MenuInvoker()

    def main_menu(self) -> Optional[MainMenuResult]:
        formatter = Formatter()

        action_lookup = {
            formatter.format_action(action): action
            for action in config.actions.values()
        }
        action_representations = tuple(
            map(formatter.format_action, config.actions.values())
        )

        chosen_representation: Optional[str] = self.menu_invoker.execute(
            action_representations
        )

        if chosen_representation is None:
            return None

        prefix_result = self.__search_for_prefix(chosen_representation)
        if prefix_result:
            return prefix_result

        chosen_action = action_lookup.get(chosen_representation)

        if chosen_action is None:
            raise RuntimeError("This should not happen")  # FIXME: handle error

        return MainMenuResult(chosen_action)

    def __search_for_prefix(self, term: str) -> Optional[MainMenuResult]:
        for action in config.actions.values():
            if action.prefix is not None and term.startswith(action.prefix):
                # FIXME: action prefix priorities instead of random
                arg = term.removeprefix(action.prefix)
                return MainMenuResult(action, {"arg": arg})
        return None

    def ask(self, prompt: str) -> Optional[str]:
        return self.menu_invoker.execute(tuple(), prompt)
    
    def copy(self, to_copy: str):
        CopyAgent().copy(to_copy)

    def show_output(self, output: str) -> Optional[str]:
        lines = output.strip().split("\n")
        return self.menu_invoker.execute(tuple(lines), "output")  # TODO: magic literal

    def show_error(self, title: str, message: str = "") -> bool:
        return False

    def show_warning(self, title: str, message: str = "") -> bool:
        return self.show_error(title, message)
