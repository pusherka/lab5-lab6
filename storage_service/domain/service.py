from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Item:
    id: int
    name: str


class ItemRepository(Protocol):
    def create(self, name: str) -> Item: ...
    def get(self, item_id: int) -> Item | None: ...


class ItemService:
    def __init__(self, repository: ItemRepository) -> None:
        self.repository = repository

    def create(self, name: str) -> Item:
        cleaned = name.strip()
        if not cleaned or len(cleaned) > 100 or not cleaned.isascii() or not cleaned.isprintable():
            raise ValueError("name must be 1-100 printable ASCII characters")
        return self.repository.create(cleaned)

    def get(self, item_id: int) -> Item | None:
        if item_id < 1:
            raise ValueError("id must be positive")
        return self.repository.get(item_id)
