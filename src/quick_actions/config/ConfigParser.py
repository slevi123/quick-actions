from pathlib import Path
from benedict import benedict
from tomllib import TOMLDecodeError
from pydantic import ValidationError
from typing import Self, Callable
import typer
from rich import print

from quick_actions.config.types.Config import MainConfig
from quick_actions.config.ActionConfigProcessor import ActionConfigProcessor


class ConfigParser:
    PATH = None
    CONFIG_INSTANCE: MainConfig = None

    @classmethod
    def get_instance(cls) -> MainConfig:
        if cls.CONFIG_INSTANCE is None:
            raise RuntimeError("Config not initialized!")
        return cls.CONFIG_INSTANCE

    @classmethod
    def load(cls, path: Path):
        cls.PATH = path
        cls.CONFIG_INSTANCE = cls.parse()

    @classmethod
    def parse(cls):
        read_data = benedict()
        # try:
        toml_data = cls.parse_all_files_per_language("toml", benedict.from_toml)
        read_data.merge(toml_data)
        yaml_data = cls.parse_all_files_per_language("yaml", benedict.from_yaml)
        read_data.merge(yaml_data)
        # POSSIBLE NEW LANGUAGE HERE
        # except ValueError as exc:
        #     cls._handle_broken_config_(exc)

        read_data_dict = dict(read_data)

        action_config_processor = ActionConfigProcessor()
        action_config_processor.load(read_data_dict["actions"])
        read_data_dict["actions"] = action_config_processor.actions
        print(read_data_dict)
        # print()
        # print()
        try:
            return MainConfig(**read_data_dict)
        except ValidationError as exc:
            print(repr(exc.errors()))
            # > 'arguments_type'

    @classmethod
    def parse_all_files_per_language(
        cls, type_suffix: str, parse: Callable[[Path], benedict]
    ):
        file_contents_merged = benedict()
        for file in cls.PATH.rglob(f"*.{type_suffix}"):
            content_dict = parse(file)

            cls._delegate_parent_down_(file.parent, content_dict)

            relative_parts = file.parent.relative_to(cls.PATH).parts
            prefix = ".".join(relative_parts)

            if prefix == "":
                file_contents_merged.merge(content_dict)
            else:
                file_contents_merged[prefix] = content_dict

        return file_contents_merged

    @classmethod
    def _delegate_parent_down_(cls, parent_dir: Path, content_dict: benedict):
        def callback(d, k, v):
            if ActionConfigProcessor.is_action_candidate(v):
                v["parent_dir"] = parent_dir

        content_dict.traverse(callback)

    @classmethod
    def _handle_broken_config_(cls, exc: ValueError):
        # FIXME: broken config handling
        print(exc)
        Typer.Exit()

    @classmethod
    def _handle_unkown_options_(cls):
        # FIXME: unkown config option handling
        print("unkown config option")
        Typer.Exit()


if __name__ == "__main__":
    ConfigParser.load(Path("./examples").resolve())
