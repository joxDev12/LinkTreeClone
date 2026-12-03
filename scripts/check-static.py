"""Check the files the built static page needs, without external services."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

ROOT = (Path(__file__).resolve().parents[1] / "src" / "dist").resolve()


class AssetReferences(HTMLParser):
    def __init__(self):
        super().__init__()
        self.references = set()

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag in {"img", "script", "source", "video"} and attributes.get("src"):
            self.references.add(attributes["src"])
        if tag == "link" and attributes.get("href"):
            self.references.add(attributes["href"])
        if tag == "use" and attributes.get("href"):
            self.references.add(attributes["href"])


parser = AssetReferences()
parser.feed((ROOT / "index.html").read_text(encoding="utf-8"))
local = set()
for value in parser.references:
    url = urlsplit(value)
    if not url.scheme and not url.netloc and url.path:
        path = urlsplit(urljoin("https://example.test/", value)).path
        local.add((ROOT / unquote(path).lstrip("/")).resolve())

for name in ("css/style.css", "assets/vendor/bootstrap.bundle.min.js"):
    path = (ROOT / name).resolve()
    if path not in local:
        raise SystemExit(f"Generated file not referenced by index.html: {name}")

missing = sorted(str(path) for path in local
                 if not path.is_relative_to(ROOT) or not path.is_file() or path.stat().st_size == 0)
if missing:
    raise SystemExit("Missing or invalid local assets:\n" + "\n".join(missing))
print(f"Verified {len(local)} local assets referenced by index.html")
