/* Progressive enhancement for the server-rendered public archive. No remote requests. */
;(() => {
'use strict'
const $=s=>document.querySelector(s), esc=x=>String(x??'').replace(/[&<>"']/g,v=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[v])), fmt=x=>x==null?'—':x.toLocaleString('en-US',{maximumFractionDigits:2})
const web='https://www.x-lab.info/', repo='https://github.com/X-lab2017/X-lab2017.github.io/blob/main/portal/', statusURL='https://open-digger.cn/data-status/',snapshot='https://github.com/X-lab2017/open-dipper/blob/main/public/data/snapshot.json',guide='https://open-digger.cn/docs/user-docs/metrics/metrics-usage-guide'
const nav={overview:['Overview','总览'],audience:['Web audience','网站访问'],digger:['OpenDigger','OpenDigger'],outputs:['Research & teaching','科研与教学'],reuse:['Impact','全球影响力'],sources:['Sources','数据说明'],news:['News & events','新闻与活动']}
const topics={data:['Data','数据'],'open-source':['Open source','开源'],ai:['AI','人工智能'],'public-knowledge':['Public knowledge','公共知识']}
const palette={data:'mint','open-source':'gold',ai:'blue','public-knowledge':'green'}
const groups={paper:['Papers','论文'],book:['Books','著作'],report:['Reports','报告'],projects:['Projects','项目'],courses:['Courses','课程']}
const outputGroups={publications:['Papers, books & reports','学术成果'],...groups}
const kinds={lab:['Lab news','实验室'],research:['Research','学术研究'],community:['Community','开源社区'],release:['Releases','项目发布'],education:['Education','人才培养'],event:['Events','会议与交流'],outreach:['Publications & media','出版与传播']}

const ids=['calgary','edu-us','edu-br','paris','china']
const places={
 calgary:[-114.07,51.05,'Calgary','卡尔加里','calgary'],
 'edu-us':[-100,37,'United States','美国','education-research'],
 'edu-br':[-53,-12,'Brazil','巴西','education-research'],
 paris:[2.35,48.86,'Paris','巴黎','gosim'],
 china:[116.4,39.9,'Beijing','北京','hypercrx'],
 chengdu:[104.07,30.67,'Chengdu','成都','cncc'],
 wuhan:[114.3,30.6,'Wuhan','武汉','teaching'],
 geneva:[6.14,46.2,'Geneva','日内瓦','itu']
}
const host=document.getElementById('lab')
const {summary:D, records}=JSON.parse($('#lab-records').textContent)
const isNews=document.body.dataset.page==='news', zh=document.documentElement.lang!=='en'
const t=(en,cn)=>zh?cn:en,L=x=>x?.[zh?1:0]||'',get=()=>records,url=x=>(zh?'/':'/en/')+x
const urlData=name=>'/data/'+(zh?'zh':'en')+'/'+name
const released=D.traffic?{rows:D.traffic,public:true}:null
let tab=isNews?'news':'overview',mode='all',point='calgary',metric='openrank',count=24,selectedMonth=0
let person=released?.rows[0].channel||'browser',period=28,traffic=released,heatZone=0
let kind='all',topic='all',yr='all',query='',drafts=[],rawIndex=0
const href=to=>to.startsWith('news')?url('news/')+(to.includes('/')?'#'+to.split('/')[1]:''):url('numbers/')+(to==='overview'?'':'#'+to)
const goto=(id,txt,cl='textlink')=>`<a class="${cl}" href="${href(id)}">${txt}</a>`
function ext(u,name,cl='textlink'){
 const local=u.startsWith(web)||u.startsWith('/')
 const rel=u.startsWith(web)&&!u.startsWith(web+'/')?u.slice(web.length-1):u
 return `<a class="${cl}" ${local?'':'target="_blank" rel="noopener noreferrer"'} href="${esc(rel)}">${esc(name)}</a>`
}
const stamp=x=>x.slice(0,16).replace('T',' ')+' UTC'
const sum=xs=>xs.reduce((a,b)=>a+b,0)

const btn=(a,label,val='',cl='btn',other='')=>`<button type="button" class="${cl}" data-a="${a}" data-v="${esc(val)}" ${other}>${label}</button>`
const seg=(a,options,val)=>`<div class="switch">${options.map(([id,l])=>btn(a,l,id,'',`aria-pressed="${val==id}"`)).join('')}</div>`
const opt=(v,q,l)=>`<option value="${esc(v)}" ${v===q?'selected':''}>${esc(l)}</option>`
const select=(id,label,items,val)=>`<select id="${id}" aria-label="${label}">${items.map(([v,l])=>opt(v,val,l)).join('')}</select>`
const field=(id,label,items,val)=>select(id,label,[['all',label],...Object.entries(items).map(([k,l])=>[k,L(l)])],val)
const box=(title,side,body,cls='')=>`<section class="box ${cls}"><div class="panel-head"><h2>${title}</h2>${side}</div>${body}</section>`
const money=(v,label,desc)=>`<div class="chartTitle"><div class="big">${v}</div><b>${label}</b></div><p class="scope">${desc}</p>`
const taglist=(ls,enabled=false)=>`<div class="tags">${ls.map(id=>{let a=`<i class="dot" style="--d:var(--${palette[id]})"></i>${L(topics[id])}`;return enabled?btn('chooseTopic',a,id,''):`<span>${a}</span>`}).join('')}</div>`
const key=(a,b)=>`<div class="key"><span>${a}</span><b>${b}</b></div>`
const table=(heads,rows)=>`<div class="table"><table><thead><tr>${heads.map(x=>`<th>${x}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>'<tr>'+r.map(x=>`<td>${esc(x)}</td>`).join('')+'</tr>').join('')}</tbody></table></div>`
function progress(name,val,top,color='mint',text=fmt(val),action='',value=''){
 let inner=`<div class="between"><span>${esc(name)}</span><span class="mono">${text}</span></div><div class="bar"><i style="--tone:var(--${color});width:${val*100/(top||1)}%"></i></div>`
 return action?btn(action,inner,value,'barrow',`aria-pressed="${(action==='chooseTopic'?topic:kind)===value}"`):`<div class="barrow">${inner}</div>`
}

const loc=id=>places[id]?.[zh?3:2]||''
const clear=()=>{kind=topic=yr='all';query=''}
// Preserve existing news links and contribution archives.
function synchronize(){
 const hash=location.hash.slice(1),[id,arg]=hash.split('/')
 if(!isNews&&['participation','series','hist'].includes(id)){
   $('#participation').open=true
   document.getElementById(id)?.scrollIntoView()
   return
 }
 clear()
 tab=isNews?'news':Object.hasOwn(nav,id)&&id!=='news'?id:'overview'
 if(tab==='outputs'&&Object.hasOwn(outputGroups,arg))kind=arg
 if(isNews&&Object.hasOwn(kinds,id))kind=id
 for(const a of host.querySelectorAll('.tabs a')){
   if(a.hash==='#'+tab)a.setAttribute('aria-current','page')
   else a.removeAttribute('aria-current')
 }
 view()
 if(isNews&&(hash.startsWith('news-')||hash==='archive-note')){
   document.getElementById(hash)?.scrollIntoView()
 }else if(isNews&&kind!=='all') $('.filters')?.scrollIntoView()
 else window.scrollTo(0,0)
}
function updateRoute(){
 const path=href(tab+(kind!=='all'&&((isNews&&Object.hasOwn(kinds,kind))||tab==='outputs')?'/'+kind:''))
 history.replaceState(null,'',path)
 const link=$('.language')
 link.href=link.href.split(/[?#]/)[0]+location.hash
}
function view(){
 $('#view').innerHTML=({overview,audience,digger,outputs,reuse,news,sources})[tab]()
}
function kpis(){
 const list=[['projects',get().projects.length,t('Listed projects','在列项目'),t('Current catalogue','官网现行目录'),'mint'],['publications',get().publications.length,t('Publications','学术成果'),t('Papers, books & reports','论文、著作、报告'),'blue'],['courses',get().courses.length,t('Courses','课程'),t('Undergraduate & graduate','本科与研究生'),'gold'],['impact',get().impact.length,t('Cases of reuse','影响力案例'),t('With supporting evidence','有来源可核查'),'green']]
 return `<section class="kpis">${list.map(([cat,num,label,cap,tone])=>goto(cat==='impact'?'reuse':'outputs/'+cat,`<div class="row"><strong style="--tone:var(--${tone})">${num}</strong><span>${label}</span></div><small class="tiny">${cap}</small>`,'kpi')).join('')}</section>`
}
function pin(x,y,label,color,sel,id,sz=9,up=false){
 let style=`--p:var(--${color});--sz:${sz}px;left:${(x+180)/360*100}%;top:${(87-y)/(338*.45)*100}%`
 if(id)return btn('pin',`<i></i><span>${esc(label)}</span>`,id,'pin'+(up?' up':''),`style="${style}" aria-label="${esc(label)}" aria-pressed="${sel}"`)
 return `<div class="pin" style="${style}" title="${esc(label)}"><i></i></div>`
}
const atlas=pins=>`<div class="atlas"><img class="coast" src="/assets/coast.svg" alt="">${pins.join('')}</div>`
const lastEvents=()=>get().news.filter(x=>x.origin==='annual')
function mapPanel(){
 const pins=mode==='event'?['paris','geneva','chengdu','wuhan']:mode==='impact'?['calgary','edu-us','edu-br','china']:ids
 if(!pins.includes(point))point=pins[0]
 const ref=places[point][4],item=get().impact.find(r=>r.id===ref),e=lastEvents().find(d=>d.id===ref)
 const sub=item?t('Reuse','成果使用'):t('Event record','活动记录'),when=item?item.period:e.date
 const desc=item?item.observation:e.title+' · '+t('Listed in the 2026 activity archive. The marker shows the event venue.','收录于 2026 年活动档案。标记为活动举办地。')
 return box(t('Global connections','全球足迹'),seg('map',[['all',t('Selected','精选')],['impact',t('Reuse','成果使用')],['event',t('Events','活动')]],mode),`<div class="legend"><span><i class="dot"></i>${t('Research & reuse','研究与复用')}</span><span><i class="dot" style="--d:var(--gold)"></i>${t('Event locations','活动地点')}</span></div>${atlas(pins.map(p=>pin(...places[p].slice(0,2),loc(p),['paris','geneva','chengdu','wuhan'].includes(p)?'gold':'mint',p===point,p,10,['calgary','paris','china','wuhan'].includes(p))))}<div class="mapinfo"><div><div class="over ${item?'':'gold'}">${sub}</div><h3>${loc(point)}</h3><span class="tiny mono">${when}</span></div><div><p>${esc(desc)}</p>${item?ext(item.cite_url,t('Read the case','查看案例')):ext(e.cite_url,t('Event record','查看活动'))}</div></div><div class="row maplist">${pins.map(v=>btn('pin',loc(v),v,'',`aria-pressed="${point===v}"`)).join('')}</div>`,'mapbox')
}
function minis(){
 const latest=get().news.filter(r=>r.origin==='site').slice(0,3)
 if(lastEvents().length)latest.push(lastEvents()[0])
 return `<section class="news-mini"><div class="panel-head"><h2>${L(nav.news)}</h2>${goto('news',t('View all','全部动态'))}</div>
 ${latest.map(r=>`<a class="mini" href="${esc(r.cite_url.slice(web.length-1))}"><div class="row"><time>${r.date}</time><span class="${r.origin==='annual'?'gold':'mint'}">${esc(r.type_label)}</span></div><b>${esc(r.title)}</b></a>`).join('')}
 <div class="backline">${goto('audience',t('Explore website traffic','查看网站访问'))}</div></section>`
}
function overview(){
 return kpis()+`<div class="grid">${mapPanel()}${minis()}</div>
 <div class="grid equal">${calendar()}${box(t('OpenDigger coverage','OpenDigger 数据覆盖'),goto('digger',t('View all metrics','查看全部指标')),
  money(fmt(sum(D.od.code)),t('events','条事件'),t('Four code platforms · ','四个代码平台收录 · ')+stamp(D.od.code_at))+platforms())}</div>
 <div class="grid equal">${box(t('Who builds on our work?','谁在我们的工作上继续创新？'),goto('reuse',t('Case index','全部案例')),get().impact.slice(0,3).map(c=>`<a class="mini" href="${esc(c.cite_url.slice(web.length-1))}"><b>${esc(c.subject)}</b><p class="small">${esc(c.observation)}</p></a>`).join(''))}
 ${box(t('Website traffic','网站访问'),goto('audience',t('Explore','进入')),`<div class="spaced"><span class="badge">${released?t('Published aggregates','已发布汇总'):t('Awaiting verified data','待接入访问统计')}</span><h3>${t('When and where do readers find us?','读者何时、从哪里来到这里？')}</h3>
 <p>${t('Compare page views by time, region and section. AI agent requests have their own series.','按地区、时段和栏目观察阅读规律，单独统计智能体请求。')}</p>
 <p class="small">${t('The map above shows research and events. Website audience data comes from a separate source.','上方地图标记成果使用地与活动地点。访问数据另行统计。')}</p>
 ${goto('audience',t('Explore audience data','查看访问分析'),'btn')}</div>`)}</div>`
}
function calendar(){
 const {months,total,year}=D.activity_calendar
 const note=t('Itemised annual activity records. The timeline includes a selection.','按年度活动档案逐条计数，新闻时间线仅收录部分活动。')
 let bars=months.map((v,i)=>`<g class="hit" data-a="month" data-v="${i+1}" role="button" tabindex="0" aria-label="${i+1} / ${v}"><rect x="${10+41*i}" y="${145-v*114/Math.max(1,...months)}" width="24" height="${v*114/Math.max(1,...months)}" fill="${selectedMonth===i+1?'var(--gold)':v===Math.max(...months)?'var(--mint)':'#438b80'}" rx="2"/><text class="value" x="${22+41*i}" y="${139-v*114/Math.max(1,...months)}" text-anchor="middle">${v}</text><text x="${22+41*i}" y="165" text-anchor="middle">${('0'+(i+1)).slice(-2)}</text></g>`).join('')
 let m=selectedMonth-1
 return box(t('A year of activities','一年的活动节奏'),goto('news/event',t('Event archive','活动档案')),money(total,t('records · ','条 · ')+year,t('Itemised activities by month','逐月活动明细'))+`<svg class="chart" viewBox="0 0 500 173"><line x1="3" x2="498" y1="146" y2="146"/>${bars}</svg><div class="small mapnote" aria-live="polite">${m>=0?`${year}-${('0'+(m+1)).slice(-2)} · ${months[m]} ${t('records','条')}　`:''}${note}</div>`)
}


function newsItems(){
 return [...drafts.map(r=>({id:r.id,title:t(r.en,r.zh),where:t(r.cityEn,r.cityZh),type:r.type,date:r.date,source_url:r.source,themes:[r.topic],from:'draft'})),...get().news.map(r=>({...r,from:r.origin}))].sort((a,b)=>b.date.localeCompare(a.date))
}
const unique=xs=>[...new Set(xs)]
function filters(options,rows,withYears=false){
 let years=unique(rows.map(x=>(x.date||String(x.year||'')).slice(0,4)).filter(Boolean)).sort().reverse()
 return `<div class="filters">${field('kind',t('All types','全部类型'),options,kind)}${field('topic',t('All themes','全部方向'),topics,topic)}${withYears?field('yr',t('All years','全部年份'),Object.fromEntries(years.map(y=>[y,[y,y]])),yr):''}<input type="search" id="q" class="search" aria-label="${t('Search','搜索')}" value="${esc(query)}" placeholder="${t('Search titles and topics','搜索标题或主题')}">${btn('reset',t('Reset','重置'),'','textlink')}</div>`
}
function filtered(rows,byType=true){
 return rows.filter(x=>(!byType||kind==='all'||kind===x.type||(kind==='publications'&&['paper','book','report'].includes(x.type)))&&(topic==='all'||x.themes?.includes(topic))&&(yr==='all'||(x.date||String(x.year)).slice(0,4)===yr)&&[x.title,x.where,x.work,x.description,x.observation,x.venue_or_edition,x.edition_or_role,...(x.themes||[]).map(id=>topics[id]?.join(' '))].join(' ').toLowerCase().includes(query.toLowerCase().trim()))
}
function tally(a,b,c){return `<div class="between tally"><h2>${c}</h2><span class="small" role="status">${a} / ${b} ${t('records','条记录')}</span></div>`}
const empty=()=>`<div class="noitems"><p>${t('No matching records.','没有匹配的记录。')}</p>${btn('reset',t('Clear filters','清空筛选'))}</div>`
function news(){
 let show=kind==='all'&&topic==='all'&&query===''&&yr==='all'
 return `<div class="feature" id="spot" ${show?'':'style="display:none"'}><div><div class="over">${t('Featured　 /　 1 Jan 2027','焦点　 /　 2027 年 1 月 1 日')}</div><h2>${t('Towards a <em>Neo Lab</em>','迈向 <em>Neo Lab</em>')}</h2><p>${t('Our tenth anniversary declaration asks how AI can help more people explore different paths to innovation.','当每个人都有能力走得更快，人类能否因此走向更多不同的方向？')}</p><div class="actions">${ext(url('neo-lab/'),t('Read the declaration','阅读十周年宣言'))}</div></div><img src="/assets/neo-night.webp" alt="${t('X-shaped trails of light above the campus','校园上空的 X 形星轨')}"></div>${filters(kinds,newsItems(),true)}<div class="small">${t(`${records.news.length-lastEvents().length} website posts · ${lastEvents().length} selected events from the annual archive`,`${records.news.length-lastEvents().length} 条官网新闻 · ${lastEvents().length} 条年度活动选摘`)} ${drafts.length?btn('export',t('Export drafts','导出草稿')+' ('+drafts.length+')','','textlink'):''}</div><div id="listing">${newsResults()}</div>`
}
function newsResults(){
 const items=newsItems(),rows=filtered(items)
 return tally(rows.length,items.length,t('Timeline','时间线'))+(rows.length?rows.map(r=>{
 let archive=r.from==='annual',draft=r.from==='draft'
 return `<article class="newsrow" id="news-${esc(r.id)}"><div class="meta"><time>${draft?esc(r.date):`<a href="#news-${esc(r.id)}">${esc(r.date)}</a>`}</time><span class="over ${archive?'gold':''}">${L(kinds[r.type])}</span></div><div><h3>${r.source_url?ext(r.source_url,r.title,''):esc(r.title)}</h3>${r.where?`<p class="small">${esc(r.where)}</p>`:''}${taglist(r.themes,true)}</div><div class="details"><div class="small">${draft?t('Local draft','本地草稿'):archive?t('Annual archive','年度活动选摘'):t('Website','官网新闻')}</div>${draft?btn('remove',t('Discard draft','移除草稿'),r.id,'textlink'):r.source_url?ext(r.source_url,archive?t('Event site','活动官网'):t('Read more','阅读原文')):ext(url('news/#archive-note'),t('Source note','来源说明'))}</div></article>`
 }).join(''):empty())
}
function draft(){
 const m=$('#modal'), dateDefault=todayStr(Date.now()+8*3600000)
 m.innerHTML=`<form id="editor"><div class="panel-head"><h2 id="draft-title">${t('Draft an update','起草动态')}</h2>${btn('close','×','','close',`aria-label="${t('Close','关闭')}"`)}</div><p class="small">${t('Export the JSON for review before leaving or switching languages. This local draft is never sent to the lab.','请在切换语言或离开前导出 JSON 供审核。草稿仅在本页预览，不会自动发送或公开。')}</p><div class="grid equal"><label>${t('Event date','发生日期')}<input name="date" type="date" value="${dateDefault}" required></label><label>${t('Publication date','拟发布日')}<input name="publish" type="date" value="${dateDefault}" required></label><label>${t('Category','类型')}${select('dtype','Category',Object.entries(kinds).map(([k,v])=>[k,L(v)]),'event')}</label><label>${t('Research theme','研究方向')}${select('dtopic','Theme',Object.entries(topics).map(([k,v])=>[k,L(v)]),'data')}</label></div>
 <label>Headline in English<input name="en" placeholder="English" required maxlength="200" pattern=".*\\S.*"></label><label>中文标题<input name="zh" placeholder="简体中文" required maxlength="140" pattern=".*\\S.*"></label>
 <div class="grid equal"><label>Location (optional)<input name="cityEn" placeholder="Online"></label><label>地点（选填）<input name="cityZh" placeholder="线上"></label></div>
 <label>${t('Source link','来源链接')}<input type="url" name="source" required pattern="https://.+" placeholder="https://"></label><div class="formfoot">${btn('close',t('Cancel','取消'))}<button class="solid">${t('Preview on timeline','在时间线预览')}</button></div></form>`
 m.showModal()
 $('#editor').onsubmit=ev=>{
  ev.preventDefault()
  let obj=Object.fromEntries(new FormData(ev.target).entries())
  try{let u=new URL(obj.source);if(u.protocol!=='https:'||u.username||u.password)throw Error()}catch{let field=ev.target.elements.source;field.setCustomValidity(t('Enter a public HTTPS link','请填写公开 HTTPS 链接'));field.reportValidity();field.oninput=()=>field.setCustomValidity('');return}
  drafts.unshift({...obj,id:'draft-'+ ++rawIndex,topic:$('#dtopic').value,type:$('#dtype').value,status:'review'})
  m.close();clear();updateRoute();view()
  $('#listing').insertAdjacentHTML('afterbegin',`<div class="flag" role="status">${t('Draft in this tab only. Export it before leaving.','草稿仅暂存于此页面，请离开前导出。')}　${btn('export',t('Export JSON','导出 JSON'),'','textlink')}</div>`)
  $('#listing').scrollIntoView()
 }
}
function outputList(){
 return [...get().publications.map(r=>({...r,type:r.kind})),...get().projects.map(r=>({...r,type:'projects',title:r.name})),...get().courses.map(r=>({...r,type:'courses'}))]
}
const cases=()=>get().impact.map(r=>({...r,title:r.subject,type:r.category}))
const categoryGroups=()=>Object.fromEntries(cases().map(r=>[r.type,[r.category_label,r.category_label]]))
function distribution(rows,options,primary){
 let totals=Object.keys(options).map(k=>rows.filter(x=>x.type===k).length)
 return `<div class="grid equal under"><section><div class="panel-head"><h2>${primary}</h2><span class="small">${t('Filter by type','按类型筛选')}</span></div>${Object.entries(options).map(([k,v],i)=>progress(L(v),totals[i],Math.max(...totals),'mint',fmt(totals[i]),'chooseType',k)).join('')}</section><section><div class="panel-head"><h2>${t('Four research themes','四个研究方向')}</h2></div>${Object.entries(topics).map(([id,v])=>{let count=rows.filter(r=>r.themes.includes(id)).length;return progress(L(v),count,rows.length,palette[id],fmt(count),'chooseTopic',id)}).join('')}<p class="small mapnote">${t('A record can span several themes. Select a bar to filter the records below.','一条记录可关联多个方向。点击横条，在下方查看相应记录。')}</p></section></div>`
}
function outputs(){
 let rows=outputList()
 return distribution(rows,groups,t('Research & teaching','科研与教学'))+`<p class="small backline">${t('Publications include working editions and research materials. Reports can also have their own project page. Counts for each category are shown separately.','出版成果含评审稿和研究材料。报告也可能有项目页，各类分别计数。')}</p>${filters(outputGroups,rows)}<div id="listing">${entryResults(false)}</div>`
}
function reuse(){
 return distribution(cases(),categoryGroups(),t('Who builds on our work?','谁在使用我们的成果？'))+`<p class="small backline">${t('Each case records a specific use. The evidence describes what happened and what it can establish.','每条案例追溯一个具体使用场景。证据说明了什么、结论的边界在哪里，都可以展开核查。')}</p>${filters(categoryGroups(),cases())}<div id="listing">${entryResults(true)}</div>`
}
function entryResults(isCase){
 const total=isCase?cases():outputList(), rows=filtered(total)
 const statuses={review_and_working_editions:t('Review & working editions','评审与工作版本'),review_draft:t('Review draft','评审稿'),research_materials:t('Research materials','研究材料')}
 return tally(rows.length,total.length,t('Browse records','记录索引'))+(rows.length?rows.map(r=>`<article class="entry"><div><span class="over">${isCase?r.category_label:L(groups[r.type])}</span><div class="small">${esc(r.year||r.level||r.period||r.category)} ${esc(r.venue_or_edition||r.edition_or_role||'')}</div>${statuses[r.status]?`<span class="badge gold">${statuses[r.status]}</span>`:''}</div><div><h3>${ext(r.cite_url,r.title,'')}</h3><p>${esc(r.observation||r.description||'')}</p>${taglist(r.themes,true)}${isCase?`<details><summary>${t('Scope of the evidence','证据边界')}</summary><p class="small">${esc(r.limit)}</p></details>`:''}</div><div class="rowGroup">${ext(r.cite_url,t('Lab record','站内记录'))}${r.source_url?ext(r.source_url,t('Source','原始来源')):''}</div></article>`).join(''):empty())
}
function platforms(){
 let total=D.od.code.reduce((a,b)=>a+b,0)
 return `<div class="stackbar">${D.od.code.map((x,i)=>`<div style="width:${x/total*100}%;background:var(--${['mint','gold','blue','green'][i]})"></div>`).join('')}</div>`+D.od.code.map((v,i)=>key(`<i class="dot" style="--d:var(--${['mint','gold','blue','green'][i]})"></i>${['GitHub','Gitee','GitLab','AtomGit'][i]}`,fmt(v))).join('')
}
const measures={openrank:['OpenRank','OpenRank'],activity:['Activity','活跃度'],participants:['Participants','参与者'],contributors:['Contributors','贡献者'],stars:['New stars','新增 Star'],change_requests_accepted:['Merged PRs','合并 PR']}
function series(){
 const s=D.od.series[metric], [year,month]=s.last.split('-').map(Number)
 const x=Array.from({length:count},(_,i)=>new Date(Date.UTC(year,month-count+i,1)).toISOString().slice(0,7)),y=x.map(k=>s.values[k]??null)
 const w=760,h=206,W=(w-70)/(count-1),max=Math.ceil(Math.max(...y)*1.08)||1
 let path='',dots='',lines=''
 for(let i=0;i<=4;i++){let yy=18+i*40;lines+=`<line x1="45" x2="742" y1="${yy}" y2="${yy}"/><text x="36" y="${yy+4}" text-anchor="end">${fmt(max*(4-i)/4)}</text>`}
 y.forEach((v,i)=>{let xx=48+i*W,yy=178-v*160/max
 if(v!=null){
 path+=(y[i-1]==null?'M':'L')+xx+','+yy+' '
 dots+=`<circle cx="${xx}" cy="${yy}" r="4.4" fill="var(--mint)" stroke="var(--panel)" stroke-width="2"><title>${x[i]} · ${v}</title></circle>`
 }else{dots+=`<rect x="${xx-W*.32}" y="18" width="${W*.64}" height="160" fill="var(--gold)" opacity=".09"/><text x="${xx}" y="100" text-anchor="middle" style="fill:var(--gold)">—</text>`}
 if(i%(count/6)===0||i===count-1)dots+=`<text x="${xx}" y="200" text-anchor="${i===count-1?'end':'middle'}">${x[i]}</text>`
 })
 return `<div class="chartTitle"><span class="big">${fmt(s.values[s.last])}</span><b>${L(measures[metric])}　·　${s.last}</b></div><div class="scroll chartWrap"><svg viewBox="0 0 ${w} ${h}" class="chart" role="img" aria-label="${L(measures[metric])}">${lines}<path fill="none" stroke="var(--mint)" stroke-width="2.3" d="${path}"/>${dots}</svg></div>
 <p class="small mapnote">${stamp(s.at||D.od.at)+t(' · Shaded gaps mark missing observations.',' · 阴影为缺测月份，保留断点。')}　${ext(urlData('numbers.json'),t('Snapshot','数据快照'))}　${ext(s.url,t('Upstream JSON','上游 JSON'))}</p>
 <details><summary>${t('Monthly observations','查看月度明细')}</summary>${table([t('Month','月份'),L(measures[metric])],x.map((k,i)=>[k,fmt(y[i])]).reverse())}</details>`
}
function digger(){
 let [r,p,v,d]=D.od.reg,[m,u,q]=D.od.hf
 return `<div class="between subhead"><h2>${t('What can OpenDigger observe?','OpenDigger 能观测多大的开源世界？')}</h2>${ext(statusURL,t('Live source','查看最新状态'))}</div><p class="desc">${t('A dated snapshot of the global infrastructure. Repository activity is measured separately below.','这组数据描述平台收录范围。下方单列项目仓库的协作指标。')}</p><div class="statgrid pad">
 ${box(t('Code platforms','代码平台'),'',money(fmt(sum(D.od.code)),t('events','事件'),stamp(D.od.code_at))+platforms())}
 ${box(t('Software supply chain','软件供应链'),'',money(fmt(p),t('packages','制品包'),stamp(D.od.reg_at))+key(t('Registries · 1 Jan 2027','制品仓 · 2027-01-01'),r)+key(t('Versions','版本'),fmt(v))+key(t('Dependencies','依赖关系'),fmt(d)))}
 ${box('Hugging Face','',money(fmt(m),t('models','模型'),t('Counts as of ','计数截至 ')+stamp(D.od.hf_at))+key(t('Model versions','模型版本'),fmt(u))+key(t('Derivations','派生关系'),fmt(q)))}</div>
 <div class="subhead between"><h2>${t('One project over time','同一项目的月度变化')}</h2>${ext(guide,t('Metric definitions','指标定义'))}</div>
 ${box('X-lab2017/open-digger',seg('periods',[[12,t('12 months','12 个月')],[24,t('24 months','24 个月')]],count),`<div class="metricNav">${seg('metric',Object.entries(measures).map(([k,l])=>[k,L(l)]),metric)}</div>${series()}`)}
 <div class="subhead between"><h2>${t('Collaboration across 12 lab repositories','12 个实验室仓库的公开协作')}</h2>${ext(repo+'activity.json',t('GitHub sample','GitHub 样本'))}</div>
 <p class="small">${stamp(D.git.until)+t(' · Accounts opening issues or PRs. Accounts can appear in multiple years.',' · 按发起议题或 PR 的账号统计。同一账号可能跨年出现。')}</p>
 <div class="grid equal">${box(t('Accounts opening issues or PRs','发起议题或 PR 的账号'),'',money(D.git.accounts,t('distinct accounts','去重账号'),D.git.multi+t(' contributed to multiple repositories.',' 个账号在多个样本仓库发起过协作。'))+D.git.years.map(x=>progress(x.year,x.accounts,Math.max(...D.git.years.map(y=>y.accounts)),'blue')).join(''))}
 ${box(t('Issues and pull requests','议题与合并请求'),'',money(fmt(D.git.issues)+' / '+fmt(D.git.prs),'Issues / PRs',t('Counts by creation year','按创建年份统计'))+table([t('Year','年份'),'Issues','PRs'],D.git.years.map(x=>[x.year,x.issues,x.prs])))}</div>`
}


const coordinates={CN:[104,35],US:[-100,38],CA:[-107,56],FR:[2,47],IN:[79,22],BR:[-51,-12],DE:[10,51],GB:[-2,54],JP:[138,36],SG:[103.8,1.2],AU:[135,-25],ZA:[25,-29],MX:[-102,23],NL:[5,52],CH:[8,47],KR:[127,36],ID:[115,-4],IT:[12,42],ES:[-3,40],RU:[87,58],SE:[16,60],FI:[26,64],BE:[4,51],AT:[14,48],NO:[10,61],NZ:[172,-42],AR:[-65,-35],EG:[31,27],TR:[34,39],TH:[101,15],VN:[107,16],KE:[37,1],NG:[8,9],MY:[102,4],PL:[20,52],DK:[10,56],IE:[-8,53],PH:[122,12],SA:[45,24],AE:[54,24]}
const channels={browser:['Page views','页面浏览'],agent:['Agent requests','智能体请求'],bot:['Other bots','其他机器人'],unknown:['Unclassified','未分类请求']}
const csvHeader='date,hour_utc,country,channel,section,count'
const sections={home:['Home','首页'],research:['Research','研究方向'],news:nav.news,projects:groups.projects,publications:['Publications','学术成果'],impact:nav.reuse,agents:['Agent resources','Agent 资源'],other:['Other','其他'],people:['People','师生与校友'],education:['Education','人才培养'],numbers:['X-lab in Numbers','数说 X-lab']}
const todayStr=n=>new Date(n).toISOString().slice(0,10)
function simulate(){
 let seed=83,rand=()=>((seed=(seed*48271)%2147483647)/2147483647)
 let rows=[]
 const places=['CN','CN','CN','CN','US','US','SG','DE','BR','GB','IN','CA','JP','AU','ZA','FR']
 for(let i=0;i<28;i++){
  let d=Date.UTC(2026,11,4+i),weekend=[0,6].includes(new Date(d).getUTCDay())
  for(let j=0;j<430;j++){
   let country=places[Math.floor(rand()*places.length)],hour=Math.floor(rand()*24),x=rand(),channel=x<.69?'browser':x<.87?'agent':x<.95?'bot':'unknown'
   let section=(channel==='agent'?['agents','agents','projects','publications','impact','other']:['home','research','education','projects','projects','publications','news','publications','impact','people','numbers'])[Math.floor(rand()* (channel==='agent'?6:11))]
   let local=(hour+Math.round(coordinates[country][0]/15)+24)%24
   if(channel==='browser'&&((local<7||local>21)&&rand()<.86||weekend&&rand()<.46))continue
   let count=1+Math.floor(rand()*(channel==='browser'?6:3))
   rows.push({date:todayStr(d),hour,country,channel,section,count})
  }
 }
 traffic={rows,sim:true};person='browser';period=28
}
function parseTraffic(txt){
 const lines=txt.replace(/^\uFEFF/,'').trim().split(/\r?\n/)
 if(lines[0]!==csvHeader||lines.length<2)throw Error(t('Use the exact six-column template.','请使用六列的原始表头并填写数据。'))
 let rows=lines.slice(1).map((s,i)=>{
  let [date,h,country,channel,section,n]=s.trim().split(',')
  if(s.split(',').length!==6||!/^(20\d\d)-\d\d-\d\d$/.test(date)||!Number.isFinite(Date.parse(date))||todayStr(Date.parse(date))!==date||!/^(?:[01]?\d|2[0-3])$/.test(h)||!/^[A-Z]{2}$/.test(country)||!Object.hasOwn(channels,channel)||!Object.hasOwn(sections,section)||!/^\d{1,9}$/.test(n))throw Error(t('Check CSV row ','请检查 CSV 行 ')+(i+2))
  return {date,hour:+h,country,channel,section,count:+n}
 })
 return {sim:false,rows}
}
const regionName=c=>c==='ZZ'?t('Unknown','未知地区'):new Intl.DisplayNames([zh?'zh-CN':'en'],{type:'region'}).of(c)
const groupSum=(rows,k)=>{let result={};for(const r of rows)result[r[k]]=(result[r[k]]||0)+r.count;return Object.entries(result).sort((a,b)=>b[1]-a[1])}
function importPanel(){
 return `<div class="rowGroup">${btn('demo',t('Explore simulated data','查看模拟数据'),'','solid')}${btn('import',t('Import local CSV','导入本地 CSV'))}${traffic&&!traffic.public?btn('clearTraffic',t('Clear','清除')):''}<input hidden aria-label="CSV" id="file" type="file" accept=".csv,text/csv" style="display:none"></div>
 <p id="err" class="gold small" role="status"></p><details class="backline" id="format"><summary>${t('CSV format and counting rules','CSV 模板与统计口径')}</summary><p class="small">${t('Use UTF-8 aggregate counts only, up to 5 MB. Each row is a UTC day, UTC hour, two-letter country code (ZZ for unknown), channel, section and count. Aggregate beforehand and exclude identifiers, query strings, IP addresses and complete user agents.','仅导入 5 MB 以内的 UTF-8 汇总表。每行依次为 UTC 日期、UTC 小时、地区两字母代码（未知用 ZZ）、流量类型、栏目和计数。请先汇总，去除识别码、查询参数、IP 与完整设备标识。')}</p><p class="small mono" style="overflow-wrap:anywhere">${csvHeader}<br>${Object.keys(channels).join(' / ')}<br>${Object.keys(sections).join(' / ')}</p><p class="small">${t('Use page views for browser, classified document requests for agent, bot and unknown. Exclude assets and operational probes. Export all hours including zeroes when coverage is complete.','browser 计页面浏览，agent、bot、unknown 分别计识别出的智能体、其他机器人和未分类的文档请求。排除静态资源与探活请求。完整采集的时段如实填写 0。')}</p><div class="actions backline">${btn('csv',t('Download sample CSV','下载模拟 CSV'))}</div></details>`
}
function audience(){
 let top=`<div class="subhead panel-head"><h2>${t('Website traffic','网站访问')}</h2><span class="badge">${released?t('Public aggregates available','已接入公开汇总'):t('Awaiting verified data','待接入访问统计')}</span></div>`
 if(!traffic)return top+`<div class="grid"><section class="box spaced"><div class="over">www.x-lab.info</div><h2>${t('Where do our readers come from?','读者从哪里来？')}</h2><p>${t('See what a week of reading looks like across time zones. Explore visits by region and page, then switch to requests from AI agents.','按地区和页面了解读者的分布，按星期和时段观察访问节奏。切换到智能体，可单独查看机器请求。')}</p><p class="notebox">${t('No verified traffic data is available yet. You can explore a labelled example or import aggregates for this tab only. Reload to clear them.','尚无已核验的访问数据。可查看明确标注的模拟示例，或导入汇总表在本地试算。导入内容仅保留在当前标签页，刷新即清空。')}</p>${importPanel()}</section>${box(t('Before connecting','接入前的口径'),'',`<div class="spaced"><p>${t('Readers','读者')} · ${t('Page views by day, time and section.','按日、时段和栏目统计页面浏览。')}</p><p>${t('Agents','智能体')} · ${t('Count recognised requests from server logs separately.','从服务端日志单列识别出的请求。')}</p><p>${t('Privacy','隐私')} · ${t('No personal data. Suppress small cells before releasing aggregate counts.','发布前对小样本做合并或隐藏处理，不展示个人明细。')}</p></div>`)}</div>`
 let right=traffic.rows.reduce((m,r)=>r.date>m?r.date:m,''),base=Date.parse(right)
 let dates=Array.from({length:period},(_,i)=>todayStr(base-(period-1-i)*86400000)),rows=traffic.rows.filter(x=>x.channel===person&&x.date>=dates[0])
 let data=groupSum(rows,'country'),valid=data.filter(([k,n])=>k!=='ZZ'&&n>=10),total=rows.reduce((s,r)=>s+r.count,0)
 let secs=groupSum(rows,'section'),days=Object.fromEntries(groupSum(rows,'date')),hi=Math.max(1,...Object.values(days)),heat=Array(168).fill(null)
 rows.forEach(r=>{let i=(((new Date(r.date).getUTCDay()+6)%7)*24+r.hour+heatZone)%168;heat[i]=(heat[i]||0)+r.count})
 let peak=Math.max(1,...heat),dow=zh?'一二三四五六日'.split(''):['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
 let label=L(channels[person]),flag=traffic.public?t('Published aggregates · small cells omitted','已发布汇总 · 已省略小样本'):traffic.sim?t('Simulated data · No X-lab traffic measurements','模拟数据 · 非官网实际访问记录'):t('Imported aggregate data · Local to this tab','本地导入汇总 · 仅当前标签页')
 let zoneName=heatZone?'UTC+8':'UTC'
 let calendar=`<div class="heat-switch">${seg('zone',[[0,'UTC'],[8,t('Beijing · UTC+8','北京时间 · UTC+8')]],heatZone)}</div><div class="scroll"><div class="heat"><small>${heatZone?'+8':'UTC'}</small>${Array.from({length:24},(_,i)=>`<small>${i%3===0?i:''}</small>`).join('')}${heat.map((v,i)=>{let title=dow[Math.floor(i/24)]+' '+String(i%24).padStart(2,'0')+':00 '+zoneName+' · '+fmt(v);return (i%24?'':'<small>'+dow[Math.floor(i/24)]+'</small>')+`<i class="cell" tabindex="0" title="${title}" aria-label="${title}" style="background:${v===null?'var(--rule)':'color-mix(in srgb,var(--mint) '+(8+92*v/peak)+'%,var(--panel))'}"></i>`}).join('')}</div></div><p class="small heatdetail" id="heatdetail">${t('Hover or focus a cell to read its count.','移入或聚焦一个格子查看计数。')}</p>`
 return top+`<div class="flag" role="status">${flag}</div><div class="panel-head">${seg('channel',Object.entries(channels).map(([k,v])=>[k,L(v)]),person)}${seg('days',[[7,t('7 days','7 天')],[28,t('28 days','28 天')]],period)}</div>
 <p class="small">${dates[0]} — ${right} UTC　·　${t('The window ends with the last date in the file. Counts do not represent unique people.','截至文件中的最后一天。计数不等于独立人数。')}</p>`+
 (rows.length?`<div class="grid equal">${box(label,`<small>${flag.split(' · ')[0]}</small>`,money(fmt(total),t('total','合计'),t('Daily totals','每日总量'))+`<div class="vbar">${dates.map(d=>`<i class="cell" tabindex="0" title="${d} · ${fmt(days[d])}" style="height:${days[d]==null?3:Math.max(days[d]*100/hi,1)}%;background:${days[d]==null?'var(--rule)':'var(--mint)'}"></i>`).join('')}</div><div class="small between"><time>${dates[0]}</time><time>${right}</time></div>`)}
 ${box(t('Weekday × hour','星期与时段'),`<small>${flag.split(' · ')[0]}</small>`,calendar)}
 ${box(t('Regional distribution','地区分布'),`<small>${flag.split(' · ')[0]}</small>`,atlas(valid.filter(([k])=>coordinates[k]).map(([k,n])=>pin(...coordinates[k],regionName(k)+' · '+fmt(n),'mint',false,null,5+Math.sqrt(n/(valid[0]?.[1]||1))*16)))+`<p class="small">${t('Representative markers where coordinates are available. Countries with fewer than ten counts and unknowns are grouped.','地图仅显示有参考坐标的地区。未知及不足 10 次的地区计入合并项。')}</p>`+valid.map(([k,n])=>progress(regionName(k),n,valid[0][1])).join('')+key(t('Other or unknown','合并或未知'),fmt(total-valid.reduce((s,[,n])=>s+n,0))),'mapbox')}
 ${box(t('Sections','页面栏目'),`<small>${flag.split(' · ')[0]}</small>`,secs.map(([k,n])=>progress(L(sections[k]),n,secs[0][1],'blue')).join(''))}</div>
 <p class="small mapnote">${t('Dashes and slate cells indicate missing observations.','短横线和灰色格子表示缺少观测值。')}</p>`:`<p class="pad">${t('No observations for this channel and period.','这一时段没有该类型的观测记录。')}</p>`)+`<div class="pad">${importPanel()}</div>`
}
function sources(){
 const s=(title,p,links='')=>`<section class="methods"><h3>${title}</h3><div><p>${p}</p><div class="actions backline">${links}</div></div></section>`
 return `<h2 class="subhead">${t('Sources and definitions','来源和统计口径')}</h2>
 ${s(L(nav.news),t('Dates on the timeline refer to the events. The feed uses publication dates. Monthly totals use itemised records in the 2026 activity archive. The timeline carries a selection.','新闻时间线按发生日排序，订阅按发布日期更新。月度活动图逐条统计 2026 年活动档案，其中部分收录于时间线。'),ext(urlData('news.json'),'News JSON')+ext(urlData('news.atom'),'Atom'))}
 ${s(t('Global connections','全球足迹'),t('Selected venues and locations documented in reuse studies. The US and Brazil are part of a single case. Pins cannot be used to infer visitors, attendance or the number of collaborations.','地图标记活动举办地与复用案例中的机构或研究地区。美国和巴西属于同一案例。地图不用于推断访问来源、个人行程或合作次数。'),ext('https://www.naturalearthdata.com/downloads/110m-physical-vectors/110m-land/','Natural Earth · 1:110m')+goto('reuse',L(nav.reuse)))}
 ${s(L(nav.outputs),t('Counts refer to the current public catalogue. Projects exclude the historical archive. Publications include review editions. Records can belong to several research themes.','按官网当前选录范围计数，项目不含历史归档，出版成果含评审稿和研究材料。一个条目可以关联多个方向。'),['publications','courses','projects','impact'].map(id=>ext(urlData(id+'.json'),id+'.json')).join(''))}
 ${s('OpenDigger',t('Platform coverage and X-lab2017/open-digger metrics are dated separately. Missing months are left blank. The GitHub collaboration archive covers users opening issues and pull requests in 12 repositories. It excludes comments, reviews and direct commits.','平台收录量和单仓库月度指标分别标明统计时间。缺测月份保留空白。GitHub 协作档案涵盖 12 个仓库的议题与合并请求发起者，不计评论、评审和直接提交。'),ext(statusURL,t('Platform status','数据状态'))+ext(urlData('numbers.json'),'JSON')+ext(snapshot,'OpenDipper')+ext(repo+'activity.json','GitHub')+ext(guide,t('Definitions','指标说明')))}
 ${s(L(nav.audience),t('Page views and agent requests must come from separate, verified measurements. Unknown requests stay separate. Simulations and local imports never enter published statistics.','分别统计网页浏览和智能体文档请求，单列未分类请求。模拟数据和本地试算均不计入公开统计。'),goto('audience',t('Website traffic','网站访问')))}`
}
function download(filename,data,type){
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([data],{type}));a.download=filename;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)
}
function results(){
 let area=$('#listing');if(area)area.innerHTML=tab==='news'?newsResults():entryResults(tab==='reuse')
 if(tab==='news')$('#spot').style.display=kind==='all'&&topic==='all'&&!query&&yr==='all'?'':'none'
}
function dispatch(target){
 const {a,v}=target.dataset,oldY=window.scrollY

 if(a==='close'){$('#modal').close();return}
 if(a==='write'){draft();return}
 if(a==='reset'){clear();updateRoute();view();return}
 if(a==='export'){download('xlab-editorial-drafts.json',JSON.stringify(drafts,null,2),'application/json');return}
 if(a==='remove'){drafts=drafts.filter(x=>x.id!==v);view();return}
 if(a==='demo')simulate()
 if(a==='clearTraffic'){traffic=released;person=traffic?.rows[0].channel||'browser'}
 if(a==='import'){$('#file').click();return}
 if(a==='csv'){
  let keep=traffic,pp=person,pr=period;simulate()
  download('xlab-traffic-simulated.csv',[csvHeader,...traffic.rows.map(x=>[x.date,x.hour,x.country,x.channel,x.section,x.count].join(','))].join('\n'),'text/csv')
  traffic=keep;person=pp;period=pr;return
 }
 if(a==='chooseTopic'||a==='chooseType'){
  if(a==='chooseTopic'){topic=topic===v?'all':v;kind='all'}else{kind=kind===v?'all':v;topic='all'}
  yr='all';query='';updateRoute();view();$('.filters')?.scrollIntoView();return
 }
 if(a==='pin')point=v
 if(a==='map')mode=v
 if(a==='month')selectedMonth=selectedMonth===+v?0:+v
 if(a==='metric')metric=v
 if(a==='periods')count=+v
 if(a==='channel')person=v
 if(a==='days')period=+v
 if(a==='zone')heatZone=+v
 view()
 if(['demo','clearTraffic'].includes(a))window.scrollTo(0,0)
 else if(a){window.scrollTo(0,oldY);if(a!=='month')host.querySelector('[data-a="'+a+'"][data-v="'+v+'"]')?.focus({preventScroll:true})}
}
host.addEventListener('click',e=>{let x=e.target.closest('#lab [data-a]');if(x)dispatch(x);if(e.target.closest('.cell')&&$('#heatdetail'))$('#heatdetail').textContent=e.target.title})
host.addEventListener('keydown',e=>{if(e.target.matches('g.hit')&&['Enter',' '].includes(e.key)){e.preventDefault();dispatch(e.target)}})
for(let ev of ['focusin','mouseover'])host.addEventListener(ev,e=>{if(e.target?.classList?.contains('cell')&&$('#heatdetail'))$('#heatdetail').textContent=e.target.title})
host.addEventListener('input',e=>{if(e.target.id==='q'){query=e.target.value;results()}})
host.addEventListener('change',async e=>{
 let el=e.target
 if(['kind','topic','yr'].includes(el.id)){
  if(el.id==='kind')kind=el.value;if(el.id==='topic')topic=el.value;if(el.id==='yr')yr=el.value
  updateRoute();results()
 }
 if(el.id==='file'&&el.files?.length){
  try{let file=el.files[0];if(file.size>5e6)throw Error(t('File exceeds 5 MB.','文件超过 5 MB。'))
   traffic=parseTraffic(await file.text());person=traffic.rows[0].channel;period=28;view();window.scrollTo(0,0)
  }catch(error){$('#err').textContent=error.message;el.value=''}
 }
})
if(isNews)$('#draft-open').hidden=false
// Avoid clearing a draft on accidental navigation. Nothing is stored or uploaded.
if(isNews)window.addEventListener('beforeunload',e=>{
 if(drafts.length){e.preventDefault();e.returnValue=true}
})
window.addEventListener('hashchange',synchronize)
synchronize()
})()
