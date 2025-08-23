from abc import ABCMeta
from typing import Dict, Generic, Iterator, Optional, Type, TypeVar


T = TypeVar("T")


class ContainerMeta(ABCMeta):
    def __new__(cls, name: str, bases: tuple, dct: dict) -> Type:
        dct["_first_adapter_"] = None
        dct["__port_registry__"] = {}
        dct["__configured_adapter__"] = None

        new_cls = super().__new__(cls, name, bases, dct)

        return new_cls


class ContainerBase(Generic[T], metaclass=ContainerMeta):
    _first_adapter_: Optional[str]
    __port_registry__: Dict[str, T]
    __configured_adapter__: Optional[T]

    @classmethod
    def register_adapter(cls, key_id: str, clazz: Type[T]):
        if cls.__port_registry__.get(key_id) is not None:
            raise RuntimeError(f"Duplicate key id! {key_id}") # FIXME: handle duplicate key_id
        
        if cls._first_adapter_ is None:
            cls._first_adapter_ = key_id
            # FIXME: maybe avoid eager initializtion,
            #   for example, if only one executor will be run, consider daemon and caching.
        cls.__port_registry__[key_id] = clazz()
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
