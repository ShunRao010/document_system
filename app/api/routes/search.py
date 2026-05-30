from fastapi import APIRouter, Query

router = APIRouter(tags=["search"])


@router.get("/search")
async def search(query: str = Query(..., min_length=1)) -> dict[str, str]:
    _ = query
    return {"message": "Not implemented"}
