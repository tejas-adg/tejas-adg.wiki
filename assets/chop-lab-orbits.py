#!/usr/bin/env python3
"""Live top-down inner planets. NASA/JPL SSD approximate positions, table 1.
https://ssd.jpl.nasa.gov/planets/approx_pos.html
Earth marker uses Earth-Moon barycenter; UTC approximates ephemeris time.
"""
import argparse
import curses
from datetime import datetime, timezone
import math as m

TABLE = [
 ('Mercury', (0.38709927,.20563593,7.00497902,252.25032350,77.45779628,48.33076593),
             (.00000037,.00001906,-.00594749,149472.67411175,.16047689,-.12534081)),
 ('Venus', (.72333566,.00677672,3.39467605,181.97909950,131.60246718,76.67984255),
           (.00000390,-.00004107,-.00078890,58517.81538729,.00268329,-.27769418)),
 ('Earth', (1.00000261,.01671123,-.00001531,100.46457166,102.93768193,0.),
           (.00000562,-.00004392,-.01294668,35999.37244981,.32327364,0.)),
 ('Mars', (1.52371034,.09339410,1.84969142,-4.55343205,-23.94362959,49.55953891),
          (.00001847,.00007882,-.00813131,19140.30268499,.44441088,-.29257343)),
]
# JPL approximate Keplerian table, plus the Pluto row in Standish & Williams,
# Explanatory Supplement to the Astronomical Almanac, table 8.10.2.
OUTER = [
 ('Jupiter', (5.20288700,.04838624,1.30439695,34.39644051,14.72847983,100.47390909),
             (-.00011607,-.00013253,-.00183714,3034.74612775,.21252668,.20469106)),
 ('Saturn', (9.53667594,.05386179,2.48599187,49.95424423,92.59887831,113.66242448),
            (-.00125060,-.00050991,.00193609,1222.49362201,-.41897216,-.28867794)),
 ('Uranus', (19.18916464,.04725744,.77263783,313.23810451,170.95427630,74.01692503),
            (-.00196176,-.00004397,-.00242939,428.48202785,.40805281,.04240589)),
 ('Neptune', (30.06992276,.00859048,1.77004347,-55.12002969,44.96476227,131.78422574),
             (.00026291,.00005105,.00035372,218.45945325,-.32241464,-.00508664)),
 ('Pluto', (39.48211675,.24882730,17.14001206,238.92903833,224.06891629,110.30393684),
           (-.00031596,.00005170,.00004818,145.20780515,-.04062942,-.01183482)),
]
def orbit(t, base, rates):
    a,e,i,L,p,n = [v+t*r for v,r in zip(base,rates)]
    i,w,n = map(m.radians,(i,p-n,n))
    M = m.radians((L-p+180)%360-180)
    E = M
    for _ in range(8):
        E -= (E-e*m.sin(E)-M)/(1-e*m.cos(E))
    def point(angle):
        x=a*(m.cos(angle)-e)
        y=a*m.sqrt(1-e*e)*m.sin(angle)
        u=m.cos(w)*x-m.sin(w)*y
        v=(m.sin(w)*x+m.cos(w)*y)*m.cos(i)
        return complex(m.cos(n)*u-m.sin(n)*v,m.sin(n)*u+m.cos(n)*v)
    return point(E), [point(m.tau*j/320) for j in range(320)]

# Each drawing is literal printable ASCII, not a font glyph or image.
SPRITES = {
 'Sun':     [r"\ | /",r" .-. ",r"-(@)-",r" '-' ",r"/ | \\"[:-1]],
 'Mercury': [" . ","(o)"," ' "],
 'Venus':   [" .-. ","(===)"," '-' "],
 'Earth':   [" .-. ","(~#~)"," '-' "],
 'Mars':    [" .-. ","(.:.)"," '-' "],
}
def moon_vector(t):
    # Approximate Astronomical Almanac series, reproduced in NASA NTRS 19890004071.
    def trig(fn, terms):
        return sum(a*fn(m.radians((b+c*t)%360)) for a,b,c in terms)
    longitude = 218.32 + (481267.833-1.397)*t + trig(m.sin, [
        (6.29,134.9,477198.85),(-1.27,259.2,-413335.38),
        (.66,235.7,890534.23),(.21,269.9,954397.70),
        (-.19,357.5,35999.05),(-.11,186.6,966404.05)])
    latitude = trig(m.sin, [(5.13,93.3,483202.03),(.28,228.2,960400.87),
                            (-.28,318.3,6003.18),(-.17,217.6,-407332.20)])
    parallax = .9508 + trig(m.cos, [(.0518,134.9,477198.85),(.0095,259.2,-413335.38),
                                    (.0078,235.7,890534.23),(.0028,269.9,954397.70)])
    km = 6378.137/m.sin(m.radians(parallax))
    length = km*m.cos(m.radians(latitude))
    theta=m.radians(longitude%360)
    return length*complex(m.cos(theta),m.sin(theta)),km

