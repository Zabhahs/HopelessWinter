import re,sys,html,os
src,dst=sys.argv[1],sys.argv[2]
for f in sorted(os.listdir(src)):
    t=open(os.path.join(src,f),encoding='utf-8',errors='replace').read()
    m=re.search(r'<title[^>]*>(.*?)</title>',t,re.S)
    title=html.unescape(m.group(1).strip()) if m else ''
    d=re.search(r'<meta[^>]+name="description"[^>]+content="([^"]*)"',t)
    desc=html.unescape(d.group(1)) if d else ''
    t=re.sub(r'(?s)<(script|style|noscript|svg|nav|footer|header)[^>]*>.*?</\1>',' ',t)
    t=re.sub(r'(?s)<!--.*?-->',' ',t)
    t=re.sub(r'</(p|h[1-6]|li|tr|div|section|figcaption|blockquote)>|<br\s*/?>','\n',t)
    t=html.unescape(re.sub(r'<[^>]+>',' ',t))
    lines=[re.sub(r'[ \t\xa0]+',' ',l).strip() for l in t.split('\n')]
    out=[];prev=None
    for l in lines:
        if l and l!=prev: out.append(l)
        prev=l
    open(os.path.join(dst,f.replace('.html','.txt')),'w').write(f'TITLE: {title}\nDESC: {desc}\n\n'+'\n'.join(out))
