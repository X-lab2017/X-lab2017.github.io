(() => {
"use strict";
const $=s=>document.querySelector(s), all=s=>Array.from(document.querySelectorAll(s));
const lang=document.documentElement.lang==='en', tr=(zh,en)=>lang?en:zh;
const made=(tag,cls='',text='')=>{let el=document.createElement(tag);el.className=cls;el.textContent=text;return el};
function anchor(href,cls,text){let a=made('a',cls,text);a.href=href;return a}
const theme=$('#theme'),burger=$('#burger'),nav=$('#nav');
function renderLogo(){
 const dark=document.documentElement.dataset.theme==='dark';
 $('.logo source').media=dark?'all':'not all';
}
renderLogo();
theme.onclick=()=>{
 const root=document.documentElement;
 root.dataset.theme=root.dataset.theme==='dark'?'light':'dark';
 renderLogo();
 try{localStorage.setItem('xlab-theme',root.dataset.theme)}catch(e){}
};
const print=$('#print');
if(print){print.hidden=false; print.onclick=()=>window.print()}
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('open')){menu(false);burger.focus()}});
function menu(open){burger.setAttribute('aria-expanded',String(open));nav.classList.toggle('open',open)}
burger.onclick=()=>menu(!nav.classList.contains('open'));
document.addEventListener('click',e=>{if(!burger.contains(e.target))menu(false)});
const alt=$('.language'),altBase=alt.href.split(/[?#]/)[0];
function localize(){alt.href=altBase+location.search+location.hash}
localize();window.addEventListener('hashchange',localize);
// Deep links into folded studies and bookmarks from earlier editions.
function openReading() {
 const dest=document.getElementById(location.hash.slice(1));
 if(!dest)return;
 if(dest.matches('.legacy-links a')){location.replace(dest.href);return}
 const fold=dest.closest('details.inquiry, details.more-research');
 if(fold && !fold.open){
   fold.open=true;
   requestAnimationFrame(()=>dest.scrollIntoView({block:'start'}));
 }
}
openReading();window.addEventListener('hashchange',openReading);
window.addEventListener('beforeprint',()=>{
 for(const item of all('details:is(.inquiry,.more-research):not([open])')){
   item.dataset.printOpen='';item.open=true;
 }
});
window.addEventListener('afterprint',()=>{for(const item of all('details[data-print-open]')){item.open=false;delete item.dataset.printOpen}});
function filter(group){
 const filters=all('[data-filter]');
 if(!filters.some(b=>b.dataset.filter===group))group='all';
 filters.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.filter===group)));
 all('#catalog article').forEach(c=>c.hidden=group!=='all'&&c.dataset.g!==group)
}
const params=new URLSearchParams(location.search);
if($('#catalog')){
 const fromURL=()=>filter(location.hash.startsWith('#item-')?'all':new URLSearchParams(location.search).get('group'));
 fromURL();window.addEventListener('hashchange',fromURL);
 for(let b of all('[data-filter]'))b.onclick=()=>{
   const group=b.dataset.filter;filter(group);
   let uri=new URL(location.href);uri.hash='';
   if(group==='all')uri.searchParams.delete('group');else uri.searchParams.set('group',group);
   history.replaceState(null,'',uri);localize()
 }
}
if($('#hist')){
 const columns=all('#hist>div');
 const change=series=>{
   const max=Math.max(...columns.map(c=>+c.dataset[series]),1);
   all('[data-series]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.series===series)));
   columns.forEach(c=>{c.querySelector('b').textContent=c.dataset[series];c.querySelector('i').style.height=(c.dataset[series]/max*82)+'%'})
 };
 for(let b of all('[data-series]'))b.onclick=()=>{
   change(b.dataset.series);const uri=new URL(location.href);uri.searchParams.set('series',b.dataset.series);
   history.replaceState(null,'',uri);localize()
 };
 if(['accounts','first','issues','prs'].includes(params.get('series')))change(params.get('series'));
}
if($('#works')){
 const choose=k=>{
   const btns=all('[data-kind]');
   if(!btns.some(b=>b.dataset.kind===k))k='all';
   btns.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.kind===k)));
   all('[data-type]').forEach(c=>c.hidden=k!=='all'&&c.dataset.type!==k);
 };
 const fromURL=()=>choose(location.hash?'all':new URLSearchParams(location.search).get('type'));
 fromURL();window.addEventListener('hashchange',fromURL);
 for(const b of all('[data-kind]'))b.onclick=()=>{
   let k=b.dataset.kind;choose(k);const uri=new URL(location.href);uri.hash='';
   if(k==='all')uri.searchParams.delete('type');else uri.searchParams.set('type',k);
   history.replaceState(null,'',uri);localize()
 }
}
// Local retrieval only. The search text never goes to a server.
const dialog=$('#searchbox'),q=$('#query'),result=$('#results'),summary=$('#queryinfo');
const searchSource=document.currentScript.dataset.index;
let index, corpus, loading;
function loadIndex(){
 if(!loading) loading=new Promise((resolve,reject)=>{
   const tag=document.createElement('script');
   tag.src=searchSource;
   tag.onload=()=>{
     index=window.LAB.index;
     corpus=index.map(([title,desc,to,tag,more])=>[title,desc,tag,more].map(clean));
     resolve();
   };
   tag.onerror=()=>{tag.remove();loading=null;reject()};
   document.head.appendChild(tag);
 });
 return loading;
}
const clean=s=>s.toLowerCase().normalize('NFKC').replace(/[^\p{L}\p{N}]+/gu,' ').trim();

