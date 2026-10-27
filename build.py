"""Inlines Phosphor icons into src.html -> index.html. Usage: python3 build.py"""
import re, pathlib

root = pathlib.Path(__file__).parent
src = (root / "src.html").read_text(encoding="utf-8")

def icon(m):
    name, _, cls = m.group(1).partition("|")
    svg = (root / "icons" / f"{name}.svg").read_text(encoding="utf-8").strip()
    return svg.replace("<svg ", f'<svg class="ic {cls}" aria-hidden="true" focusable="false" ', 1)

out = re.sub(r"\{\{i:([^}]+)\}\}", icon, src)
(root / "index.html").write_text(out, encoding="utf-8")
print("built index.html", len(out), "bytes; em-dashes:", out.count("—") + out.count("–"))
