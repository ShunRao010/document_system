from app.services.storage.interfaces import AbstractStorage
from app.services.storage.local import LocalFilesystemStorage

__all__ = ["AbstractStorage", "LocalFilesystemStorage"]
