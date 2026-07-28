import logging
import sys


class Logger:

    @staticmethod
    def setup():

        logger = logging.getLogger("IconBuilder")

        if logger.handlers:
            return logger

        logger.setLevel(logging.INFO)

        formatter = logging.Formatter(
            "%(message)s"
        )

        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(formatter)

        logger.addHandler(handler)

        return logger


logger = Logger.setup()