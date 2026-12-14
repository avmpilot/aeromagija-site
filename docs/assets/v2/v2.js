{
/* always open at the very top (no restored scroll, no jump to an old #anchor) */
if('scrollRestoration' in history)history.scrollRestoration='manual';
const HT=location.hash&&document.getElementById(decodeURIComponent(location.hash.slice(1)));
if(location.hash)history.replaceState(null,'',location.pathname+location.search);
if(HT){addEventListener('load',()=>HT.scrollIntoView(),{once:true})}else{scrollTo(0,0);addEventListener('load',()=>scrollTo(0,0),{once:true})}
const hd=document.querySelector('header.top');let last=scrollY;
addEventListener('scroll',()=>{const y=scrollY;hd.classList.toggle('solid',y>40);
 if(Math.abs(y-last)>6){hd.classList.toggle('hide',y>last&&y>120);last=y}},{passive:true});

const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
const CAPS=JSON.parse(document.getElementById('caps').textContent);
const LOADING=document.body.dataset.loading||'Loading';

/* scroll-scrubbed films */
const state=[...document.querySelectorAll('.scrolly')].map(sec=>{
  const v=sec.querySelector('video'),cap=sec.querySelector('.cap'),bar=sec.querySelector('.bar i'),load=sec.querySelector('.load');
  const list=CAPS[sec.id]||[];
  cap.innerHTML=list.map(c=>`<div class="item"><div class="num" translate="no">${c[0]}</div><h3>${c[1]}</h3><p>${c[2]}</p></div>`).join('');
  v.poster=sec.dataset.poster;
  {const g=document.createElement('img');g.className='bgp';g.alt='';g.setAttribute('aria-hidden','true');g.decoding='async';g.src=sec.dataset.poster;sec.querySelector('.stage').prepend(g);}
  return {sec,v,items:[...cap.children],list,bar,load,dur:0,cur:0,ready:false,started:false,title:sec.querySelector('.title')};
});
async function grab(s){
  s.started=true;
  try{
    const r=await fetch(s.sec.dataset.src);if(!r.ok)throw 0;
    const total=+r.headers.get('content-length')||0,rd=r.body.getReader(),parts=[];let got=0;
    for(;;){const {done,value}=await rd.read();if(done)break;parts.push(value);got+=value.length;
      s.load.textContent=LOADING+' '+(total?Math.round(got/total*100)+'%':(got/1048576).toFixed(1)+' MB');}
    s.v.src=URL.createObjectURL(new Blob(parts,{type:'video/mp4'}));
  }catch(e){s.v.src=s.sec.dataset.src}
  s.v.addEventListener('error',()=>{s.load.textContent=''},{once:true});
  s.v.addEventListener('loadedmetadata',()=>{s.dur=s.v.duration;s.ready=true;s.load.textContent=''},{once:true});
}
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const s=state.find(x=>x.sec===e.target);if(s&&!s.started)grab(s)}}),{rootMargin:'200% 0px'});
state.forEach(s=>io.observe(s.sec));
function frame(){
  const vh=innerHeight;
  for(const s of state){
    const r=s.sec.getBoundingClientRect();
    const p=Math.min(1,Math.max(0,-r.top/(r.height-vh)));
    s.bar.style.width=(p*100)+'%';
    if(s.ready){
      s.cur+=(p*(s.dur-0.05)-s.cur)*(reduce?1:0.18);
      if(Math.abs(s.v.currentTime-s.cur)>0.02&&!s.v.seeking)s.v.currentTime=s.cur;
      let k=0;s.list.forEach((c,i)=>{if(s.cur>=c[3])k=i});
      s.items.forEach((el,i)=>el.classList.toggle('on',i===k&&r.top<vh&&r.bottom>0));
      if(s.title)s.title.style.opacity=k===0?1:0;
    }else if(s.list.length){
      const k=Math.min(s.list.length-1,Math.floor(p*s.list.length*1.05));
      s.items.forEach((el,i)=>el.classList.toggle('on',i===k&&r.top<vh&&r.bottom>0));
      if(s.title)s.title.style.opacity=k===0?1:0;
    }
  }
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);

/* Binom1 CAD turn */
if(document.getElementById('binom-turn')){const sec=document.getElementById('binom-turn'),v=sec.querySelector('video');let ready=false,cur=0;
const go=()=>{fetch(v.dataset.src).then(r=>r.blob()).then(b=>{v.src=URL.createObjectURL(b);v.addEventListener('loadedmetadata',()=>{ready=true},{once:true})}).catch(()=>{v.src=v.dataset.src;v.addEventListener('loadedmetadata',()=>{ready=true},{once:true})})};
new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){go();o.disconnect()}},{rootMargin:'150% 0px'}).observe(sec);
(function f(){if(ready&&v.duration){const r=sec.getBoundingClientRect(),vh=innerHeight;
let p=r.height>vh+1?-r.top/(r.height-vh):(vh-r.top)/(vh+r.height);p=Math.min(1,Math.max(0,p));
cur+=(p*(v.duration-0.05)-cur)*(reduce?1:0.18);if(Math.abs(v.currentTime-cur)>0.02&&!v.seeking)v.currentTime=cur;}
requestAnimationFrame(f)})();}

