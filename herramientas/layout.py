import json,sys
src,dst=sys.argv[1],sys.argv[2]
d=json.load(open(src));G=d['glyphs']
def tw(t):
    w=sum((G.get(c) or G.get('n') or {'a':.6})['a'] for c in t[5])*t[2]
    return w
items=[]  # dict(ref,(x0,y0,x1,y1),fn,kind,cls,obj)
def add(ref,pts,fn,kind,cls=None,obj=None):
    xs=[p[0] for p in pts];ys=[p[1] for p in pts]
    items.append(dict(ref=ref,bb=(min(xs),min(ys),max(xs),max(ys)),fn=fn,kind=kind,cls=cls,obj=obj))
def shflat(a,i0,step,dx,dy,neg=False):
    for i in range(i0,len(a),step):
        a[i]+=dx;a[i+1]+=(-dy if neg else dy)
for cls,v in d['segs'].items():
    for i in range(0,len(v),4):
        def f(dx,dy,v=v,i=i):v[i]+=dx;v[i+1]+=dy;v[i+2]+=dx;v[i+3]+=dy
        add(((v[i]+v[i+2])/2,(v[i+1]+v[i+3])/2),[(v[i],v[i+1]),(v[i+2],v[i+3])],f,'seg',cls)
for cls,v in d['circ'].items():
    for i in range(0,len(v),3):
        def f(dx,dy,v=v,i=i):v[i]+=dx;v[i+1]+=dy
        r=v[i+2];add((v[i],v[i+1]),[(v[i]-r,v[i+1]-r),(v[i]+r,v[i+1]+r)],f,'circ',cls)
for t in d['texts']:
    def f(dx,dy,t=t):t[0]+=dx;t[1]+=dy
    w=tw(t);x0=t[0]-(w/2 if t[4]==1 else 0)
    pts=[(x0,t[1]),(x0+w,t[1]+t[2])] if abs(t[3])<0.01 else [(t[0]-t[2],t[1]-w/2),(t[0]+t[2],t[1]+w/2)]
    add((t[0],t[1]),pts,f,'text',t[6],t)
for key in ('walls','cols'):
    for w in d[key]:
        def f(dx,dy,w=w):
            for r in w: shflat(r,0,2,dx,dy)
        pts=[(r[i],r[i+1]) for r in w for i in range(0,len(r),2)]
        add(pts[0],pts,f,key)
fx=d['fx']
for e in fx['fp']:
    def f(dx,dy,e=e):shflat(e[1],0,2,dx,dy)
    r=e[1];add((r[0],r[1]),[(r[i],r[i+1]) for i in range(0,len(r),2)],f,'fp')
for e in fx['lamps']:
    def f(dx,dy,e=e):e[0]+=dx;e[1]+=dy
    add((e[0],e[1]),[(e[0],e[1])],f,'lamp')
for e in fx['light']+fx['sky']:
    def f(dx,dy,e=e):e[0]+=dx;e[1]+=dy;e[2]+=dx;e[3]+=dy
    add((e[0],e[1]),[(e[0],e[1]),(e[2],e[3])],f,'lt')
for e in fx['f3']:
    def f(dx,dy,e=e):
        if e.get('ring'):shflat(e['ring'],0,2,dx,dy)
        for k in ('m','d','v'):shflat(e[k],0,2,dx,dy)
        shflat(e['c'],0,4,dx,dy)
    pts=[]
    if e.get('ring'):pts+=[(e['ring'][i],e['ring'][i+1]) for i in range(0,len(e['ring']),2)]
    for k in ('m','d','v'):pts+=[(e[k][i],e[k][i+1]) for i in range(0,len(e[k]),2)]
    pts+=[(e['c'][i],e['c'][i+1]) for i in range(0,len(e['c']),4)]
    if pts:add(pts[0],pts,f,'f3')
for e in fx['fills']:
    def f(dx,dy,e=e):
        for r in e[5]:shflat(r,0,2,dx,dy)
    pts=[(r[i],r[i+1]) for r in e[5] for i in range(0,len(r),2)]
    add(pts[0],pts,f,'fill')
for e in fx['sprites']+fx['spr3']:
    def f(dx,dy,e=e):e[1]+=dx;e[2]+=dy;e[3]+=dx;e[4]+=dy
    add(((e[1]+e[3])/2,e[2]),[(e[1],e[2]),(e[3],e[4])],f,'spr')
