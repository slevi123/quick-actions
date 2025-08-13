import typer
from importlib.metadata import version as ver, PackageNotFoundError

from quick_actions import constants
from quick_actions.config.ConfigProvider import config
from quick_actions.config.ConfigParser import ConfigParser
from quick_actions.config.types.ActionConfig import ActionConfig
from rich import print

app = typer.Typer()


def short_action_rich_repr(self):
    yield "id", self.id
    yield "label", self.label


@app.command()
def dump_config(short_action: bool = False):
    config = ConfigParser.get_instance()

    if short_action:
        ActionConfig.__rich_repr__ = short_action_rich_repr

    print(config)
