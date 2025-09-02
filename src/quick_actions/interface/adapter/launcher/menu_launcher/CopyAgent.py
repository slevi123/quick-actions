from quick_actions.utility.CommandRunner import CommandRunner


class CopyAgent:
    def __init__(self, adapter_config) -> None:
        self.adapter_config = adapter_config

    def copy(self, to_copy: str):
        command = self.adapter_config.copy_command.replace("{text_to_copy}", to_copy)
        CommandRunner(command, capture_output=False)
