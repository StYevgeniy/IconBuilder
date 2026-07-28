from pathlib import Path

from PIL import Image

from .base_exporter import BaseExporter
from .config import ANDROID_SIZES
from .image_utils import ImageUtils


class AndroidExporter(BaseExporter):

    name = "Android"

    def process(
        self,
        image: Image.Image,
        output_dir: Path
    ):

        android_dir = output_dir / "android"

        android_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        for size in ANDROID_SIZES:

            prepared = ImageUtils.prepare(
                image,
                size
            )

            ImageUtils.save_png(
                prepared,
                android_dir / f"android-chrome-{size}.png"
            )