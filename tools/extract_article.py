import json, sys
src, out = sys.argv[1], sys.argv[2]
best = ""
for line in open(src, encoding="utf-8"):
    try: rec = json.loads(line)
    except Exception: continue
    msg = rec.get("message") or {}
    if rec.get("type") != "user" or msg.get("role") != "user": continue
    content = msg.get("content")
    parts = [content] if isinstance(content, str) else [p.get("text", "") for p in content if isinstance(p, dict) and p.get("type") == "text"]
    for t in parts:
        if "tossed around" in t and "Miyagi" in t and len(t) > len(best): best = t
open(out, "w", encoding="utf-8").write(best)
print(len(best), "chars;", len(best.split()), "words")
print(best[:600])
