from pathlib import Path

from PIL import Image

from .base_exporter import BaseExporter
from .config import PNG_SIZES
from .image_utils import ImageUtils


class PNGExporter(BaseExporter):

    name = "PNG"

    def process(
        self,
        image: Image.Image,
        output_dir: Path
    ):

        png_dir = output_dir / "png"

        png_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        for size in PNG_SIZES:

            prepared = ImageUtils.prepare(
                image,
                size
            )

            ImageUtils.save_png(
                prepared,
                png_dir / f"{size}.png"
            )