def whole_system(put, x, top, t, rot, inner):
    width = 30
    def label(y, s, color=2):
        put(x,top+y,'|'+s.center(width-2)+'|',color)
    edge='+'+'-'*(width-2)+'+'
    put(x,top,edge,2)
    label(1,'SOLAR SYSTEM / 8 + PLUTO',1)
    for y in range(2,13):
        label(y,'')
    cx,cy=x+14,top+7
    def dot(p):
        z=p*rot
        return cx+round(2.03*m.log1p(abs(z)/.20)*m.cos(m.atan2(z.imag,z.real))),cy-round(1.00*m.log1p(abs(z)/.20)*m.sin(m.atan2(z.imag,z.real)))
    objects=inner+[orbit(t,b,r) for _,b,r in OUTER]
    for _,ring in objects[4:]:
        for p in ring[::2]:
            a,b=dot(p)
            if x+1<=a<x+width-1 and top+2<=b<=top+12:
                put(a,b,'.',2)
    occupied={(cx,cy)}
    put(cx,cy,'*',1)
    for i,((p,_),glyph) in enumerate(zip(objects,'mveaJSUNp')):
        a,b=dot(p)
        # Char-grid rounding sometimes puts two distinct bodies in one cell;
        # move the glyph one cell if necessary to keep the map legible.
        options=[(dx,dy) for dy in range(-2,3) for dx in range(-2,3)]
        for dx,dy in sorted(options,key=lambda z:z[0]**2+4*z[1]**2):
            q=(a+dx,b+dy)
            if q not in occupied and x+1<=q[0]<x+width-1 and top+2<=q[1]<=top+12:
                occupied.add(q)
                put(*q,glyph,(3,4,5,6,4,1,5,5,3)[i])
                break
    label(13,'m/v/e/a = inner planets')
    label(14,'J/S/U/N  p = Pluto')
    label(15,'Distances compressed')
    label(16,'OBJECT 10: SEARCHING...',1)
    put(x,top+17,edge,2)

