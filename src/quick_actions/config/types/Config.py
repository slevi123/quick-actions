from pydantic import BaseModel, Field
from typing import List, Dict

from quick_actions.config.types.GeneralConfig import GeneralConfig
from quick_actions.config.types.ActionConfig import ActionConfig


class MainConfig(BaseModel, extra="forbid"):
    general: GeneralConfig = Field(default_factory=GeneralConfig)
    actions: Dict[str, ActionConfig] = Field(default_factory=dict)
