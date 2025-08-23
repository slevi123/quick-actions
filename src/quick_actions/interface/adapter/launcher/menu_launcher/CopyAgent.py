from quick_actions.config.ConfigProvider import config
from quick_actions.utility.CommandRunner import CommandRunner


class CopyAgent:
    def copy(self, to_copy: str):
        command = config.general.launcher.copy_command.replace("{text_to_copy}", to_copy)
        CommandRunner(command, capture_output=False)