print('items',len(items))
FIX={'rotulo','code'}
log=[]
for s in d['sheets']:
    X0,Y0=s['x0'],s['y0']
    inS=lambda p:X0+0.5<p[0]<X0+49.5 and Y0+0.5<p[1]<Y0+34.5
    mine=[it for it in items if inS(it['ref']) and it['cls'] not in FIX]
    col=[it for it in mine if it['ref'][0]>=X0+37.4]
    draw=[it for it in mine if it['ref'][0]<X0+37.4]
    # bloques de notas en el área de dibujo (planos E): encabezado 0.22 alineado a la izquierda
    heads=[it for it in draw if it['kind']=='text' and it['obj'][4]==0 and abs(it['obj'][2]-0.22)<0.01 and it['ref'][1]>Y0+30]
    moved=set()
    for h in heads:
        hx,hy=h['ref'];blk=[h];y=hy
        lines=sorted([it for it in draw if it['kind']=='text' and abs(it['ref'][0]-hx)<0.05 and it['ref'][1]<hy],key=lambda it:-it['ref'][1])
        for it in lines:
            if y-it['ref'][1]<0.8:blk.append(it);y=it['ref'][1]
            else:break
        # destino: columna derecha, debajo de lo que ya haya
        colt=[it for it in col if it['kind']=='text']
        top=min([it['bb'][1] for it in colt],default=Y0+33.6)-0.9 if colt else hy
        dx=(X0+37.8)-hx;dy=top-hy
        for it in blk:it['fn'](dx,dy);it['ref']=(it['ref'][0]+dx,it['ref'][1]+dy);it['bb']=(it['bb'][0]+dx,it['bb'][1]+dy,it['bb'][2]+dx,it['bb'][3]+dy);moved.add(id(it));col.append(it)
        log.append((s['code'],'notas movidas',h['obj'][5],len(blk)))
    draw=[it for it in draw if id(it) not in moved]
    if not draw:continue
    # bandas horizontales
    iv=sorted((it['bb'][1],it['bb'][3]) for it in draw)
    bands=[];cur=list(iv[0])
    for a,b in iv[1:]:
        if a>cur[1]+2.5:bands.append(cur);cur=[a,b]
        else:cur[1]=max(cur[1],b)
    bands.append(cur)
    # una banda que es solo un título se une con la banda de arriba
    def onlytext(b):return all(it['kind']=='text' for it in draw if b[0]-1e-6<=it['bb'][1] and it['bb'][3]<=b[1]+1e-6)
    bands.sort(key=lambda b:-b[1]);nb=[]
    for b in bands:
        if nb and onlytext(b):nb[-1][0]=min(nb[-1][0],b[0])
        else:nb.append(b)
    bands=nb
    groups=[[it for it in draw if b[0]-1e-6<=it['bb'][1] and it['bb'][3]<=b[1]+1e-6] for b in bands]
    # alinear títulos dentro de cada banda
    for g in groups:
        tit=[it for it in g if it['kind']=='text' and it['obj'][2]>=0.28 and it['obj'][4]==1 and len(it['obj'][5])>3]
        rows=[]
        for t in sorted(tit,key=lambda t:t['ref'][1]):
            if rows and t['ref'][1]-rows[-1][0]['ref'][1]<4:rows[-1].append(t)
            else:rows.append([t])
        for tit in rows:
          if len(tit)<2:continue
          ymin=min(it['ref'][1] for it in tit)
          for t in tit:
                dy=ymin-t['ref'][1]
                if abs(dy)<1e-3:continue
                subs=[it for it in g if it['kind']=='text' and it is not t and abs(it['ref'][0]-t['ref'][0])<0.6 and t['ref'][1]-0.8<it['ref'][1]<t['ref'][1]]
                for it in [t]+subs:it['fn'](0,dy);it['ref']=(it['ref'][0],it['ref'][1]+dy);it['bb']=(it['bb'][0],it['bb'][1]+dy,it['bb'][2],it['bb'][3]+dy)
                log.append((s['code'],'título alineado',t['obj'][5],round(dy,2)))
    # centrar cada banda en x y repartir en y
    AX0,AX1,AY0,AY1=X0+1.5,X0+36.5,Y0+1.5,Y0+33.5
    bb=[(min(it['bb'][0] for it in g),min(it['bb'][1] for it in g),max(it['bb'][2] for it in g),max(it['bb'][3] for it in g)) for g in groups]
    hs=[b[3]-b[1] for b in bb];gap=max(0.8,((AY1-AY0)-sum(hs))/(len(bb)+1))
    order=sorted(range(len(bb)),key=lambda k:-bb[k][3])
    y=AY1
    for k in order:
        b=bb[k];y-=gap;dy=y-b[3];dx=(AX0+AX1)/2-(b[0]+b[2])/2;y-=hs[k]
        for it in groups[k]:it['fn'](dx,dy)
        log.append((s['code'],'banda',k,round(dx,2),round(dy,2),[round(v,1) for v in b]))
json.dump(d,open(dst,'w'),separators=(',',':'))
for l in log:print(l)
