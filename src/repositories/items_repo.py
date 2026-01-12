from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional, Protocol
import time
import uuid

import boto3

from config import DYNAMODB_ENDPOINT_URL, ITEMS_TABLE_NAME


@dataclass
class Item:
    id: str
    name: str
    created_at: int


class ItemsRepository(Protocol):
    def create(self, name: str) -> Item: ...
    def get(self, item_id: str) -> Optional[Item]: ...
    def list(self) -> List[Item]: ...
    def delete(self, item_id: str) -> bool: ...


class InMemoryItemsRepository:
    def __init__(self) -> None:
        self._data: Dict[str, Item] = {}

    def create(self, name: str) -> Item:
        item = Item(id=str(uuid.uuid4()), name=name, created_at=int(time.time()))
        self._data[item.id] = item
        return item

    def get(self, item_id: str) -> Optional[Item]:
        return self._data.get(item_id)

    def list(self) -> List[Item]:
        return list(self._data.values())

    def delete(self, item_id: str) -> bool:
        return self._data.pop(item_id, None) is not None


class DynamoItemsRepository:
    def __init__(self) -> None:
        self.ddb = boto3.resource("dynamodb", endpoint_url=DYNAMODB_ENDPOINT_URL)
        self.table = self.ddb.Table(ITEMS_TABLE_NAME)

    def create(self, name: str) -> Item:
        item = Item(id=str(uuid.uuid4()), name=name, created_at=int(time.time()))
        self.table.put_item(Item={"pk": item.id, "name": item.name, "created_at": item.created_at})
        return item

    def get(self, item_id: str) -> Optional[Item]:
        resp = self.table.get_item(Key={"pk": item_id})
        data = resp.get("Item")
        if not data:
            return None
        return Item(id=data["pk"], name=data["name"], created_at=int(data["created_at"]))

    def list(self) -> List[Item]:
        resp = self.table.scan(Limit=50)
        out: List[Item] = []
        for data in resp.get("Items", []):
            out.append(Item(id=data["pk"], name=data["name"], created_at=int(data["created_at"])))
        return out

    def delete(self, item_id: str) -> bool:
        self.table.delete_item(Key={"pk": item_id})
        return True
