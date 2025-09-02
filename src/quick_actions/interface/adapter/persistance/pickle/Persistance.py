from pathlib import Path
import pickle
from typing import Any, Dict, Type
from pydantic import BaseModel
from quick_actions.interface.adapter.persistance.ConfigModel import ConfigModel
from quick_actions.interface.ports.PersistancePort import PersistancePort


class Persistance(PersistancePort[ConfigModel]):
    config_class = ConfigModel

    def __init__(self, adapter_config) -> None:
        super().__init__(adapter_config)
        self.store: Dict[str, Any] = {}
        
        
    def load_hook(self):
        store_path = Path(self.config.store_path)
        if store_path.exists():
            with open(store_path, "rb") as fd:
                self.store = pickle.load(fd)
        else:
            self.store = {}

    def persist_hook(self):
        """Intended to be called before program exit"""
        store_path = Path(self.config.store_path)
        with open(store_path, "wb") as fd:
            pickle.dump(self.store, fd)


    def get(self, key: str) -> Any:
        return self.store.get(key)
    
    def save(self, key: str, obj: Any) -> None:
        self.store[key] = obj
