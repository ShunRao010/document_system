from typing import Any

from app.repositories.base import BaseRepository


class DocumentRepository(BaseRepository):
    async def create(self, data: dict[str, Any]) -> None:
        raise NotImplementedError

    async def get_by_id(self, document_id: int) -> None:
        raise NotImplementedError
