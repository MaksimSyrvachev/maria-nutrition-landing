"""Inlines Phosphor icons into src.html -> index.html. Usage: python3 build.py"""
import re, pathlib

root = pathlib.Path(__file__).parent
# Payment link for all "buy" buttons. Replace with the real payment URL when it exists.
PAY_URL = "https://auth.robokassa.ru/merchant/Invoice/XzJ1RekQkECqoDfShPOUcw"

src = (root / "src.html").read_text(encoding="utf-8")

def icon(m):
    name, _, cls = m.group(1).partition("|")
    svg = (root / "icons" / f"{name}.svg").read_text(encoding="utf-8").strip()
    return svg.replace("<svg ", f'<svg class="ic {cls}" aria-hidden="true" focusable="false" ', 1)

out = re.sub(r"\{\{i:([^}]+)\}\}", icon, src).replace("{{PAY_URL}}", PAY_URL)
(root / "index.html").write_text(out, encoding="utf-8")
print("built index.html", len(out), "bytes; em-dashes:", out.count("—") + out.count("–"))
