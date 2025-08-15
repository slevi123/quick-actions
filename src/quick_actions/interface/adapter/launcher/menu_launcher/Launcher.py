from typing import List, Optional

from quick_actions.interface.ports.LauncherPort import LauncherPort
from quick_actions.config.types.ActionConfig import ActionConfig

from quick_actions.interface.adapter.launcher.menu_launcher.MenuInvoker import (
    MenuInvoker,
)
from quick_actions.interface.adapter.launcher.menu_launcher.Formatter import Formatter
from quick_actions.utility.functions import find_first


class Launcher(LauncherPort, key_id="menu-launcher"):
    def __init__(self):
        self.menu_invoker = MenuInvoker()

    def main_menu(self, actions: List[ActionConfig]) -> Optional[ActionConfig]:
        formatter = Formatter()

        action_lookup = {formatter.format_action(action): action for action in actions}
        action_representations = tuple(map(formatter.format_action, actions))

        chosen_representation: Optional[str] = self.menu_invoker.execute(
            action_representations
        )
        chosen_id = action_lookup.get(chosen_representation)

        return chosen_id

    def ask(self, prompt: str) -> Optional[str]:
        return self.menu_invoker.execute([], prompt)

    def show_output(self, output: str) -> Optional[str]:
        lines = output.strip().split("\n")
        return self.menu_invoker.execute(lines, "output") # TODO: magic literal 

    def show_error(self, title: str, message: str = "") -> bool:
        pass

    def show_warning(self, title: str, message: str = "") -> bool:
        show_error(title, message)
