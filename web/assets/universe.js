/* An abstract collaboration sphere. Labels are shortcuts into the editorial network. */
(()=>{
const canvas=document.querySelector('#globe'),box=canvas.parentElement,control=document.querySelector('#motion');
const ctx=canvas.getContext('2d'),zh=document.documentElement.lang!=='en',tau=Math.PI*2;
let seed=1729;
function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
const points=[],wires=[],dots=[],arcs=[],tracks=[];
const palettes=[['#1058ed','#008adb','#00b1c3','#83c322','#1651bc'],['#4a91ff','#41d4fc','#0cddd5','#b8f548','#5086ff']];
const reduced=matchMedia('(prefers-reduced-motion:reduce)');
let width,height,R,cx,cy,dark,angle=0,tilt=0,active=!reduced.matches,visible=false,drag,raf,last=0,phase=0;
function ball(x,y,z){
 const r=1/Math.hypot(x,y,z);return {x:x*r,y:y*r,z:z*r}
}
function randomPoint(){
 let a=rand()*tau,b=rand()*2-1,r=Math.sqrt(1-b*b);
 return {x:Math.sin(a)*r,y:b,z:Math.cos(a)*r}
}
function place(p,sz,bright){
 const c=rand(),s=p.x*.7+p.y*.64+p.z*.43;
 points.push({...p,size:sz,hot:bright,tone:c<.075?3:s<-.3?(c<.47?1:0):s>.3?(c<.62?2:1):(c<.69?0:4)});
}
for(let i=0;i<702;i++)place(randomPoint(),.002+.008*rand()**3,i%15===0);
for(let j=0;j<34;j++){
 let p=randomPoint(),scale=.055+.13*rand();
 place(p,.011+rand()*.008,true);
 for(let i=0;i<14;i++){
 let n=randomPoint(),k=scale*rand();place(ball(p.x+n.x*k,p.y+n.y*k,p.z+n.z*k),.0016+.005*rand(),false)}
}
for(let i=0;i<points.length;i++){
 const p=points[i];let near=[];
 for(let j=0;j<points.length;j++){
  if(i===j)continue;
  const q=points[j],d=(q.x-p.x)**2+(q.y-p.y)**2+(q.z-p.z)**2;
  if(d<.093)near.push([d,j]);
 }
 near.sort((a,b)=>a[0]-b[0]);
 for(const [d,j] of near.slice(0,p.hot?13:i<702?8:5))if(j>i||p.hot)wires.push([p,points[j]]);
}
for(let i=0;i<1251;i++){const p=randomPoint();place(p,.0012+.003*rand(),false)}
// Curves are projected in 3D so lines along the limb never collapse into flat circles.
for(let j=0;j<74;j++){
 const a=points[Math.floor(rand()*702)],b=points[Math.floor(rand()*702)],curve=[];
 if(a.x*b.x+a.y*b.y+a.z*b.z<-.63)continue;
 let height=.015+rand()**3*.24;
 for(let i=0;i<=38;i++){
  const t=i/38,m=1+height*Math.sin(Math.PI*t);
  const n=ball(a.x*(1-t)+b.x*t,a.y*(1-t)+b.y*t,a.z*(1-t)+b.z*t);
  curve.push({x:n.x*m,y:n.y*m,z:n.z*m});
 }
 arcs.push({curve,tone:rand()<.1?3:a.tone,offset:rand(),light:j%3===0});
}
for(let j=0;j<12;j++){
 const r=1+rand()*.04,curve=[],alpha=rand()*tau,beta=rand()*tau;
 for(let i=0;i<=210;i++){
 const a=i*tau/210,b=Math.sin(alpha)*Math.sin(a);
 curve.push({x:(Math.cos(a)*Math.cos(beta)-b*Math.sin(beta))*r,y:(Math.cos(a)*Math.sin(beta)+b*Math.cos(beta))*r,z:Math.sin(a)*Math.cos(alpha)*r})
 }
 tracks.push(curve)
}
for(let j=0;j<680;j++){const a=rand()*tau,r=1.01+rand()**1.7*.9;dots.push([Math.cos(a)*r*1.32,Math.sin(a)*r,.001+rand()**3*.006,rand()<.1?3:Math.floor(rand()*3),rand()*.65])}
const rings=[[-.34,1.80,.36,1,.37],[-.37,1.65,.39,0,.25],[.45,1.52,.54,1,.31],[-.62,1.4,.62,2,.28],[.09,1.87,.48,0,.24],[.94,1.18,.87,3,.55],[-.81,1.15,.94,0,.26]];
function paint(){
 const c=ctx,P=palettes[+dark];c.clearRect(0,0,width,height);c.save();c.translate(cx,cy);c.lineWidth=.7;
 function dot(x,y,r,t,a=1){c.fillStyle=P[t];c.globalAlpha=a;c.beginPath();c.arc(x,y,r,0,tau);c.fill()}
 function glow(x,y,r,col,a){const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,col+'00');c.fillStyle=g;c.globalAlpha=a;c.fillRect(x-r,y-r,r*2,r*2)}
 function jewel(x,y,r,k,a){glow(x,y,r*4,P[k],a*.32);dot(x,y,r*1.65,k,a*.16);dot(x,y,r,k,a);if(r>2.1){c.lineWidth=1.1;c.strokeStyle=dark?'#cceeff':'white';c.stroke()}}
 for(const [x,y,r,t,a] of dots)dot(x*R,y*R,Math.max(.45,r*R),t,a);
 function orbits(front){
 rings.forEach(([tilt,rx,ry,t,opacity],i)=>{
 c.save();c.rotate(tilt);c.beginPath();c.ellipse(0,0,rx*R,ry*R,0,front?0:Math.PI,front?Math.PI:tau);
 c.strokeStyle=P[t];c.lineWidth=i===0?1.1:.83;c.globalAlpha=opacity;c.setLineDash(i%3===1?[2,5]:[]);c.stroke();c.setLineDash([]);
 for(let j=0;j<4;j++){const a=((i*.935+j*1.77)+phase*(.095+.021*j))%tau;
 if((a<Math.PI)!==front)continue;
 jewel(Math.cos(a)*rx*R,Math.sin(a)*ry*R,R*(j===0?.017:.009),j===1?3:t,.92)}
 c.restore()})
 }
 orbits(false);
 glow(.12*R,-.55*R,R,'#3abeea',.11);
 c.beginPath();c.arc(0,0,R,0,tau);
 const g=c.createRadialGradient(-R*.23,-R*.3,.02*R,-R*.08,-R*.1,1.16*R);
 [[0,dark?'#122c53':'#fcffff'],[.5,dark?'#10366a':'#d9f2ff'],[.82,dark?'#0c2150':'#c1dcff'],[1,dark?'#0e3c58':'#cbfcf6']].forEach(([i,k])=>g.addColorStop(i,k));
 c.globalAlpha=.77;c.fillStyle=g;c.fill();c.lineWidth=1;c.strokeStyle=dark?'#5198ef':'#73b9fd';c.stroke();
 const ca=Math.cos(angle),sa=Math.sin(angle),cb=Math.cos(tilt),sb=Math.sin(tilt);
 function project(p){
  let z=p.z*ca-p.x*sa;p.u=R*(p.x*ca+p.z*sa);p.v=R*(p.y*cb-z*sb);p.d=z*cb+p.y*sb;
 }
 points.forEach(project);
 for(const path of tracks){c.beginPath();for(const p of path){project(p);c.lineTo(p.u,p.v)}c.strokeStyle=P[1];c.globalAlpha=.16;c.lineWidth=.68;c.setLineDash([1.5,2.5]);c.stroke()}
 c.setLineDash([]);
 for(const [p,q] of wires){
 c.beginPath();c.moveTo(p.u,p.v);c.lineTo(q.u,q.v);c.strokeStyle=P[p.tone===3?2:p.tone];
 c.globalAlpha=p.d<-.1?.092:.18+.15*p.d;c.lineWidth=p.hot?.96:.65;c.stroke()
 }
 for(const {curve,tone,offset,light} of arcs){
 c.beginPath();for(const p of curve){project(p);c.lineTo(p.u,p.v)}
 c.globalAlpha=curve[17].d<0?.13:light?.64:.31;c.lineWidth=light?1.05:.7;c.strokeStyle=P[tone];c.stroke();
 if(light){let f=((phase*.093+offset)%1)*37,s=Math.floor(f),q=curve[s],p=curve[s+1];if(q.d>0)dot(q.u+(p.u-q.u)*(f-s),q.v+(p.v-q.v)*(f-s),1.8,tone)}
 }
 for(const p of points){
 const r=Math.max(.38,R*p.size*(.82+.33*p.d));
 if(p.hot&&p.d>-.06)jewel(p.u,p.v,r*1.39+1.1,p.tone,.98);
 else dot(p.u,p.v,r,p.tone,p.d<0?.29:.76+.21*p.d)
 }
 orbits(true);c.restore()
}
function size(){
 const dpr=Math.min(2,window.devicePixelRatio||1);
 const rect=canvas.getBoundingClientRect();width=rect.width;height=rect.height;
 if(!width||!height)return;
 canvas.width=Math.round(width*dpr);canvas.height=Math.round(height*dpr);
 ctx.setTransform(dpr,0,0,dpr,0,0);cx=width*.51;cy=height*.498;R=Math.min(width*.249,height*.39);
 dark=document.documentElement.dataset.theme==='dark';paint()
}
function frame(tm){
 if(!visible||!active||document.hidden||drag){raf=0;return}
 if(tm-last>42){let dt=Math.min(.07,(tm-last)/1000);angle+=dt*.052;phase+=dt;last=tm;paint()}
 raf=requestAnimationFrame(frame)
}
function resume(){if(!raf&&active&&visible&&!document.hidden)raf=requestAnimationFrame(frame)}
new ResizeObserver(size).observe(canvas);
new MutationObserver(size).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme']});
new IntersectionObserver(([e])=>{visible=e.isIntersecting;resume()}).observe(box);
document.addEventListener('visibilitychange',resume);
function buttons(){control.children[0].hidden=!active;control.children[1].hidden=active;control.title=active?(zh?'暂停旋转':'Pause rotation'):(zh?'开始旋转':'Start rotation');control.setAttribute('aria-label',control.title);resume()}
control.onclick=()=>{active=!active;buttons()};
canvas.onpointerdown=e=>{drag=[e.clientX,e.clientY,angle,tilt];canvas.setPointerCapture(e.pointerId)};
canvas.onpointermove=e=>{if(!drag)return;angle=drag[2]+(e.clientX-drag[0])/R;tilt=drag[3]-(e.clientY-drag[1])/R;paint()};
canvas.onlostpointercapture=()=>{drag=null;resume()};
buttons();size()
})();
