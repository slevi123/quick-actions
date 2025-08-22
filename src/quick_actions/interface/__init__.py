from quick_actions.interface.adapter.argument_provider.default_provider.ArgumentProvider import (
    ArgumentProvider,
)
from quick_actions.interface.adapter.executor.local_executor.Executor import Executor
from quick_actions.interface.adapter.launcher.menu_launcher.Launcher import Launcher
from quick_actions.interface.adapter.shenanigan.builtin.Shenanigen import Shenanigan
from quick_actions.interface.container.ShenaniganContainer import ShenaniganContainer
from quick_actions.interface.container.ExecutorContainer import ExecutorContainer
from quick_actions.interface.container.ArgumentProviderContainer import (
    ArgumentProviderContainer,
)
from quick_actions.interface.container.LauncherContainer import LauncherContainer
from . import adapter
from .ports.LauncherPort import LauncherPort
from .ports.ExecutorPort import ExecutorPort
from .ports.OrdererPort import OrdererPort
from .ports.ShenaniganPort import ShenaniganPort
from .ports.ArgumentProviderPort import ArgumentProviderPort
from .ports.PersistancePort import PersistancePort
from .ports.StatisticsPort import StatisticsPort

# LauncherContainer = LauncherPort
# OrdererContainer = OrdererPort
# ExecutorContainer = ExecutorPort
# ShenaniganContainer = ShenaniganPort
# ArgumentProviderContainer = ArgumentProviderPort
# StatisticsContainer = StatisticsPort
# PersistanceContainer = PersistancePort


def register_builtin_adapters():
    ArgumentProviderContainer.register_adapter(
        "default-argument-provider", ArgumentProvider
    )
    ExecutorContainer.register_adapter("local-executor", Executor)
    LauncherContainer.register_adapter("menu-launcher", Launcher)
    # OrdererPort
    ShenaniganContainer.register_adapter("builtin", Shenanigan)


register_builtin_adapters()

__all__ = [
    "LauncherContainer",
    # "OrdererContainer",
    "ExecutorContainer",
    "ShenaniganContainer",
    "ArgumentProviderContainer",
    # "StatisticsContainer",
    # "PersistanceContainer"
]