function search(){
 if(!corpus)return;
 const term=clean(q.value.slice(0,160)), compact=term.replaceAll(' ','');
 const tokens=new Set(term.match(/[a-z0-9]+|[\u3400-\u9fff]+/g)||[]);
 for(let v of [...tokens])if(/[\u3400-\u9fff]/.test(v)&&v.length>2)for(let i=0;i<v.length-1;i++)tokens.add(v.slice(i,i+2));
 let matches=[];
 if(!term){matches=index.slice(0,8)}
 else{
 const scored=corpus.map(([a,b,c,d],i)=>{
  let val=0;
  const isGuide=i<window.LAB.faq;
  if(a.replaceAll(' ','')===compact)val=220;
  else if(a.includes(term))val=80;
  else if((d+' '+c).includes(term))val=44;
  else if(b.includes(term))val=28;
  for(let tok of tokens){
   const weight=Math.min(7,tok.length);
   if(a.includes(tok))val+=5*weight;
   else if(d.includes(tok)||c.includes(tok))val+=3*weight;
   else if(b.includes(tok))val+=weight;
  }
  if(isGuide&&tokens.size>1)val*=1.35;
  return [i,val]
 });
 matches=scored.filter(r=>r[1]>0).sort((a,b)=>b[1]-a[1]).map(([k])=>index[k]).slice(0,32)
 }
 summary.textContent=term?(matches.length?tr('相关结果 · 站内检索','Related results · Site search'):tr('没有找到匹配项。试试项目名，或直接联系实验室。','No match. Try a project name or contact the lab.')):tr('常见问题 · 答案来自本站资料，在浏览器内检索','Common questions · Search this site locally in your browser');
 result.replaceChildren();
 for(const [title,desc,href,tag] of matches){
  const a=anchor(href,'','');
  a.append(made('small','',tag),made('strong','',title),made('p','',desc));result.append(a)
 }
 if(!matches.length)result.append(anchor(document.body.dataset.root+'join/#contact','more',tr('联系实验室 →','Contact the lab →')));
 result.scrollTop=0
}
async function openSearch(){
 if(dialog.open)return;
 menu(false);q.value='';result.replaceChildren();
 summary.textContent=tr('读取站内索引…','Loading the site index…');
 dialog.showModal();q.focus();
 try{await loadIndex();search()}
 catch(e){
   summary.textContent=tr('索引未能载入，请重试或按主题查找。','Index unavailable. Try again or browse by topic.');
   result.replaceChildren(anchor(document.body.dataset.root+'atlas/','',tr('主题索引','Topic index')));
 }
}
$('#ask').onclick=openSearch;q.oninput=search;
q.onkeydown=async e=>{if(e.key==='Enter'&&!e.isComposing){e.preventDefault();if(loading)await loading.catch(()=>{});if(dialog.open)result.querySelector('a')?.click()}else if(e.key==='ArrowDown')result.querySelector('a')?.focus()};
dialog.addEventListener('click',e=>{if(e.target.closest('a,[data-close]'))dialog.close();else if(e.target===dialog){let b=dialog.getBoundingClientRect();if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)dialog.close()}});
document.addEventListener('keydown',e=>{
 if(e.key==='Escape')menu(false);
 if(e.key==='/'&&!dialog.open&&!e.metaKey&&!e.ctrlKey&&!['INPUT','TEXTAREA','SELECT'].includes(e.target.tagName)){e.preventDefault();openSearch()}
});
})();

