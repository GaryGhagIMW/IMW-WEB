"""Mirror https://imw.ca into www/ as a static 1:1 copy for GitHub Pages."""

from __future__ import annotations

import re
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "www"
HOSTS = {"imw.ca", "www.imw.ca"}
START_SITEMAPS = [
    "https://imw.ca/page-sitemap.xml",
    "https://imw.ca/liquid-portfolio-sitemap.xml",
    "https://imw.ca/liquid-portfolio-category-sitemap.xml",
]
SEED = ["https://imw.ca/"]
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)
SKIP_PARTS = (
    "/wp-admin/",
    "/wp-json/",
    "/xmlrpc.php",
    "/feed/",
    "/comments/",
    "admin-ajax.php",
    "/wp-login.php",
)
TEXT_EXT = {".html", ".css", ".js", ".svg", ".json", ".xml", ".txt", ".map"}
ASSET_EXT = {
    ".css", ".js", ".mjs", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg",
    ".ico", ".woff", ".woff2", ".ttf", ".eot", ".otf", ".mp4", ".webm", ".pdf",
    ".avif", ".map", ".json",
}

ctx = ssl.create_default_context()
seen: set[str] = set()
saved: dict[str, Path] = {}
failed: list[tuple[str, str]] = []


def fetch(url: str) -> tuple[bytes, str, str]:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, context=ctx, timeout=60) as resp:
        data = resp.read()
        ctype = resp.headers.get("Content-Type", "")
        final = resp.geturl()
        return data, ctype, final


def strip_query(url: str) -> str:
    parts = urllib.parse.urlsplit(url)
    return urllib.parse.urlunsplit((parts.scheme, parts.netloc, parts.path, "", ""))


def is_html_path(path: str, ctype: str) -> bool:
    low = path.lower()
    if "text/html" in ctype:
        return True
    if any(low.endswith(ext) for ext in ASSET_EXT):
        return False
    return True


def local_path(url: str, ctype: str) -> Path:
    parts = urllib.parse.urlsplit(strip_query(url))
    path = urllib.parse.unquote(parts.path)
    if not path or path == "/":
        return OUT / "index.html"
    path = path.lstrip("/")
    if is_html_path("/" + path, ctype):
        if path.endswith("/"):
            return OUT / path / "index.html"
        if "." not in Path(path).name:
            return OUT / path / "index.html"
        if path.endswith(".html"):
            return OUT / path
        return OUT / path / "index.html"
    return OUT / path


def should_skip(url: str) -> bool:
    low = url.lower()
    return any(part in low for part in SKIP_PARTS)


def normalize_candidate(raw: str, base: str) -> str | None:
    raw = raw.strip().strip("'\"")
    raw = raw.replace("\\/", "/")
    if not raw or raw.startswith(("data:", "mailto:", "tel:", "javascript:", "#")):
        return None
    if raw.startswith("//"):
        raw = "https:" + raw
    elif raw.startswith("/"):
        raw = "https://imw.ca" + raw
    elif raw.startswith("http"):
        pass
    else:
        return None
    parts = urllib.parse.urlsplit(raw)
    host = parts.netloc.lower().split(":")[0]
    if host not in HOSTS:
        return None
    if should_skip(parts.path):
        return None
    clean = urllib.parse.urlunsplit(("https", "imw.ca", parts.path or "/", "", ""))
    return clean


FINDERS = [
    re.compile(r"https?:\\?/\\?/imw\.ca[^\"'\\\s)>]+", re.I),
    re.compile(r"//imw\.ca[^\"'\\\s)>]+", re.I),
    re.compile(r"(?:href|src|data-src|data-lazy-src|data-bg|data-background|poster)\s*=\s*[\"']([^\"']+)[\"']", re.I),
    re.compile(r"url\(\s*[\"']?([^\"')]+)[\"']?\s*\)", re.I),
    re.compile(r"(?:data-lazy-srcset|srcset)\s*=\s*[\"']([^\"']+)[\"']", re.I),
]


def extract_urls(text: str, base: str) -> set[str]:
    found: set[str] = set()
    for match in FINDERS[0].finditer(text):
        url = normalize_candidate(match.group(0), base)
        if url:
            found.add(url)
    for match in FINDERS[1].finditer(text):
        url = normalize_candidate(match.group(0), base)
        if url:
            found.add(url)
    for match in FINDERS[2].finditer(text):
        url = normalize_candidate(match.group(1), base)
        if url:
            found.add(url)
    for match in FINDERS[3].finditer(text):
        url = normalize_candidate(match.group(1), base)
        if url:
            found.add(url)
    for match in FINDERS[4].finditer(text):
        for part in match.group(1).split(","):
            token = part.strip().split(" ")[0]
            url = normalize_candidate(token, base)
            if url:
                found.add(url)
    return found


