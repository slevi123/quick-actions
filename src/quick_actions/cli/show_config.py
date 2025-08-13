import typer
from importlib.metadata import version as ver, PackageNotFoundError

from quick_actions import constants
from quick_actions.config.ConfigProvider import config
from quick_actions.config.ConfigParser import ConfigParser
from rich import print

app = typer.Typer()


@app.command()
def dump_config():
    print(ConfigParser.get_instance())
