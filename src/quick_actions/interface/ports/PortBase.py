from abc import ABCMeta
from typing import Self, Optional, Type, TypeVar, ClassVar, Generic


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
        key_id: str = None,
        **kwargs,
    ) -> Type:
        new_cls = super().__new__(cls, name, bases, dct)

        if port:
            new_cls._first_adapter_: T = None
            new_cls.__port_registry__: Dict[str, T] = {}
            new_cls.__is_port__ = True
            return new_cls

        is_adapter = any(getattr(b, "__is_port__", False) for b in bases)

        if is_adapter:
            if key_id is None:
                raise TypeError(
                    f"{new_cls.__name__} must define class attribute 'key_id'"
                )
            new_cls._register_adapter_(key_id, new_cls)

        # is_adapter = getattr(new_cls, "__port_registry__", None) is not None
        # #new_cls.__init_subclass__ = classmethod(__init_subclass__)

        return new_cls


class PortBase(Generic[T], metaclass=PortMeta):
    # FIXME: fix this big boss of type hinting, I have some hours in this and still not works :))  
    # try:
        # executor = ExecutorContainer.get_adapter("local-executor", default="first")
        # executor.|execute(action, None)
    # the part after | won't be type hinted... :(
    # UPDATE: solved, but I still to fix some typing here in this file 
    @classmethod
    def _register_adapter_(cls, key_id: str, clazz):
        if cls._first_adapter_ is None:
            cls._first_adapter_ = clazz
            # FIXME: maybe avoid eager initializtion, 
            #   for example, if only one executor will be run, consider daemon and caching.
        cls.__port_registry__[key_id] = clazz()
        print(f"Registered {key_id} -> {cls.__name__}")

    @classmethod
    def get_adapter(cls, key_id: str, default: str = None) -> T:
        if len(cls.__port_registry__) == 0:
            # TODO: handle & log
            raise RuntimeError("No Registered Implementor")
        match default:
            case "first":
                default_impl = cls._first_adapter_
            case None:
                default_impl = None

        implementation_clazz = cls.__port_registry__.get(key_id, default_impl)
        return implementation_clazz

    @classmethod
    def adapters(cls):
        # FIXME: make sure no collision in commands
        return iter(cls.__port_registry__.values())
