from abc import ABCMeta
from typing import Any, Dict, Generic, Iterator, Optional, Type, TypeVar

from quick_actions.interface.ports.PortBase import PortBase


T = TypeVar("T", bound=PortBase)


class ContainerMeta(ABCMeta):
    def __new__(cls, name: str, bases: tuple, dct: dict) -> Type:
        dct["_first_adapter_"] = None
        dct["__port_registry__"] = {}
        dct["__configured_adapter__"] = None
        dct["__adapter_clazzes__"] = {}

        new_cls = super().__new__(cls, name, bases, dct)

        return new_cls


class ContainerBase(Generic[T], metaclass=ContainerMeta):
    __adapter_clazzes__: Dict[str, Type[T]]
    __port_registry__: Dict[str, T]
    
    _first_adapter_: Optional[str]
    __configured_adapter__: Optional[T]

    @classmethod
    def register_adapter(cls, key_id: str, clazz: Type[T]):
        if cls.__port_registry__.get(key_id) is not None:
            raise RuntimeError(f"Duplicate key id! {key_id}") # FIXME: handle duplicate key_id
        
        if cls._first_adapter_ is None:
            cls._first_adapter_ = key_id
            # FIXME: maybe avoid eager initializtion,
            #   for example, if only one executor will be run, consider daemon and caching.
        cls.__adapter_clazzes__[key_id] = clazz
        print(f"Registered {key_id} -> {cls.__name__}")

    @classmethod
    def get_adapter(
        cls, key_id: str, default_strategy: Optional[str] = None
    ) -> Optional[T]:
        if len(cls.__port_registry__) == 0:
            # TODO: handle & log
            raise RuntimeError("No Registered Implementor")

        default_impl_key = None
        match default_strategy:
            case "first":
                if cls._first_adapter_ is None:
                    raise RuntimeError(
                        "Please register adapters first!"
                    )  # TODO: handle error
                default_impl_key = cls.__port_registry__.get(cls._first_adapter_)

        implementation_clazz = cls.__port_registry__.get(key_id, default_impl_key)
        return implementation_clazz

    @classmethod
    def get_configured(cls) -> T:
        if cls.__configured_adapter__ is None:
            raise RuntimeError("No Adapter configured")  # TODO: handle error
        return cls.__configured_adapter__

    @classmethod
    def set_configured_adapter(cls, key_id: str, default: Optional[str] = None):
        cls.__configured_adapter__ = cls.get_adapter(key_id, default)

    @classmethod
    def adapters(cls) -> Iterator[T]:
        # FIXME: make sure no collision in commands
        return iter(cls.__port_registry__.values())

    @classmethod
    def init_with_conf(cls, port_conf_dict: Dict[str, Dict[str, Any]]):
        conf_models = {}

        for key, adapter_clazz in cls.__adapter_clazzes__.items():
            adapter_config = port_conf_dict.get(key)
            if adapter_config is not None:
                del port_conf_dict[key]
            else:
                adapter_config = {}

            cls.__port_registry__[key] = adapter_clazz(adapter_config)
            conf_models[key] = cls.__port_registry__[key].config

        print(cls.__port_registry__, cls.__adapter_clazzes__)


        if len(port_conf_dict) == 1:
            key = list(port_conf_dict.keys())[0]
            raise RuntimeError(f"Implementation doesnt exist with key: {key} in {cls.__name__}") # FIXME
        elif len(port_conf_dict) != 0:
            keys = ", ".join(port_conf_dict.keys())
            raise RuntimeError(f"Implementations do not exist with keys: {keys} in {cls.__name__}") # FIXME



        # for key, value in port_conf_dict.items():
        #     implementation = cls.__port_registry__.get(key)
        #     if implementation is None:
        #         raise RuntimeError(f"Implementation doesnt exists with key: {key} in {cls.__name__}") # FIXME
            
        #     schema = implementation.get_config_schema() 
        #     if schema is None:
        #         raise RuntimeError(f"Implementation {key} in {cls.__name__} doesnt expose config values")
            
        #     config = schema(**value)
        #     implementation.__class__.__config__ = config
        #     conf_models[key] = config

        return conf_models
