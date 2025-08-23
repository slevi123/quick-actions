from typing import Any, Dict, Optional
from quick_actions.config.types.ActionConfig import ActionConfig
from quick_actions.interface.container.ContainerBase import ContainerBase
from quick_actions.interface.model.MainMenuResult import MainMenuResult
from quick_actions.interface.ports.StatisticsPort import StatisticsPort


class StatisticsContainer(ContainerBase[StatisticsPort]):
    # @classmethod
    # def __register_event(cls, event: str, event_details: Dict[str, Any]):
    #     for implementation in cls.adapters():
    #         implementation.handle(event, event_details)

    # @classmethod
    # def register_selected_action(cls, action: ActionConfig):
    #     cls.__register_event("ACTION_SELECTED", {"action": action})

    # @classmethod
    # def register_provided_argument(
    #     cls, action, argument_name: str, argument_value: str
    # ):
    #     cls.__register_event(
    #         "ARGUMENT_PROVIDED",
    #         {
    #             "action": action,
    #             "argument_name": argument_name,
    #             "argument_value": argument_value,
    #         },
    #     )

    @classmethod
    def post_menu(cls, main_menu_result: Optional[MainMenuResult]):
        for implementation in cls.adapters():
            implementation.post_menu_hook(main_menu_result)

    # @classmethod
    # def register_command_run(
    #     cls,
    #     output,
    # ):
    #     cls.__register_event("COMMAND_RUN", {})  # FIXME: work out the parameters
