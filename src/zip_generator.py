import shutil
from pathlib import Path


class ZipGenerator:

    def generate(self, output_dir: Path):

        archive = output_dir.parent / output_dir.name

        shutil.make_archive(
            str(archive),
            "zip",
            root_dir=output_dir
        )