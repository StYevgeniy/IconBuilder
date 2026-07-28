from pathlib import Path

from PIL import Image

from .base_exporter import BaseExporter
from .config import FAVICON_PNG_SIZES, ICO_SIZES
from .image_utils import ImageUtils


class FaviconExporter(BaseExporter):

    name = "Favicon"

    def process(
        self,
        image: Image.Image,
        output_dir: Path
    ):

        favicon_dir = output_dir / "favicon"

        favicon_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        ico_image = ImageUtils.prepare(
            image,
            max(ICO_SIZES)
        )

        ImageUtils.save_ico(
            ico_image,
            favicon_dir / "favicon.ico"
        )

        for size in FAVICON_PNG_SIZES:

            prepared = ImageUtils.prepare(
                image,
                size
            )

            ImageUtils.save_png(
                prepared,
                favicon_dir / f"favicon-{size}.png"
            )