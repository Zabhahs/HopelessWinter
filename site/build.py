"""Build index.html from docs/brighthire-prep.md, docs/products.md, scripts/v*.md and site/cards.json.

Run from the repo root:  python3 site/build.py
Needs:  pip install markdown
"""
import html
import json
import pathlib
import re

import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "docs" / "brighthire-prep.md"
TEMPLATE = ROOT / "site" / "template.html"
CARDS = ROOT / "site" / "cards.json"
PRODUCTS = ROOT / "docs" / "products.md"
SCRIPTS = ROOT / "scripts"
OUT = ROOT / "index.html"

# Which view each "## " section of the doc goes to. Anything unlisted goes to the guide.
SCRIPT = {
    "Cold call script",
    "Objections: the Mr. Miyagi method",
    "After they show interest: qualify and book",
    "Gatekeepers and voicemails",
}
PRACTICE = {"Practice plan and interview talking points"}

TAGS = {"30MPC": "30mpc", "OCC": "occ", "BH": "bh", "New": "new", "You": "you", "SZ": "sz"}


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def render(md_text, sec_id):
    html = markdown.markdown(md_text, extensions=["tables", "sane_lists"])
    # Source tags: <strong>[30MPC]</strong> -> coloured chip.
    for label, cls in TAGS.items():
        chip = f'<span class="tag tag-{cls}">{label}</span>'
        html = html.replace(f"<strong>[{label}]</strong>", chip)
        # <strong>[OCC] Part 1</strong> -> chip, then "Part 1" in plain text.
        html = re.sub(rf"<strong>\[{label}\]\s*([^<]*)</strong>", lambda m: f"{chip} {m.group(1)}", html)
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


def load_versions():
    """One entry per scripts/v<N>-<originator>.md, in version order."""
    found = []
    for path in SCRIPTS.glob("v[0-9]*.md"):
        found.append((int(re.match(r"v(\d+)", path.name).group(1)), path))
    versions = []
    for number, path in sorted(found):
        text = path.read_text(encoding="utf-8").replace("\\[", "[").replace("\\]", "]")
        parts = re.split(r"^## (.+)$", text, flags=re.M)
        meta = {}
        for key, value in re.findall(r"^\|\s*([A-Za-z][\w ]*?)\s*\|\s*(.+?)\s*\|\s*$", parts[0], flags=re.M):
            meta[key] = value
        vid = f"v{number}"
        flow_path = path.with_suffix(".flow.json")
        flow = load_flow(flow_path, text) if flow_path.exists() else None
        # Each step points at its script heading, and each heading at the step that starts it.
        first = {}
        for nid, node in (flow["nodes"] if flow else {}).items():
            src = node.pop("src", None)
            if not src:
                continue
            i, h2, h3 = src
            sid = f"{vid}-{slug(h2)}"
            node["at"] = f"h-{sid}-{slug(h3)}" if h3 else f"s-{sid}"
            node["where"] = h3 or h2
            if (h2, h3) not in first or i < first[(h2, h3)][0]:
                first[(h2, h3)] = (i, nid)

        def practice(h2, h3):
            hit = first.get((h2, h3))
            if not hit:
                return ""
            return (f'<p class="practice"><button class="btn go-live" data-version="{vid}" data-node="{hit[1]}">'
                    "Practice this in Live call</button></p>")

        sections = []
        for title, body in zip(parts[1::2], parts[2::2]):
            title = title.strip()
            sid = f"{vid}-{slug(title)}"
            inner = render(body, sid)
            subs = iter(re.findall(r"^### (.+)$", body, flags=re.M))

            def mark(match, title=title, sid=sid, subs=subs):
                h3 = next(subs).strip()
                return f'<h3 id="h-{sid}-{slug(h3)}">{match.group(1)}</h3>{practice(title, h3)}'

            inner = re.sub(r"<h3[^>]*>(.*?)</h3>", mark, inner, flags=re.S)
            sections.append(f'<section id="s-{sid}">\n<h2>{html.escape(title)}</h2>{practice(title, "")}\n{inner}\n</section>')
        versions.append({"id": vid, "file": path.name, "meta": meta, "sections": sections, "flow": flow})
    return versions


QUOTED = re.compile(r'"([^"\n]+)"')
TAG_RE = re.compile(r"\[(" + "|".join(TAGS) + r")\]")


