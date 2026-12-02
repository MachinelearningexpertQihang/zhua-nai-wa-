/* ===================== 233乐园 内购：完整版买断（无服务端 · 本地发货） =====================
   只打进 233 包。前面要先有 window.IAP_CFG = {appKey, cpId, code, name, price, free, game, root, accent}
   - IAP233.pass(ok, cancel)：开新一局时调用。已买 → true；还有免费次数 → 记一次、true；否则弹购买窗、返回 false
     （买成功后自动执行 ok()，不买执行 cancel()）
   - IAP233.wall(kind, ok, cancel)：直接弹购买窗（复活用）
   - IAP233.owned()：是否已买完整版
   支付走 233 官方 SDK：init → login → pay；结果码只认数字 0（成功）/ 8（失败）/ 10（取消） */
(function(){
const C=window.IAP_CFG;if(!C)return;
const K="iap233_"+C.code,KP=K+"_plays";
const ls={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
let user=null,readyP=null,busy=false;
const owned=()=>{const v=ls.get(K);if(!v)return false;try{const o=JSON.parse(v);return !!(o&&o.ok)}catch(e){return false}};
const plays=()=>+(ls.get(KP)||0);
/* ---------- SDK：等 module 脚本挂上 window.H5MetaApi，再 init → login ---------- */
const waitApi=()=>new Promise((res,rej)=>{const t0=Date.now();(function f(){if(window.H5MetaApi)return res(window.H5MetaApi);if(Date.now()-t0>10000)return rej(new Error("noapi"));setTimeout(f,150)})()});
function ready(){if(user)return Promise.resolve(user);if(readyP)return readyP;
 readyP=(async()=>{const api=await waitApi();await api.init(C.appKey,C.cpId);const u=await api.login();if(!u||!u.uid)throw new Error("nologin");user={uid:String(u.uid)};return user})();
 readyP.catch(()=>{readyP=null});return readyP}
setTimeout(()=>{ready().catch(()=>{})},800);
function grant(){ls.set(K,JSON.stringify({ok:1,uid:user?user.uid:"",t:Date.now()}))}
/* ---------- 购买窗 ---------- */
const css=`.i233{position:${C.root?"absolute":"fixed"};inset:0;top:0;left:0;right:0;bottom:0;width:100%;height:100%;margin:0;box-sizing:border-box;z-index:2147483000;display:flex;align-items:center;justify-content:center;background:rgba(20,10,30,.62);backdrop-filter:blur(3px);-webkit-backdrop-filter:blur(3px);font-family:inherit;animation:i233f .2s ease}
@keyframes i233f{from{opacity:0}}@keyframes i233p{from{transform:scale(.86);opacity:0}}
.i233,.i233 *{text-shadow:none!important;-webkit-text-stroke:0!important;letter-spacing:normal;font-family:"PingFang SC","Hiragino Sans GB","Microsoft YaHei","Noto Sans CJK SC",sans-serif!important;text-transform:none}
.i233 .ib{width:min(86vw,360px);background:#fff8ea;color:#3a2418;border-radius:22px;padding:22px 20px 16px;text-align:center;box-shadow:0 14px 40px rgba(0,0,0,.35),inset 0 0 0 3px ${C.accent||"#ffb84d"};animation:i233p .25s cubic-bezier(.2,1.4,.4,1);box-sizing:border-box}
.i233.st .ib{width:470px;padding:30px 30px 22px;border-radius:28px}
.i233 .iq{font-size:13px;letter-spacing:.12em;color:#b07a3a;font-weight:700}
.i233 h3{margin:6px 0 8px;font-size:22px;line-height:1.25}.i233.st h3{font-size:30px}
.i233 .id{font-size:14px;line-height:1.6;color:#6b4a35;margin:0 0 14px}.i233.st .id{font-size:18px}
.i233 .ip{display:inline-flex;align-items:baseline;gap:6px;background:#fff;border-radius:14px;padding:8px 18px;margin-bottom:14px;box-shadow:inset 0 0 0 2px #f1dcb8}
.i233 .ip b{font-size:30px;color:#e2553a;line-height:1}.i233.st .ip b{font-size:40px}.i233 .ip span{font-size:14px;color:#8a6a50}
.i233 button{display:block;width:100%;border:0;border-radius:999px;font:inherit;cursor:pointer;-webkit-tap-highlight-color:transparent}
.i233 .ig{min-height:48px;font-size:18px;font-weight:800;color:#fff;background:linear-gradient(180deg,#ffb54d,#ff7a59);box-shadow:0 4px 0 #d9573c}.i233.st .ig{min-height:60px;font-size:22px}
.i233 .ig:active{transform:translateY(2px);box-shadow:0 2px 0 #d9573c}.i233 .ig[disabled]{opacity:.6;cursor:default}
.i233 .in{margin-top:8px;min-height:40px;background:none;color:#9a7a60;font-size:15px}.i233.st .in{font-size:18px}
.i233 .is{min-height:20px;margin:10px 0 0;font-size:13px;color:#c0392b}.i233 .is.ok{color:#2e8b57}.i233.st .is{font-size:16px}`;
function addCss(){if(document.getElementById("i233css"))return;const s=document.createElement("style");s.id="i233css";s.textContent=css;document.head.appendChild(s)}
function toast(t){try{const host=C.root&&document.querySelector(C.root)||document.body;const d=document.createElement("div");d.className="i233";d.style.background="transparent";d.style.pointerEvents="none";d.style.backdropFilter="none";
 d.innerHTML=`<div class="ib" style="width:auto;padding:14px 22px;font-size:${C.root?22:16}px;font-weight:800">${t}</div>`;if(C.root)d.classList.add("st");host.appendChild(d);setTimeout(()=>d.remove(),1800)}catch(e){}}
function wall(kind,ok,cancel){if(document.querySelector(".i233.w"))return;addCss();
 const host=C.root&&document.querySelector(C.root)||document.body;const d=document.createElement("div");d.className="i233 w"+(C.root?" st":"");
 const head=kind==="revive"?"复活需要完整版":"试玩结束啦";
 const intro=kind==="revive"?`解锁《${C.game}》完整版后，复活随便用。`:`感谢试玩《${C.game}》！${C.freeTxt||""}`;
 d.innerHTML=`<div class="ib" role="dialog" aria-modal="true"><div class="iq">奶蛙工作室</div><h3>${head}</h3>
  <p class="id">${intro}<br>解锁<b>完整版</b>：永久畅玩，所有关卡和模式随便玩${kind==="revive"||C.revive?"，复活不限次":""}。</p>
  <div class="ip"><b>${C.price}</b><span>派对币 · 一次买断</span></div>
  <button class="ig" type="button">解锁完整版</button><button class="in" type="button">以后再说</button><p class="is" aria-live="polite"></p></div>`;
 host.appendChild(d);const go=d.querySelector(".ig"),no=d.querySelector(".in"),st=d.querySelector(".is");
 const say=(t,okc)=>{st.textContent=t;st.classList.toggle("ok",!!okc)};
 const close=()=>d.remove();
 no.onclick=()=>{if(busy)return;close();try{cancel&&cancel()}catch(e){}};
 go.onclick=async()=>{if(busy)return;busy=true;go.disabled=true;no.disabled=true;go.textContent="正在连接 233…";say("");
  try{await ready()}catch(e){busy=false;go.disabled=false;no.disabled=false;go.textContent="解锁完整版";say("当前环境暂不支持购买，请在 233乐园 App 里打开游戏");return}
  if(owned()){busy=false;close();toast("已经是完整版啦");try{ok&&ok()}catch(e){}return}
  go.textContent="支付中…";
  const payInfo={cpOrderId:`${C.code}_${user.uid}_${Date.now()}_${Math.random().toString(36).slice(2,8)}`.slice(0,64),productCode:C.code,productName:C.name,price:C.price,cpExtra:C.code};
  let code;try{const r=await window.H5MetaApi.pay(payInfo);code=typeof r==="number"?r:(r&&typeof r==="object"?r.code:undefined)}
  catch(e){busy=false;go.disabled=false;no.disabled=false;go.textContent="解锁完整版";say("支付没有拉起来，请稍后再试");return}
  busy=false;go.disabled=false;no.disabled=false;go.textContent="解锁完整版";
  switch(code){
   case 0:grant();close();toast("已解锁完整版，谢谢支持！");try{ok&&ok()}catch(e){}break;
   case 8:say("支付失败，可以再试一次");break;
   case 10:say("已取消支付");break;
   default:say("没有收到支付结果，请稍后再试");}};
}
function pass(ok,cancel){if(owned())return true;const n=plays();if(n<C.free){ls.set(KP,String(n+1));return true}wall("start",ok,cancel);return false}
window.IAP233={pass,wall,owned,plays:()=>plays(),left:()=>Math.max(0,C.free-plays())};
})();
