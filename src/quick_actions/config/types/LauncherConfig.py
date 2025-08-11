from pydantic import BaseModel


class Launcher(BaseModel):
    launcher_command: str = constants.DEFAULT_LAUNCHER_COMMAND
