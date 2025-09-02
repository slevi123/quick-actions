from pydantic import BaseModel


class ConfigModel(BaseModel):
    store_path: str
