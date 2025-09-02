import argparse
from pathlib import Path
from typing_extensions import Annotated
from typing import Optional

import sys
import typer

from quick_actions.utility import default_dirs
from quick_actions import constants

from quick_actions.cli.version import app as version_app
from quick_actions.cli.menu import app as menu_app
from quick_actions.cli.show_config import app as show_config_app
from quick_actions.cli.run import app as run_app
from quick_actions.config.ConfigParser import ConfigParser
from quick_actions.interface import (
    LauncherContainer,
    ArgumentProviderContainer,
    ExecutorContainer,
)


app = typer.Typer(
    # invoke_without_command=True
    rich_markup_mode="markdown"
)


@app.callback()
def default(
    config: Annotated[
        Path,
        typer.Option(
            "--config",
            "-c",
            default_factory=lambda: default_dirs.default_config() / constants.APP_NAME,
            help=f"""**default**: 
            - linux: $XDG_DATA_HOME or $HOME/.config/{constants.APP_NAME}
            - windows: AppData\\Local\\{constants.APP_NAME}
            
        """,
        ),
    ],
    launcher: Optional[str] = None,
    # executor: str = None,
    profile: str = "default",
):
    """
    Define your actions easily ... # FIXME: will be extended
    """

    # TODO: move these loading logic elsewhere
    config_path = config.resolve()
    config_instance = ConfigParser.load(config_path)

    launcher_key = config_instance.general.default_launcher
    if launcher:
        launcher_key = launcher
        
    LauncherContainer.set_configured_adapter(launcher_key)
    ExecutorContainer.set_configured_adapter("local-executor")


app.add_typer(version_app)
app.add_typer(menu_app)
app.add_typer(show_config_app)
app.add_typer(run_app)


def main():
    app()


if __name__ == "__main__":
    main()
