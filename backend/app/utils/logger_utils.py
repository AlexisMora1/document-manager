import logging
import os

logging_level = logging.INFO
logging.basicConfig(level=logging_level)


def get_logger(path):
    logging.warning(f"Logger path: {path}")
    return logging.getLogger(path)


logger = get_logger(__name__)
