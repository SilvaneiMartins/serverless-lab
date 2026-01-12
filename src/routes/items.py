from pydantic import BaseModel, Field
from aws_lambda_powertools.event_handler import Router
from aws_lambda_powertools.event_handler.exceptions import BadRequestError, NotFoundError

from config import USE_MOCK
from repositories.items_repo import DynamoItemsRepository, InMemoryItemsRepository

router = Router()
repo = InMemoryItemsRepository() if USE_MOCK else DynamoItemsRepository()

class CreateItemBody(BaseModel):
    name: str = Field(min_length=1, max_length=120)

@router.post("/items")
def create_item():
    body = router.current_event.json_body
    
    if body is None:
        raise BadRequestError("Body obrigatório")
    payload = CreateItemBody.model_validate(body)
    item = repo.create(payload.name)
    return {"item": item.__dict__}

@router.get("/items/<item_id>")
def get_item(item_id: str):
    item = repo.get(item_id)
    if not item:
        raise NotFoundError("Item não encontrado")
    return {"item": item.__dict__}

@router.get("/items")
def list_items():
    return {"items": [i.__dict__ for i in repo.list()]}

@router.delete("/items/<item_id>")
def delete_item(item_id: str):
    return {"deleted": repo.delete(item_id)}
