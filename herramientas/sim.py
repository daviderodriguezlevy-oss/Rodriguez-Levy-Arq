import json, heapq, math, numpy as np, cv2
R=0.1;X0,Y0=1.0,-4.0
d=json.load(open('/home/claude/planos3d/planos.json'))
L={k:tuple(v) for k,v in json.load(open('labels.json')).items()}
OFF={1:(2.37,7.86),2:(18.07,7.86)}
def cell(x,y):return int(round((y-Y0)/R)),int(round((x-X0)/R))
def pos(r,c):return X0+c*R,Y0+r*R
G={}
for f in (1,2):
    g=np.load(f'g{f}.npy').copy();H,W=g.shape
    def rectline(x0,y0,x1,y1):cv2.line(g,cell(x0,y0)[::-1],cell(x1,y1)[::-1],255,1)
    def rectfill(x0,y0,x1,y1,v,arr):r0,c0=cell(x0,y0);r1,c1=cell(x1,y1);arr[r0:r1+1,c0:c1+1]=v
    inside=np.zeros_like(g)
    if f==1:
        rectfill(4.75,1.45,14.45,20.95,1,inside);rectfill(2.85,15.95,4.8,20.1,1,inside)
        rectfill(3.0,-3.6,15.0,1.45,1,inside);rectfill(4.7,20.95,14.5,24.0,1,inside)
        rectline(4.75,1.45,14.45,1.45);rectline(14.45,1.45,14.45,20.95);rectline(4.75,20.95,14.45,20.95);rectline(4.75,1.45,4.75,15.95)
        rectline(2.85,15.95,2.85,20.1);rectline(2.85,15.95,4.75,15.95);rectline(2.85,20.1,4.75,20.1);rectline(4.75,20.1,4.75,20.95)
        g2=np.load('g1.npy')
        for x0,x1,y in ((7.75,8.65,1.45),(9.65,10.45,20.95)):
            r,_=cell(0,y);_,c0=cell(x0,0);_,c1=cell(x1,0);g[r-2:r+3,c0:c1+1]=0
    else:
        rectfill(5.0,1.45,14.45,20.95,1,inside)
        rectline(5.0,1.45,14.45,1.45);rectline(14.45,1.45,14.45,20.95);rectline(5.0,20.95,14.45,20.95);rectline(5.0,1.45,5.0,20.95)
    rectfill(12.42,9.45,14.26,12.75,255,g)            # escalera / vacío de escalera
    ob=(cv2.dilate(g,np.ones((3,3),np.uint8))>0)|(inside==0)
    cost=np.ones(g.shape,np.float32)
    # muebles: se puede pasar, pero cuesta
    for e in d['fx']['f3']:
        r=e.get('ring')
        if not r or not(0<r[0]<50 and 0<r[1]<35):continue
        ff=1 if r[0]<19.5 else 2
        if ff!=f:continue
        ox,oy=OFF[f];pts=np.array([cell(r[i]-ox,r[i+1]-oy)[::-1] for i in range(0,len(r),2)],np.int32)
        m=np.zeros(g.shape,np.uint8);cv2.fillPoly(m,[pts],1);cost[m>0]=7
    # preferir centro de los pasos (lejos de muros)
    dist=cv2.distanceTransform((~ob).astype(np.uint8),cv2.DIST_L2,3)
    cost+=np.clip(3-dist,0,3)*0.6
    cost[ob]=np.inf
    G[f]=cost
def nearest_free(f,x,y):
    c=G[f];r0,c0=cell(x,y)
    if np.isfinite(c[r0,c0]):return r0,c0
    for rad in range(1,30):
        best=None
        for dr in range(-rad,rad+1):
            for dc in range(-rad,rad+1):
                r,cc=r0+dr,c0+dc
                if 0<=r<c.shape[0] and 0<=cc<c.shape[1] and np.isfinite(c[r,cc]):
                    dd=dr*dr+dc*dc
                    if best is None or dd<best[0]:best=(dd,r,cc)
        if best:return best[1],best[2]
    raise Exception('sin celda libre')
