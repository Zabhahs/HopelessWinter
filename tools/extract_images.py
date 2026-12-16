import json, sys, base64, os
src, outdir = sys.argv[1], sys.argv[2]
for line in open(src, encoding="utf-8"):
    try: rec = json.loads(line)
    except Exception: continue
    msg = rec.get("message") or {}
    content = msg.get("content")
    if rec.get("type") != "user" or not isinstance(content, list): continue
    if not any(isinstance(p, dict) and p.get("type") == "text" and "tossed around" in p.get("text", "") and "Miyagi" in p.get("text", "") for p in content): continue
    n = 0
    for p in content:
        if isinstance(p, dict) and p.get("type") == "image":
            s = p.get("source", {})
            if s.get("type") == "base64":
                n += 1
                ext = s.get("media_type", "image/png").split("/")[-1]
                path = os.path.join(outdir, f"img-{n:02d}.{ext}")
                open(path, "wb").write(base64.b64decode(s["data"]))
                print(path, os.path.getsize(path))
    print("images:", n)
    break
