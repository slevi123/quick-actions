from pathlib import Path
import os
from rich.console import Console
import typer

from quick_actions import constants

console = Console()


def default_config():
    home = Path.home()

    if os.name == "posix":  # Unix-like systems (Linux, macOS, etc.)
        config_path = Path(os.getenv("XDG_DATA_HOME"))
        if config_path is None:
            config_path = home / ".config" / constants.APP_NAME
    elif os.name == "nt":  # Windows
        config_path = home / "AppData" / "Local" / constants.APP_NAME
    else:
        console.print(
            ":warning: [bold yellow]Warning:[/]  Unsupported operating system, you may use -C option"
        )
        typer.Exit(code=254)

    return config_path.resolve()
