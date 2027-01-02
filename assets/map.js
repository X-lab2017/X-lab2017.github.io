// Every point is a link. Arrow keys move within the map as one tab stop.
(() => {
  const map = document.querySelector('.map-drawing');
  if (!map) return;
  const points = [...map.querySelectorAll('.point')];
  const edges = [...map.querySelectorAll('.edges path')];
  const tip = map.querySelector('.topic-tip');
  const pins = [...map.querySelectorAll('[data-pin]')];
  const nodes = new Map(points.map(p => [p.dataset.key,p]));
  const target = el => el?.closest?.('.point,[data-pin]');
  function highlight(el) {
    const id = el?.dataset.key || el?.dataset.pin;
    map.classList.toggle('focused',!!id);
    const neighbours=new Set();
    edges.forEach(e => {
      const {from,to}=e.dataset;
      const on = !!id && (from===id || to===id);
      if(on) neighbours.add(from===id ? to : from);
      e.classList.toggle('on',on);
    });
    for(const p of points){
      p.classList.toggle('on',p.dataset.key===id);
      p.classList.toggle('adjacent',neighbours.has(p.dataset.key));
    }
    for(const p of pins)p.classList.toggle('on',p.dataset.pin===id);
    tip.hidden=!id;
    if(!id)return;
    const p=nodes.get(id);
    const rect=p.getBoundingClientRect(),base=map.getBoundingClientRect();
    const x=rect.x+rect.width/2-base.x, y=rect.y+rect.height/2-base.y;
    tip.textContent=p.dataset.name+'  ↗';
    tip.style.left=Math.min(base.width-tip.offsetWidth/2,Math.max(tip.offsetWidth/2,x))+'px';
    tip.style.top=(y>base.height/2?y-tip.offsetHeight-15:y+15)+'px';
  }
  map.addEventListener('pointerover',e=>{if(e.pointerType!=='touch')highlight(target(e.target))});
  map.addEventListener('pointerleave',()=>highlight(target(document.activeElement)));
  map.addEventListener('focusin',e=>highlight(target(e.target)));
  map.addEventListener('focusout',()=>highlight(null));
  map.addEventListener('keydown',e=>{
    if(e.key==='Escape'){highlight(null);return}
    const i=points.indexOf(target(e.target));
    if(i<0||!['ArrowLeft','ArrowRight','ArrowUp','ArrowDown'].includes(e.key))return;
    e.preventDefault();
    const next=points[(i+points.length+(['ArrowLeft','ArrowUp'].includes(e.key)?-1:1))%points.length];
    points[i].setAttribute('tabindex','-1');
    next.setAttribute('tabindex','0');
    next.focus({preventScroll:true});
  });
})();
