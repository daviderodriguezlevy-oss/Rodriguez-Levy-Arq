import json,math,numpy as np
P='/home/claude/planos3d/planos.json'
d=json.load(open(P));fx=d['fx']
inS=lambda x,y,x0,y0:x0<=x<=x0+50 and y0<=y<=y0+35
def seg(cls,*pts):
    v=d['segs'].setdefault(cls,[])
    for i in range(len(pts)-1):v+= [round(pts[i][0],3),round(pts[i][1],3),round(pts[i+1][0],3),round(pts[i+1][1],3)]
def txt(x,y,s,size=.13,al=0,cls='txtl'):d['texts'].append([round(x,3),round(y,3),size,0.0,al,s,cls])
def fill(col,al,order,ring,tex=None,sc=1.0):fx['fills'].append([col,al,order,tex,sc,[[round(v,3) for v in ring]]])
def circ(cls,x,y,r):d['circ'].setdefault(cls,[]).extend([round(x,3),round(y,3),r])
# ================= A-04 CORTES =================
X0=165
fx['fills']=[e for e in fx['fills'] if not inS(e[5][0][0],e[5][0][1],X0,0)]
v=d['segs'].get('smobd',[]);d['segs']['smobd']=[c for i in range(0,len(v),4) for c in v[i:i+4] if not inS(v[i],v[i+1],X0,0)]
for vg,xa,xb in ((20.9,173.58,193.96),(7.35,178.54,189.11)):
    a,b=xa-1.2,xb+1.2
    fill('#1b1a19',1.0,0.15,[a,vg-0.5,b,vg-0.5,b,vg,a,vg])
    x=a
    while x<b:
        x2=min(x+0.5,b);seg('vista',(x,vg-0.5),(x2,vg-0.0)) if x2-x>0.45 else None;x+=0.3
    seg('muro',(a,vg),(b,vg))
    txt(xa+(xb-xa)*0.8,vg+1.3,'ALTURA LIBRE 2,70 m',0.11,1,'cota')
# luz del patio en B-B
top,flo=14.7,7.36
for x1,w,dx,al in ((181.4,0.55,-0.9,0.17),(182.5,0.8,-0.9,0.14),(183.6,0.45,-0.9,0.12)):
    fill('#fff4e2',al,0.6,[x1,top,x1+w,top,x1+w+dx,flo,x1+dx,flo])
fill('#fff4e2',0.10,0.59,[180.95,flo,184.7,flo,184.7,flo+0.35,180.95,flo+0.35])
for t in d['texts']:
    if inS(t[0],t[1],165,0) and (t[5].startswith('CORTE ') or t[5]=='ESCALA 1:50'):t[1]-=0.45
# ================= A-02 CUBIERTA =================
X0=55;DX,DY=57.75,7.79
keep=[]
for e in fx['fills']:
    if not inS(e[5][0][0],e[5][0][1],X0,0):keep.append(e);continue
    if e[3] in ('roof_tiles','grass') or e[0]=='#24282c':continue
    c=e[0].lstrip('#');l=(int(c[0:2],16)*.3+int(c[2:4],16)*.59+int(c[4:6],16)*.11)/255
    if not e[3] and l<0.3:continue
    if e[3]:e[0]='#4a4846';e[1]=0.55
    else:g=int(40+l*60);e[0]='#%02x%02x%02x'%(g,g,g-2);e[1]=0.8
    keep.append(e)
fx['fills']=keep
d['texts']=[t for t in d['texts'] if not (inS(t[0],t[1],X0,0) and (t[5].startswith('TEJA DE BARRO') or t[5].startswith('POLICARBONATO')))]
# contexto tenue
v=d['segs'].get('cerr',[]);ctx=d['segs'].setdefault('ctx',[]);rest=[]
for i in range(0,len(v),4):
    (ctx if inS(v[i],v[i+1],X0,0) else rest).extend(v[i:i+4])
