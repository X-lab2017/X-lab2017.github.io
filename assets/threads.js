// A conceptual X, drawn as two twisted loops. This is an illustration, not research data.
(() => {
'use strict';
const canvas=document.getElementById('threads');
if(!canvas)return;
const W=920,H=650,pi=Math.PI,tau=pi*2;
const layer=document.createElement('canvas');
const ctx=canvas.getContext('2d'), g=layer.getContext('2d');
if(!ctx||!g)return;
const palette=[['#baf872','#3ee4b5','#57e1ef','#3d93f5'],['#5899fc','#76d3ff','#33e5bc','#d4f875']];
let seed,ratio,frame=0,start=0,highlight=-1;
function random(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
function normal(){return random()+random()+random()-1.5}
const media=matchMedia('(prefers-reduced-motion: reduce)');
function point(b,t,a,f=1){
  // Two families of streamlines turn through one another at the origin.
  const dir=b===0?1:-1, c=Math.cos(t),s=Math.sin(t);
  const phase=a+t*2+dir*1.4*s;
  const twist=f*(42+20*c*c);
  const u=335*c+twist*Math.sin(phase)*(.4+.66*Math.abs(c));
  const v=170*s*c+dir*22*s+twist*(.82*Math.cos(phase)+.36*Math.sin(2*t+a));
  return [460+u*.885-dir*v*.61,325+dir*u*.58+v*.876];
}
function dot(c,x,y,r,color,alpha){
  c.fillStyle=color;c.globalAlpha=alpha;c.beginPath();c.arc(x,y,r,0,tau);c.fill();
}
function glow(c,x,y,r,color,alpha){
  const grad=c.createRadialGradient(x,y,0,x,y,r);
  grad.addColorStop(0,color);grad.addColorStop(.38,color+'48');grad.addColorStop(1,color+'00');
  c.globalAlpha=alpha;c.fillStyle=grad;c.fillRect(x-r,y-r,r*2,r*2);
}
function artwork(){
  seed=20172027;
  ratio=Math.min(2.5, Math.max(1,canvas.getBoundingClientRect().width/W*(devicePixelRatio||1)*1.7));
  layer.width=canvas.width=Math.round(W*ratio);
  layer.height=canvas.height=Math.round(H*ratio);
  for(const c of [g,ctx])c.setTransform(ratio,0,0,ratio,0,0);
  g.globalCompositeOperation='lighter';
  for(let i=0;i<1900;i++){
    const x=460+normal()*415,y=H*random();
    dot(g,x,y,random()*.93+.17,'#a1ebee',random()*.4);
  }
  // Thin arcs and ticks form a reference frame around the ribbons.
  g.strokeStyle='#7bbac4';g.lineWidth=.8;
  for(const [r,dash] of [[224,[]],[233,[1,6]],[280,[2,8]],[310,[]]]){
    g.globalAlpha=r===310?.11:.21;g.setLineDash(dash);g.beginPath();g.arc(460,325,r,0,tau);g.stroke();
  }
  g.setLineDash([]);
  for(let j=0;j<120;j++){
    const t=tau*j/120, rad=j%5?280:286;
    g.globalAlpha=j%5?.17:.45;g.beginPath();g.moveTo(460+276*Math.cos(t),325+276*Math.sin(t));
    g.lineTo(460+rad*Math.cos(t),325+rad*Math.sin(t));g.stroke();
  }
  for(let b=0;b<2;b++){
    const p=palette[b], grad=g.createLinearGradient(105,0,815,0);
    p.forEach((colour,i)=>grad.addColorStop(i/3,colour));
    const left=highlight===(b?2:0),right=highlight===(b?1:3), active=left||right;
    const intensity=highlight===-1?1:active?1.48:.42;
    if(active)glow(g,left?200:720,(left===!!b)?504:146,185,p[left?0:3],.22);
    // Draw a sheet of fine, phase-shifted curves.
    for(let j=0;j<110;j++){
      const a=tau*j/110, f=1+.055*Math.sin(5*a)+(j%11===0?.24:0);
      g.strokeStyle=grad;g.lineWidth=j%9===0?1.35:.85;
      g.globalAlpha=intensity*(j%9===0?.32:.062+.046*(1+Math.cos(a)));
      g.beginPath();
      for(let k=0;k<=265;k++){
        const [x,y]=point(b,tau*k/265,a,f);if(k===0)g.moveTo(x,y);else g.lineTo(x,y);
      }g.closePath();g.stroke();
    }
    for(let j=0;j<5300;j++){
      const t=tau*random(),a=tau*random(),f=.96+normal()*(j%3===0?1.17:.2);
      const [x,y]=point(b,t,a,f);
      const sz=.31+random()**4*1.48;
      dot(g,x,y,sz,grad,Math.min(.99,(.15+random()**2*.8)*intensity));
      if(j%54===0)glow(g,x,y,sz*6,p[Math.cos(t)<0?0:3],.34*intensity);
    }
    for(let j=0;j<11;j++){
      const t=tau*(j+.62+b*.7)/11,[x,y]=point(b,t,2*j,1.12);
      const colour=p[Math.cos(t)<0?0:3];
      glow(g,x,y,20,colour,.6*intensity);dot(g,x,y,3.3,colour,.8*intensity);dot(g,x,y,1.65,'#ffffff',.98);
    }
  }
  glow(g,460,325,62,'#76fbd8',.34);
  g.globalAlpha=1;g.globalCompositeOperation='source-over';
  paint(0);
}
function paint(ms){
  ctx.clearRect(0,0,W,H);ctx.drawImage(layer,0,0,W,H);
  if(!ms)return;
  ctx.globalCompositeOperation='lighter';
  const visibility=Math.min(1,ms/380,(4500-ms)/450);
  for(let j=0;j<42;j++){
    const t=j*3.61+ms*(.00021+(j%7)*.000045);
    const [x,y]=point(j%2,t,j*.85);
    glow(ctx,x,y,10,'#b2ffff',visibility*.51);dot(ctx,x,y,1.74,'#ffffff',visibility*.94);
  }
  ctx.globalAlpha=1;ctx.globalCompositeOperation='source-over';
}
function animate(now){
  if(!start)start=now;
  const ms=now-start;
  if(ms>=4500||media.matches){paint(0);return}
  paint(ms);frame=requestAnimationFrame(animate);
}
function run(){cancelAnimationFrame(frame);start=0;artwork();if(!media.matches)frame=requestAnimationFrame(animate)}
document.querySelectorAll('.strand').forEach((a,i)=>{
  for(const event of ['focus','pointerenter'])a.addEventListener(event,()=>{highlight=i;run()});
  for(const event of ['blur','pointerleave'])a.addEventListener(event,()=>{highlight=-1;run()});
});
let delay;
window.addEventListener('resize',()=>{clearTimeout(delay);delay=setTimeout(artwork,150)});
media.addEventListener('change',run);run();
})();
