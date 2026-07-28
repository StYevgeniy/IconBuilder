from pathlib import Path

from PIL import Image

from .base_exporter import BaseExporter
from .config import APPLE_SIZES
from .image_utils import ImageUtils


class AppleExporter(BaseExporter):

    name = "Apple"

    def process(
        self,
        image: Image.Image,
        output_dir: Path
    ):

        apple_dir = output_dir / "apple"

        apple_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        for size in APPLE_SIZES:

            prepared = ImageUtils.prepare(
                image,
                size
            )

            if size == 180:
                filename = "apple-touch-icon.png"
            else:
                filename = f"apple-touch-icon-{size}.png"

            ImageUtils.save_png(
                prepared,
                apple_dir / filename
            )