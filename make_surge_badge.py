
import base64
from urllib.parse import quote

with open("surge.svg", "rb") as f:
    svg = base64.b64encode(f.read()).decode("utf-8")

logo = quote("data:image/svg+xml;base64," + svg, safe="")

url = (
    "https://img.shields.io/badge/Surge-000000"
    "?style=for-the-badge&logo=" + logo
)

print(f"![Surge]({url})")
