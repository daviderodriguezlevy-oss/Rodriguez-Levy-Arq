<script>
{
const ALBUMS=[
 {id:'exterior',t:'Exterior',d:'La casa vista desde la calle, desde arriba, desde el patio trasero y desde el balcón del segundo piso.',imgs:[
  {f:'fachada',t:'Fachada principal al atardecer'},
  {f:'exterior_aerea',t:'Vista aérea desde la calle'},
  {f:'exterior_trasera',t:'Fachada posterior al atardecer'},
  {f:'exterior_balcon',t:'Balcón del segundo piso'}]},
 {id:'social-piso-1',t:'Zonas sociales · Piso 1',d:'Patio central, sala, comedor, cocina, zona de ropas, hall y baño social: el primer piso abierto alrededor del patio.',imgs:[
  {f:'zs06',t:'Comedor y sala hacia el patio'},
  {f:'zs01',t:'Patio central acristalado'},
  {f:'zs14',t:'Tarde de cartas en el patio central'},
  {f:'zs03',t:'Sala abierta a la cocina y el comedor'},
  {f:'zs12',t:'Tareas en el comedor, con la cocina y la sala a la vista'},
  {f:'zs13',t:'Cocina con isla hacia el jardín'},
  {f:'zs05',t:'Comedor en la noche'},
  {f:'zs10',t:'Hall hacia el patio'},
  {f:'zs11',t:'Baño social'},
  {f:'zs15',t:'Zona de ropas con luz cenital'},
  {f:'zs16',t:'Zona de ropas y salida al jardín'}]},
 {id:'social-piso-2',t:'Zonas sociales · Piso 2',d:'La escalera, el hall, los pasillos alrededor del vacío del patio y el balcón del segundo piso.',imgs:[
  {f:'zp02',t:'Vacío del patio y pasillo acristalado'},
  {f:'zp01',t:'Llegada de la escalera al segundo piso'},
  {f:'zp03',t:'Hall del segundo piso sobre el vacío'},
  {f:'zp04',t:'Pasillo hacia las habitaciones de los niños'},
  {f:'exterior_balcon',t:'Balcón del segundo piso'}]},
 {id:'habitaciones-secundarias',t:'Habitaciones secundarias',d:'Las habitaciones de la familia fuera de la principal, en el primer y el segundo piso, y la oficina.',sub:[
  {id:'piso-1',t:'Habitación · Piso 1',d:'La habitación del primer piso, con baño privado y vestier.',imgs:[
   {f:'hs1_01',t:'Habitación del primer piso'},
   {f:'hs1_02',t:'Habitación con baño privado'},
   {f:'hs1_03',t:'Lavamanos y vestier'},
   {f:'hs1_04',t:'Baño privado'}]},
  {id:'piso-2',t:'Habitaciones · Piso 2',d:'Las habitaciones de Tomás y Sara y el baño de los niños, en el segundo piso.',imgs:[
   {f:'hs2_01',t:'Habitación de Tomás'},
   {f:'hs2_02',t:'Tomás: escritorio y cama'},
   {f:'hs2_03',t:'Habitación de Sara'},
   {f:'hs2_04',t:'Sara: tocador y cama'},
   {f:'hs2_05',t:'Baño de los niños'}]},
  {id:'oficina-piso-2',t:'Oficina · Piso 2',d:'La oficina del segundo piso, con escritorio en L y biblioteca.',imgs:[
   {f:'of2_01',t:'Oficina con escritorio en L'},
   {f:'of2_02',t:'Biblioteca de la oficina'}]}]},
 {id:'habitacion-principal',t:'Habitación principal',d:'La habitación principal del segundo piso, con su vestier y el baño con lavamanos doble.',imgs:[
  {f:'hp_01',t:'Habitación principal'},
  {f:'hp_02',t:'Cama y mesas de noche'},
  {f:'hp_03',t:'Zona de TV y acceso al vestier'},
  {f:'hp_04',t:'Vestier y baño principal'},
  {f:'hp_05',t:'Baño principal con lavamanos doble'}]}];
{const seen=new Set(),all=[];const walk=a=>a.sub?a.sub.forEach(walk):a.imgs.forEach(i=>{if(!seen.has(i.f)){seen.add(i.f);all.push(i)}});ALBUMS.forEach(walk);
 ALBUMS.push({id:'todas',t:'Todas las imágenes',d:'Todas las fotos del proyecto en un solo lugar, del exterior a la habitación principal.',imgs:all})}
const PLANS=[{h:'planos-arquitectonicos',t:'Arquitectónicos',n:'4 láminas',d:'Plantas, cubiertas, fachadas y cortes',img:'img/planos_arq.jpg?v=202612120005',u:'planos/index.html?v=202612120005#arq'},
 {h:'planos-estructurales',t:'Estructurales',n:'3 láminas',d:'Cimentación, entrepiso y cubierta',img:'img/planos_est.jpg?v=202612120005',u:'planos/index.html?v=202612120005#est'},
 {h:'planos-redes',t:'Redes',n:'4 láminas',d:'Hidráulica, sanitaria, eléctrica y gas',img:'img/planos_red.jpg?v=202612120005',u:'planos/index.html?v=202612120005#red'}];
const MODS=[{h:'modelos-casa',t:'Casa completa',n:'Maqueta y simulación',d:'Acrílico esmerilado y un día de la familia',img:'img/mod_casa.jpg?v=202612120005',u:'modelo/index.html?v=202612120005'},
 {h:'modelos-estructura',t:'Estructura',n:'Sin pilotes',d:'Zapatas, columnas, vigas y cubierta',img:'img/mod_estr.jpg?v=202612120005',u:'estructura/index.html?v=202612120005'},
 {h:'modelos-redes',t:'Redes',n:'6 sistemas',d:'Agua, desagües, electricidad y gas',img:'img/mod_redes.jpg?v=202612120005',u:'redes/index.html?v=202612120005'}];
const esc=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const flat=a=>a.sub?a.sub.flatMap(flat):a.imgs;
const nF=n=>n===1?'1 foto':n+' fotos';
const NODES={};(function idx(list,pre,parent){list.forEach(a=>{const h=pre+'-'+a.id;NODES[h]={a,parent,h};if(a.sub)idx(a.sub,h,NODES[h])})})(ALBUMS,'imagenes',null);
const card=(h,img,t,m,alt,cta)=>`<a class="it" href="#${esc(h)}"><div class="im" data-cta="${esc(cta)}"><img class="ph" src="${esc(img)}" alt="${esc(alt||'')}" loading="lazy"></div><div class="c"><span>${esc(t)}</span><span class="lbl">${esc(m)}</span></div><span class="cta lbl">${esc(cta)} →</span></a>`;
const albCard=(a,h)=>{const im=flat(a);return card(h,'img/'+im[0].f+'.jpg',a.t,a.sub?`${a.sub.length} álbumes · ${nF(im.length)}`:nF(im.length),im[0].t,a.sub?'Ver álbumes':'Ver álbum')};
document.getElementById('gAlb').innerHTML=ALBUMS.map(a=>albCard(a,'imagenes-'+a.id)).join('');
document.getElementById('gPl').innerHTML=PLANS.map(p=>card(p.h,p.img,p.t,p.n,p.d,'Ver planos')).join('');
document.getElementById('gMo').innerHTML=MODS.map(p=>card(p.h,p.img,p.t,p.n,p.d,'Abrir modelo')).join('');
// barra superior
const top=document.getElementById('top');const onS=()=>top.classList.toggle('solid',scrollY>window.innerHeight*.6);addEventListener('scroll',onS,{passive:true});onS();
// capa a pantalla completa
const ov=document.getElementById('ov'),ovB=document.getElementById('ovB'),ovT=document.getElementById('ovT'),ovN=document.getElementById('ovN');let back='',curAlb=null,frame=null;
function openOv(t,n,b){ovT.textContent=t;ovN.textContent=n;back=b;ov.classList.add('on');document.body.style.overflow='hidden'}
function closeOv(){ov.classList.remove('on');document.body.style.overflow='';curAlb=null}
document.getElementById('ovX').addEventListener('click',()=>{location.hash=back});
function viewer(p,sec){if(!frame){frame=document.createElement('iframe');frame.title='Visor'}
  ovB.innerHTML='';ovB.style.overflow='hidden';ovB.appendChild(frame);if(frame.getAttribute('src')!==p.u)frame.setAttribute('src',p.u);openOv(p.t,p.d,sec)}
function album(n){const a=n.a;ovB.style.overflow='';ovB.scrollTop=0;
  const bk=n.parent?n.parent.h:'imagenes';
  if(a.sub){curAlb=null;ovB.innerHTML=`<div class="alb"><div class="head"><div><span class="lbl">01 — Imágenes</span><h2>${esc(a.t)}</h2></div><p>${esc(a.d)}</p></div><div class="grid">${a.sub.map(s=>albCard(s,n.h+'-'+s.id)).join('')}</div></div>`;openOv(a.t,`${a.sub.length} álbumes`,bk);return}
  curAlb=a;ovB.innerHTML=`<div class="alb"><div class="head"><div><span class="lbl">01 — Imágenes</span><h2>${esc(a.t)}</h2></div><p>${esc(a.d)}</p></div><div class="mos">${a.imgs.map((i,k)=>`<figure style="margin:0" class="${k===0?'big':''}"><button data-k="${k}" aria-label="Ampliar: ${esc(i.t)}"><img class="ph" src="img/${esc(i.f)}${k===0?'':'_t'}.jpg" alt="${esc(i.t)}" loading="lazy"></button><figcaption>${esc(i.t)}</figcaption></figure>`).join('')}</div></div>`;
  ovB.querySelectorAll('.mos button').forEach(b=>b.addEventListener('click',()=>openLb(+b.dataset.k)));openOv(a.t,nF(a.imgs.length),bk)}
// visor de fotos
const lb=document.getElementById('lb'),track=document.getElementById('track');let lbI=0;
function openLb(k){track.innerHTML=curAlb.imgs.map(i=>`<figure><img class="ph" src="img/${esc(i.f)}.jpg" alt="${esc(i.t)}"></figure>`).join('');lb.classList.add('on');requestAnimationFrame(()=>{track.scrollLeft=k*track.clientWidth;upd(k)});document.getElementById('lbClose').focus()}
function upd(k){lbI=k;document.getElementById('lbCount').textContent=String(k+1).padStart(2,'0')+' / '+String(curAlb.imgs.length).padStart(2,'0');document.getElementById('lbCap').textContent=curAlb.imgs[k].t}
function goLb(d){const n=curAlb.imgs.length,k=(lbI+d+n)%n;track.scrollTo({left:k*track.clientWidth,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});upd(k)}
track.addEventListener('scroll',()=>{const k=Math.round(track.scrollLeft/Math.max(1,track.clientWidth));if(k!==lbI&&curAlb&&k<curAlb.imgs.length)upd(k)},{passive:true});
document.getElementById('lbPrev').addEventListener('click',()=>goLb(-1));document.getElementById('lbNext').addEventListener('click',()=>goLb(1));
document.getElementById('lbClose').addEventListener('click',()=>lb.classList.remove('on'));
addEventListener('keydown',e=>{if(lb.classList.contains('on')){if(e.key==='Escape')lb.classList.remove('on');if(e.key==='ArrowRight')goLb(1);if(e.key==='ArrowLeft')goLb(-1);return}
  if(ov.classList.contains('on')&&e.key==='Escape')location.hash=back});
// rutas
function route(){const h=decodeURIComponent(location.hash.slice(1));
  if(NODES[h])return album(NODES[h]);
  const p=PLANS.find(x=>x.h===h);if(p)return viewer(p,'planos');
  const m=MODS.find(x=>x.h===h);if(m)return viewer(m,'modelos');
  lb.classList.remove('on');closeOv()}
addEventListener('hashchange',route);route();
// video tutorial: solo aparece si el archivo existe
(function(){const SRC='img/tutorial.mp4?v=1',btn=document.getElementById('tutBtn'),ov=document.getElementById('vid'),v=document.getElementById('vidV'),toast=document.getElementById('tutToast');
  const seen=()=>{try{return localStorage.getItem('tutVisto')==='1'}catch(e){return false}},mark=()=>{try{localStorage.setItem('tutVisto','1')}catch(e){}};
  const hideToast=()=>{toast.classList.remove('on');setTimeout(()=>{toast.hidden=true},500)};
  const open=()=>{mark();hideToast();if(!v.getAttribute('src'))v.src=SRC;ov.classList.add('on');document.body.style.overflow='hidden';const pr=v.play();if(pr&&pr.catch)pr.catch(()=>{})};
  const close=()=>{v.pause();ov.classList.remove('on');document.body.style.overflow=''};
  btn.addEventListener('click',open);document.getElementById('ttGo').addEventListener('click',open);document.getElementById('ttImg').addEventListener('click',open);
  document.getElementById('ttNo').addEventListener('click',()=>{mark();hideToast()});
  document.getElementById('vidX').addEventListener('click',close);ov.addEventListener('click',e=>{if(e.target===ov)close()});
  addEventListener('keydown',e=>{if(e.key==='Escape'&&ov.classList.contains('on'))close()});
  fetch(SRC,{method:'HEAD'}).then(r=>{if(!r.ok)return;btn.hidden=false;
    if(!seen()&&!location.hash)setTimeout(()=>{toast.hidden=false;requestAnimationFrame(()=>toast.classList.add('on'))},2200)}).catch(()=>{});
})();
}
</script>
</body>
</html>
