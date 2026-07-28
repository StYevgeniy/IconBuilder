from pathlib import Path

from PIL import Image

from .logger import logger


class Validator:

    MIN_SIZE = 1024

    @classmethod
    def validate(cls, path: Path):

        try:

            image = Image.open(path)

        except Exception as ex:

            logger.error(f"Cannot open {path.name}")
            logger.error(str(ex))
            return False

        width, height = image.size

        if width < cls.MIN_SIZE or height < cls.MIN_SIZE:

            logger.warning(
                f"{path.name}: recommended size is at least "
                f"{cls.MIN_SIZE}x{cls.MIN_SIZE}"
            )

        return True