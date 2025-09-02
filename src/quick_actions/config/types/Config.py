from pydantic import BaseModel, Field
from typing import Any, List, Dict

from quick_actions.config.types.GeneralConfig import GeneralConfig
from quick_actions.config.types.ActionConfig import ActionConfig


class MainConfig(BaseModel, extra="forbid"):
    general: GeneralConfig = Field(default_factory=GeneralConfig)
    actions: Dict[str, ActionConfig] = Field(default_factory=dict)
    # persistance: Dict[str, Dict[str, Any]] = Field(default_factory=dict)
    persistance: Dict[str, Any] = Field(default_factory=dict)
    launcher: Dict[str, Any] = Field(default_factory=dict)
    executor: Dict[str, Any] = Field(default_factory=dict)