def load_flow(path, script_text):
    """Read scripts/<version>.flow.json and fill in each line from the script itself.

    A flow holds the routing for the Live call tab. Its "say" entries are the start of a
    spoken line (or the whole line). The full wording and the source tags are taken from the
    script file, so a flow cannot drift from the version it belongs to. A line that is not
    in the script stops the build.
    """
    flow = json.loads(path.read_text(encoding="utf-8"))
    spoken = []
    h2 = h3 = ""
    for i, raw in enumerate(script_text.splitlines()):
        if raw.startswith("## "):
            h2, h3 = raw[3:].strip(), ""
            continue
        if raw.startswith("### "):
            h3 = raw[4:].strip()
            continue
        tags = list(dict.fromkeys(TAG_RE.findall(raw)))
        spoken += [(m.group(1), tags, (i, h2, h3)) for m in QUOTED.finditer(raw)]
    problems = []

    def find(key):
        hits = [s for s in spoken if s[0] == key] or [s for s in spoken if s[0].startswith(key)]
        texts = {s[0] for s in hits}
        if len(texts) != 1:
            problems.append(f'{"no line" if not texts else f"{len(texts)} different lines"} for "{key}"')
            return key, [], None
        # The same line can appear twice. Prefer a copy that carries tags.
        return max(hits, key=lambda s: len(s[1]))

    for nid, node in flow["nodes"].items():
        lines = []
        for entry in node.get("say", []):
            entry = {"line": entry} if isinstance(entry, str) else entry
            text, tags, where = find(entry["line"])
            # The step belongs to the script heading its first line sits under.
            if where and "src" not in node and where[1] and not entry.get("cue"):
                node["src"] = where
            line = {"t": text, "tags": entry.get("tags") or tags or node.get("tags", [])}
            if entry.get("cue"):
                line["cue"] = entry["cue"]
            lines.append(line)
        node["say"] = lines
        node.pop("tags", None)
        for opt in node.get("options", []):
            if opt["goto"] not in flow["nodes"]:
                problems.append(f'{nid}: option "{opt["label"]}" goes to unknown step "{opt["goto"]}"')
        if node.get("stage") not in flow["stages"]:
            problems.append(f'{nid}: stage "{node.get("stage")}" is not in the stages list')
    for obj in flow.get("objections", []):
        if obj["goto"] not in flow["nodes"]:
            problems.append(f'objection "{obj["label"]}" goes to unknown step "{obj["goto"]}"')
    for route in flow.get("routes", []):
        for key, value in route.get("swap", {}).items():
            for nid in (key, value):
                if nid not in flow["nodes"]:
                    problems.append(f'call "{route["id"]}" swaps unknown step "{nid}"')
    if flow["start"] not in flow["nodes"]:
        problems.append(f'start step "{flow["start"]}" does not exist')
    if problems:
        raise SystemExit(f"{path.name}:\n  " + "\n  ".join(problems))
    return flow


def version_html(versions):
    """The version picker and one hidden block per version."""
    chips = ['<div class="filter versions" role="group" aria-label="Script version">',
             '<span class="lbl">Version</span>']
    blocks = []
    for v in versions:
        # Short label from the file name: v2-call-script-skill.md -> "Call script skill".
        who = re.sub(r"^v\d+-?", "", v["file"][:-3]).replace("-", " ").capitalize() or v["id"]
        who = re.sub(r"\b30mpc\b", "30MPC", who, flags=re.I)
        full = html.escape(v["meta"].get("Originator", who), quote=True)
        latest = " · study this one" if v is versions[-1] and len(versions) > 1 else ""
        chips.append(f'<button class="chip vchip" data-version="{v["id"]}" aria-pressed="false" title="{full}">'
                     f'<b>{v["id"].upper()}</b> {html.escape(who)}{latest}</button>')
        rows = "".join(f"<div><dt>{html.escape(k)}</dt><dd>{html.escape(val)}</dd></div>"
                       for k, val in v["meta"].items())
        rows += f'<div><dt>File</dt><dd><code>scripts/{html.escape(v["file"])}</code></dd></div>'
        blocks.append(f'<div class="version" data-version="{v["id"]}" hidden>\n<dl class="vmeta">{rows}</dl>\n'
                      + "\n".join(v["sections"]) + "\n</div>")
    chips.append("</div>")
    return "\n".join(chips), "\n".join(blocks)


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

    # The script view shows every version in scripts/. Without any, it falls back to the doc's own script sections.
    versions = load_versions()
    picker, blocks = version_html(versions) if versions else ("", "\n".join(views["script"]))

    cards = json.loads(CARDS.read_text(encoding="utf-8"))
    page = TEMPLATE.read_text(encoding="utf-8")
    page = page.replace("<!--GUIDE-->", "\n".join(views["guide"]))
    bits = re.split(r"^## (.+)$", PRODUCTS.read_text(encoding="utf-8"), flags=re.M)
    page = page.replace("<!--PRODUCTS-->", "\n".join(
        f'<section id="s-{slug(t)}">\n<h2>{html.escape(t.strip())}</h2>\n{render(b, slug(t))}\n</section>'
        for t, b in zip(bits[1::2], bits[2::2])))
    page = page.replace("<!--VERSIONS-->", picker)
    page = page.replace("<!--SCRIPT-->", blocks)
    page = page.replace("<!--PRACTICE-->", "\n".join(views["practice"]))
    page = page.replace("<!--CARDS-->", json.dumps(cards, ensure_ascii=False).replace("</", "<\\/"))
    flows = {v["id"]: v["flow"] for v in versions if v["flow"]}
    page = page.replace("<!--FLOWS-->", json.dumps(flows, ensure_ascii=False).replace("</", "<\\/"))
    OUT.write_text(page, encoding="utf-8")
    n = sum(len(d["cards"]) for d in cards["decks"])
    print(f"wrote {OUT.relative_to(ROOT)}: {len(page) // 1024} KB, {n} cards, "
          + ", ".join(f"{k} {len(v)} sections" for k, v in views.items() if k != "script" or not versions)
          + "".join(f", script {v['id']} {len(v['sections'])} sections"
                    + (f" and {len(v['flow']['nodes'])} live steps" if v["flow"] else " (no live flow)")
                    for v in versions))


if __name__ == "__main__":
    main()