def astar(f,a,b):
    c=G[f];H,W=c.shape;s=nearest_free(f,*a);t=nearest_free(f,*b)
    if s==t:return [pos(*s)]
    N=[(1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,1,1.414),(1,-1,1.414),(-1,1,1.414),(-1,-1,1.414)]
    gs={s:0};prev={};pq=[(0,s)]
    while pq:
        _,u=heapq.heappop(pq)
        if u==t:break
        for dr,dc,w in N:
            v=(u[0]+dr,u[1]+dc)
            if not(0<=v[0]<H and 0<=v[1]<W) or not np.isfinite(c[v]):continue
            if dr and dc and (not np.isfinite(c[u[0]+dr,u[1]]) or not np.isfinite(c[u[0],u[1]+dc])):continue
            ng=gs[u]+w*c[v]
            if ng<gs.get(v,1e18):gs[v]=ng;prev[v]=u;heapq.heappush(pq,(ng+math.hypot(v[0]-t[0],v[1]-t[1]),v))
    p=[t]
    while p[-1]!=s:p.append(prev[p[-1]])
    p=p[::-1]
    # suavizado por línea de vista
    def los(a,b):
        n=int(max(abs(a[0]-b[0]),abs(a[1]-b[1])))+1
        for i in range(n+1):
            r=round(a[0]+(b[0]-a[0])*i/n);cc=round(a[1]+(b[1]-a[1])*i/n)
            if not np.isfinite(c[r,cc]) or c[r,cc]>2.2:return False
        return True
    out=[p[0]];i=0
    while i<len(p)-1:
        j=len(p)-1
        while j>i+1 and not los(p[i],p[j]):j-=1
        out.append(p[j]);i=j
    return [pos(*q) for q in out]
# ---------- espacios ----------
def L1(k):return (1,)+L['1|'+k]
def L2(k):return (2,)+L['2|'+k]
SP={'cama_beatriz':(1,11.2,4.4),'bano_beatriz':L1('BAÑO'),'closet_beatriz':L1('WALK-IN CLOSET'),'bano_social':L1('BAÑO SOCIAL'),
 'hall_acceso':L1('HALL DE ACCESO'),'circulacion':L1('CIRCULACIÓN'),'patio':L1('PATIO CENTRAL'),'sala':L1('SALA'),'estar':L1('ESTAR'),
 'cocina':L1('COCINA'),'comedor':L1('COMEDOR'),'ropas':L1('ZONA DE ROPAS'),'patio_post':L1('PATIO POSTERIOR / JARDÍN'),
 'jardin':L1('JARDÍN'),'parqueadero':L1('PARQUEADERO 2 VEHÍCULOS'),'calle':(1,8.2,-3.4),
 'cama_padres':(2,10.0,4.6),'bano_princ':L2('BAÑO PRINCIPAL'),'closet_princ':L2('WALK-IN CLOSET'),'oficina':L2('OFICINA'),
 'cama_sara':L2('HABITACIÓN SARA'),'cama_tomas':L2('HABITACIÓN TOMÁS'),'bano_ninos':L2('BAÑO NIÑOS'),'hall2':L2('HALL'),'balcon':L2('BALCÓN')}
SEAT={'andres':(-0.6,0.4),'laura':(0.6,0.4),'sara':(0.6,-0.4),'tomas':(-0.6,-0.4),'beatriz':(0,0.75)}
NAMES={'cama_beatriz':'Habitación de Beatriz','bano_beatriz':'Baño de Beatriz','closet_beatriz':'Vestier de Beatriz','bano_social':'Baño social','hall_acceso':'Hall de acceso',
 'circulacion':'Circulación','patio':'Patio central','sala':'Sala','estar':'Estar','cocina':'Cocina','comedor':'Comedor','ropas':'Zona de ropas','patio_post':'Patio posterior',
 'jardin':'Jardín','parqueadero':'Parqueadero','calle':'Calle','cama_padres':'Habitación principal','bano_princ':'Baño principal','closet_princ':'Vestier principal',
 'oficina':'Oficina','cama_sara':'Habitación de Sara','cama_tomas':'Habitación de Tomás','bano_ninos':'Baño de los niños','hall2':'Hall 2.º piso','balcon':'Balcón'}
STAIR_DN=(13.79,9.05);STAIR_UP=(12.87,9.05)
STAIR3D=[(13.79,9.05,0.0),(13.79,9.45,0.0),(13.79,11.85,1.45),(13.79,12.3,1.45),(12.87,12.3,1.45),(12.87,11.85,1.45),(12.87,9.45,2.9),(12.87,9.05,2.9)]
ZF={1:0.0,2:2.9}
def route(a,b):
    fa,ax,ay=a;fb,bx,by=b
    if fa==fb:return [(x,y,ZF[fa]) for x,y in astar(fa,(ax,ay),(bx,by))]
    if fa==1:return [(x,y,0.0) for x,y in astar(1,(ax,ay),STAIR_DN)]+STAIR3D[1:-1]+[(x,y,2.9) for x,y in astar(2,STAIR_UP,(bx,by))]
    return [(x,y,2.9) for x,y in astar(2,(ax,ay),STAIR_UP)]+STAIR3D[::-1][1:-1]+[(x,y,0.0) for x,y in astar(1,STAIR_DN,(bx,by))]
