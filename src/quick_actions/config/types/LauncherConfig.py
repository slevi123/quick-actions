from typing import Optional
from pydantic import BaseModel

from quick_actions import constants


class LauncherConfig(BaseModel):
    launcher_command: str = constants.DEFAULT_LAUNCHER_COMMAND
    copy_command: str = "wl-copy '{text_to_copy}'" # TODO: OS, session based default value
