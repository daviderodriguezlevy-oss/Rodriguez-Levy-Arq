# biblioteca: carga planos.json y crea lista de items movibles/escalables
import json
def load(path):
    d=json.load(open(path));G=d['glyphs'];items=[]
    def tw(t):return sum((G.get(c) or G.get('n') or {'a':.6})['a'] for c in t[5])*t[2]
    def add(pts,kind,cls,obj,tf):
        xs=[p[0] for p in pts];ys=[p[1] for p in pts]
        items.append(dict(bb=(min(xs),min(ys),max(xs),max(ys)),kind=kind,cls=cls,obj=obj,tf=tf))
    def flat(a,i0,step):
        def tf(f):
            for i in range(i0,len(a),step):a[i],a[i+1]=f(a[i],a[i+1])
        return tf
    for cls,v in d['segs'].items():
        for i in range(0,len(v),4):
            def tf(f,v=v,i=i):
                v[i],v[i+1]=f(v[i],v[i+1]);v[i+2],v[i+3]=f(v[i+2],v[i+3])
            add([(v[i],v[i+1]),(v[i+2],v[i+3])],'seg',cls,None,tf)
    for cls,v in d['circ'].items():
        for i in range(0,len(v),3):
            def tf(f,v=v,i=i,sc=None):
                x,y=f(v[i],v[i+1]);x2,_=f(v[i]+v[i+2],v[i+1]);v[i+2]=abs(x2-x);v[i],v[i+1]=x,y
            r=v[i+2];add([(v[i]-r,v[i+1]-r),(v[i]+r,v[i+1]+r)],'circ',cls,None,tf)
    for t in d['texts']:
        def tf(f,t=t):
            x,y=f(t[0],t[1]);x2,_=f(t[0]+1,t[1]);x1,_=f(t[0],t[1]);t[2]*=abs(x2-x1);t[0],t[1]=x,y
        w=tw(t);x0=t[0]-(w/2 if t[4]==1 else 0)
        pts=[(x0,t[1]),(x0+w,t[1]+t[2])] if abs(t[3])<0.01 else [(t[0]-t[2],t[1]-w/2),(t[0]+t[2],t[1]+w/2)]
        add(pts,'text',t[6],t,tf)
    for key in ('walls','cols'):
        for w in d[key]:
            def tf(f,w=w):
                for r in w:flat(r,0,2)(f)
            add([(r[i],r[i+1]) for r in w for i in range(0,len(r),2)],key,None,w,tf)
    if 'dots' in d and isinstance(d['dots'],dict):
        for cls,v in d['dots'].items():
            if isinstance(v,list) and v and isinstance(v[0],(int,float)):
                for i in range(0,len(v),2):
                    def tf(f,v=v,i=i):v[i],v[i+1]=f(v[i],v[i+1])
                    add([(v[i],v[i+1])],'dot',cls,None,tf)
    fx=d['fx']
    for e in fx['fp']:add([(e[1][i],e[1][i+1]) for i in range(0,len(e[1]),2)],'fp',None,e,flat(e[1],0,2))
    for e in fx['lamps']:
        def tf(f,e=e):e[0],e[1]=f(e[0],e[1])
        add([(e[0],e[1])],'lamp',None,e,tf)
    for e in fx['light']+fx['sky']:
        def tf(f,e=e):e[0],e[1]=f(e[0],e[1]);e[2],e[3]=f(e[2],e[3])
        add([(e[0],e[1]),(e[2],e[3])],'lt',None,e,tf)
    for e in fx['f3']:
        def tf(f,e=e):
            if e.get('ring'):flat(e['ring'],0,2)(f)
            for k in ('m','d','v'):flat(e[k],0,2)(f)
            flat(e['c'],0,4)(f)
        pts=[]
        if e.get('ring'):pts+=[(e['ring'][i],e['ring'][i+1]) for i in range(0,len(e['ring']),2)]
        for k in ('m','d','v'):pts+=[(e[k][i],e[k][i+1]) for i in range(0,len(e[k]),2)]
        if pts:add(pts,'f3',None,e,tf)
    for e in fx['fills']:
        def tf(f,e=e):
            for r in e[5]:flat(r,0,2)(f)
        add([(r[i],r[i+1]) for r in e[5] for i in range(0,len(r),2)],'fill',None,e,tf)
    for e in fx['sprites']+fx['spr3']:
        def tf(f,e=e):e[1],e[2]=f(e[1],e[2]);e[3],e[4]=f(e[3],e[4])
        add([(e[1],e[2]),(e[3],e[4])],'spr',None,e,tf)
    return d,items
def inside(it,x0,y0,x1,y1):
    b=it['bb'];return b[0]>=x0 and b[2]<=x1 and b[1]>=y0 and b[3]<=y1
