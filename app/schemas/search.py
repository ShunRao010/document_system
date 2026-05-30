from pydantic import BaseModel


class SearchResult(BaseModel):
    document_id: int
    chunk_id: int
    score: float


class SearchResponse(BaseModel):
    results: list[SearchResult]
