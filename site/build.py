"""Build index.html from docs/brighthire-prep.md and site/cards.json.

Run from the repo root:  python3 site/build.py
Needs:  pip install markdown
"""
import json
import pathlib
import re

import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "docs" / "brighthire-prep.md"
TEMPLATE = ROOT / "site" / "template.html"
CARDS = ROOT / "site" / "cards.json"
OUT = ROOT / "index.html"

# Which view each "## " section of the doc goes to. Anything unlisted goes to the guide.
SCRIPT = {
    "Cold call script",
    "Objections: the Mr. Miyagi method",
    "After they show interest: qualify and book",
    "Gatekeepers and voicemails",
}
PRACTICE = {"Practice plan and interview talking points"}

TAGS = {"30MPC": "30mpc", "OCC": "occ", "BH": "bh", "New": "new"}


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def render(md_text, sec_id):
    html = markdown.markdown(md_text, extensions=["tables", "sane_lists"])
    # Source tags: <strong>[30MPC]</strong> -> coloured chip.
    for label, cls in TAGS.items():
        chip = f'<span class="tag tag-{cls}">{label}</span>'
        html = html.replace(f"<strong>[{label}]</strong>", chip)
        html = re.sub(rf"(?<![\w>])\[{label}\](?!\()", chip, html)
    html = html.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    # Task lists become checkboxes that the page remembers.
    count = 0

    def box(match):
        nonlocal count
        count += 1
        cid = f"{sec_id}-drill-{count}"
        return f'<li><input type="checkbox" id="{cid}"><label for="{cid}">{match.group(1)}</label></li>'

    if "<li>[ ] " in html:
        html = re.sub(r"<li>\[ \] (.*?)</li>", box, html, flags=re.S)
        html = re.sub(r"<ul>(\s*<li><input)", r'<ul class="drill">\1', html)
    html = html.replace('<a href="http', '<a rel="noopener" href="http')
    return html


def main():
    text = SRC.read_text(encoding="utf-8").replace("\\[", "[").replace("\\]", "]")
    parts = re.split(r"^## (.+)$", text, flags=re.M)
    views = {"guide": [], "script": [], "practice": []}
    for title, body in zip(parts[1::2], parts[2::2]):
        title = title.strip()
        view = "script" if title in SCRIPT else "practice" if title in PRACTICE else "guide"
        sid = slug(title)
        inner = render(body, sid)
        views[view].append(f'<section id="s-{sid}">\n<h2>{title}</h2>\n{inner}\n</section>')

    cards = json.loads(CARDS.read_text(encoding="utf-8"))
    page = TEMPLATE.read_text(encoding="utf-8")
    page = page.replace("<!--GUIDE-->", "\n".join(views["guide"]))
    page = page.replace("<!--SCRIPT-->", "\n".join(views["script"]))
    page = page.replace("<!--PRACTICE-->", "\n".join(views["practice"]))
    page = page.replace("<!--CARDS-->", json.dumps(cards, ensure_ascii=False).replace("</", "<\\/"))
    OUT.write_text(page, encoding="utf-8")
    n = sum(len(d["cards"]) for d in cards["decks"])
    print(f"wrote {OUT.relative_to(ROOT)}: {len(page) // 1024} KB, {n} cards, "
          + ", ".join(f"{k} {len(v)} sections" for k, v in views.items()))


if __name__ == "__main__":
    main()
