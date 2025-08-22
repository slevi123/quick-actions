from pydantic import BaseModel, Field
from typing import Optional, List


class ActionArgumentConfig(BaseModel):
    prompt: Optional[str] = None
    options_command: Optional[str] = None
    provider: str = "default"
    store_frecency: bool = True
    options: List = Field(default_factory=list)
    allow_any: bool = True
