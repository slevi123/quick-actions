from abc import ABC
from typing import Any, ClassVar, Dict, Generic, Optional, Type, TypeVar

from pydantic import BaseModel


class EmptySchema(BaseModel):
    pass

ConfigClass = TypeVar("ConfigClass", bound=BaseModel, default=EmptySchema)


class PortBase(Generic[ConfigClass], ABC):
    config_class: ClassVar

    def __init__(self, adapter_config: Dict[str, Any]) -> None:
        print(self.config_class, self.__class__.__name__)
        self.__config__: ConfigClass = self.config_class(**adapter_config)

    def get_config_schema(self) -> Optional[Type[ConfigClass]]:
        return None
    
    @property
    def config(self) -> ConfigClass:
        if self.__config__ is None:
            return EmptySchema # type: ignore   # FIXME: resolve this type 
        else:
            return self.__config__

    @config.setter
    def set_config(self, config):
        self.__config__ = config
