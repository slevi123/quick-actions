from pydantic import BaseModel, Field
from typing import List

from quick_actions.config.types.FormatConfig import FormatConfig
from quick_actions.config.types.LauncherConfig import LauncherConfig


class GeneralConfig(BaseModel):
    disabled_units: List[str] = Field(default_factory=list)

    # copy_command: str = "wl-copy {text_to_copy}"

    # launcher: LauncherConfig

    format: FormatConfig = Field(default_factory=FormatConfig)
    launcher: LauncherConfig = Field(default_factory=LauncherConfig)

    default_launcher: str = "menu-launcher"
    default_executor: str = "local-executor"

    # persistance_settings: Persistance = None
    # persistance: InitVar[ Dict | None] = None
