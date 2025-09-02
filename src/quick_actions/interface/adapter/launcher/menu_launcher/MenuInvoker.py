from typing import Dict, List, Optional, Tuple

from quick_actions.utility.CommandRunner import CommandRunner


class MenuInvoker:
    def __init__(self, adapter_config) -> None:
        self.adapter_config = adapter_config

    def execute(self, options: Tuple[str, ...], prompt: str = "") -> Optional[str]:
        actions_joined = "\n".join(options)
        menu_command = (
            f"echo '{actions_joined}' | {self.expand_launcher_command(prompt)}"
        )

        menu_runner = CommandRunner(menu_command, print_err=False)

        if menu_runner.returncode != 0:
            # FIXME: error handling
            print("User cancelled the operation.")
            exit(0)

        menu_output = menu_runner.output.strip()
        return menu_output

    def expand_launcher_command(self, prompt: str):
        template = self.adapter_config.launcher_command
        template = template.replace("{prompt}", prompt)

        return template
