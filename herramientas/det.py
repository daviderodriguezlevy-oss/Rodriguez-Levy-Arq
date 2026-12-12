import sys,json;sys.path.insert(0,'/home/claude')
from items import load
src,dst=sys.argv[1],sys.argv[2]
d,items=load(src);S={s['code']:s for s in d['sheets']}
def sel(X,Y,x0,y0,x1,y1,excl=('rotulo',)):
    return [it for it in items if X+x0<=it['bb'][0] and it['bb'][2]<=X+x1 and Y+y0<=it['bb'][1] and it['bb'][3]<=Y+y1 and it['cls'] not in excl]
def bbox(g):return (min(i['bb'][0] for i in g),min(i['bb'][1] for i in g),max(i['bb'][2] for i in g),max(i['bb'][3] for i in g))
def xform(g,k,ox,oy,nx,ny,tk=None):
    # escala k alrededor de (ox,oy) y lleva ese punto a (nx,ny); texto escala tk
    tk=tk or k
    for it in g:
        if it['kind']=='text':
            t=it['obj'];t[0]=nx+(t[0]-ox)*k;t[1]=ny+(t[1]-oy)*k;t[2]*=tk
        else:it['tf'](lambda x,y:(nx+(x-ox)*k,ny+(y-oy)*k))
def stack(code,k=2.0,tk=1.45,gap=1.5):
    s=S[code];X,Y=s['x0'],s['y0']
    allg=sel(X,Y,20,0.6,37.4,14.2)
    title=[i for i in allg if i['kind']=='text' and 'DETALLES' in i['obj'][5]]
    rest=[i for i in allg if i not in title]
    rest.sort(key=lambda i:i['bb'][0]);groups=[];cur=[];r=-1e9
    for it in rest:
        if cur and it['bb'][0]>r+0.8:groups.append(cur);cur=[];r=-1e9
        cur.append(it);r=max(r,it['bb'][2])
    groups.append(cur)
    # espacio libre: entre el dibujo principal y la columna de notas
    plan=[i for i in items if X<i['bb'][0] and i['bb'][2]<X+20 and Y<i['bb'][1] and i['bb'][3]<Y+35 and i['cls']!='rotulo']
    cx=(max(i['bb'][2] for i in plan)+X+37.4)/2
    bbs=[bbox(g) for g in groups];hs=[(b[3]-b[1])*k for b in bbs]
    th=0.22*tk+0.9
    total=sum(hs)+gap*(len(groups)-1)+th
    top=Y+(11+34)/2+total/2  # centrado verticalmente sobre el rótulo
    t=title[0]['obj'];t[2]=0.24;t[4]=1;w=None
    # centrar título: alineación centrada
    t[0]=cx;t[1]=top-0.24
    y=top-th
    for g,b,h in zip(groups,bbs,hs):
        ox=(b[0]+b[2])/2;oy=b[3]
        xform(g,k,ox,oy,cx,y,tk);y-=h+gap
    print(code,'grupos',len(groups),'cx',round(cx-X,2),'top',round(top-Y,2),'bottom',round(y+gap-Y,2))
stack('E-01');stack('E-02',k=2.8,tk=1.6)
# A-02
s=S['A-02'];X,Y=s['x0'],s['y0']
na=sel(X,Y,19.8,29.3,23.5,32.5,excl=('rotulo','ctx'))
print('norte',len(na),[(i['kind'],i['cls']) for i in na])
b=bbox(na);xform(na,1,b[0],(b[1]+b[3])/2,X+27.4,Y+26.0)
de=sel(X,Y,20.3,12.2,35,20.5,excl=('rotulo','ctx'))
print('detalle',len(de),[round(v-o,2) for v,o in zip(bbox(de),(X,Y,X,Y))])
b=bbox(de);xform(de,1,b[0],(b[1]+b[3])/2,X+27.0,Y+15.0)
json.dump(d,open(dst,'w'),separators=(',',':'))
