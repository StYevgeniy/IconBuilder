import shutil
from pathlib import Path

from .android import AndroidExporter
from .apple import AppleExporter
from .favicon import FaviconExporter
from .logger import logger
from .png import PNGExporter
from .validator import Validator
from .webp import WebPExporter
from .html_generator import HtmlGenerator
from .zip_generator import ZipGenerator
from .report_generator import ReportGenerator
from .logo_generator import LogoGenerator


class IconBuilder:

    def __init__(self, source_dir: Path, output_dir: Path):

        self.source_dir = Path(source_dir)
        self.output_dir = Path(output_dir)

        self.exporters = [
            PNGExporter(),
            FaviconExporter(),
            AppleExporter(),
            AndroidExporter(),
            WebPExporter(),
        ]

    def build(self):

        categories = self.find_categories()

        success = 0
        warnings = 0
        errors = 0

        if not categories:
            logger.warning("No categories found.")
            return

        self.clean_output()

        logger.info("")
        logger.info(f"Found {len(categories)} categories.")
        logger.info("")

        for index, category in enumerate(categories, start=1):

            logger.info("=" * 60)
            logger.info(f"[{index}/{len(categories)}] {category.name}")

            icons = []

            for pattern in ("*.png", "*.jpg", "*.jpeg", "*.webp"):
                icons.extend(category.glob(pattern))

            if len(icons) == 0:

                warnings += 1

                logger.warning("Image file not found")
                logger.info("")
                continue

            if len(icons) > 1:

                warnings += 1

                logger.warning("More than one image file found")
                logger.info("")
                continue

            icon = icons[0]

            if not Validator.validate(icon):

                warnings += 1

                logger.info("")
                continue

            try:

                self.process(
                    category.name,
                    icon
                )

                success += 1

            except Exception as ex:

                errors += 1

                logger.error(str(ex))

            logger.info("")

        LogoGenerator().generate(
            self.output_dir
        )
        
        ReportGenerator().generate(
            self.output_dir
        )
        
        logger.info("=" * 60)
        logger.info("BUILD COMPLETED")
        logger.info("=" * 60)

        logger.info(f"Categories : {len(categories)}")
        logger.info(f"Success    : {success}")
        logger.info(f"Warnings   : {warnings}")
        logger.info(f"Errors     : {errors}")

        logger.info("")
        logger.info(f"Output : {self.output_dir}")
        logger.info("=" * 60)

    def process(
        self,
        category_name: str,
        icon_path: Path
    ):

        destination = self.output_dir / category_name

        destination.mkdir(
            parents=True,
            exist_ok=True
        )

        for exporter in self.exporters:

            exporter.export(
                icon_path,
                destination
            )
            
        HtmlGenerator().generate(destination)
        
        ZipGenerator().generate(destination)

    def clean_output(self):

        if self.output_dir.exists():

            shutil.rmtree(self.output_dir)

        self.output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        logger.info("Output directory cleaned.")
        logger.info("")

    def find_categories(self):

        categories = []

        for item in self.source_dir.iterdir():

            if item.is_dir():
                categories.append(item)

        categories.sort(
            key=lambda x: x.name.lower()
        )

        return categories