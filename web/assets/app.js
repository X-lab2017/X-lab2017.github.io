(() => {
"use strict";
const $=s=>document.querySelector(s), all=s=>Array.from(document.querySelectorAll(s));
const lang=document.documentElement.lang==='en', tr=(zh,en)=>lang?en:zh;
const made=(tag,cls='',text='')=>{let el=document.createElement(tag);el.className=cls;el.textContent=text;return el};
function anchor(href,cls,text){let a=made('a',cls,text);a.href=href;return a}
const theme=$('#theme'),burger=$('#burger'),nav=$('#nav');
theme.onclick=()=>{
 const root=document.documentElement;
 root.dataset.theme=root.dataset.theme==='dark'?'light':'dark';
 try{localStorage.setItem('xlab-theme',root.dataset.theme)}catch(e){}
};
function menu(open){burger.setAttribute('aria-expanded',String(open));nav.classList.toggle('open',open)}
burger.onclick=()=>menu(!nav.classList.contains('open'));
document.addEventListener('click',e=>{if(!burger.contains(e.target))menu(false)});
const alt=$('.language'),altBase=alt.href;
function localize(){alt.href=altBase+location.search+location.hash}
localize();window.addEventListener('hashchange',localize);
const entries=all('#newsline a');
if(entries.length && $('#next')){
 let n=0;
 function move(d){n=(n+d+entries.length)%entries.length;entries.forEach((a,i)=>a.hidden=i!==n)}
 $('#next').onclick=()=>move(1);$('#prev').onclick=()=>move(-1);
 const years=all('[data-year]'),stories=all('[data-story]');
 const yearsBox=$('.yearpicker');
 function selectYear(b){
   for(let x of years)x.setAttribute('aria-pressed',String(b===x));
   for(let x of stories)x.hidden=b.dataset.year!==x.dataset.story;
   yearsBox.scrollLeft=b.offsetLeft-years[0].offsetLeft-yearsBox.clientWidth/2+b.offsetWidth/2;
 }
 selectYear(years.find(b=>b.dataset.year===new URLSearchParams(location.search).get('year'))||years.find(b=>b.getAttribute('aria-pressed')==='true'));
 for(let b of years)b.onclick=()=>{
   selectYear(b);const uri=new URL(location.href);uri.searchParams.set('year',b.dataset.year);history.replaceState(null,'',uri);localize()
 };
}
function filter(group){
 const filters=all('[data-filter]');
 if(!filters.some(b=>b.dataset.filter===group))group='all';
 filters.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.filter===group)));
 all('#catalog article').forEach(c=>c.hidden=group!=='all'&&c.dataset.g!==group)
}
const params=new URLSearchParams(location.search);
if($('#catalog')){
 filter(params.get('group'));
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
const dialog=$('#searchbox'),q=$('#query'),result=$('#results'),summary=$('#queryinfo'),index=window.LAB.index;
const clean=s=>s.toLowerCase().normalize('NFKC').replace(/[^\p{L}\p{N}]+/gu,' ').trim();
const corpus=index.map(([title,desc,to,tag,more])=>[title,desc,tag,more].map(clean));
function search(){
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
function openSearch(){if(dialog.open)return;menu(false);q.value='';search();dialog.showModal();q.focus()}
$('#ask').onclick=openSearch;q.oninput=search;
q.onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing){e.preventDefault();result.querySelector('a')?.click()}else if(e.key==='ArrowDown')result.querySelector('a')?.focus()};
dialog.addEventListener('click',e=>{if(e.target.closest('a,[data-close]'))dialog.close();else if(e.target===dialog){let b=dialog.getBoundingClientRect();if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)dialog.close()}});
document.addEventListener('keydown',e=>{
 if(e.key==='Escape')menu(false);
 if(e.key==='/'&&!dialog.open&&!e.metaKey&&!e.ctrlKey&&!['INPUT','TEXTAREA','SELECT'].includes(e.target.tagName)){e.preventDefault();openSearch()}
});
// Each link opens an addressable neighbourhood. Geometry only shows context.
if($('#chart')){
 const net=window.LAB.nodes,chart=$('#chart'),pick=$('#pick'),panel=$('#detail');
 const svgNS='http://www.w3.org/2000/svg';
 function attrs(tag,obj){const x=document.createElementNS(svgNS,tag);for(let [k,v] of Object.entries(obj))x.setAttribute(k,v);return x}
 const short={dase:'DaSE101',shui:tr('水杉在线','ShuiShan'),literacy:tr('数字素养','Literacy'),governance:tr('治理课程','Gov. course'),lineage:tr('派生网络','Derivations'),gauge:'OpenGauge',atom:'AtomGit',library:tr('知识库','Library'),class:tr('交互课','LLM class'),sound:tr('乱弹声纹','Soundprint'),gosd:'GOSD',cosd:'COSD',lecture:tr('COSP 讲读','COSP Lectures'),primer:tr('COSP 研读','COSP Study'),future:tr('乱弹星图','Podcast'),annual:tr('年度报告','Annual report'),hours:tr('小时归档','GitHub archive'),paper:tr('ICSE 论文','ICSE paper'),tags:tr('标签库','Labels'),book:tr('开源评价学','Evaluatology'),standards:tr('治理标准','Standards'),mcp:'MCP',npm:'npm'};
 const name=k=>short[k]||net[k].name;
 function render(){
  const hash=location.hash.slice(1),current=Object.hasOwn(net,hash)?hash:'model',obj=net[current];
  pick.value=current;panel.replaceChildren();chart.replaceChildren();
  const svg=attrs('svg',{viewBox:'0 0 1000 1000',preserveAspectRatio:'none','aria-hidden':'true'});
  chart.append(svg);
  for(let r of [195,285,391,462])svg.append(attrs('ellipse',{cx:500,cy:500,rx:r,ry:r,fill:'none',stroke:'var(--blue)','stroke-opacity':.18,'stroke-width':1.5,'stroke-dasharray':r===391?'0':'3 7'}));
  const center=made('strong','',name(current));chart.append(center);
  const head=made('div','cat'+obj.g);head.append(made('div','meta',obj.status));panel.append(head,made('h2','',obj.name),made('p','',obj.desc));
  const links=made('div','pair');links.append(anchor(obj.link,'btn primary',obj.link.startsWith('/')?tr('查看专题 →','Read more →'):tr('访问原站 ↗','Visit source ↗')));
  if(obj.repo&&obj.link!==obj.repo)links.append(anchor(obj.repo,'more',tr('项目仓库 ↗','Repository ↗')));
  panel.append(links);
  if(obj.related?.length){
    const readings=made('div','atlas-refs');
    readings.append(made('h3','',tr('相关人物与实践','People and practice')));
    for(const [address,caption] of obj.related)readings.append(anchor(address,'',caption));
    panel.append(readings);
  }
  panel.append(made('h3','',tr('继续探索','Explore further')+' · '+obj.edges.length));
  const neighbours=made('div','neighbours');panel.append(neighbours);
  const count=obj.edges.length;
  obj.edges.forEach(([i,label],k)=>{
   const angle=Math.PI*2*k/count-Math.PI/2;
   let x=.5+.343*Math.cos(angle),y=.5+.394*Math.sin(angle);
   if(count>=8){const side=k<count/2?1:-1, offset=side===1?k:count-1-k, size=side===1?Math.ceil(count/2):Math.floor(count/2);
    y=.106+.788*offset/(size-1);x=.5+side*(.24+.103*Math.sin((y-.106)/.788*Math.PI))}
   const curve=attrs('path',{d:'M500 500 Q'+(500+(x-.5)*730)+' '+(500+(y-.5)*250)+' '+(x*1000)+' '+(y*1000),stroke:'var(--blue)','stroke-opacity':.48,'stroke-width':2.1,fill:'none'});
   svg.append(curve);
   let a=anchor('#'+i,'cat'+net[i].g,name(i));a.title=net[i].name+' · '+label;a.style.left=x*100+'%';a.style.top=y*100+'%';chart.append(a);
   let jump=anchor('#'+i,'',net[i].name);jump.append(made('span','',label+' →'));neighbours.append(jump);
   for(let el of [a,jump]){
    const toggle=on=>{a.classList.toggle('lit',on);curve.setAttribute('stroke-width',on?5:2.1);curve.setAttribute('stroke-opacity',on?1:.48)};
    el.onmouseenter=el.onfocus=()=>toggle(true);el.onmouseleave=el.onblur=()=>toggle(false)
   }
  })
 }
 pick.onchange=()=>location.hash=pick.value;$('#reset').onclick=()=>location.hash='model';
 window.addEventListener('hashchange',()=>{render();if(chart.getBoundingClientRect().bottom<180)chart.scrollIntoView({block:'center'})});render()
}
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
