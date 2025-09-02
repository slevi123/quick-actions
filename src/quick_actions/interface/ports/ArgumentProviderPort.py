from typing import List, Tuple, Optional, Callable, Dict
from abc import ABC, abstractmethod

from quick_actions.config.types.ActionConfig import ActionConfig
from quick_actions.interface.ports.PortBase import PortBase
from quick_actions.utility.WriteOnceDict import WriteOnceDict


class ArgumentProviderPort(PortBase, ABC):
    @abstractmethod
    def register_arguments(self) -> Tuple[str, ...]:
        pass

    @abstractmethod
    def provide(
        self,
        action: ActionConfig,
        to_match: Tuple[str, ...],
        args: WriteOnceDict[str, str],
        use_shenanigan: Callable,
    ) -> WriteOnceDict[str, str]:
        pass
