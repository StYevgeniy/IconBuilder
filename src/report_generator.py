from pathlib import Path
from datetime import datetime


class ReportGenerator:

    def generate(self, output_dir: Path):

        rows = []

        for item in sorted(output_dir.iterdir()):

            if not item.is_dir():
                continue

            rows.append(f"""
<tr>
<td>{item.name}</td>
<td>OK</td>
</tr>
""")

        html = f"""<!DOCTYPE html>

<html>

<head>

<meta charset="utf-8">

<title>IconBuilder Report</title>

<style>

body{{
    font-family:Arial;
    margin:40px;
}}

table{{
    border-collapse:collapse;
    width:100%;
}}

th,td{{
    border:1px solid #ccc;
    padding:10px;
}}

th{{
    background:#f3f3f3;
}}

h1{{
    margin-bottom:5px;
}}

</style>

</head>

<body>

<h1>IconBuilder Report</h1>

<p>
Generated:
{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
</p>

<table>

<tr>

<th>Category</th>
<th>Status</th>

</tr>

{''.join(rows)}

</table>

</body>

</html>
"""

        file = output_dir / "report.html"

        file.write_text(
            html,
            encoding="utf-8"
        )