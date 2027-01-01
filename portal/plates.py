"""Procedural vector plates for the bilingual X-lab site.

The fixed coordinates are an editorial layout. Vertex IDs and relationships
come from catalog.psv and links.psv. The engraved ribbons are decorative.
"""
from math import cos, sin, pi
from random import Random
from markupsafe import Markup

# Four loosely grouped reading routes, not classifications or data coordinates.
BRANCHES = [
    ('#006c68', 'digger dipper tags hours crx mcp share galaxy',
     [(211,154),(110,160),(221,72),(93,99),(132,216),(295,210),(265,144),(178,113)]),
    ('#255da3', 'model rank lineage book gauge npm research paper perf',
     [(594,137),(490,223),(662,116),(554,185),(592,77),(683,171),(632,212),(714,105),(530,144)]),
    ('#cc5f28', 'aios atom class shui oss library lecture primer governance dase literacy',
     [(201,446),(145,389),(90,461),(228,492),(299,378),(154,494),(106,418),(249,410),(168,439),(115,365),(249,457)]),
    ('#00836c', 'all gosd cosd annual standards future sound wonder wuhan',
     [(606,431),(525,356),(660,383),(559,455),(691,460),(632,494),(727,418),(561,398),(467,370)])
]
W,H=800,590
C=(400,295)


def points():
    return {k:(x,y,g) for g,(_,keys,coords) in enumerate(BRANCHES)
            for k,(x,y) in zip(keys.split(),coords,strict=True)}


def cross(a,x,y,r,color,opacity=1):
    a(f'<path d="M{x-r} {y}h{2*r}m{-r} {-r}v{2*r}" fill="none" stroke="{color}" opacity="{opacity}"/>')


def grid(a):
    a('<g fill="none" stroke="#4b817e" stroke-width=".8">')
    for radius,dash,op in [(165,"2 5",.22),(223,"2 6",.32),(264,"0",.26),(275,"1 4",.56)]:
        a(f'<circle cx="400" cy="295" r="{radius}" stroke-dasharray="{dash}" opacity="{op}"/>')
    a('<path d="M400 8V582M26 295H774" opacity=".32" stroke-dasharray="3 5"/>')
    a('<g transform="translate(400 295)">')
    for ang in range(0,360,3):
        a(f'<path transform="rotate({ang})" d="M267 0h{11 if ang%15==0 else 4}" opacity="{.69 if ang%15==0 else .34}"/>')
    a('</g></g>')
    for x,y in [(400,17),(400,573),(122,295),(678,295),(39,295),(761,295)]:
        cross(a,x,y,5,'#326f70',.65)


