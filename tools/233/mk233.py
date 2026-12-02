#!/usr/bin/env python3
"""233 乐园 H5 版：从 B站 包做出一份去掉 B站 SDK、关注门槛、站外引导的 H5 包
用法：python3 mk233.py <game> <B站包.zip>   → /home/claude/p233/<game>/ 和 /home/claude/p233/<game>-233-<ver>.zip"""
import sys,os,re,zipfile,shutil
G,SRC=sys.argv[1],sys.argv[2];HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,G)
shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT)
with zipfile.ZipFile(SRC) as z:
    for n in z.namelist():
        if n.endswith("/"):continue
        p=os.path.join(OUT,n);os.makedirs(os.path.dirname(p),exist_ok=True);open(p,"wb").write(z.read(n))
idx=os.path.join(OUT,"index.html");h=open(idx,encoding="utf8").read()
h=re.sub(r'<script src="(https?:)?//s1\.hdslb\.com/bfs/seed/toy/app/sdk/toy-sdk\.js"></script>\n?',"",h)
h=re.sub(r'<script src="(follow|bili)\.js[^"]*"></script>\n?',"",h)
h=h.replace('t.src="https://s1.hdslb.com/bfs/seed/toy/app/sdk/toy-sdk.js"','t.src=""')
for f in ("follow.js","bili.js"):
    if os.path.exists(os.path.join(OUT,f)):os.remove(os.path.join(OUT,f))
open(idx,"w",encoding="utf8").write(h)

# ---------- 233 内购（完整版买断，无服务端本地发货） ----------
IAP=os.path.join(HERE,"iap")
if os.path.exists(os.path.join(IAP,G+".js")):
    shutil.copy(os.path.join(IAP,"iap233.js"),os.path.join(OUT,"iap233.js"))
    shutil.copy(os.path.join(IAP,G+".js"),os.path.join(OUT,"iap_cfg.js"))
    tags='<script type="module" src="https://wstatic-01-ali.233leyuan.com/common/h5API/mta-h5-api.js"></script><script src="iap_cfg.js"></script><script src="iap233.js"></script>'
    if os.path.exists(os.path.join(IAP,G+"_hook.js")):
        shutil.copy(os.path.join(IAP,G+"_hook.js"),os.path.join(OUT,"iap_hook.js"));tags+='<script src="iap_hook.js"></script>'
    h=open(idx,encoding="utf8").read();assert h.count("</body>")==1;h=h.replace("</body>",tags+"\n</body>");open(idx,"w",encoding="utf8").write(h)
    if G=="zhua":
        gj=[f for f in os.listdir(OUT) if re.match(r"game\.[0-9a-f]+\.js$",f)];assert len(gj)==1;gp=os.path.join(OUT,gj[0]);g=open(gp,encoding="utf8").read()
        P=[("function startLevel2(n,opts){","function startLevel2(n,opts){if(!(opts&&(opts.cont||opts.__iap))&&window.IAP233){const o2=Object.assign({},opts||{},{__iap:1});if(!IAP233.pass(()=>startLevel2(n,o2),()=>{try{toHome()}catch(e){}}))return;opts=o2}"),
           ('"</h2><p>每关有一次免费复活机会。"','"</h2><p>"+(window.IAP233&&!IAP233.owned()?"解锁完整版后，每关有一次复活机会。":"每关有一次免费复活机会。")'),
           ('id="mRevive">免费复活</button>','id="mRevive">\'+(window.IAP233&&!IAP233.owned()?"解锁完整版并复活":"免费复活")+\'</button>'),
           ('$("mRevive").onclick=()=>{closeModal();doRevive(kind)}','$("mRevive").onclick=()=>{closeModal();if(window.IAP233&&!IAP233.owned()){IAP233.wall("revive",()=>doRevive(kind),()=>{paused=false;A.paused=false;realLose(t,p)});return}doRevive(kind)}')]
        for a,b in P:
            assert g.count(a)==1,("zhua patch",a);g=g.replace(a,b)
        open(gp,"w",encoding="utf8").write(g)
    print(G,"IAP on")
left=[x for x in ("toy-sdk.js\"","follow.js","bili.js") if x in h]
js=sorted([f for f in os.listdir(OUT) if f.endswith(".js")],key=lambda f:(not f.startswith("game"),f))
ver=sys.argv[3] if len(sys.argv)>3 else (re.search(r'VER\s*=\s*"([^"]+)"',"".join(open(os.path.join(OUT,f),encoding="utf8",errors="ignore").read() for f in js))or[None,"x"])[1]
zp=os.path.join(HERE,f"{G}-233-v{ver}.zip")
if os.path.exists(zp):os.remove(zp)
with zipfile.ZipFile(zp,"w",zipfile.ZIP_DEFLATED) as z:
    for root,_,fs in os.walk(OUT):
        for f in fs:p=os.path.join(root,f);z.write(p,os.path.relpath(p,OUT))
print(G,"ver",ver,"files",sum(len(f) for _,_,f in os.walk(OUT)),"left",left,"->",zp,round(os.path.getsize(zp)/1e6,1),"MB")
