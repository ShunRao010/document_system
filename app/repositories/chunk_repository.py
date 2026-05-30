from typing import Any

from app.repositories.base import BaseRepository


class ChunkRepository(BaseRepository):
    async def bulk_create(self, data: list[dict[str, Any]]) -> None:
        raise NotImplementedError
