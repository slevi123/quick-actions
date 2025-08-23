from typing import Optional
from quick_actions.interface.model.MainMenuResult import MainMenuResult
from quick_actions.interface.ports.StatisticsPort import StatisticsPort


class StatisticsCollector(StatisticsPort):
    def post_menu_hook(self, main_menu_result: Optional[MainMenuResult]):
        print(f"store {main_menu_result}")
