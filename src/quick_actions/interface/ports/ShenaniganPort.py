from abc import ABC, abstractmethod
from typing import TypeVar

from quick_actions.interface.ports.PortBase import PortBase


class ShenaniganPort(PortBase, ABC, port=True):
    @abstractmethod
    def use(args, kwargs):
        pass
