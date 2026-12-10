import logging
import os
import sys


def get_logger(name: str = "nexora") -> logging.Logger:
    """Clean console logger. Set LOG_LEVEL=DEBUG in .env for detailed logs."""
    logger = logging.getLogger(name)

    if logger.handlers:
        return logger

    logger.setLevel(os.getenv("LOG_LEVEL", "INFO").upper())

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(logging.Formatter("%(asctime)s | %(message)s", "%H:%M:%S"))

    logger.addHandler(handler)
    logger.propagate = False
    return logger