d['segs']['cerr']=rest
sp=[];
for e in fx['sprites']:
    if inS(e[1],e[2],X0,0) and e[0].startswith('tree_top'):
        cx,cy,r=(e[1]+e[3])/2,(e[2]+e[4])/2,(e[3]-e[1])/2*0.85
        circ('ctx',cx,cy,round(r,3));circ('ctx',cx,cy,0.06)
    else:sp.append(e)
fx['sprites']=sp
# aguas de la cubierta desde el modelo 3D
m=json.load(open('/home/claude/modelo3d/modelo.json'))
SUN=np.array([-0.55,0.62,0.56]);SUN/=np.linalg.norm(SUN)
planes={}
for c in m:
    if c['n'] not in ('Cubiertas','Cubierta zona de ropas'):continue
    t=np.array(c['t'],float).reshape(-1,3,3)
    for tri in t:
        n=np.cross(tri[1]-tri[0],tri[2]-tri[0]);a=np.linalg.norm(n)/2
        if a<1e-4:continue
        n=n/np.linalg.norm(n)
        if n[2]<0:n=-n
        if n[2]<0.5:continue
        top=tri[:,2].max()
        key=(c['n'],round(n[0],2),round(n[1],2))
        planes.setdefault(key,[]).append((tri,a,n))
for key,L in planes.items():
    # solo la cara superior de cada agua
    n=L[0][2];lam=float(np.clip(n@SUN,0,1))
    g=int(48+lam*150);col='#%02x%02x%02x'%(g,g,g-3)
    lc=key[0]=='Cubierta zona de ropas'
    for tr,a,_ in L:
        fill(col,0.4 if lc else 1.0,0.205,[tr[0][0]+DX,tr[0][1]+DY,tr[1][0]+DX,tr[1][1]+DY,tr[2][0]+DX,tr[2][1]+DY])
    A=sum(a for _,a,_ in L)
    if A<6:continue
    cx=sum(tr[:,0].mean()*a for tr,a,_ in L)/A+DX;cy=sum(tr[:,1].mean()*a for tr,a,_ in L)/A+DY
    if key[0]=='Cubiertas' and abs(n[0])>0.2:cx=(65.0 if n[0]<0 else 70.1)+DX-57.75+0*DX;cy=12.0+DY-7.79
    h=np.array([n[0],n[1]]);hn=np.linalg.norm(h)
    if hn<1e-3:continue
    u=h/hn;slope=round(hn/n[2]*100)
    p0=(cx-u[0]*0.9,cy-u[1]*0.9);p1=(cx+u[0]*0.9,cy+u[1]*0.9)
    seg('cubierta',p0,p1)
    for s in (1,-1):
        ang=math.atan2(u[1],u[0])+math.pi+s*0.45
        seg('cubierta',p1,(p1[0]+0.28*math.cos(ang),p1[1]+0.28*math.sin(ang)))
    txt(cx-u[1]*0.35-0.25,cy+u[0]*0.35-0.06,f'{slope} %',0.14,0,'txtl')
    print(key,round(A,1),slope,round(cx,1),round(cy,1))
# quitar flechas antiguas, mover el norte y bajar el título
N=[t for t in d['texts'] if t[5]=='N' and inS(t[0],t[1],X0,0)][0]
v=d['segs']['txtl'];nv=[];ndx,ndy=77.6-N[0],29.6-N[1]
for i in range(0,len(v),4):
    x1,y1,x2,y2=v[i:i+4]
    if inS(x1,y1,X0,0):
        if abs((x1+x2)/2-N[0])<3.5 and abs((y1+y2)/2-N[1])<3.5:nv+=[x1+ndx,y1+ndy,x2+ndx,y2+ndy]
        continue
    nv+=[x1,y1,x2,y2]
d['segs']['txtl']=nv;N[0]+=ndx;N[1]+=ndy
for t in d['texts']:
    if inS(t[0],t[1],X0,0) and t[5] in ('PLANTA DE CUBIERTAS Y LOCALIZACIÓN','ESCALA 1:50') and t[1]<4:t[1]-=0.95
