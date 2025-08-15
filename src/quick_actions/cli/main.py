import argparse
from pathlib import Path
from typing_extensions import Annotated

import sys
import typer

from quick_actions.utility import default_dirs
from quick_actions import constants

from quick_actions.cli.version import app as version_app
from quick_actions.cli.menu import app as menu_app
from quick_actions.cli.show_config import app as show_config_app
from quick_actions.cli.run import app as run_app
from quick_actions.config.ConfigParser import ConfigParser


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
    profile: str = "default",
):
    """
    Define your actions easily ... # FIXME: will be extended
    """
    config_path = config.resolve()
    ConfigParser.load(config_path)


app.add_typer(version_app)
app.add_typer(menu_app)
app.add_typer(show_config_app)
app.add_typer(run_app)


def main():
    app()


if __name__ == "__main__":
    main()