def engraving():
    rng=Random(20172027)
    out=[]
    a=out.append
    a('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 590">')
    a('<defs>')
    for k,pal in enumerate([['#32b085','#006159','#004442','#008d72','#69be83'],
                           ['#edad54','#ca5225','#863b36','#244c94','#559fd0']]):
        a(f'<linearGradient id="flow{k}" gradientUnits="userSpaceOnUse" x1="65" y1="0" x2="735" y2="0">')
        for i,col in enumerate(pal):
            a(f'<stop offset="{i*.25}" stop-color="{col}"/>')
        a('</linearGradient>')
    a('</defs>')
    grid(a)
    # Two crossing flows. The phase offset gives each colour its own fold.
    for k in (1,0):
        a(f'<g fill="none" stroke="url(#flow{k})" stroke-linecap="round">')
        d=1-2*k
        for i in range(188):
            q=i/187
            ph=2*pi*q
            edge=1 if i%9 else 1.23
            def pt(u):
                a=abs(u)
                ang=ph+u*3.8+.6*k
                spread=(.16+.92*a**.93)*edge
                b=cos(ang)*spread
                c=sin(ang)*spread
                x=400+u*(274+19*k)+u*24*sin(u*7+k)+d*43*b+29*c
                y=295+d*(u*(166+9*k)+30*sin(u*3.5+u*u*.3)+23*sin(u*4.6+k*.5))+109*b-19*c
                return (x,y)
            t0=-(.94+.076*cos(ph*4+k)+rng.uniform(-.025,.025))
            t1=.96+.07*sin(ph*3-k)+rng.uniform(-.025,.025)
            a0=pt(t0)
            path=[f'M{a0[0]:.1f} {a0[1]:.1f}']
            step=(t1-t0)/8
            for j in range(8):
                u=t0+j*step
                v=u+step
                s=pt(u);e=pt(v)
                v1=pt(u+.001);v2=pt(v-.001)
                c1=[s[n]+(v1[n]-s[n])*step/.003 for n in range(2)]
                c2=[e[n]+(v2[n]-e[n])*step/.003 for n in range(2)]
                path.append('C'+' '.join(f'{x:.1f}' for x in (*c1,*c2,*e)))
            dash=' stroke-dasharray="1 5"' if i%6==0 else ''
            alpha=(.21+.24*abs(sin(ph*3)))*(.6 if i%2==0 else 1)
            a(f'<path d="{"".join(path)}" opacity="{alpha:.2f}" stroke-width="{.67 if i%7 else 1.25}"{dash}/>')
        a('</g>')
    for g,(colour,_,_) in enumerate(BRANCHES):
        a(f'<g fill="{colour}">')
        xsign,ysign=(-1 if g%2==0 else 1),(-1 if g<2 else 1)
        for i in range(430):
            u=rng.uniform(.08,1.1)
            x=400+xsign*(u*283+rng.gauss(0,45*u))
            y=295+ysign*(u*174+27*sin(u*4)+rng.gauss(0,48*u+11))
            if 35<x<765 and 36<y<554:
                a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{.6+1.5*rng.random()**5:.1f}" opacity="{rng.uniform(.24,.88):.2f}"/>')
        a('</g>')
    a('</svg>')
    return ''.join(out)


def graph(items,links):
    """Set each edge once. Home and the topic index share this drawing."""
    pts=points()
    assert items.keys()==pts.keys()
    out=[]
    a=out.append
    a('<g class="edges" fill="none">')
    for i,(src,dst,_) in enumerate(links):
        x,y,g=pts[src];u,v,k=pts[dst]
        if g==k:
            h=(i%5-2)*.20
            path=f'Q{(x+u)/2+(v-y)*h:.1f} {(y+v)/2-(u-x)*h:.1f} {u} {v}'
        elif g+k==3:
            h=i%5-2
            path=f'C{400+27*h} {295+25*h} {400-28*h} {295-32*h} {u} {v}'
        else:
            lift=150+(i%4)*38
            p=(400,295+(1 if y>295 else -1)*lift) if g//2==k//2 else (400+(1 if x>400 else -1)*(lift+43),295)
            path=f'Q{p[0]} {p[1]} {u} {v}'
        a(f'<path class="v{g}" data-from="{src}" data-to="{dst}" d="M{x} {y}{path}"/>')
    a('</g>')
    return Markup(''.join(out))


