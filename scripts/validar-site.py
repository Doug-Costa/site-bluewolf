"""Valida todas as paginas HTML, links internos, imagens, JSON-LD, sitemap.xml e conformidade."""
import json
import re
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORBIDDEN = [
    "na raiz do problema",
    "resíduos metabólicos",
    "resultado garantido",
    "elimina a dor",
    "+500 atletas",
    "24/7",
]


class AuditParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.h1_count = 0
        self.in_main = False
        self.main_text = []
        self.in_script = False
        self.script_type = ""
        self.script_buf = []
        self.jsonlds = []
        self.links = []
        self.imgs = []
        self.title = ""
        self.in_title = False
        self.desc = ""
        self.canonical = ""
        self.og_image = ""
        self.lang = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang", "")
        if tag == "h1":
            self.h1_count += 1
        if tag == "main":
            self.in_main = True
        if tag == "title":
            self.in_title = True
        if tag == "meta":
            if a.get("name") == "description":
                self.desc = a.get("content", "")
            if a.get("property") == "og:image":
                self.og_image = a.get("content", "")
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href", "")
        if tag == "script":
            self.in_script = True
            self.script_type = a.get("type", "")
            self.script_buf = []
        if tag == "a":
            self.links.append(a)
        if tag == "img":
            self.imgs.append(a)

    def handle_endtag(self, tag):
        if tag == "main":
            self.in_main = False
        if tag == "title":
            self.in_title = False
        if tag == "script":
            if self.script_type == "application/ld+json":
                self.jsonlds.append("".join(self.script_buf))
            self.in_script = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.in_script:
            self.script_buf.append(data)
        elif self.in_main:
            self.main_text.append(data)


def main():
    html_files = sorted(ROOT.rglob("*.html"))
    print(f"Total HTML files: {len(html_files)}")

    errors = []
    warnings = []
    titles = set()
    descs = set()

    for f in html_files:
        rel = f.relative_to(ROOT).as_posix()
        raw = f.read_text(encoding="utf-8")
        p = AuditParser()
        p.feed(raw)

        if p.lang != "pt-BR":
            errors.append(f"{rel}: missing lang=pt-BR")
        if p.h1_count != 1:
            errors.append(f"{rel}: h1_count={p.h1_count}")
        if not p.canonical:
            errors.append(f"{rel}: missing canonical")
        if not p.og_image:
            errors.append(f"{rel}: missing og:image")
        if p.title in titles:
            errors.append(f"{rel}: duplicate title {p.title}")
        titles.add(p.title)
        if p.desc in descs:
            errors.append(f"{rel}: duplicate desc")
        descs.add(p.desc)
        if len(p.title) > 65:
            warnings.append(f"{rel}: title len {len(p.title)} ({p.title})")
        if not (120 <= len(p.desc) <= 165):
            warnings.append(f"{rel}: desc len {len(p.desc)}")

        for idx, jtxt in enumerate(p.jsonlds):
            try:
                json.loads(jtxt)
                if "[" in jtxt and "Preencher" in jtxt:
                    errors.append(f"{rel}: placeholder inside JSON-LD #{idx}")
            except Exception as exc:
                errors.append(f"{rel}: invalid JSON-LD #{idx}: {exc}")

        for a in p.links:
            href = a.get("href", "")
            if a.get("target") == "_blank" and "noopener" not in a.get("rel", ""):
                errors.append(f"{rel}: target=_blank without noopener on {href}")
            if href and not href.startswith(("http://", "https://", "tel:", "mailto:", "#")):
                clean = href.split("#")[0].split("?")[0]
                if clean == "":
                    target = f.parent / "index.html"
                elif clean.startswith("/"):
                    target = ROOT / clean.lstrip("/")
                else:
                    target = (f.parent / clean).resolve()
                if target.is_dir():
                    target = target / "index.html"
                if not target.exists():
                    errors.append(f"{rel}: broken link {href} -> {target}")

        for im in p.imgs:
            src = im.get("src", "")
            if not im.get("alt"):
                errors.append(f"{rel}: img missing alt ({src})")
            if not im.get("width") or not im.get("height"):
                errors.append(f"{rel}: img missing width/height ({src})")
            target = (ROOT / src.lstrip("/")).resolve() if src.startswith("/") else (f.parent / src).resolve()
            if not target.exists():
                errors.append(f"{rel}: broken img {src}")

        low = raw.lower()
        for phrase in FORBIDDEN:
            if phrase in low:
                errors.append(f"{rel}: forbidden phrase found: {phrase}")

        words = len(re.findall(r"\w+", " ".join(p.main_text)))
        if rel in (
            "fisioterapia/index.html",
            "quiropraxia/index.html",
            "recovery/index.html",
            "preparacao-fisica/index.html",
        ):
            print(
                f"  Service {rel}: {words} words, {len(p.jsonlds)} JSON-LD, "
                f"title={len(p.title)}c, desc={len(p.desc)}c"
            )

    tree = ET.parse(ROOT / "sitemap.xml")
    urls = tree.getroot().findall("{http://www.sitemaps.org/schemas/sitemap/0.9}url")
    print(f"sitemap.xml valid XML with {len(urls)} URLs")
    print(f"robots.txt exists: {(ROOT / 'robots.txt').exists()}")
    print(f"llms.txt exists: {(ROOT / 'llms.txt').exists()}")
    print(f"ERRORS: {len(errors)}")
    for e in errors:
        print("  ERR:", e)
    print(f"WARNINGS: {len(warnings)}")
    for w in warnings:
        print("  WARN:", w)


if __name__ == "__main__":
    main()
