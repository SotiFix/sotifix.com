from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
root=Path(__file__).resolve().parent.parent
class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[]
    def handle_starttag(self,tag,attrs):
        for key,value in attrs:
            if key in ("href","src") and value:
                self.links.append(value)
errors=[]
for page in root.rglob("index.html"):
    if any(part in {".venv","static-collected",".git","templates"} for part in page.relative_to(root).parts):
        continue
    p=Links();p.feed(page.read_text(encoding="utf-8"))
    for ref in p.links:
        url=urlsplit(ref)
        if url.scheme or url.netloc or not url.path:
            continue
        target=(root / unquote(url.path.lstrip("/"))) if url.path.startswith("/") else (page.parent / unquote(url.path))
        if target.is_dir():
            target/= "index.html"
        if not target.is_file():
            errors.append(f"{page.relative_to(root)}: {ref}")
if errors:
    raise SystemExit("\n".join(errors))
print("Static page links OK")