def T(h):hh,mm=h.split(':');return int(hh)*3600+int(mm)*60
P=[
 dict(id='andres',name='Andrés',age=41,color='#7fa7d6',speed=1.05,role='Papá · trabaja desde casa en la oficina',
  plan=[('5:55','cama_padres'),('6:00','bano_princ'),('6:15','cama_sara'),('6:25','cocina'),('6:40','comedor'),('6:58','hall_acceso'),('7:08','cocina'),('7:30','bano_princ'),('7:50','closet_princ'),('8:00','oficina'),
        ('10:15','cocina'),('10:35','ropas'),('10:50','oficina'),('12:15','cocina'),('13:38','hall_acceso'),('13:50','comedor'),('14:30','oficina'),('16:30','patio'),('17:00','oficina'),
        ('18:00','cocina'),('19:15','comedor'),('19:50','bano_ninos'),('20:15','sala'),('21:00','estar'),('22:00','bano_princ'),('22:15','cama_padres')]),
 dict(id='laura',name='Laura',age=39,color='#e0a95c',speed=1.0,role='Mamá · trabaja fuera de casa y maneja',
  plan=[('5:40','cama_padres'),('5:45','bano_princ'),('6:05','closet_princ'),('6:15','cocina'),('6:35','comedor'),('6:55','hall_acceso'),('7:00','parqueadero'),('7:05','FUERA'),
        ('18:15','parqueadero'),('18:18','bano_social'),('18:30','estar'),('19:15','comedor'),('20:00','sala'),('20:10','cama_sara'),('20:30','sala'),('21:20','balcon'),('21:50','bano_princ'),('22:10','cama_padres')]),
 dict(id='sara',name='Sara',age=7,color='#e391a8',speed=1.15,role='Hija · estudia en jornada de la mañana',
  plan=[('6:15','cama_sara'),('6:25','bano_ninos'),('6:40','comedor'),('6:55','hall_acceso'),('7:00','parqueadero'),('7:05','FUERA'),
        ('13:35','calle'),('13:38','hall_acceso'),('13:50','comedor'),('15:30','patio'),('17:00','sala'),('18:00','cama_sara'),('19:15','comedor'),('19:50','bano_ninos'),('20:10','cama_sara')]),
 dict(id='tomas',name='Tomás',age=12,color='#7cc4a4',speed=1.2,role='Hijo · colegio hasta la tarde, fútbol en el patio',
  plan=[('6:00','cama_tomas'),('6:05','bano_ninos'),('6:25','cama_tomas'),('6:40','comedor'),('6:57','hall_acceso'),('7:00','parqueadero'),('7:05','FUERA'),
        ('15:25','calle'),('15:28','hall_acceso'),('15:35','cocina'),('15:55','cama_tomas'),('17:30','patio_post'),('18:15','bano_ninos'),('18:35','estar'),('19:15','comedor'),('20:00','sala'),('21:00','cama_tomas')]),
 dict(id='beatriz',name='Beatriz',age=74,color='#b99ad8',speed=0.45,role='Abuela · movilidad reducida, vive en el primer piso',
  plan=[('6:30','cama_beatriz'),('6:45','bano_beatriz'),('7:15','closet_beatriz'),('7:30','comedor'),('8:15','patio'),('10:15','cocina'),('10:40','estar'),('12:00','cocina'),
        ('13:50','comedor'),('14:30','cama_beatriz'),('16:00','patio'),('17:30','estar'),('19:15','comedor'),('20:00','bano_beatriz'),('20:20','cama_beatriz')]),
]
DESC={'andres':'Pasa la mayor parte del día en la oficina del segundo piso; baja a la cocina, a la zona de ropas y al patio en sus pausas.',
 'laura':'Sale a las 7:00 con los niños y vuelve a las 6:15 p. m.; las noches son de sala, cuento para Sara y un rato en el balcón.',
 'sara':'Colegio en la mañana; en la tarde almuerza, hace tareas en el comedor y juega en el patio central con la abuela.',
 'tomas':'Llega a las 3:30 p. m.; tareas y videojuegos en su cuarto, fútbol en el patio posterior y televisión con su papá.',
 'beatriz':'Todo su día ocurre en el primer piso: sol de la mañana en el patio, cocina, novela en el estar y siesta. Nunca usa la escalera.'}
T0,T1,DT=T('5:30'),T('23:00'),10
def spot(p,k):
    f,x,y=SP[k]
    if k=='comedor':ox,oy=SEAT[p];return (f,x+ox,y+oy)
    j={'andres':(0.25,0.1),'laura':(-0.25,0.15),'sara':(0.2,-0.2),'tomas':(-0.2,-0.2),'beatriz':(0.0,0.25)}[p]
    if k in('sala','estar','patio','cocina','hall_acceso','patio_post'):return (f,x+j[0]*2,y+j[1]*2)
    return (f,x,y)
