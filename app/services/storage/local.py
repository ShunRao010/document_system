from pathlib import Path

from app.services.storage.interfaces import AbstractStorage


class LocalFilesystemStorage(AbstractStorage):
    def __init__(self, base_path: str) -> None:
        self.base_path = Path(base_path)
        self.base_path.mkdir(parents=True, exist_ok=True)

    async def save(self, path: str, content: bytes) -> str:
        destination = self.base_path / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(content)
        return str(destination)

    async def read(self, path: str) -> bytes:
        source = self.base_path / path
        return source.read_bytes()

    async def delete(self, path: str) -> None:
        target = self.base_path / path
        if target.exists():
            target.unlink()
