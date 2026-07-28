from pathlib import Path


class HtmlGenerator:

    def generate(self, output_dir: Path):

        html = """<!-- IconBuilder -->

<link rel="icon" type="image/png" sizes="16x16" href="favicon/favicon-16.png">
<link rel="icon" type="image/png" sizes="32x32" href="favicon/favicon-32.png">
<link rel="icon" type="image/png" sizes="48x48" href="favicon/favicon-48.png">

<link rel="apple-touch-icon" sizes="180x180" href="apple/apple-touch-icon.png">

<link rel="icon" type="image/png" sizes="192x192" href="android/android-chrome-192.png">
<link rel="icon" type="image/png" sizes="512x512" href="android/android-chrome-512.png">
"""

        file = output_dir / "head.html"

        file.write_text(
            html,
            encoding="utf-8"
        )