import typer
from pathlib import Path
from typing_extensions import Annotated

from quick_actions import constants
from quick_actions.utility import default_dirs  



app = typer.Typer()

@app.command()
def menu():
    print()


