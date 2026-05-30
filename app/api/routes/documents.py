from fastapi import APIRouter, File, UploadFile

router = APIRouter(prefix="/documents", tags=["documents"])


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)) -> dict[str, str]:
    _ = file
    return {"message": "Not implemented"}


@router.get("/{document_id}")
async def get_document(document_id: int) -> dict[str, str]:
    _ = document_id
    return {"message": "Not implemented"}
