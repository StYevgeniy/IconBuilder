from pathlib import Path

from PIL import Image

from .base_exporter import BaseExporter
from .config import WEBP_QUALITY
from .image_utils import ImageUtils


class WebPExporter(BaseExporter):

    name = "WebP"

    def process(
        self,
        image: Image.Image,
        output_dir: Path
    ):

        webp_dir = output_dir / "webp"

        webp_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        prepared = ImageUtils.prepare(
            image,
            1024
        )

        ImageUtils.save_webp(
            prepared,
            webp_dir / "icon.webp",
            quality=WEBP_QUALITY
        )