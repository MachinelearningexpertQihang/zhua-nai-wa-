# 233 包：去掉一切 B站 痕迹（玩家看得到的文字、链接、排行榜入口、云存档入口）
# 每条规则：(文件通配, 旧, 新, 是否正则)；旧文本找不到就报错，防止改漏
import glob, os, re

COMMON_CSS = "#tRank,.tRank,#rankBtn,#sCloud,#stCloud,#title #tRank.gbtn.sm,#title #sCloud{display:none!important}"

RULES = {
 "zhua": [
  ("game.*.js", "你的 B站 账号里有一份进度更多的存档", "你的账号里有一份进度更多的存档", 0),
  ("game.*.js", "进度跟着你的 B站 账号走，换手机、清缓存都不会丢。", "进度跟着你的账号走，换手机、清缓存都不会丢。", 0),
  ("game.*.js", "<b>云存档没开启</b>：没有登录 B站，进度只存在这台设备上，容易丢。登录 B站 后重新打开游戏就会自动开启。", "进度保存在这台设备上。换手机之前，先导出存档码。", 0),
  ("game.*.js", 'return"B站用户"', 'return"玩家"', 0),
  ("game.*.js", "<span class=\"rk-l\">登录 B站 后自动上全服榜</span>", "", 0),
  ("game.*.js", "成绩自动同步到全服榜（需要登录 B站）。名字来自 B站 昵称。", "", 0),
  ("game.*.js", "<span>登录 B站 后，成绩会自动上榜</span>", "", 0),
  ("game.*.js", 'L.push("B站 App："+(/BiliApp|bili/i.test(ua)?(bv||"是"):"不是在 B站 App 里打开"));', "", 0),
  ("game.*.js", "私信发给 B站「乔乔的异想大陆」，再用一两句话说说遇到了什么", "发到游戏的评论区，再用一两句话说说遇到了什么", 0),
  ("game.*.js", "<p>记得在 B站 Toy 里玩，登录后进度跟着账号走，换手机也不会丢。有什么想说的，私信 B站「乔乔的异想大陆」就好。</p>", "<p>有什么想说的，在游戏的评论区告诉我们就好。</p>", 0),
  ("game.*.js", "在 B站 搜「数字门 奶蛙军团」就能玩到。", "在 233乐园 搜「数字门 奶蛙军团」就能玩到。", 0),
  ("game.*.js", "在 B站 搜「奶蛙牌」就能玩到。", "在 233乐园 搜「奶蛙牌」就能玩到。", 0),
  ("game.*.js", r"<p>在 B站 搜「奶蛙之塔」就能找到它，用浏览器的话也可以直接打开：<a [^>]*>'\+TOWER_URL\+'</a></p>", "<p>在 233乐园 搜「奶蛙之塔」就能找到它。</p>", 1),
  ("game.*.js", "我们一直在查，也在和 B站一起修。", "我们一直在查，现在已经修好了。", 0),
  ("game.*.js", "通过第二关后开放无尽模式，可以冲排行榜。", "通过第二关后开放无尽模式，看看你能打多远。", 0),
  ("game.*.js", 'return"https://www.bilibili.com/toy/"+m[1]+"/index.html"', 'return location.origin+location.pathname', 0),
  ("game.*.js", 'const TOWER_URL="https://machinelearningexpertqihang.github.io/zhua-nai-wa-/tower/";', 'const TOWER_URL="";', 0),
  ("index.html", "可以把 B站 App 更新到最新版后再打开试试。", "可以把 App 更新到最新版后再打开试试。", 0),
  ("index.html", "更新 B站 App / 系统浏览器", "更新 App / 系统浏览器", 0),
 ],
 "tower": [
  ("game.js", "请登录 B站 开启云存档，否则退出后进度会丢", "请不要清理应用数据，否则进度会丢", 0),
  ("game.js", '"（登录 B站 后才有云存档）"', '""', 0),
  ("game.js", '"登录 B站 后可以存到云端"', '"请不要关闭游戏，稍后再试"', 0),
  ("game.js", "，登录 B站 还会同步到云端，重进以后能接着打", "，重进以后能接着打", 0),
  ("game.js", "在 B站 搜「奶蛙之塔」，一起来爬塔", "在 233乐园 搜「奶蛙之塔」，一起来爬塔", 0),
  ("game.js", "然后发到 B站 动态。", "然后发给朋友看看。", 0),
  ("toy.js", 'nologin:"☁ 登录 B站 后可开启云存档（现在只存在这台设备上）"', 'nologin:""', 0),
  ("toy.js", "全服排行榜要在 B站 Toy 里打开才能看到。", "排行榜暂未开放。", 0),
  ("v60.js", r',\s*"【6\.1\.1 紧急修复】[^"]*"', "", 1),
  ("v60.js", "要在 B站 里打开游戏，才能用云存档", "这个版本暂时没有云存档", 0),
  ("v60.js", "（请确认已经登录 B站）", "", 0),
  ("v60.js", "修好排行榜「最痛一击」：B站排行榜最多只能记到", "修好排行榜「最痛一击」：排行榜最多只能记到", 0),
  ("v63.js", "在 B站 搜「数字门 奶蛙军团」就能玩到。", "在 233乐园 搜「数字门 奶蛙军团」就能玩到。", 0),
  ("v63.js", "通过第二关后开放无尽模式，可以冲排行榜。", "通过第二关后开放无尽模式，看看你能打多远。", 0),
 ],
 "pai": [
  ("game.js", "<p>B站搜索<b>乔乔 奶蛙工作室</b>、<b>龙井茉莉 奶蛙工作室</b>，继续关注我们。</p>", "", 0),
  ("*.js", r',\s*"B站关注我们：[^"]*"', "", 1),
  ("v24.js", r"\s*\"<span class='lt2'>· 在 B站 里玩，关注一下我们就能开局。</span>\",", "", 1),
  ("run.js", "B站搜索「奶蛙牌」 · 奶蛙工作室", "233乐园搜索「奶蛙牌」 · 奶蛙工作室", 0),
  ("run.js", "在 B站 里打开游戏，就能看到每日挑战排行榜。", "每日挑战排行榜暂未开放。", 0),
  ("toy.js", "在 B站 里打开游戏，就能看到全服排行榜。<br>现在只显示你自己的成绩。", "全服排行榜暂未开放，现在只显示你自己的成绩。", 0),
  ("save.js", '"（在 B站 里打开才有云存档）"', '""', 0),
  ("save.js", '"云存档：在 B站 里打开才有"', '"进度存在这台设备上"', 0),
  ("save.js", 'nologin:"云存档：登录 B站 后才能开启（现在只存在这台设备上）"', 'nologin:"进度存在这台设备上"', 0),
  ("save.js", "要在 B站 里打开游戏，才能用云存档", "这个版本暂时没有云存档", 0),
  ("v27.js", "在 B站 搜「数字门 奶蛙军团」就能玩到。", "在 233乐园 搜「数字门 奶蛙军团」就能玩到。", 0),
  ("v27.js", "通过第二关后开放无尽模式，可以冲排行榜。", "通过第二关后开放无尽模式，看看你能打多远。", 0),
 ],
 "gates": [
  ("*.js", "<p>在 B站 里打开游戏，就能看到全服排行榜。</p>", "<p>排行榜暂未开放。</p>", 0),
  ("ach.js", '"B站搜「数字门 奶蛙军团」"', '"233乐园搜「数字门 奶蛙军团」"', 0),
  ("ach.js", "冲<b>今日排行榜</b>", "刷新<b>今日最好成绩</b>", 0),
  ("mail.js", "都欢迎在 B站 给我们留言", "都欢迎在游戏的评论区给我们留言", 0),
  ("mail.js", r' \{id:"v121",.*?\]\},\n', "", 1),
  ("ui.js", "一路打下去，分数上排行榜", "一路打下去，挑战最高分", 0),
  ("ui.js", "无尽模式解锁了！可以冲排行榜了", "无尽模式解锁了！看看你能打多远", 0),
 ],
}
DROP = {"zhua": ["naiwa.html", "nettest.html"], "gates": ["cloud.js"]}
TEXT = (".js", ".html", ".css", ".json", ".txt", ".md")

