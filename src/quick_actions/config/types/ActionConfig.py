from pydantic import BaseModel
from pathlib import Path


class ActionConfig(BaseModel):
    id: str
    label: str
    exec: str = ""
    parent_dir: Path
    # sleep_before: float | int | None = None
    # search_tags: str | None = None
    # prefix: str | None = None
    # populate_options: str | None = ""
    # show_response: bool = False
    # copy: bool = False

    # use_shell: bool = True
    # capture_output: bool = True