def frame(w,h,now):
    rows=[[(' ',0)]*w for _ in range(h)]
    def put(x,y,s,c=0):
        if 0<=y<h:
            for k,ch in enumerate(s):
                if 0<=x+k<len(rows[y]): rows[y][x+k]=(ch,c)
    put(1,0,'INNER ORBITS',1)
    if w<24 or h<10:
        put(1,2,'Enlarge this pane.',1)
        return rows
    if not 1800 <= now.year < 2050:
        put(1,3,'Check clock (model: 1800-2050)',1)
        return rows
    t=(now.timestamp()/86400+2440587.5-2451545)/36525
    datasets = [orbit(t,b,r) for _,b,r in TABLE]
    full_w=w
    solar=w>=75 and h>=34
    inset=w>=69 and h>=16
    if inset: w-=32 if solar else 24
    ox,oy=round(w*.27),max(4,round(h*.27))
    # Screen cells are roughly twice as tall as they are wide.
    # Auto-frame by rotating the whole camera and fitting the visible markers
    # with ONE uniform scale; never bend the relative angles/distances.
    bounds=(ox-4,w-5-ox,2*(oy-3),2*(h-5-oy))
    def fit(angle):
        rot=complex(m.cos(angle),m.sin(angle))
        pts=[p*rot for p,_ in datasets]
        demand=max(max(-p.real/bounds[0],p.real/bounds[1],p.imag/bounds[2],-p.imag/bounds[3]) for p in pts)
        return 0.91/max(demand,1e-9),rot
    scale,rot=max((fit(m.radians(j*2)) for j in range(180)),key=lambda x:x[0])
    def project(p):
        z=p*rot*scale
        return round(ox+z.real),round(oy-z.imag/2)
    for _,arc in datasets:
        for p in arc:
            x,y=project(p)
            if 1<=x<w-1 and 2<=y<h-3:
                put(x,y,'.',2)
    spots=[(ox,oy,'*','Sun',1)]+[(*project(p),name[0] if name!='Mars' else 'R',name,k+3)
                                             for k,((p,_),(name,_,_)) in enumerate(zip(datasets,TABLE))]
    used={(x,y) for x,y,*_ in spots}
    radii={}
    # Keep the true marker center even if a tiny pane needs a one-cell fallback.
    for x,y,c,name,color in spots:
        sprite=SPRITES[name]
        left=x-len(sprite[0])//2
        top=y-len(sprite)//2
        cells={(left+dx,top+dy) for dy,line in enumerate(sprite) for dx in range(len(line))}
        if all(1<=a<w-1 and 2<=b<h-3 for a,b in cells) and not ((used-{(x,y)})&cells):
            used.update(cells)
            for dy,line in enumerate(sprite): put(left,top+dy,line,color)
            radii[name]=(len(sprite[0])//2,len(sprite)//2)
        else:
            put(x,y,c,color)
            radii[name]=(0,0)
    for x,y,c,name,color in spots:
        rx,ry=radii[name]
        label=' '+name
        for a,b in ((x+rx+1,y),(x-rx-len(label),y),(x,y-ry-1),(x,y+ry+1),(x-len(label)+1,y+ry+1)):
            cells={(k,b) for k in range(a,a+len(label))}
            if 1<=a and a+len(label)<w and 2<=b<h-3 and not (used&cells):
                put(a,b,label,color)
                used.update(cells)
                break
    legend=('ASCII / TOP-DOWN / REAL TIME' if all(rx for rx,_ in radii.values())
            else '* Sun  M Mercury  V Venus  E Earth  R Mars')
    if w>len(legend)+2: put(1,h-3,legend,2)
    put(1,h-2,now.strftime('%Y-%m-%d %H:%M UTC'),1)
    lunar,km=moon_vector(t)
    moon=lunar*rot
    if inset:
        bx=w+(5 if solar else 1)
        put(bx,3,'+--------------------+',2)
        put(bx,4,'| EARTH / MOON       |',1)
        put(bx,5,'| Magnified view     |',2)
        put(bx,6,'|                    |',2)
        for y in range(7,16):
            put(bx,y,'|                    |',2)
        put(bx,13,'| (~) Earth  o Moon  |',2)
        put(bx,14,'|'+f'{round(km/1000)*1000:,} km approx'.center(20)+'|',2)
        put(bx,15,'+--------------------+',2)
        cx,cy=bx+10,9
        for j in range(80):
            angle=j*m.tau/80
            put(round(cx+5.5*m.cos(angle)),round(cy+2.75*m.sin(angle)),'.',2)
        put(cx-1,cy,'(~)',5)
        put(round(cx+moon.real/70000),round(cy-moon.imag/140000),'o',3)
        if solar: whole_system(put,w+1,16,t,rot,datasets)
    elif full_w>=39:
        heading=('right','upper right','up','upper left','left','lower left','down','lower right')
        i=round(m.atan2(moon.imag,moon.real)/(m.tau/8))%8
        put(23,h-2,'Moon: '+heading[i],3)
    return rows
def live(scr):
    curses.curs_set(0)
    colors=[curses.A_NORMAL]*7
    if curses.has_colors():
        curses.start_color()
        curses.use_default_colors()
        for i,fg in enumerate((curses.COLOR_YELLOW,curses.COLOR_MAGENTA,curses.COLOR_WHITE,
                              curses.COLOR_YELLOW,curses.COLOR_CYAN,curses.COLOR_RED),1):
            curses.init_pair(i,fg,-1)
            colors[i]=curses.color_pair(i)|(curses.A_BOLD if i!=2 else curses.A_DIM)
    scr.timeout(1000)
    while True:
        h,w=scr.getmaxyx()
        scr.erase()
        for y,row in enumerate(frame(max(0,w-1),h,datetime.now(timezone.utc))):
            for x,(ch,c) in enumerate(row):
                if ch!=' ': scr.addch(y,x,ch,colors[c])
        scr.refresh()
        if scr.getch() in (ord('q'),ord('Q')): return
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--snapshot',nargs=2,type=int,metavar=('COLS','ROWS'))
    p.add_argument('--at',help='ISO timestamp in UTC for snapshots')
    args=p.parse_args()
    if args.snapshot:
        when=datetime.fromisoformat(args.at).replace(tzinfo=timezone.utc) if args.at else datetime.now(timezone.utc)
        for row in frame(*args.snapshot,when):
            print(''.join(ch for ch,_ in row).rstrip())
    else:
        curses.wrapper(live)
