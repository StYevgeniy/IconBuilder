from pathlib import Path
import sys

from src.builder import IconBuilder
from src.logger import logger


def main():

    root = Path(__file__).parent

    source = root / "master"
    output = root / "output"

    logger.info("")
    logger.info("=" * 60)
    logger.info("Icon Builder")
    logger.info("=" * 60)

    if not source.exists():

        logger.error("")
        logger.error("Directory 'master' not found.")
        sys.exit(1)

    builder = IconBuilder(
        source_dir=source,
        output_dir=output
    )

    builder.build()

    logger.info("")
    logger.info("=" * 60)
    logger.info("Finished.")
    logger.info("=" * 60)


if __name__ == "__main__":
    main()