/* Edificio abstracto en nube de puntos 3D que gira sobre su eje — portada
   Todo ortogonal, con retícula; vista casi de frente (perspectiva suave a media altura). */
(function(){
const cv=document.getElementById('edificio');if(!cv)return;
const ctx=cv.getContext('2d');
let s=11;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;   // aleatorio con semilla: siempre el mismo edificio
const gauss=()=>{let u=0;for(let i=0;i<4;i++)u+=rnd();return u/2-1};
const noise=(x,y,z)=>.5+.5*Math.sin(x*.045+Math.sin(y*.031)*2)*Math.sin(y*.052+Math.sin(z*.04)*2)*Math.sin(z*.047+x*.02);
const P=[];   // x,y,z, nx,ny,nz, brillo (negativo = sin sombreado), tamaño

/* Cara con puntos manchados + retícula (pisos y montantes) */
function face(cx,cy,cz,ux,uy,uz,vx,vy,vz,nx,ny,nz,dens,amp,grid){
  const lu=Math.hypot(ux,uy,uz),lv=Math.hypot(vx,vy,vz),n=lu*lv*dens;
  for(let i=0;i<n;i++){
    const a=rnd()-.5,b=rnd()-.5,nz_=noise(cx+a*ux+b*vx,cy+a*uy+b*vy,cz+a*uz+b*vz);
    if(rnd()>.2+.8*nz_)continue;                               // textura manchada
    P.push([cx+a*ux+b*vx,cy+a*uy+b*vy,cz+a*uz+b*vz,nx,ny,nz,amp*(.5+.5*nz_)*.8,1]);
  }
  const line=(a0,b0,a1,b1,st,br)=>{const L=Math.hypot((a1-a0)*lu,(b1-b0)*lv),m=L/st;
    for(let i=0;i<=m;i++){if(rnd()>.88)continue;const t=i/m,a=a0+(a1-a0)*t,b=b0+(b1-b0)*t;
      P.push([cx+a*ux+b*vx,cy+a*uy+b*vy,cz+a*uz+b*vz,nx,ny,nz,br,1])}};
  line(-.5,-.5,.5,-.5,1.6,amp*1.5);line(-.5,.5,.5,.5,1.6,amp*1.5);line(-.5,-.5,-.5,.5,1.6,amp*1.5);line(.5,-.5,.5,.5,1.6,amp*1.5);
  if(!grid)return;
  const [gu,gv]=grid;                                           // separación de la retícula
  for(let k=1;k<lu/gu;k++){const a=k*gu/lu-.5;line(a,-.5,a,.5,3,amp*.6)}
  for(let k=1;k<lv/gv;k++){const b=k*gv/lv-.5;line(-.5,b,.5,b,3,amp*.75)}
}
function box(cx,cz,w,d,y0,h,dens,amp,grid){
  const cy=y0+h/2,hw=w/2,hd=d/2,g=grid&&[grid,grid*1.25],gt=grid&&[grid,grid];
  face(cx,cy,cz+hd, w,0,0, 0,h,0,  0,0,1, dens,amp,g); face(cx,cy,cz-hd, w,0,0, 0,h,0, 0,0,-1,dens,amp,g);
  face(cx+hw,cy,cz, 0,0,d, 0,h,0,  1,0,0, dens,amp,g); face(cx-hw,cy,cz, 0,0,d, 0,h,0, -1,0,0,dens,amp,g);
  face(cx,y0+h,cz,  w,0,0, 0,0,d,  0,1,0, dens,amp*1.1,gt); face(cx,y0,cz, w,0,0, 0,0,d, 0,-1,0,dens*.4,amp*.5,null);
}
function seg(x1,y1,z1,x2,y2,z2,step,amp){const n=Math.hypot(x2-x1,y2-y1,z2-z1)/step;
  for(let i=0;i<=n;i++){if(rnd()>.85)continue;const t=i/n;P.push([x1+(x2-x1)*t+gauss()*.5,y1+(y2-y1)*t+gauss()*.5,z1+(z2-z1)*t+gauss()*.5,0,0,0,-amp*(.6+rnd()*.4),1.4])}}
function wire(cx,cz,w,d,y0,h,step,amp,floors){const X=[cx-w/2,cx+w/2],Z=[cz-d/2,cz+d/2];
  for(const x of X)for(const z of Z)seg(x,y0,z,x,y0+h,z,step,amp);
  const ys=[y0,y0+h];if(floors)for(let y=y0+floors;y<y0+h-1;y+=floors)ys.push(y);
  ys.forEach((y,i)=>{const a=i<2?amp:amp*.45;for(const z of Z)seg(X[0],y,z,X[1],y,z,step,a);for(const x of X)seg(x,y,Z[0],x,y,Z[1],step,a)});
}

/* Volúmenes macizos: [x, z, ancho, fondo, base, altura, retícula] */
box(  0,  0,120,120,   0, 980,.05,1.2,34);   // torre principal
box( 70, 30, 60, 60, 300, 860,.05,1.0,30);   // torre delgada (sube hasta 1160)
box(  0,  0,260,200,   0, 140,.05,1.0,35);   // basamento
box(-60,-20,140,160, 140, 360,.05,1.1,36);   // bloque medio
box( 40, 10,170,150, 620, 220,.05,1.1,37);   // bloque alto
/* Losas: todas centradas y alineadas con los niveles de los volúmenes */
[[140,300,230],[500,320,240],[620,300,230],[840,260,200],[980,200,170]].forEach(([y,w,d])=>box(0,0,w,d,y-2,4,.12,.7,null));
/* Marcos de retícula (solo aristas) */
wire( 70, 30,100,100,700, 560,4,.4,70);     // marco de la torre delgada
/* Polvo muy tenue alrededor */
for(let i=0;i<2400;i++)P.push([gauss()*320,rnd()*1250,gauss()*320,0,0,0,-.3*rnd(),rnd()<.1?2:1]);

for(let i=P.length-1;i>=0;i--)if(P[i][6]>0&&rnd()<.5)P.splice(i,1);   // aligerar: menos puntos, más aire
const N=P.length;
const O=P.map(()=>[gauss()*500,gauss()*700+600,gauss()*500,rnd()*.7]);   // posiciones de partida dispersas
const J=P.map(()=>{const r=Math.pow(rnd(),1.1);return[gauss()*140*r,gauss()*110*r,gauss()*140*r,rnd()*6.283,rnd()<.07?2.2:(rnd()<.25?1.5:1)]}); // nube: desvío de cada punto
P.forEach((p,i)=>{if(J[i][4]>1)p[7]=J[i][4]});
const quiet=matchMedia('(prefers-reduced-motion:reduce)').matches;
let W,H,dpr,img,buf32,buf8,t0=null;
function size(){dpr=Math.min(devicePixelRatio||1,1.5);W=Math.round(cv.clientWidth*dpr);H=Math.round(cv.clientHeight*dpr);cv.width=W;cv.height=H;img=ctx.createImageData(W,H);buf8=img.data;buf32=new Uint32Array(buf8.buffer)}
const LX=-.6,LY=.35,LZ=.72;                     // luz
const CAM=600,F=6000;                           // cámara a media altura, perspectiva suave
function draw(now){
  if(t0===null)t0=now;const T=quiet?20:(now-t0)/1000;
  buf32.fill(0x00ffffff);
  const ang=-.5+T*.2,ca=Math.cos(ang),sa=Math.sin(ang);
  const k=H/1520,cx=W/2;
  for(let i=0;i<N;i++){
    const p=P[i],o=O[i];let e=Math.min(1,Math.max(0,(T-o[3])/2.6));e=1-Math.pow(1-e,3);
    const jj=J[i],br=.75+.25*Math.sin(T*.6+jj[3]);           // la nube respira
    const tx=p[0]+jj[0]*br,ty=p[1]+jj[1]*br,tz=p[2]+jj[2]*br;
    const x0=o[0]+(tx-o[0])*e,y0=o[1]+(ty-o[1])*e,z0=o[2]+(tz-o[2])*e;
    const x=x0*ca+z0*sa,z=-x0*sa+z0*ca;          // giro sobre el eje vertical
    const sc=F/(F-z),px=cx+x*sc*k,py=H-(130+CAM+(y0-CAM)*sc)*k;
    if(px<1||py<1||px>=W-1||py>=H-1)continue;
    let a;
    if(p[6]<0)a=-p[6];
    else{const nx=p[3]*ca+p[5]*sa,nz=-p[3]*sa+p[5]*ca,l=Math.max(0,nx*LX+p[4]*LY+nz*LZ);a=p[6]*(.35+.65*l)*.6}
    a*=e;const v=a*255|0,j=((py|0)*W+(px|0))*4+3;
    buf8[j]+=v;
    if(p[7]>1||dpr>1.2){buf8[j+4]+=v>>1;buf8[j+W*4]+=v>>1}
    if(p[7]>1.6){buf8[j+W*4+4]+=v>>1;buf8[j-4]+=v>>2;buf8[j-W*4]+=v>>2}
  }
  ctx.putImageData(img,0,0);
  if(!quiet&&!document.hidden)requestAnimationFrame(draw);
}
size();addEventListener('resize',size);requestAnimationFrame(draw);
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&!quiet)requestAnimationFrame(draw)});
})();
