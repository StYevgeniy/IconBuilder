from abc import ABC, abstractmethod
from pathlib import Path

from PIL import Image

from .image_utils import ImageUtils
from .logger import logger


class BaseExporter(ABC):

    name = "Exporter"

    def export(self, icon_path: Path, output_dir: Path):

        try:

            image = ImageUtils.load(icon_path)

            self.process(
                image=image,
                output_dir=output_dir
            )

            logger.info(f"     ✓ {self.name}")

        except Exception as ex:

            logger.error(f"     ✗ {self.name}")
            logger.error(f"       {ex}")

    @abstractmethod
    def process(
        self,
        image: Image.Image,
        output_dir: Path
    ):
        pass