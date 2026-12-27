"""Build the single offline page: python build.py

Puts the fonts and node-forge into src/index.html, adds a security policy that
allows only those two scripts, and writes dist/bills-ssl-tool.html.
"""
import base64
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(path):
    return (ROOT / path).read_bytes().decode("utf-8").replace("\r\n", "\n")


def csp_hash(script):
    return "'sha256-" + base64.b64encode(hashlib.sha256(script.encode()).digest()).decode() + "'"


page = read("src/index.html")
fonts = read("vendor/fonts.html").strip()
forge = re.sub(r"\n?//# sourceMappingURL=\S+\s*$", "", read("vendor/forge-1.4.6.min.js"))
licence = read("vendor/forge-LICENSE").replace("--", "- -").strip()
font_licence = read("vendor/OFL.txt").replace("--", "- -").strip()

assert page.count("<!-- BUILD:HEAD -->") == 1 and page.count("<script>") == 1
assert not re.search(r"</script|<!--|<script", forge, re.I)

app = page[page.index("<script>") + len("<script>"):page.rindex("</script>")]
policy = (
    f"default-src 'none'; script-src {csp_hash(forge)} {csp_hash(app)}; "
    "style-src 'unsafe-inline'; font-src data:; img-src data:; base-uri 'none'; form-action 'none'"
)
head = f"""<!-- Security policy: only the two scripts in this file may run, and the page cannot contact any server.
     Built from src/index.html. Edit that file and run build.py, not this one: changing a script here stops the page working. -->
<meta http-equiv="Content-Security-Policy" content="{policy}">
<meta name="referrer" content="no-referrer">
{fonts}
<!-- License of both fonts:
{font_licence}
-->
<!-- node-forge 1.4.6 license:
{licence}
-->
<script>{forge}</script>"""

out = ROOT / "dist" / "bills-ssl-tool.html"
out.parent.mkdir(exist_ok=True)
out.write_bytes(page.replace("<!-- BUILD:HEAD -->", head).encode("utf-8"))
print(f"{out.relative_to(ROOT)}: {out.stat().st_size:,} bytes")
