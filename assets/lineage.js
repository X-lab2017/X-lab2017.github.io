/* The source table, sampling note and layout recipe are linked from /lineage/. */
(()=>{
 'use strict';
 const graph=window.XLAB_FIGURE,c=document.querySelector('#plate'),ctx=c.getContext('2d');
 const {nodes,edges,hubs}=graph;
 function unpack(data,size){
   const pairs=[];
   for(let i=0;i<data.length;i+=size*2)pairs.push([parseInt(data.slice(i,i+size),16),parseInt(data.slice(i+size,i+size*2),16)]);
   return pairs;
 }
 const points=unpack(nodes,3).map(([x,y])=>({x:x/4,y:y/4,adj:[],to:[],id:-1}));
 const links=unpack(edges,4);
 for(const [a,b] of links){points[a].adj.push(b);points[b].adj.push(a);points[a].to.push(b)}
 function reach(i,key){
   const ids=new Set([i]);
   for(const k of ids)for(const x of points[k][key])ids.add(x);
   return ids;
 }
 const groups=[];
 for(const i of [...hubs.map(h=>h[0]),...points.keys()]){
   if(points[i].id!==-1)continue;
   const component=reach(i,'adj');
   for(const x of component)points[x].id=groups.length;
   groups.push(component);
 }
 const pale=['#07675f','#1964a0','#bf532f','#267c98','#408e76','#516eac','#116c75','#08568a','#288687','#226990','#609e9c','#87aca7','#24867a','#435e87','#9c7955'];
 const night=['#70e2c4','#77b6fb','#ff9e7b','#95d5eb','#75cd9a','#99adff','#72dedf','#87b9ff','#75e1d1','#74aaec','#66b3b5','#a8d8e0','#81dcbe','#88afcf','#e1b569'];
 const labels=[...document.querySelectorAll('[data-hub]')];
 const details=document.querySelector('#relations');
 const controls=[...document.querySelectorAll('[data-focus]')];
 let current=-1,over=-1;
 const cached=document.createElement('canvas');
 function draw(g,choice){
   const dark=document.documentElement.dataset.theme==='dark';
   const colors=dark?night:pale;
   const col=i=>colors[i<6?i:(6+(i*17)%9)];
   const active=choice>=0;
   const valid=active?reach(hubs[choice][0],'to'):null;
   const show=(p,i)=>!active || valid.has(i);
   g.clearRect(0,0,900,540);
   if(!active){
     for(let i=0;i<6;i++){
       const [v,,,,,r]=hubs[i], {x,y}=points[v];
       let halo=g.createRadialGradient(x,y,0,x,y,r*1.38);
       halo.addColorStop(0,col(i)+'22');halo.addColorStop(.83,col(i)+'07');halo.addColorStop(1,col(i)+'00');
       g.fillStyle=halo;g.fillRect(x-r*1.4,y-r*1.4,r*2.8,r*2.8)
     }
   }
   for(const [a,b] of links){
     const p=points[a],q=points[b];
     if(!show(p,a))continue;
     const dx=q.x-p.x,dy=q.y-p.y;
     const bend=p.id<6?.115:.06;
     g.strokeStyle=col(p.id);g.globalAlpha=active?.84:p.id<6?.58:groups[p.id].size>7?.52:.46;
     g.lineWidth=active?1.23:p.id<6?1.02:1.05;
     g.beginPath();g.moveTo(p.x,p.y);
     g.quadraticCurveTo(p.x+dx*.42-dy*bend,p.y+dy*.42+dx*bend,q.x,q.y);g.stroke();
   }
   points.forEach((p,i)=>{
     if(!show(p,i))return;
     const count=p.to.length;
     const k=p.id;
     const size=groups[k].size;
     const r=(count>2?1.62+Math.sqrt(count)*.46:1.04+(i*71%29)/43)*(active?1.24:1);
     g.globalAlpha=active||k<6||count>4?.95:size>9?.8:.55;
     g.fillStyle=col(k);g.beginPath();g.arc(p.x,p.y,r,0,Math.PI*2);g.fill();
     if(count>20){
       g.lineWidth=1.6;g.strokeStyle=dark?'#0c2023':'#fff';g.stroke();
       g.globalAlpha=.55;g.strokeStyle=col(k);g.lineWidth=.87;
       g.beginPath();g.arc(p.x,p.y,r+3,0,Math.PI*2);g.stroke()
     }
   });
   g.globalAlpha=1;
 }
 function present(){
   const cut=over<0?current:over;
   ctx.setTransform(1,0,0,1,0,0);ctx.clearRect(0,0,c.width,c.height);
   ctx.globalAlpha=cut<0?1:.19;ctx.drawImage(cached,0,0);ctx.globalAlpha=1;
   if(cut>=0){
     const layer=document.createElement('canvas');layer.width=c.width;layer.height=c.height;
     const g=layer.getContext('2d');g.scale(c.width/900,c.height/540);draw(g,cut);ctx.drawImage(layer,0,0);
   }
   for(const a of labels){
     a.classList.toggle('focus',cut===+a.dataset.hub);
     a.classList.toggle('fade',cut>=0&&cut!==+a.dataset.hub)
   }
 }
 function size(){
   c.width=cached.width=Math.round(Math.max(950,Math.min(2300,c.clientWidth*Math.max(2,window.devicePixelRatio))));
   c.height=cached.height=Math.round(c.width*.6);
   const g=cached.getContext('2d');g.scale(c.width/900,c.height/540);draw(g,-1);present()
 }
 function choose(){
   const k=hubs.findIndex((h,i)=>location.hash==='#base'+(i+1));
   current=k;over=-1;
   if(details){
     for(const el of details.children)el.hidden=+el.dataset.group!==k;
     for(const b of controls)b.setAttribute('aria-pressed',String(k===+b.dataset.focus));
   }
   present()
 }
 for(const a of labels){
   a.onmouseenter=a.onfocus=()=>{if(!details){over=+a.dataset.hub;present()}};
   a.onmouseleave=a.onblur=()=>{if(!details){over=-1;present()}};
 }
 if(details){
   const set=i=>{location.hash=i<0?'sample':'base'+(i+1);choose()};
   controls.forEach(b=>b.addEventListener('click',()=>set(+b.dataset.focus)));
   window.addEventListener('hashchange',choose);
   function hit(e){
     const b=c.getBoundingClientRect(),x=(e.clientX-b.left)*900/b.width,y=(e.clientY-b.top)*540/b.height;
     return hubs.findIndex(([v,,,,,r])=>Math.hypot(points[v].x-x,points[v].y-y)<r)
   }
   c.onpointermove=e=>{if(e.pointerType==='touch')return;const k=hit(e);c.style.cursor=k>=0?'pointer':'default'};
   c.onclick=e=>{const k=hit(e);set(k===current?-1:k)}
 }
 new ResizeObserver(size).observe(c);
 new MutationObserver(size).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});
 size();if(details)choose()
})();
