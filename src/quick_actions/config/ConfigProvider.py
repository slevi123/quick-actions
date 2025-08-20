from typing import TYPE_CHECKING

from quick_actions.config.ConfigParser import ConfigParser
from quick_actions.config.types.Config import MainConfig
from rich import print


class ConfigProvider:
    """This class is kinda a small proxy around MainConfig,
    to be able to call 'config.get_instance()' simply 'config'.
    (`from ConfigProvider import config`)

    Problem it solves:
        using like `config = ConfigParser.get_instance()` would run at import time,
        before loading configs.

    Why:
        to use like config, instead of self.config :))) always
    """

    def __getattribute__(self, name):
        return ConfigParser.get_instance().__getattribute__(name)

    def __repr__(self):
        return repr(ConfigParser.get_instance())

    def __str__(self):
        return str(ConfigParser.get_instance())


# Only this should be imported everywhere, type is a trick for type hinting to work properly
config: MainConfig = ConfigProvider()