out=[];stats={}
for p in P:
    pid=p['id'];plan=[(T(t),k) for t,k in p['plan']]
    first=spot(pid,plan[0][1])
    cur=first;curk=plan[0][1];away=False
    segs=[]  # (t_start, t_end, path pts[(x,y,z)], key_dest)
    timeline=[]  # list of (t, (x,y,z) or None)
    dist=0;stairs=0;keyT={}
    events=[]
    for i,(t,k) in enumerate(plan[1:] if True else []):
        pass
    t_prev=plan[0][0]
    state=[(T0,first,None)]
    for t,k in plan[1:]:
        if k=='FUERA':
            path=route(cur,SP['calle']);
            events.append((t,path,'FUERA'));away=True;continue
        if away:
            cur=SP['calle'];away=False
        dst=spot(pid,k);path=route(cur,dst);events.append((t,path,k));cur=dst
    # muestrear
    sm=[];walking=None;ei=0;posn=(first[1],first[2],ZF[first[0]]);hidden=False;lastk=plan[0][1]
    evq=sorted(events,key=lambda e:e[0])
    act=None
    for ts in range(T0,T1+1,DT):
        while ei<len(evq) and evq[ei][0]<=ts:
            t0,path,k=evq[ei];ei+=1
            L_=[0]
            for a,b in zip(path,path[1:]):L_.append(L_[-1]+math.dist(a,b))
            act=(t0,path,L_,k);hidden=False
            dist+=L_[-1];stairs+=1 if any(abs(a[2]-b[2])>0.1 for a,b in zip(path,path[1:])) else 0
        if act:
            t0,path,L_,k=act;s=(ts-t0)*p['speed']*(0.55 if False else 1)
            # en la escalera se va más lento
            if s>=L_[-1]:
                posn=path[-1];lastk=k;act=None
                if k=='FUERA':hidden=True
            else:
                i=max(j for j in range(len(L_)) if L_[j]<=s);a,b=path[i],path[min(i+1,len(path)-1)];u=(s-L_[i])/max(1e-6,L_[i+1]-L_[i]) if i+1<len(L_) else 0
                posn=tuple(a[q]+(b[q]-a[q])*u for q in range(3))
        sm.append(None if hidden else posn)
        if not hidden and act is None:keyT[lastk]=keyT.get(lastk,0)+DT
    flat=[]
    for q in sm:flat+= [-9999,-9999,-9999] if q is None else [round(q[0]*100),round(q[1]*100),round(q[2]*100)]
    mv=[[t0,[round(v,2) for pt in path for v in pt],k if k=='FUERA' else NAMES[k]] for t0,path,k in evq]
    top=sorted(((v,k) for k,v in keyT.items() if k not in('calle','parqueadero') ),reverse=True)[:4]
    stats[pid]=dict(dist=round(dist),stairs=stairs,top=[[NAMES[k],round(v/3600,1)] for v,k in top])
    out.append(dict(id=pid,name=p['name'],age=p['age'],color=p['color'],role=p['role'],desc=DESC[pid],sp=p['speed'],p0=[first[1],first[2],ZF[first[0]]],mv=mv,s=flat,st=stats[pid]))
    print(pid,stats[pid])
# encuentros: 3 o más personas a menos de 3 m en el mismo piso
n=(T1-T0)//DT+1;enc=[];cur=None
for i in range(n):
    pts=[(o['name'],o['s'][i*3:i*3+3]) for o in out if o['s'][i*3]!=-9999]
    best=[]
    for a,pa in pts:
        g=[b for b,pb in pts if abs(pa[2]-pb[2])<100 and math.hypot(pa[0]-pb[0],pa[1]-pb[1])<300]
        if len(g)>len(best):best=g
    if len(best)>=3:
        key=tuple(sorted(best))
        if cur and cur[2]==key and cur[1]==i-1:cur[1]=i
        else:
            if cur:enc.append(cur)
            cur=[i,i,key]
    elif cur:enc.append(cur);cur=None
if cur:enc.append(cur)
def hm(s):s=int(s);return f'{s//3600}:{(s%3600)//60:02d}'
E=[]
for a,b,key in enc:
    if (b-a+1)*DT<300:continue
    # espacio del encuentro: el de la primera persona
    o=[x for x in out if x['name']==key[0]][0];q=o['s'][a*3:a*3+3]
    E.append(dict(t=T0+a*DT,t1=T0+b*DT,who=list(key),x=q[0],y=q[1],z=q[2]))
print('encuentros',[(hm(e['t']),hm(e['t1']),e['who']) for e in E])
for o in out:del o['s']
json.dump(dict(t0=T0,t1=T1,dt=DT,people=out,meet=E),open('/home/claude/modelo3d/dia.json','w'),ensure_ascii=False,separators=(',',':'))
