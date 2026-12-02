/* ===================== 233乐园 激励视频：看广告复活一次 =====================
   只打进 233 包，放在 iap233.js 后面（借用它的弹窗样式）。
   - 只用激励视频（adType 1）；进游戏先 isAdSupport，不支持就不出现广告复活
   - 只有回调 code===0、adType===1、data.status===4 才算看完、才复活；关闭/跳过/失败都不给
   - 每次点击生成一个 requestId，同一次广告重复回调 status 4 也只复活一次
   IAA233.revive({desc, ok, no})：弹「看广告复活」窗；不支持广告时直接 no()
   IAA233.bindBtn(btn, ok)：把游戏自己弹窗里的按钮变成「观看激励视频复活」 */
(function(){
const T=1,C=window.IAP_CFG||{};let sup=null,supP=null,busy=false;const granted=new Set();
const api=()=>window.MetaH5Ad;
function support(){if(sup===true)return Promise.resolve(true);if(supP)return supP;
 supP=new Promise(res=>{const t0=Date.now();(function wait(){if(!api()){if(Date.now()-t0<8000)return setTimeout(wait,200);return res(false)}
  let done=false;const fin=v=>{if(done)return;done=true;res(v)};setTimeout(()=>fin(false),4000);
  try{api().isAdSupport(T,r=>fin(!!(r&&r.code===0&&r.data===1)))}catch(e){fin(false)}})()}).then(v=>{sup=v;supP=null;return v});return supP}
setTimeout(()=>{support()},1000);
/* 播放一次。结果：ok（看完，status 4）/ close / skip / fail / err */
function play(){return new Promise(res=>{if(busy)return res("busy");busy=true;const rid="ad_"+Date.now()+"_"+Math.random().toString(36).slice(2,8);let done=false;
 const fin=v=>{if(done)return;done=true;busy=false;res(v)};
 try{api().showAd(T,r=>{if(!r||r.code!==0||r.adType!==T){fin("err");return}const st=r.data&&r.data.status;
   if(st===4){if(!granted.has(rid)){granted.add(rid);fin("ok")}}
   else if(st===-1)fin("fail");else if(st===1)fin("close");else if(st===2)fin("skip")})}
 catch(e){fin("err")}})}
const why=v=>v==="close"||v==="skip"?"广告没看完，这次没有复活":v==="busy"?"广告正在播放":"广告暂时加载不出来，可以再试一次";
function bindBtn(b,ok,label){if(!b)return;const L=label||"▶ 观看激励视频复活";b.textContent="广告检查中…";b.disabled=true;
 support().then(s=>{if(!b.isConnected)return;if(!s){b.textContent="当前环境不支持广告复活";b.disabled=true;return}b.textContent=L;b.disabled=false;
  b.onclick=async()=>{if(b.disabled)return;b.disabled=true;b.textContent="广告加载中…";const v=await play();
   if(v==="ok"){try{ok()}catch(e){}return}b.disabled=false;b.textContent=L;try{window.IAP233&&IAP233._toast(why(v))}catch(e){}}})}
async function revive(o){const s=await support();if(!s){try{o.no&&o.no()}catch(e){}return}
 try{window.IAP233&&IAP233._css()}catch(e){}
 const host=C.root&&document.querySelector(C.root)||document.body;const d=document.createElement("div");d.className="i233 w a"+(C.root?" st":"");
 d.innerHTML=`<div class="ib" role="dialog" aria-modal="true"><div class="iq">奶蛙工作室</div><h3>${o.head||"要复活吗？"}</h3>
  <p class="id">${o.desc||""}<br>看完一段<b>激励视频</b>就能复活，${o.once||"这一局只有一次机会"}。</p>
  <button class="ig" type="button">▶ 观看激励视频复活</button><button class="in" type="button">不用了</button><p class="is" aria-live="polite"></p></div>`;
 host.appendChild(d);const go=d.querySelector(".ig"),no=d.querySelector(".in"),st=d.querySelector(".is");
 no.onclick=()=>{if(busy)return;d.remove();try{o.no&&o.no()}catch(e){}};
 go.onclick=async()=>{if(busy)return;go.disabled=true;no.disabled=true;go.textContent="广告加载中…";st.textContent="";const v=await play();go.disabled=false;no.disabled=false;go.textContent="▶ 观看激励视频复活";
  if(v==="ok"){d.remove();try{o.ok&&o.ok()}catch(e){}try{IAP233._toast("复活成功！")}catch(e){}return}st.textContent=why(v)}}
window.IAA233={support,revive,bindBtn,supported:()=>sup===true};
})();
