import logging
from logging.config import dictConfig


LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "standard": {
            "format": "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        }
    },
    "handlers": {
        "default": {
            "class": "logging.StreamHandler",
            "formatter": "standard",
        }
    },
    "root": {
        "handlers": ["default"],
        "level": "INFO",
    },
}


def setup_logging(log_level: str) -> None:
    config = LOGGING_CONFIG.copy()
    config["root"] = {**LOGGING_CONFIG["root"], "level": log_level.upper()}
    dictConfig(config)
    logging.captureWarnings(True)
