from abc import ABCMeta
from typing import Self, Optional, Type, TypeVar, ClassVar, Generic, Iterator, Dict


T = TypeVar("T", bound="PortBase")
# ImplT = TypeVar("ImplT", bound="PortBase")


class PortMeta(ABCMeta):
    """ """

    def __new__(
        cls,
        name: str,
        bases: tuple,
        dct: dict,
        port: bool = False,
        key_id: Optional[str] = None,
        **kwargs,
    ) -> Type:
        if port:
            dct["_first_adapter_"] = None
            dct["__port_registry__"] = {}
            dct["__is_port__"] = True
            dct["__configured_adapter__"] = None

        is_adapter = any(getattr(b, "__is_port__", False) for b in bases)

        new_cls = super().__new__(cls, name, bases, dct)
        if is_adapter:
            if key_id is None:
                raise TypeError(f"{name} must define class attribute 'key_id'")

            for base in bases:
                if base.__is_port__:
                    base._register_adapter_(key_id, new_cls())

        return new_cls


class PortBase(Generic[T], metaclass=PortMeta):
    _first_adapter_: Optional[str]
    __port_registry__: Dict[str, T]
    __is_port__: bool
    __configured_adapter__: Optional[T]

    @classmethod
    def _register_adapter_(cls, key_id: str, clazz_instance: T):
        if cls._first_adapter_ is None:
            cls._first_adapter_ = key_id
            # FIXME: maybe avoid eager initializtion,
            #   for example, if only one executor will be run, consider daemon and caching.
        cls.__port_registry__[key_id] = clazz_instance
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
