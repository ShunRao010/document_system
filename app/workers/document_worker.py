class DocumentProcessingWorker:
    async def process_document(self, document_id: int) -> None:
        raise NotImplementedError
