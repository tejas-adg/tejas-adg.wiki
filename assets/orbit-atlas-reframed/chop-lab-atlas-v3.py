#!/usr/bin/env python3
"""Offline CHOP LAB exhibit renderer. Reads a local copy of the dashboard and JPL tracks."""
import datetime as dt
import gzip
import json
import math
from pathlib import Path
import struct
import zlib

here=Path(__file__).resolve().parent
utc=dt.timezone.utc
W,H=86,34
def replace(s, old, new):
    assert s.count(old)==1, old
    return s.replace(old,new)

s=(here/'chop-lab-orbits-v3.py').read_text()
def trace(put, project, points, bounds):
    x0,y0,x1,y1=bounds
    marked=set()
    last=None
    for pt in points:
        p=project(complex(*pt[:2]))
        if last is not None:
            a,b=last
            dx,dy=p[0]-a,p[1]-b
            n=max(abs(dx),abs(dy),1)
            for i in range(n+1):
                x,y=round(a+dx*i/n), round(b+dy*i/n)
                if x0<=x<=x1 and y0<=y<=y1:
                    marked.add((x,y))
        last=p
    for x,y in marked:
        put(x,y,'+',10)

s=replace(s,'def frame(w,h,now):','def frame(w,h,now, exhibit=None, star_clock=None, metrics=None):')
s=replace(s,'if not 1800 <= now.year < 2050:', 'if not 1800 <= now.year < 2050 and not (exhibit and exhibit.get("planets")):')
s=replace(s,'full_w=w', '''if exhibit and exhibit.get("planets"):
        datasets=[(complex(*p[:2]), arc) for p,(_,arc) in zip(exhibit["planets"][:4],datasets)]
    full_w=w''')
s=replace(s,'starfield(put,w,h,now.timestamp()-946728000)','starfield(put,w,h,now.timestamp()-946728000 if star_clock is None else star_clock)')
s=replace(s,'    def project(p):','''    old_rotation=m.degrees(m.atan2(rot.imag,rot.real)) % 360
    choices=[]
    for i in range(180):
        theta=i*2
        r=complex(m.cos(m.radians(theta)),m.sin(m.radians(theta)))
        points=[0j]+[p*r for p,_ in datasets]
        if exhibit and exhibit.get('fit'):
            points += [complex(*e[:2])*r for e in exhibit['fit']]
        xmin,xmax=min(q.real for q in points),max(q.real for q in points)
        ymin,ymax=min(q.imag for q in points),max(q.imag for q in points)
        zoom=.96*min((w-15)/max(xmax-xmin,1e-9),2*(h-13)/max(ymax-ymin,1e-9))
        center_x=(w-1)/2-zoom*(xmin+xmax)/2
        center_y=(5+h-8)/2+zoom*(ymin+ymax)/4
        delta=abs((theta-old_rotation+180)%360-180)
        choices.append((zoom,delta,r,center_x,center_y,theta))
    maxzoom=max(c[0] for c in choices)
    scale,_,rot,x,y,angle=min((c for c in choices if c[0]>=maxzoom*.965),key=lambda c:c[1])
    ox,oy=round(x),round(y)
    if metrics is not None:
        metrics[:] = [scale,angle,ox,oy]
    def project(p):''')
s=replace(s,'pts=[p*rot for p,_ in datasets]','''pts=[p*rot for p,_ in datasets]
        if exhibit and exhibit.get("fit"):
            pts.extend(complex(*p[:2])*rot for p in exhibit["fit"])''')
s=replace(s,"    spots=[(ox,oy",'''    if exhibit:
        trace(put,project,exhibit.get("inner",[]),(1,2,w-2,h-5))
    spots=[(ox,oy''')
s=replace(s,"    put(1,h-2,now.strftime",'''    if exhibit:
        put(1,h-3,exhibit["inner_note"].ljust(w-2),10)
        if exhibit.get("main_marker"):
            x,y=project(complex(*exhibit["main_marker"][:2]))
            opts=[(0,0)]+sorted(((a,b) for a in range(-5,6) for b in range(-3,4)),key=lambda p:p[0]**2+4*p[1]**2)
            for a,b in opts:
                q=x+a,y+b
                if q not in used and 1<=q[0]<w-1 and 2<=q[1]<h-4:
                    put(*q,'@',10)
                    break
    put(1,h-2,now.strftime''')
