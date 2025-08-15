import typer
from pathlib import Path
from typing_extensions import Annotated

from quick_actions import constants
from quick_actions.utility import default_dirs
from quick_actions.interface.Runner import Runner


app = typer.Typer()


@app.command()
def run(action: str):

    Runner().run_id(action)

