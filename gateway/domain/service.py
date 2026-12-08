from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Item:
    id: int
    name: str


class StorageUnavailable(Exception):
    pass


class StoragePort(Protocol):
    def create(self, name: str) -> Item: ...
    def get(self, item_id: int) -> Item | None: ...


class GatewayService:
    def __init__(self, storage: StoragePort) -> None:
        self.storage = storage

    def create(self, name: str) -> Item:
        cleaned = name.strip()
        if not cleaned or len(cleaned) > 100 or not cleaned.isascii() or not cleaned.isprintable():
            raise ValueError("name must be 1-100 printable ASCII characters")
        return self.storage.create(cleaned)

    def get(self, item_id: int) -> Item | None:
        return self.storage.get(item_id)
