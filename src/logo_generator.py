from pathlib import Path

from PIL import Image


class LogoGenerator:

    SIZES = (
        1024,
        512,
        256,
        128,
    )

    def generate(self, output_root):

        source = Path("branding") / "logo.png"

        if not source.exists():
            raise FileNotFoundError(
                f"Logo not found: {source}"
            )

        destination = Path(output_root) / "branding"

        destination.mkdir(
            parents=True,
            exist_ok=True
        )

        image = Image.open(source).convert("RGBA")

        image.save(destination / "logo.png")

        self.make_white(
            image,
            destination / "logo_white.png"
        )

        self.make_dark(
            image,
            destination / "logo_dark.png"
        )

        for size in self.SIZES:
        
            resized = image.copy()
        
            resized.thumbnail(
                (size, size),
                Image.LANCZOS
            )
        
            resized.save(
                destination / f"logo_{size}.png"
            )

    def make_white(self, image, filename):

        white = Image.new(
            "RGBA",
            image.size,
            (255, 255, 255, 255)
        )

        white.paste(
            image,
            mask=image.split()[3]
        )

        white.save(filename)

    def make_dark(self, image, filename):

        dark = Image.new(
            "RGBA",
            image.size,
            (32, 32, 32, 255)
        )

        dark.paste(
            image,
            mask=image.split()[3]
        )

        dark.save(filename)