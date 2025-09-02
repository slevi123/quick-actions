from pathlib import Path
from benedict import benedict
from tomllib import TOMLDecodeError
from pydantic import ValidationError
from typing import Self, Callable, Dict, Any
import typer
from rich import print
from typing import Optional

from quick_actions.config.AdapterParser import AdapterParser
from quick_actions.config.types.Config import MainConfig
from quick_actions.config.ActionConfigProcessor import ActionConfigProcessor


class ConfigParser:
    PATH = None
    CONFIG_INSTANCE: Optional[MainConfig] = None

    @classmethod
    def get_instance(cls) -> MainConfig:
        if cls.CONFIG_INSTANCE is None:
            raise RuntimeError("Config not initialized!")
        return cls.CONFIG_INSTANCE

    @classmethod
    def load(cls, path: Path) -> MainConfig:
        cls.PATH = path
        cls.CONFIG_INSTANCE = cls.parse()
        return cls.CONFIG_INSTANCE

    @classmethod
    def parse(cls) -> MainConfig:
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
        AdapterParser().parse(read_data_dict)
        actions_dict: Dict[str, Any] = read_data_dict["actions"]
        action_config_processor.load(actions_dict)
        read_data_dict["actions"] = action_config_processor.actions
        try:
            return MainConfig(**read_data_dict)
        except ValidationError as exc:
            print(repr(exc.errors()))
            # FIXME: error handling
            raise RuntimeError("wrong config", exc)
            # > 'arguments_type'

    @classmethod
    def parse_all_files_per_language(
        cls, type_suffix: str, parse: Callable[[Path], benedict]
    ) -> Dict[str, Any]:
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
        typer.Exit()

    @classmethod
    def _handle_unkown_options_(cls):
        # FIXME: unkown config option handling
        print("unkown config option")
        typer.Exit()


if __name__ == "__main__":
    ConfigParser.load(Path("./examples").resolve())
