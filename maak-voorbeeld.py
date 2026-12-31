"""Maakt voorbeeld.html: de hele site in één bestand (lettertypes en beelden erin)."""
import base64, json, pathlib, re
hier = pathlib.Path(__file__).parent
site = hier / "docs"
SOORT = {".webp": "image/webp", ".jpg": "image/jpeg", ".png": "image/png", ".woff2": "font/woff2"}
def data(pad):
    p = site / pad
    return f"data:{SOORT[p.suffix]};base64," + base64.b64encode(p.read_bytes()).decode()
html = (site / "index.html").read_text("utf-8")
beelden = {f"beelden/{p.name}": data(f"beelden/{p.name}") for p in sorted((site / "beelden").iterdir())}
html = re.sub(r"fonts/[\w-]+\.woff2", lambda m: data(m[0]), html)
html = re.sub(r'href="(beelden/[^"]+)"', lambda m: f'href="{beelden.pop(m[1])}"', html)
# Beelden staan er één keer in; een klein script zet ze op hun plaats.
html = re.sub(r'src="(beelden/[^"]+)"', r'data-src="\1"', html)
extra = "<script>{const B=" + json.dumps(beelden) + ";document.querySelectorAll('[data-src]').forEach(i=>i.src=B[i.dataset.src])}</script>\n</body>"
(hier / "voorbeeld.html").write_text(html.replace("</body>", extra), "utf-8")
