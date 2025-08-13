from pydantic import BaseModel

from quick_actions import constants


class LauncherConfig(BaseModel):
    launcher_command: str = constants.DEFAULT_LAUNCHER_COMMAND
