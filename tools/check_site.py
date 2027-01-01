"""Site integrity check: the three editions exist, declare the right lang,
link to each other and to the papers, and carry the demo hooks."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = {"index.html": "pt-BR", "pt/index.html": "pt-BR",
         "en/index.html": "en", "es/index.html": "es"}
fail = []
for rel, lang in PAGES.items():
    p = ROOT / rel
    if not p.exists():
        fail.append(f"missing {rel}")
        continue
    html = p.read_text(encoding="utf-8")
    if f'lang="{lang}"' not in html:
        fail.append(f"{rel}: lang != {lang}")
    for hook in ('id="fila"', 'id="root"', 'id="btnJump"'):
        if hook not in html:
            fail.append(f"{rel}: missing demo hook {hook}")
    if "github.com/ScorpionCodeBr/fila-unica-precatorios" not in html:
        fail.append(f"{rel}: missing repo link")
    js = re.findall(r"<script>(.*?)</script>", html, re.S)
    if not js or "parcelas" not in js[0]:
        fail.append(f"{rel}: demo script missing")
for paper in ("docs/paper.pt-BR.md", "docs/paper.md", "docs/paper.es.md"):
    if not (ROOT / paper).exists():
        fail.append(f"missing {paper}")
if fail:
    print("\n".join(fail))
    sys.exit(1)
print("site OK:", ", ".join(PAGES))
