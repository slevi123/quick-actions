from typing import Generic, TypeVar

K = TypeVar("K")
V = TypeVar("V")


class WriteOnceDict(Generic[K, V], dict[K, V]):
    def __setitem__(self, key: K, value: V):
        if key in self:
            # FIXME: ! handle error, if a plugin faults it should not crash the app! should only raise in test mode
            raise KeyError(f"Key '{key}' already set, cannot overwrite")
        super().__setitem__(key, value)
