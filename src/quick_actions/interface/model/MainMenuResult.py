from dataclasses import dataclass, field
from typing import Optional, Dict

from quick_actions.config.types.ActionConfig import ActionConfig


@dataclass
class MainMenuResult:
    action: ActionConfig
    args: Dict[str, str] = field(default_factory=dict)
