import logging

TIMEOUT = 3


def get_logger(nume):
    log = logging.getLogger(nume)
    logging.basicConfig(level=logging.INFO)
    return log