def run(G, OUT):
    for f in DROP.get(G, []):
        p = os.path.join(OUT, f)
        if os.path.exists(p): os.remove(p)
    idx = os.path.join(OUT, "index.html")
    h = open(idx, encoding="utf8").read()
    for f in DROP.get(G, []):
        h = re.sub(r'<script src="%s[^"]*"></script>\n?' % re.escape(f), "", h)
    h = h.replace("</head>", "<style>%s</style>\n</head>" % COMMON_CSS, 1)
    open(idx, "w", encoding="utf8").write(h)
    for pat, a, b, isre in RULES.get(G, []):
        files = sorted(glob.glob(os.path.join(OUT, pat)))
        hit = 0
        for p in files:
            s = open(p, encoding="utf8").read()
            n = len(re.findall(a, s, re.S)) if isre else s.count(a)
            if n:
                s = re.sub(a, lambda m: b, s, flags=re.S) if isre else s.replace(a, b)
                open(p, "w", encoding="utf8").write(s); hit += n
        assert hit, (G, "debili rule missed", pat, a[:50])
    # 剩下的只会是代码注释和开发用的诊断字样：统一换掉，确保包里一个「B站」都不剩
    left = []
    for root, _, fs in os.walk(OUT):
        for f in fs:
            if not f.endswith(TEXT): continue
            p = os.path.join(root, f); s = open(p, encoding="utf8", errors="ignore").read()
            t = s.replace("B站", "平台").replace("B 站", "平台").replace("b站", "平台").replace("哔哩哔哩", "平台")
            t = re.sub(r"https?://[a-z0-9.]*bilibili\.com[^\s\"'<)]*", "", t)
            if t != s: open(p, "w", encoding="utf8").write(t); left.append(f)
    return left
