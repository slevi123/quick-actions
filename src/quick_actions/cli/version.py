import typer
from importlib.metadata import version as ver, PackageNotFoundError

from quick_actions import constants


app = typer.Typer()


@app.command()
def version():
    try:
        __version__ = ver(constants.APP_NAME)
        # __version__ = "slm"
    except PackageNotFoundError:
        __version__ = "unknown"

    print(__version__)
