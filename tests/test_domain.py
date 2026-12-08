import pytest

from gateway.domain.service import GatewayService, Item as GatewayItem
from storage_service.domain.service import Item as StoredItem
from storage_service.domain.service import ItemService


class FakeRepository:
    def __init__(self) -> None:
        self.items: dict[int, StoredItem] = {}

    def create(self, name: str) -> StoredItem:
        item = StoredItem(id=len(self.items) + 1, name=name)
        self.items[item.id] = item
        return item

    def get(self, item_id: int) -> StoredItem | None:
        return self.items.get(item_id)


class FakeStorageClient:
    def __init__(self) -> None:
        self.items: dict[int, GatewayItem] = {}

    def create(self, name: str) -> GatewayItem:
        item = GatewayItem(id=len(self.items) + 1, name=name)
        self.items[item.id] = item
        return item

    def get(self, item_id: int) -> GatewayItem | None:
        return self.items.get(item_id)


def test_storage_create_cleans_name() -> None:
    service = ItemService(FakeRepository())
    assert service.create("  note  ") == StoredItem(id=1, name="note")


def test_storage_rejects_invalid_name() -> None:
    service = ItemService(FakeRepository())
    with pytest.raises(ValueError):
        service.create("   ")
    with pytest.raises(ValueError):
        service.create("non-ascii: привет")


def test_storage_get_and_missing() -> None:
    service = ItemService(FakeRepository())
    created = service.create("note")
    assert service.get(created.id) == created
    assert service.get(99) is None


def test_gateway_create_delegates_to_storage() -> None:
    service = GatewayService(FakeStorageClient())
    assert service.create("note") == GatewayItem(id=1, name="note")


def test_gateway_get_delegates_to_storage() -> None:
    service = GatewayService(FakeStorageClient())
    created = service.create("note")
    assert service.get(created.id) == created
    assert service.get(99) is None


def test_gateway_rejects_empty_name() -> None:
    service = GatewayService(FakeStorageClient())
    with pytest.raises(ValueError):
        service.create("  ")