s=replace(s,"    lunar,km,lunar_z=moon_vector(t)",'''    lunar,km,lunar_z=moon_vector(t)
    if exhibit and exhibit.get("moon"):
        earth_to_moon=[(a-b)*149597870.7 for a,b in zip(exhibit["moon"],exhibit["planets"][2])]
        lunar=complex(*earth_to_moon[:2])
        km,lunar_z=m.hypot(*earth_to_moon),earth_to_moon[2]''')
s=replace(s,"if solar: whole_system(put,full_w-30,h-18,t,rot,datasets)","if solar: whole_system(put,full_w-30,h-18,t,rot,datasets,exhibit)")
s=replace(s,"def whole_system(put, x, top, t, rot, inner):","def whole_system(put, x, top, t, rot, inner, exhibit=None):")
s=replace(s,"    occupied={(cx,cy)}",'''    if exhibit:
        if exhibit.get("planets"):
            objects=[(complex(*p[:2]),arc) for p,(_,arc) in zip(exhibit["planets"],objects)]
        trace(put,dot,exhibit["path"],(x+1,top+2,x+width-2,top+12))
    occupied={(cx,cy)}''')
s=replace(s,"    label(13,'')",'''    if exhibit:
        a,b=dot(complex(*exhibit["marker"][:2]))
        # Preserve planet glyphs when the coarse inset shares the marker cell.
        opts=[(0,0),(1,0),(-1,0),(0,-1),(0,1),(2,0),(-2,0)]
        for dx,dy in opts:
            q=(a+dx,b+dy)
            if q not in occupied and x+1<=q[0]<x+width-1 and top+2<=q[1]<=top+12:
                put(*q,'@',10)
                break
    label(13,'')''')
ns={'__name__':'archive','trace':trace}
exec(compile(s,'archive-only-overlay','exec'),ns)

font=gzip.decompress(Path('/usr/share/consolefonts/Lat15-VGA16.psf.gz').read_bytes())
assert font[:2]==bytes((54,4)) and font[3]==16
font=font[4:4+256*16]
palette=bytes(sum([
    (11,9,22),(255,223,129),(112,106,132),(233,220,247),
    (246,198,119),(135,230,234),(246,140,132),(142,133,156),
    (65,62,107),(151,139,188),(255,220,52),(208,158,241)
],()))
lut={(i,b):bytes(i if b&(128>>k) else 0 for k in range(8)) for i in range(12) for b in range(256)}
def pixels(rows):
    return b''.join(b'\0'+b''.join(lut[c,font[ord(ch)*16+j]] for ch,c in row)
                    for row in rows for j in range(16))
def chunk(typ, body):
    return struct.pack('!I',len(body))+typ+body+struct.pack('!I',zlib.crc32(typ+body))
def png(name, frames, delays=None):
    p=b'\x89PNG\r\n\x1a\n'
    p+=chunk(b'IHDR',struct.pack('!IIBBBBB',W*8,H*16,8,3,0,0,0))
    p+=chunk(b'PLTE',palette)
    if delays:
        p+=chunk(b'acTL',struct.pack('!II',len(frames),0))
    seq=0
    for i,r in enumerate(frames):
        if delays:
            p+=chunk(b'fcTL',struct.pack('!IIIIIHHBB',seq,W*8,H*16,0,0,delays[i],1000,0,0))
            seq+=1
        packed=zlib.compress(pixels(r),9)
        if i:
            p+=chunk(b'fdAT',struct.pack('!I',seq)+packed)
            seq+=1
        else: p+=chunk(b'IDAT',packed)
    (here/name).write_bytes(p+chunk(b'IEND',b''))

def render(date, scene=None, offset=0):
    when=dt.datetime.fromisoformat(date).replace(tzinfo=utc)
    metrics=[]
    rows=ns['frame'](W,H,when,scene,when.timestamp()-946728000+offset,metrics)
    label=f'CAMERA {metrics[0]:.1f} cols/AU / {metrics[1]%360:.0f} deg'
    rows[1][1:1+len(label)]=[(ch,11) for ch in label]
    if not scene:
        caption='ASCII / TOP-DOWN / DATE STUDY'
        rows[H-3][:54]=[(ch,2) for ch in (' '+caption).ljust(54)]
    if scene:
        title=scene["title"]
        rows[0][1:1+len(title)]=[(ch,11) for ch in title]
        if "2061" in date:
            stamp=(when+dt.timedelta(seconds=30)).strftime('%Y-%m-%d %H:%M TDB')
            rows[H-2][:54]=[(ch,1) for ch in (' '+stamp).ljust(54)]
            civil=dt.datetime.fromisoformat(scene['civil'].replace('Z','+00:00'))
            pt=civil.astimezone(ns['PACIFIC_ZONE']).strftime('%m/%d %H:%M')
            dl=civil.astimezone(ns['DELHI_ZONE']).strftime('%m/%d %H:%M')
            local=f' Pacific {pt}  |  New Delhi {dl}'
            rows[-1][:54]=[(ch,1) for ch in local.ljust(54)]
    return rows

