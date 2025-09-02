from pydantic import BaseModel, Field

from quick_actions.interface.adapter.launcher.menu_launcher.config.FormatConfig import FormatConfig


class MenuLauncherConfig(BaseModel):
    format: FormatConfig = Field(default_factory=FormatConfig)

    copy_command: str = "wl-copy {text_to_copy}"
    launcher_command: str