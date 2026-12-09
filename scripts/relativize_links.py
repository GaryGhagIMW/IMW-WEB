"""Rewrite root-absolute local URLs to paths relative to each file.

Works on GitHub project Pages and later on https://imw.ca.
"""

from __future__ import annotations

import os
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1] / "www"
SRCSET = re.compile(
    r"""(?P<prefix>\b(?:srcset|data-lazy-srcset)\s*=\s*["'])(?P<body>[^"']+)(?P<end>["'])""",
    re.I,
)
ATTR = re.compile(
    r"""(?P<prefix>\b(?:href|src|data-src|data-lazy-src|data-bg|poster)\s*=\s*["'])(?P<url>/[^"'#?]*)(?P<rest>[^"']*)(?P<end>["'])""",
    re.I,
)
CSS_URL = re.compile(r"""url\(\s*(?P<q>["']?)(?P<url>/[^"'#?)]*)(?P<rest>[^)"']*)(?P=q)\s*\)""", re.I)
ESCAPED = re.compile(
    r"""(?<=["'])(?P<url>\\/(?:wp-content|wp-includes)(?:\\/[^"'\\]+)+)"""
)


def is_local(url_path: str) -> bool:
    path = unquote(urlsplit(url_path).path)
    if path in ("", "/"):
        return True
    if path.startswith("/wp-content/") or path.startswith("/wp-includes/"):
        return True
    target = ROOT / path.lstrip("/")
    if target.exists():
        return True
    if (ROOT / path.strip("/") / "index.html").exists():
        return True
    return False


def to_relative(from_file: Path, url_path: str) -> str:
    path = unquote(urlsplit(url_path).path)
    if path in ("", "/"):
        target = ROOT
    else:
        target = ROOT / path.lstrip("/")
        if not target.exists() and (ROOT / path.strip("/") / "index.html").exists():
            target = ROOT / path.strip("/")
    rel = os.path.relpath(target, from_file.parent).replace("\\", "/")
    if target.is_dir() or str(target).endswith("index.html") or path.endswith("/"):
        if not rel.endswith("/"):
            rel += "/"
    if not rel.startswith((".", "/")):
        rel = "./" + rel
    return rel


def rewrite_text(text: str, file: Path) -> str:
    def attr_sub(match: re.Match) -> str:
        url = match.group("url")
        if not is_local(url):
            return match.group(0)
        return f"{match.group('prefix')}{to_relative(file, url)}{match.group('rest')}{match.group('end')}"

    def css_sub(match: re.Match) -> str:
        url = match.group("url")
        if "\\" in url or not is_local(url):
            return match.group(0)
        quote = match.group("q") or ""
        return f"url({quote}{to_relative(file, url)}{match.group('rest')}{quote})"

    def esc_sub(match: re.Match) -> str:
        raw = match.group("url").replace("\\/", "/")
        if not is_local(raw):
            return match.group(0)
        rel = to_relative(file, raw)
        return rel.replace("/", "\\/")

    def srcset_sub(match: re.Match) -> str:
        parts = []
        for part in match.group("body").split(","):
            bits = part.strip().split()
            if bits and bits[0].startswith("/") and is_local(bits[0]):
                bits[0] = to_relative(file, bits[0])
            parts.append(" ".join(bits) if bits else part)
        return f"{match.group('prefix')}{', '.join(parts)}{match.group('end')}"

    text = SRCSET.sub(srcset_sub, text)
    text = ATTR.sub(attr_sub, text)
    text = CSS_URL.sub(css_sub, text)
    text = ESCAPED.sub(esc_sub, text)
    return text


def main() -> None:
    changed = 0
    for file in ROOT.rglob("*"):
        if file.suffix.lower() not in {".html", ".css"}:
            continue
        original = file.read_text(encoding="utf-8", errors="replace")
        updated = rewrite_text(original, file)
        if updated != original:
            file.write_text(updated, encoding="utf-8", newline="\n")
            changed += 1
    print(f"updated {changed} files")


if __name__ == "__main__":
    main()
