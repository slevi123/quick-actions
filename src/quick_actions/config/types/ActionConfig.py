from pydantic import BaseModel, Field
from pathlib import Path
from typing import List, Dict, Optional, Tuple, Any

from quick_actions.config.types.ActionArgumentConfig import ActionArgumentConfig


class ActionConfig(BaseModel):
    id: str
    label: str
    prefix: Optional[str] = None
    exec: str = ""
    # TODO: maybe create config which represents better the config and create models...
    envs: Dict = Field(default_factory=dict)
    ask_arg: bool | int | Tuple[str] = False
    copy_output: bool = False
    parent_dir: Path

    arguments: List[ActionArgumentConfig] = Field(default_factory=list)
    shenanigen_extra: Dict[str, Any]
    #### persistance: Dict[str, Dict[str, Any]] = Field(default_factory=dict)
    # sleep_before: float | int | None = None
    # search_tags: str | None = None
    # prefix: str | None = None
    # populate_options: str | None = ""
    # show_response: bool = False
    # copy: bool = False

    # use_shell: bool = True
    # capture_output: bool = True