def vignette(idx):
    """Small, purely illustrative studies of branching, activity and collaboration."""
    rng=Random(921+idx)
    out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 210" fill="none">']
    a=out.append
    ink=['#026951','#ad4b13','#245795'][idx]
    wash=['#e3f2e9','#fcf0dc','#e6eff9'][idx]
    accent=['#62ac68','#e28a19','#5f87be'][idx]
    a(f'<rect width="480" height="210" fill="{wash}"/>')
    a('<defs><pattern width="15" height="15" patternUnits="userSpaceOnUse" id="field"><circle cx="1" cy="1" r=".65" fill="#4e6867" opacity=".22"/></pattern></defs><rect width="480" height="210" fill="url(#field)"/>')
    def dot(x,y,r,col=ink,opacity=1):
        a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{col}" opacity="{opacity}"/>')
    def line(x,y,u,v,alpha=.56,col=ink):
        a(f'<path d="M{x:.1f} {y:.1f}L{u:.1f} {v:.1f}" stroke="{col}" opacity="{alpha:.2f}" stroke-width=".78"/>')
    def ring(x,y,r,alpha=.6):
        a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" stroke="{ink}" stroke-width=".8" opacity="{alpha}" stroke-dasharray="2 4"/>')
    if idx==0:
        # Radial clusters around a trunk, with smaller clusters at the tips.
        def branch(x,y,r,n,depth):
            if depth>0:
                ring(x,y,r*1.08,.34)
            for j in range(n):
                t=2*pi*(j+rng.random()*.8)/n
                L=r*rng.uniform(.48,1.09)
                u,v=x+L*cos(t),y+L*sin(t)
                leaf=depth and j%(7 if depth==2 else 12)==0
                tone=ink if j%7 else accent
                line(x,y,u,v,.42 if not leaf else .89,tone)
                if leaf:
                    branch(u,v,L*rng.uniform(.22,.47),24 if depth==2 else 7,depth-1)
                else: dot(u,v,rng.uniform(1,2.25),tone,rng.uniform(.5,.94))
            dot(x,y,4+depth*2,wash)
            dot(x,y,3+depth*2,ink)
        roots=[(248,112,98,93),(74,54,36,33),(414,65,52,47),(121,178,40,27),(386,202,33,28)]
        for x,y,_,_ in roots[1:]:
            for u,v,_,_ in roots[1:]:
                if x<u: line(x,y,u,v,.12)
            line(x,y,248,112,.64)
        for x,y,r,n in roots: branch(x,y,r,n,2 if n>80 else 1)
    elif idx==1:
        for i in range(76):
            u=i/75
            y0=88+52*sin(u*4.4)
            y1=79+78*cos(u*4.8)
            y2=87+79*sin(6*u)
            y3=108+89*sin(5*u+2.4)
            y4=82+60*sin(6*u-.3)
            y5=103+64*cos(5*u+1)
            a(f'<path d="M-8 {y0:.1f} C59 {y1:.1f} 108 {y2:.1f} 208 {y3:.1f} S367 {y4:.1f} 498 {y5:.1f}" stroke="{ink if i%3 else accent}" stroke-width="{.95 if i%12==0 else .76}" opacity="{.73 if i%12==0 else .51}"/>')
        for x in range(28,480,43):
            y=rng.randrange(41,170)
            line(x,0,x,210,.25)
            ring(x,y,8)
            dot(x,y,3)
        for _ in range(180):
            dot(rng.random()*480,107+rng.gauss(0,31),rng.random()*1.8,ink,.44)
    else:
        # Epicycles depicting the idea of reciprocal contribution.
        for i in range(59):
            theta=(i/58-.5)*144
            w=104+69*sin(pi*i/58)**2
            h=35+15*cos(i*.15)
            x=240+59*cos(i*.11-1.4)
            y=105+14*sin(i*.22+1)
            a(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{w:.1f}" ry="{h:.1f}" transform="rotate({theta:.2f} {x:.1f} {y:.1f})" stroke="{ink}" stroke-width=".83" opacity=".56"/>')
            for j in range(4):
                t=rng.random()*pi*2
                ang=theta*pi/180
                dx,dy=w*cos(t),h*sin(t)
                u,v=x+dx*cos(ang)-dy*sin(ang),y+dx*sin(ang)+dy*cos(ang)
                dot(u,v,1.3 if j else rng.uniform(1.5,4.5),ink if j%2 else accent)
        for r in [110,168,180,208]: ring(240,105,r,.46)
        for x,y in [(71,76),(230,35),(138,151),(420,65),(336,162)]:
            line(240,105,x,y,.42)
            dot(x,y,6,wash)
            dot(x,y,4,ink)
        dot(240,105,6)
    a('</svg>')
    return ''.join(out)


def margin(idx):
    """An engraved margin for each section. These curves carry no data."""
    out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 200" fill="none">']
    colour=('#03715d','#265996','#b94e17','#086e78')[idx]
    a=out.append
    a(f'<g stroke="{colour}">')
    if idx in (0,2):
        for j in range(58):
            t=pi*j/58
            x=237+59*cos(2*t)
            y=107+17*sin(t*4)
            rx=176+36*cos(2*t+.3)
            ry=29+25*sin(t+.64)
            tilt=(-36 if idx==0 else 50)+83*j/58*(1 if idx==0 else -1)
            a(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" transform="rotate({tilt:.1f} {x:.1f} {y:.1f})" stroke-width=".85" opacity=".62"/>')
        for r in (157,186,223):
            a(f'<circle cx="245" cy="100" r="{r}" stroke-dasharray="2 5" opacity=".65"/>')
    else:
        for j in range(56):
            t=(j/55-.5)*pi
            f=idx*8
            y0=114+45*cos(t)
            y1=36+190*sin(t*1.7+f)
            y2=50+126*cos(t+f)
            y3=129+86*sin(t*1.1+f)
            y4=92+118*sin(t*2-f)
            a(f'<path d="M0 {y0:.1f}Q160 {y1:.1f} 249 {y2:.1f}T380 {y3:.1f}T516 {y4:.1f}" stroke-width=".84" opacity=".6"/>')
        for x in range(22,500,53):
            a(f'<path d="M{x} 0V200" stroke-dasharray="1 6" opacity=".54"/>')
    a('</g>')
    rng=Random(177+idx)
    for j in range(90):
        x=rng.uniform(60,455);y=rng.uniform(0,200)
        a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rng.uniform(.55,2.8):.1f}" fill="{colour}" opacity=".66"/>')
    a('</svg>')
    return ''.join(out)


def write(dest,put):
    for dark in (True, False):
        put(dest/('assets/x-dark.svg' if dark else 'assets/x-light.svg'), crossing(dark))
        put(dest/('assets/innovation-dark.svg' if dark else 'assets/innovation-light.svg'), crossing(dark, cover=True))
    put(dest/'assets/engraving.svg',engraving())
    for i in range(3):
        put(dest/f'assets/study-{i}.svg',vignette(i))
    for i in range(4):
        put(dest/f'assets/margin-{i}.svg',margin(i))


def crossing(dark, cover=False):
    # X diagram. The four anchors are the only topical marks.
    r=Random(2037)
    out=['<svg viewBox="0 0 670 392" xmlns="http://www.w3.org/2000/svg">']
    a=out.append
    guide='#72abac' if dark else '#54817c'
    bg='#102324' if dark else '#fafaf5'
    colors=['#83e2c5','#a5c5fe','#ffb178','#9ad9a9'] if dark else ['#007068','#2c549a','#b1531a','#297754']
    for k,stops in enumerate([[colors[0], '#8bd7c9' if dark else '#2e837e',colors[3]],[colors[2],'#edbead' if dark else '#995773',colors[1]]]):
        a(f'<defs><linearGradient id="flow{int(dark)}{k}" gradientUnits="userSpaceOnUse" x1="60" x2="610" y1="0" y2="0">')
        for i,col in enumerate(stops):a(f'<stop offset="{i/2}" stop-color="{col}"/>')
        a('</linearGradient></defs>')
    a(f'<g fill="none" stroke="{guide}" opacity=".58" stroke-width=".8"><path d="M18 196H652M335 4V388" stroke-dasharray="2 6" opacity=".8"/>')
    for rad,ds in [(125,'2 6'),(175,'none'),(186,'1 5')]:
        a(f'<circle cx="335" cy="196" r="{rad}" stroke-dasharray="{ds}" opacity=".62"/>')
    for ang in range(0,360,3):
        a(f'<path transform="rotate({ang},335,196)" d="M513 196h{9 if ang%15==0 else 3.6}" opacity="{1 if ang%15==0 else .65}"/>')
    for x,y in [(335,10),(335,382),(28,196),(642,196)]:a(f'<path d="M{x-5} {y}h10m-5 -5v10"/>')
    a('</g>')
    for k in (1,0):
        a(f'<g fill="none" stroke="url(#flow{int(dark)}{k})">')
        sgn=1-2*k
        def pt(u,ph,extra):
            t=abs(u)
            spread=(.11+.9*t**1.12)*extra
            turn=ph+u*4.65+1.3*k
            x=335+u*271+spread*(26*sin(turn)+14*cos(turn*2+ph))
            y=196+sgn*(109*u+38*sin(u*3.24)+8*sin(6.7*u))+spread*72*cos(turn)-10*spread*sin(turn*2+1)
            return (x,y)
        traces = []
        for i in range(114):
            ph=i*2*pi/114
            extra=1.13 if i%11==0 else 1
            a0=-.97+.066*cos(3*ph+k)+r.uniform(-.025,.025)
            a1=.97+.06*cos(ph*2-k)+r.uniform(-.022,.022)
            step=(a1-a0)/10
            x0,y0=pt(a0,ph,extra)
            p=[f'M{x0:.2f},{y0:.2f}']
            for j in range(10):
                u=a0+j*step
                v=u+step
                left=pt(u,ph,extra);x1=pt(u+.001,ph,extra)
                right=pt(v,ph,extra);x2=pt(v-.001,ph,extra)
                c1=[a+(b-a)*step/.003 for a,b in zip(left,x1)]
                c2=[a+(b-a)*step/.003 for a,b in zip(right,x2)]
                p.append('C'+' '.join('%.2f'%z for z in (*c1,*c2,*right)))
            if cover and i%17==0:
                traces.append(''.join(p))
            dash='stroke-dasharray="1.7 4" ' if i%9==0 else ''
            op=(.26+.23*abs(sin(ph*2.6)))*(.70 if i%3==0 else 1)
            a('<path d="' + ''.join(p) + f'" {dash}opacity="{op:.2f}" stroke-width="{1.05 if i%7==0 else .60}"/>')
        a('</g>')
        if cover:
            # Small samples of the same curves, not measured data.
            for curve in traces:
                a(f'<path d="{curve}" stroke="url(#flow{int(dark)}{k})" stroke-width=".85" opacity=".79" fill="none"/>')
            for j in range(154):
                u=r.uniform(-.98,.98)
                x,y=pt(u,r.uniform(0,2*pi),r.uniform(.45,1.14))
                col=colors[(0 if u<0 else 3) if k==0 else (2 if u<0 else 1)]
                rad=round(.65+2.4*r.random()**6,2)
                a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad}" fill="{col}" opacity="{r.uniform(.5,.96):.2f}"/>')
                if j%37==0:
                    a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="none" stroke="{col}" stroke-width=".7" opacity=".8"/>')
    if cover:
        a('</svg>')
        return ''.join(out)
    for k,(x,y) in enumerate([(112,67),(558,67),(112,325),(558,325)]):
        col=colors[k]
        a(f'<g stroke="{col}" fill="none"><circle cx="{x}" cy="{y}" r="16" stroke-width=".8" opacity=".75"/><circle cx="{x}" cy="{y}" r="10.3" fill="{bg}" stroke-width="1.6"/></g>')
        a(f'<circle fill="{col}" cx="{x}" cy="{y}" r="5.25"/>')
        a(f'<path d="M{x} {y+(-16 if k<2 else 16)} V{3 if k<2 else 389}" fill="none" stroke="{col}" stroke-width=".85" opacity=".78"/>')
    a('</svg>')
    return ''.join(out)
