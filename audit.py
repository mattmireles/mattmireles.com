import re, os, urllib.parse, sys
root='public'
refs=set()
pat=re.compile(r'(?:https?:)?//mattmireles\.com(/[^\s"\'<>\\)]+)')
for dirpath,_,files in os.walk(root):
    for fn in files:
        if fn.endswith(('.html','.css','.js')):
            text=open(os.path.join(dirpath,fn),encoding='utf-8',errors='ignore').read()
            for m in pat.finditer(text):
                u=m.group(1).split('?')[0].split('#')[0].replace('\\/','/')
                refs.add(u)
skip=re.compile(r'(/wp-json|admin-ajax|xmlrpc|df-gravityforms-divi-plugin-premium|^/coach/|^/post/|/fotograf$|/plugins/gravityforms$|/gravityforms/images$|/dist/$|/Divi/images$|/builder/images$|/assets/vendors$|^/wp-content/uploads/2013/05/fotograf)')
out=[]
for u in sorted(refs):
    if skip.search(u): continue
    uq=urllib.parse.unquote(u)
    if u.endswith('/') or '.' not in os.path.basename(uq):
        p=os.path.join(root,uq.strip('/'),'index.html') if uq!='/' else os.path.join(root,'index.html')
    else:
        p=os.path.join(root,uq.lstrip('/'))
    if not os.path.exists(p): out.append('https://mattmireles.com'+u)
open('missing-loop.txt','w').write('\n'.join(out))
print(len(out))
