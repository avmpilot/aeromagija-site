{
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
  cap.innerHTML=list.map(c=>`<div class="item"><div class="num">${c[0]}</div><h3>${c[1]}</h3><p>${c[2]}</p></div>`).join('');
  v.poster=sec.dataset.poster;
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
{const sec=document.getElementById('binom-turn'),v=sec.querySelector('video');let ready=false,cur=0;
const go=()=>{fetch(v.dataset.src).then(r=>r.blob()).then(b=>{v.src=URL.createObjectURL(b);v.addEventListener('loadedmetadata',()=>{ready=true},{once:true})}).catch(()=>{v.src=v.dataset.src;v.addEventListener('loadedmetadata',()=>{ready=true},{once:true})})};
new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){go();o.disconnect()}},{rootMargin:'150% 0px'}).observe(sec);
(function f(){if(ready&&v.duration){const r=sec.getBoundingClientRect(),vh=innerHeight;
let p=r.height>vh+1?-r.top/(r.height-vh):(vh-r.top)/(vh+r.height);p=Math.min(1,Math.max(0,p));
cur+=(p*(v.duration-0.05)-cur)*(reduce?1:0.18);if(Math.abs(v.currentTime-cur)>0.02&&!v.seeking)v.currentTime=cur;}
requestAnimationFrame(f)})();}

/* NERINGA zoom + levels */
{const s=document.querySelector('.ner2'),img=s.querySelector('img'),L=[...s.querySelectorAll('.lv')];
(function f(){const r=s.getBoundingClientRect(),vh=innerHeight;const p=Math.min(1,Math.max(0,-r.top/(r.height-vh)));
 if(innerWidth>820)img.style.transform=`scale(${1+p*0.9})`;else img.style.transform='';
 L.forEach((l,i)=>l.classList.toggle('on',innerWidth<=820||p>0.12+i*0.24));requestAnimationFrame(f)})();}

/* AD-27 collage */
{const sec=document.getElementById('ad27-field'),T=[...sec.querySelectorAll('.t')],C=[...sec.querySelectorAll('.ccap>div')];let cur=-1;
function lay(a){const W=innerWidth,H=innerHeight;if(W<=820)return;const big={l:W*.32,t:H*.16,w:W*.44,h:H*.72};
 const others=T.map((_,i)=>i).filter(i=>i!==a);const sw=W*.18,sx=W*.78,gap=H*.02,sh=(H*.72-gap*(others.length-1))/others.length;
 T.forEach((el,i)=>{let r;if(i===a)r=big;else{const k=others.indexOf(i);r={l:sx,t:H*.16+k*(sh+gap),w:sw,h:sh}}
  Object.assign(el.style,{left:r.l+'px',top:r.t+'px',width:r.w+'px',height:r.h+'px'});el.classList.toggle('on',i===a);
  const v=el.querySelector('video');if(v){if(i===a){v.preload='auto';v.play().catch(()=>{})}else v.pause()}});
 C.forEach((c,i)=>c.classList.toggle('on',i===a));}
function tick(){const r=sec.getBoundingClientRect(),vh=innerHeight;const p=Math.min(.999,Math.max(0,-r.top/(r.height-vh)));const a=Math.floor(p*T.length);
 if(a!==cur){cur=a;lay(a)}requestAnimationFrame(tick)}
addEventListener('resize',()=>lay(cur));lay(0);cur=0;tick();}
}