def tour():
    scenes=json.loads((here/'scenes.json').read_text())
    for i,s in enumerate(scenes,1):
        rows=render(s['when'])
        title=f'{i:02}/06  {s["title"]}'
        rows[0][1:1+len(title)]=[(c,1) for c in title]
        note=s['note'] if i!=5 else 'Former widest shot, with the frame recentered'
        rows[H-3][:54]=[(c,2) for c in (' '+note).ljust(54)]
        png(f'tour-{i:02}.png',[rows])
        stats(s['when'],rows)

def stats(date, rows):
    coords=[(x,y) for y,row in enumerate(rows) for x,(ch,c) in enumerate(row) if c==10]
    print(date,'yellow_cells',len(coords),'stars',sum(c in (8,9) for row in rows for _,c in row))

dates=["2026-12-09T04:30:00","2027-01-09T04:30:00","2027-06-21T04:30:00","2027-09-22T04:30:00"]
def dated():
    frames=[]
    for k,date in enumerate(dates,1):
        rows=[render(date,offset=i*.4) for i in range(16)]
        png(f'inner-zoom-{k}.png',[rows[0]])
        frames+=rows
        stats(date,rows[0]); print(''.join(ch for ch,c in rows[0][1][:54]).strip())
        assert rows[0]!=rows[8]
        assert all([(ch,c) if c not in (8,9) else (' ',0) for ch,c in a] ==
                   [(ch,c) if c not in (8,9) else (' ',0) for ch,c in b] for a,b in zip(rows[0],rows[8]))
    png('inner-zoom-twinkle.png',frames,[400]*len(frames))

def voyager():
    d=json.loads((here/'voyager.json').read_text(encoding='utf-8-sig'))
    for typ,date,marker,title,note in [
      ('launch',d['launch_date'],d['launch'],'VOYAGER 1 / LAUNCH','1977 LAUNCH'),
      ('crossing',d['crossing_date'],d['crossing'],'VOYAGER 1 / PLUTO DISTANCE','39.48 AU MILESTONE')]:
        scene={'title':title,'path':d['path'],'inner':d['launch_inner'],'marker':marker,
               'inner_note':'+ planned-by-history trail  @ epoch position' if typ=='launch' else '+ departure trail (craft now beyond this view)',
               'inset_note':note,'main_marker':marker if typ=='launch' else None}
        if typ=='launch': scene['inner_note']='+ flight path  @ launch position'
        rows=render(date,scene)
        assert any(c==10 and ch=='+' for row in rows[:29] for ch,c in row[:54])
        png('voyager-'+typ+'.png',[rows]); stats(date,rows)

def halley():
    d=json.loads((here/'halley.json').read_text(encoding='utf-8-sig'))
    p=d['positions']
    jd=d['closest_jd_tdb']
    for k in ('full','inner'):
        d[k].append([jd,*p['halley']]); d[k].sort()
    marker=p['halley']
    d=dict(date='2061-07-29T11:13:56',civil=d["closest_utc"],planets=[p[k] for k in
          ('mercury','venus','earth','mars','jupiter','saturn','uranus','neptune','pluto')],
          moon=p['moon'],path=[r[1:] for r in d['full']],inner=[r[1:] for r in d['inner']],
          fit=[marker],main_marker=marker,marker=marker,
          title='1P/HALLEY / EARTH CLOSEST APPROACH',inner_note='+ projected track  @ comet',
          inset_note='@ COMET / + ORBIT')
    rows=render(d['date'],d)
    assert any(c==10 and ch=='@' for row in rows[:29] for ch,c in row[:54])
    assert any(c==10 and ch=='+' for row in rows[18:29] for ch,c in row[57:85])
    png('halley-2061.png',[rows]); stats(d['date'],rows)

if __name__=='__main__':
    import sys
    for part in sys.argv[1:] or ['dated','voyager','halley','tour']:
        {'dated':dated,'voyager':voyager,'halley':halley,'tour':tour}[part]()
