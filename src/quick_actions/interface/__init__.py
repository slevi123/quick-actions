from quick_actions.interface.adapter.argument_provider.default_provider.ArgumentProvider import (
    ArgumentProvider,
)
from quick_actions.interface.adapter.executor.local_executor.Executor import Executor
from quick_actions.interface.adapter.launcher.menu_launcher.Launcher import Launcher
from quick_actions.interface.adapter.persistance.pickle.Persistance import Persistance
from quick_actions.interface.adapter.shenanigan.builtin.Shenanigen import Shenanigan
from quick_actions.interface.adapter.statistics.frecency.Statistics import (
    StatisticsCollector,
)
from quick_actions.interface.container.PersistanceContainer import PersistanceContainer
from quick_actions.interface.container.ShenaniganContainer import ShenaniganContainer
from quick_actions.interface.container.ExecutorContainer import ExecutorContainer
from quick_actions.interface.container.ArgumentProviderContainer import (
    ArgumentProviderContainer,
)
from quick_actions.interface.container.LauncherContainer import LauncherContainer
from quick_actions.interface.container.StatisticsContainer import StatisticsContainer
from . import adapter


def register_builtin_adapters():
    ArgumentProviderContainer.register_adapter(
        "default-argument-provider", ArgumentProvider
    )
    ExecutorContainer.register_adapter("local-executor", Executor)
    LauncherContainer.register_adapter("menu-launcher", Launcher)
    # OrdererPort
    ShenaniganContainer.register_adapter("builtin", Shenanigan)
    StatisticsContainer.register_adapter("frecency-statistics", StatisticsCollector)
    PersistanceContainer.register_adapter("pickle", Persistance)


register_builtin_adapters()

__all__ = [
    "LauncherContainer",
    # "OrdererContainer",
    "ExecutorContainer",
    "ShenaniganContainer",
    "ArgumentProviderContainer",
    "StatisticsContainer",
    # "PersistanceContainer"
]
