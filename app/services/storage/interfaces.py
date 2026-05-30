from abc import ABC, abstractmethod


class AbstractStorage(ABC):
    @abstractmethod
    async def save(self, path: str, content: bytes) -> str:
        raise NotImplementedError

    @abstractmethod
    async def read(self, path: str) -> bytes:
        raise NotImplementedError

    @abstractmethod
    async def delete(self, path: str) -> None:
        raise NotImplementedError