def sitemap_urls() -> list[str]:
    urls = list(SEED)
    for sm in START_SITEMAPS:
        try:
            data, _, _ = fetch(sm)
            text = data.decode("utf-8", "replace")
            urls.extend(re.findall(r"<loc>\s*([^<]+)\s*</loc>", text))
        except Exception as exc:  # noqa: BLE001
            failed.append((sm, str(exc)))
    cleaned = []
    for url in urls:
        norm = normalize_candidate(url.strip(), "https://imw.ca/")
        if norm and norm not in cleaned:
            cleaned.append(norm)
    return cleaned


def save_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def is_asset(url: str) -> bool:
    path = urllib.parse.urlsplit(url).path.lower()
    if path.startswith("/wp-content/") or path.startswith("/wp-includes/"):
        return True
    return any(path.endswith(ext) for ext in ASSET_EXT)


def crawl() -> None:
    seeds = sitemap_urls()
    seed_keys = {strip_query(url) for url in seeds}
    queue = deque(seeds)
    print(f"Seed URLs: {len(queue)}", flush=True)
    while queue:
        url = queue.popleft()
        key = strip_query(url)
        if key in seen or should_skip(url):
            continue
        if key not in seed_keys and not is_asset(key):
            continue
        seen.add(key)
        path = local_path(url, "text/html" if key in seed_keys else "application/octet-stream")
        if path.exists() and path.stat().st_size > 0 and path.suffix.lower() != "":
            data = path.read_bytes()
            ctype = "text/html" if path.name == "index.html" else "application/octet-stream"
            if path.suffix.lower() == ".css":
                ctype = "text/css"
            elif path.suffix.lower() == ".js":
                ctype = "application/javascript"
        else:
            try:
                data, ctype, _final = fetch(url)
            except Exception as exc:  # noqa: BLE001
                failed.append((url, str(exc)))
                print(f"FAIL {url} :: {exc}", flush=True)
                continue
            if key in seed_keys and "text/html" not in ctype.lower():
                failed.append((url, f"not html: {ctype}"))
                continue
            path = local_path(url, ctype if key in seed_keys else "application/octet-stream")
            save_bytes(path, data)
            print(f"OK {url} -> {path.relative_to(ROOT)} ({len(data)} bytes)", flush=True)
        saved[key] = path
        name = path.name.lower()
        if path.suffix.lower() in {".css", ".js", ".svg"} or name == "index.html" or "text/html" in ctype or "text/css" in ctype or "javascript" in ctype:
            text = data.decode("utf-8", "replace")
            base = key if key.endswith("/") else key + "/"
            for found in extract_urls(text, base):
                found_key = strip_query(found)
                if found_key in seen:
                    continue
                if found_key in seed_keys or is_asset(found_key):
                    queue.append(found)
    print(f"Downloaded {len(saved)} files, failed {len(failed)}", flush=True)


def rewrite_tree() -> None:
    replacements = [
        ("https:\\/\\/www.imw.ca", ""),
        ("http:\\/\\/www.imw.ca", ""),
        ("https:\\/\\/imw.ca", ""),
        ("http:\\/\\/imw.ca", ""),
        ("https://www.imw.ca", ""),
        ("http://www.imw.ca", ""),
        ("https://imw.ca", ""),
        ("http://imw.ca", ""),
        ("//imw.ca", ""),
        ("\\/\\/imw.ca", ""),
    ]
    query_re = re.compile(r"((?:/wp-content|/wp-includes|/wp-json)[^\"'\\\s>]*)\?[^\"'\\\s>]*")
    count = 0
    for file in OUT.rglob("*"):
        if not file.is_file():
            continue
        if file.suffix.lower() not in TEXT_EXT and file.name.lower() not in {"index.html"}:
            if file.suffix.lower() not in {".html", ".css", ".js", ".svg"}:
                continue
        raw = file.read_bytes()
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            continue
        new = text
        for old, repl in replacements:
            new = new.replace(old, repl)
        new = query_re.sub(r"\1", new)
        if new != text:
            file.write_text(new, encoding="utf-8", newline="\n")
            count += 1
    print(f"Rewrote {count} text files to root-relative links")


def main() -> None:
    if OUT.exists():
        print(f"Output exists: {OUT}")
    OUT.mkdir(parents=True, exist_ok=True)
    crawl()
    rewrite_tree()
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    (OUT / "CNAME").write_text("imw.ca\n", encoding="utf-8")
    report = OUT / "_mirror-report.txt"
    lines = [
        f"files: {len(saved)}",
        f"failed: {len(failed)}",
        "",
        "FAILED",
    ]
    lines.extend(f"{url} :: {err}" for url, err in failed)
    report.write_text("\n".join(lines), encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
