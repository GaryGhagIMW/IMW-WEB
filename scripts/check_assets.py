import re
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "www"
html = (root / "index.html").read_text(encoding="utf-8", errors="replace")
urls = re.findall(r"""(?:href|src)=['\"](/wp-content/[^'\"]+)['\"]""", html)
seen = []
for url in urls:
    clean = url.split("?")[0]
    if clean not in seen:
        seen.append(clean)
missing = [url for url in seen if not (root / url.lstrip("/")).is_file()]
print(f"refs {len(seen)} missing {len(missing)}")
for url in missing:
    print(url)