# patio central en negro
fill('#000000',1.0,0.19,[64.62,15.15,68.46,15.15,68.46,18.88,64.62,18.88])
for t in d['texts']:
    if inS(t[0],t[1],X0,0) and t[5]=='PATIO CENTRAL (DESCUBIERTO)':t[5]='PATIO CENTRAL';t[2]=0.15;t[1]+=0.1
txt(66.54,16.75,'DESCUBIERTO',0.11,1,'txtl')
# bajantes
for k,(x,y) in enumerate([(63.0,28.6),(72.2,28.7),(72.3,23.9),(72.1,9.3),(62.8,20.5)]):
    circ('ll',x,y,0.13);txt(x+0.22,y+0.1,f'B-{k+1}',0.12,0,'txtl')
# escala gráfica bajo el título
bx,by=62.95,1.2
seg('cubierta',(bx,by),(bx+5,by))
for k,s in enumerate([0,1,2,5]):seg('cubierta',(bx+s,by),(bx+s,by+0.15));txt(bx+s,by+0.25,str(s),0.11,1,'txtl')
txt(bx+5.4,by-0.05,'m',0.11,0,'txtl')
for i in range(5):
    if i%2==0:fill('#bdbab5',1.0,0.3,[bx+i,by-0.08,bx+i+1,by-0.08,bx+i+1,by,bx+i,by])
# detalle de cubierta 1:10
S=5.0;a=math.atan(0.30);ca,sa=math.cos(a),math.sin(a);O=(76.6,14.2)
def Pt(u,w):return (O[0]+S*(u*ca-w*sa),O[1]+S*(u*sa+w*ca))
U1=1.25
def rect(u0,w0,u1,w1,cls='cubierta'):seg(cls,Pt(u0,w0),Pt(u1,w0),Pt(u1,w1),Pt(u0,w1),Pt(u0,w0))
rect(-0.04,0,U1,0.018)                      # tablero
fill('#8a8680',0.9,0.3,[*Pt(-0.04,0),*Pt(U1,0),*Pt(U1,0.018),*Pt(-0.04,0.018)])
seg('cubierta',Pt(-0.04,0.024),Pt(U1,0.024))  # manto
for uc in (0.28,1.08):                       # correas C 100x50
    seg('cubierta',Pt(uc+0.05,0),Pt(uc,0),Pt(uc,-0.10),Pt(uc+0.05,-0.10))
    seg('cubierta',Pt(uc+0.05,0),Pt(uc+0.05,-0.012));seg('cubierta',Pt(uc+0.05,-0.10),Pt(uc+0.05,-0.088))
pts=[];u=-0.06                               # teja de barro ondulada
while u<=U1:
    pts.append(Pt(u,0.06+0.035*math.sin((u+0.06)/0.16*math.pi*2)));u+=0.01
seg('cubierta',*pts)
seg('cubierta',Pt(-0.19,-0.14),Pt(-0.19,0.02),Pt(-0.06,0.02),Pt(-0.06,-0.14),Pt(-0.19,-0.14))  # canal
seg('cubierta',Pt(-0.04,0.018),Pt(-0.04,-0.12))   # tapa del alero
labs=[(Pt(0.6,0.08),'Teja de barro'),(Pt(0.75,0.024),'Manto asfáltico'),(Pt(0.9,0.009),'Tablero de madera 18 mm'),(Pt(1.08,-0.05),'Correa metálica PHR C 100 x 50 x 2,0 c/0,80'),(Pt(-0.125,-0.06),'Canal en lámina galvanizada cal. 24')]
LX=O[0]+7.0;ys=[O[1]+3.9-i*0.62 for i in range(5)]
for (p,s),yl in zip(labs,ys):
    seg('cota',p,(LX-0.25,yl),(LX-0.05,yl));circ('cota',p[0],p[1],0.035);txt(LX,yl-0.06,s,0.13,0,'txtl')
txt(O[0]+3.0,O[1]-1.6,'DETALLE DE CUBIERTA',0.22,1,'txtl');txt(O[0]+3.0,O[1]-1.95,'ESCALA 1:10',0.13,1,'txtl')
json.dump(d,open(P,'w'),separators=(',',':'))
print('ok')