/* NERINGA zoom + levels */
if(document.querySelector('.ner2')){const s=document.querySelector('.ner2'),img=s.querySelector('img'),H=s.querySelector('.hou'),TX=s.querySelector('.tx'),hv=H&&H.querySelector('video'),L=[...s.querySelectorAll('.lv')];
(function f(){const r=s.getBoundingClientRect(),vh=innerHeight;const p=Math.min(1,Math.max(0,-r.top/(r.height-vh)));
 if(innerWidth>820)img.style.transform=`scale(${1+Math.min(1,p/0.6)*0.9})`;else img.style.transform='';
 L.forEach((l,i)=>l.classList.toggle('on',innerWidth<=820||p>0.08+i*0.16));
 if(H){const m=innerWidth<=820,o=m?1:Math.min(1,Math.max(0,(p-0.6)/0.06)),near=r.top<vh*1.5&&r.bottom>-vh*0.5;H.style.opacity=m?'':o;TX.style.opacity=m?'':1-o;
  if(near&&!hv.src){hv.src=hv.dataset.src;hv.preload='auto'}
  const show=m?(r.top<vh&&r.bottom>0):(o>0&&r.bottom>0);if(show){if(hv.paused&&hv.src)hv.play().catch(()=>{})}else if(!hv.paused)hv.pause()}
 requestAnimationFrame(f)})();}

/* film: scroll-driven — the page holds the film until every scene has passed */
document.querySelectorAll('.cine').forEach(sec=>{const scr=sec.querySelector('.screen');if(scr){
const S=[...scr.querySelectorAll('.sc')],B=[...scr.querySelectorAll('.segs button')],cue=scr.querySelector('.cue2');let cur=-1,vis=false;
const vidOf=k=>S[k]&&S[k].querySelector('video:not(.l2)');
function prep(k){const v=vidOf(k);if(v&&!v.src){v.src=v.dataset.src;v.preload='auto'}}
function show(k){S.forEach((s,j)=>{s.classList.toggle('on',j===k);const v=vidOf(j);if(v&&j!==k)v.pause()});
 const v=vidOf(k);if(v){prep(k);v.currentTime=0;if(vis)v.play().catch(()=>{})}
 const img=S[k].querySelector('img');if(img){img.style.animation='none';img.offsetWidth;img.style.animation=''}
 prep(k+1);cur=k}
function prog(){const r=sec.getBoundingClientRect(),h=r.height-innerHeight;return Math.min(.9999,Math.max(0,-r.top/h))}
B.forEach((b,j)=>b.addEventListener('click',()=>{const h=sec.offsetHeight-innerHeight;scrollTo({top:sec.offsetTop+h*(j+.5)/S.length,behavior:'smooth'})}));
new IntersectionObserver(e=>{vis=e[0].isIntersecting;const v=vidOf(cur);if(v){vis?v.play().catch(()=>{}):v.pause()}},{threshold:.2}).observe(sec);
(function f(){const p=prog(),x=p*S.length,k=Math.floor(x);if(k!==cur)show(k);
 const l2=S[k]&&S[k].querySelector('video.l2');if(l2){if(!l2.src){l2.src=l2.dataset.src;l2.preload='auto'}const o=Math.min(1,Math.max(0,(x-k-0.4)/0.2));l2.style.opacity=o;if(o>0&&vis){if(l2.paused)l2.play().catch(()=>{})}else if(!l2.paused)l2.pause()}
 B.forEach((b,j)=>b.firstChild.style.setProperty('--p',j<k?1:j===k?x-k:0));
 if(cue)cue.style.opacity=k>=S.length-1?0:.8;requestAnimationFrame(f)})();
}});

/* reveal */
{const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.2});
document.querySelectorAll('.rv').forEach(el=>io.observe(el));}

/* contact dialog: mailto/tel often do nothing on desktops without a mail app */
{const d=document.getElementById('cdlg');if(d&&d.showModal){
const mail=d.dataset.mail,phone=d.dataset.phone,h=d.querySelector('h2'),addr=d.querySelector('.addr'),cp=d.querySelector('[data-copy]');let mode='m';
function open(m,subj){mode=m;d.classList.toggle('ph',m==='p');h.textContent=h.dataset[m];addr.textContent=m==='p'?phone:mail;cp.textContent=cp.dataset[m];
 if(m==='m'){d.querySelector('[data-gmail]').href='https://mail.google.com/mail/?view=cm&fs=1&to='+encodeURIComponent(mail)+'&su='+encodeURIComponent(subj||'');
  d.querySelector('[data-app]').href='mailto:'+mail+(subj?'?subject='+encodeURIComponent(subj):'')}
 d.showModal()}
document.querySelectorAll('[data-mail]:not(dialog)').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();open('m',a.dataset.mail)}));
document.querySelectorAll('a[data-phone]').forEach(a=>a.addEventListener('click',e=>{if(matchMedia('(pointer:coarse)').matches)return;e.preventDefault();open('p')}));
cp.addEventListener('click',()=>{const v=mode==='p'?phone:mail;const done=()=>{cp.textContent=d.dataset.copied;setTimeout(()=>{cp.textContent=cp.dataset[mode]},1600)};
 if(navigator.clipboard)navigator.clipboard.writeText(v).then(done,()=>{});});
d.addEventListener('click',e=>{if(e.target===d)d.close()});}}
}
