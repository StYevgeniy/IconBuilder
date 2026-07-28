from pathlib import Path

from PIL import Image


class ImageUtils:

    @staticmethod
    def load(path: Path) -> Image.Image:

        image = Image.open(path)

        if image.mode != "RGBA":
            image = image.convert("RGBA")

        return image

    @staticmethod
    def trim(image: Image.Image) -> Image.Image:

        bbox = image.getbbox()

        if bbox is None:
            return image

        return image.crop(bbox)

    @staticmethod
    def prepare(
        image: Image.Image,
        size: int
    ) -> Image.Image:

        image = ImageUtils.trim(image)

        width, height = image.size

        scale = min(size / width, size / height)

        new_width = max(1, round(width * scale))
        new_height = max(1, round(height * scale))

        image = image.resize(
            (new_width, new_height),
            Image.LANCZOS
        )

        canvas = Image.new(
            "RGBA",
            (size, size),
            (0, 0, 0, 0)
        )

        x = (size - new_width) // 2
        y = (size - new_height) // 2

        canvas.paste(
            image,
            (x, y),
            image
        )

        return canvas

    @staticmethod
    def save_png(
        image: Image.Image,
        filename: Path
    ):

        filename.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        image.save(
            filename,
            format="PNG",
            optimize=True
        )

    @staticmethod
    def save_webp(
        image: Image.Image,
        filename: Path,
        quality: int = 90
    ):

        filename.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        image.save(
            filename,
            format="WEBP",
            quality=quality,
            method=6
        )

    @staticmethod
    def save_ico(
        image: Image.Image,
        filename: Path
    ):

        filename.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        image.save(
            filename,
            format="ICO",
            sizes=[
                (16, 16),
                (32, 32),
                (48, 48),
                (64, 64)
            ]
        )