// One photograph at a time. Both originals remain available as links.
(() => {
  const album=document.querySelector('.print');
  if (album) {
    const tabs=[...album.querySelectorAll('[data-select]')];
    const photos=[...album.querySelectorAll('[data-print]')];
    function showPhoto(n,share=true) {
      tabs.forEach((tab,i)=>tab.setAttribute('aria-pressed',String(i===n)));
      photos.forEach((photo,i)=>photo.hidden=i!==n);
      album.querySelector('[data-count]').textContent='0'+(n+1)+' / 02';
      album.querySelector('[data-caption]').textContent=tabs[n].getAttribute('aria-label');
      if(share){
        const uri=new URL(location.href);
        if(n===0)uri.searchParams.delete('photo');else uri.searchParams.set('photo',String(n+1));
        history.replaceState(null,'',uri);
        const langLink=document.querySelector('.language');
        langLink.href=langLink.href.split(/[?#]/)[0]+uri.search+uri.hash;
      }
    }
    if(new URLSearchParams(location.search).get('photo')==='2')showPhoto(1,false);
    tabs.forEach((t,n)=>t.addEventListener('click',()=>showPhoto(n)));
    album.addEventListener('keydown',e=>{
      if(['ArrowRight','ArrowLeft'].includes(e.key)){
        e.preventDefault();
        const next=photos.findIndex(p=>p.hidden);
        showPhoto(next); tabs[next].focus();
      }
    });
    let start=null;
    album.addEventListener('touchstart',e=>{start=e.touches.length===1?e.touches[0]:null},{passive:true});
    album.addEventListener('touchend',e=>{
      if(!start)return;
      const end=e.changedTouches[0];
      if(Math.abs(end.clientX-start.clientX)>58&&Math.abs(end.clientY-start.clientY)<36)showPhoto(photos.findIndex(p=>p.hidden));
      start=null;
    });
  }
  function openProfile() {
    const profile=document.querySelector('.profile-panel');
    const target=document.getElementById(location.hash.slice(1));
    if (profile && target && profile.contains(target) && !profile.open) {
      profile.open=true;
      requestAnimationFrame(()=>target.scrollIntoView({block:'start'}));
    }
  }
  openProfile();
  window.addEventListener('hashchange',openProfile);
  function revealTopic(){
    if(document.body.dataset.page!=='atlas')return;
    const topic=document.getElementById(location.hash.slice(1));
    const details=topic?.matches('.topic-ref') && topic.querySelector('details');
    if(details)details.open=true;
  }
  revealTopic();window.addEventListener('hashchange',revealTopic);
  const rows=[...document.querySelectorAll('[data-cohort]')];
  if(rows.length){
    const filters=[...document.querySelectorAll('[data-level]')];
    function filter(level){
      if(!filters.some(f=>f.dataset.level===level))level='all';
      filters.forEach(f=>f.setAttribute('aria-pressed',String(level===f.dataset.level)));
      rows.forEach(r=>r.hidden=level!=='all' && r.dataset.cohort!==level);
      document.querySelector('[data-total]').textContent=rows.filter(r=>!r.hidden).length;
    }
    const requested=()=>filter(rows.some(r=>'#'+r.id===location.hash)?'all':new URLSearchParams(location.search).get('level'));
    filters.forEach(f=>f.addEventListener('click',()=>{
      filter(f.dataset.level);
      const uri=new URL(location.href);
      uri.hash='paths';
      if(f.dataset.level==='all')uri.searchParams.delete('level');else uri.searchParams.set('level',f.dataset.level);
      history.replaceState(null,'',uri);
      const langLink=document.querySelector('.language');
      langLink.href=langLink.href.split(/[?#]/)[0]+uri.search+uri.hash;
    }));
    requested();window.addEventListener('hashchange',requested);
  }
})();

// Retrieve the official citation on demand and preserve its original authorship.
for (const button of document.querySelectorAll('[data-copy]')) {
  const en=document.documentElement.lang==='en';
  button.hidden=false;
  button.addEventListener('click',async()=>{
    const file=button.closest('.citation').querySelector('a[download]');
    const status=button.parentNode.querySelector('[role=status]');
    try {
      const response=await fetch(file.href);
      if(!response.ok)throw new Error('Citation unavailable');
      const text=await response.text();
      if(!text.startsWith('@'))throw new Error('Expected BibTeX');
      await navigator.clipboard.writeText(text);
      status.textContent=en?'Copied':'已复制';
    } catch {
      status.textContent=en?'Use the download link for the full citation.':'请使用下载链接获取完整引用。';
    }
  });
}
