import argparse
from pathlib import Path
from typing_extensions import Annotated

import sys
import typer

from quick_actions.utility import default_dirs  
from quick_actions import constants

from quick_actions.cli.version import app as version_app
from quick_actions.cli.menu import app as menu_app


app = typer.Typer(
    # invoke_without_command=True
    rich_markup_mode="markdown"
    )

@app.callback()
def default(
    config: Annotated[Path, typer.Option(
        "--config", 
        '-c',
        default_factory=default_dirs.default_config, 
        help=f"""**default**: 
            - linux: $XDG_DATA_HOME or $HOME/.config/{constants.APP_NAME}
            - windows: AppData\\Local\\{constants.APP_NAME}
            
        """
    )],
    profile: str = "default"
):
    """
    Define your actions easily ... # FIXME: will be extended
    """
    print(config.resolve())

app.add_typer(version_app)
app.add_typer(menu_app)


def main():
    app()


if __name__ == "__main__":
    main()

