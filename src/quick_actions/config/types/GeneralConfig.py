from pydantic import BaseModel, Field
from typing import List

from quick_actions.config.types.FormatConfig import FormatConfig


class GeneralConfig(BaseModel):
    disabled_units: List[str] = Field(default_factory=list)

    # copy_command: str = "wl-copy {text_to_copy}"

    # launcher: LauncherConfig

    format: FormatConfig = Field(default_factory=FormatConfig)

    # persistance_settings: Persistance = None
    # persistance: InitVar[ Dict | None] = None
