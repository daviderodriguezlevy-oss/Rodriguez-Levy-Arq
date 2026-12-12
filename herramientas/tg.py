import re
CSS='''<style id="sw2">
input[type=checkbox]{-webkit-appearance:none;appearance:none;flex:none;width:34px;height:20px;margin:0;border-radius:999px;background:rgba(243,236,228,.13);position:relative;cursor:pointer;transition:background .2s;accent-color:auto}
input[type=checkbox]::after{content:"";position:absolute;left:3px;top:3px;width:14px;height:14px;border-radius:50%;background:#7d746b;transition:transform .22s cubic-bezier(.3,.7,.3,1),background .2s}
input[type=checkbox]:checked{background:#e9e1d6}
input[type=checkbox]:checked::after{transform:translateX(14px);background:#151311}
input[type=checkbox]:focus-visible{outline:2px solid #e9e1d6;outline-offset:2px}
.lay,.net,.chk{display:flex!important;align-items:center;gap:14px;padding:11px 2px!important;margin:0!important;border-radius:0!important;border-bottom:1px solid rgba(243,236,228,.07);background:none!important;cursor:pointer;user-select:none}
.chk{flex-direction:row-reverse;justify-content:space-between;font-size:14.5px;color:#f3ece4}
.lay:focus-within,.net:focus-within{outline:none!important}
.tx,.net>div{flex:1;min-width:0;display:block}
.tx b,.net>div>b{display:block;font-size:14.5px!important;font-weight:400!important;color:#f3ece4;transition:color .2s}
.ds,.net>div>span{display:block;font-size:12px!important;color:#8a8076!important;line-height:1.35!important;margin-top:2px}
.lay.off,.net.off{opacity:1!important}.lay.off b,.net.off b{color:#7d746b}
.lay>.sw{display:none}
.net>.sw{width:8px!important;height:8px!important;border-radius:50%!important;margin:0!important;flex:none}
.dot{display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:9px;vertical-align:1px}
details.more{margin-top:14px}details.more summary{list-style:none;cursor:pointer;font-size:12.5px;color:#9b9086;padding:8px 0;letter-spacing:.02em}
details.more summary::-webkit-details-marker{display:none}details.more summary::before{content:"+";display:inline-block;width:16px;color:#b8b1a7}
details.more[open] summary::before{content:"−"}
</style>
'''
def add_css(s):
    s=re.sub(r'<style id="sw2">.*?</style>\n','',s,flags=re.S)
    i=s.rfind('</style>')+len('</style>\n');return s[:i]+CSS+s[i:]
# modelo
p='modelo3d/index.html';s=open(p).read()
D={'mu':'Acrílico esmerilado, primer y segundo piso','fa':'Ladrillo, madera y remates exteriores','lo':'Pisos, entrepiso y terrazas','cu':'Teja y cubierta de la zona de ropas','ve':'Vidrio y marcos, con el ventanal del patio','es':'Escaleras, extractor y aparatos','ce':'Reja y muro del antejardín','mo':'Muebles y la familia a escala','re':'Agua, desagües, gas y electricidad iluminados'}
for k,d in D.items():
    a="{k:'%s',t:"%k;assert s.count(a)==1,k;s=s.replace(a,"{k:'%s',d:'%s',t:"%(k,d))
a="<i class=\"sw\" style=\"background:${l.red?'linear-gradient(90deg,#3d6dff,#ff3b4e,#ff6a1a,#2bff9a,#ffe14a,#c77dff)':l.c}\"></i><b>${l.t}</b>"
assert a in s;s=s.replace(a,'<span class="tx"><b>${l.t}</b><span class="ds">${l.d}</span></span>')
open(p,'w').write(add_css(s))
# redes
p='redes3d/index.html';s=open(p).read();open(p,'w').write(add_css(s))
# planos
p='planos3d/index.html';s=open(p).read()
PD={'relieve':('Muros y columnas en relieve','Levanta muros y columnas sobre la lámina'),'mob':('Mobiliario y vegetación','Muebles, árboles y jardín'),'piso':('Materiales y texturas','Madera, cerámica, pasto y teja'),'luz':('Luz y sombras','Sol, sombras y lámparas'),'redes':('Redes en color','Agua, desagües, gas y electricidad'),'cota':('Cotas','Medidas en metros'),'txt':('Textos','Nombres de espacios y notas'),'rotulo':('Marco y rótulo','Margen y cuadro de datos de la lámina')}
for k,(t,d) in PD.items():
    a='<input type="checkbox" data-l="%s" checked> %s</label>'%(k,t);assert a in s,k
    s=s.replace(a,'<input type="checkbox" data-l="%s" checked><span class="tx"><b>%s</b><span class="ds">%s</span></span></label>'%(k,t,d))
open(p,'w').write(add_css(s))
# estructura
p='estr3d/index.html';s=open(p).read()
ED={'zap':'Base de cada columna, a −1,10 m','solado':'Capa de limpieza bajo las zapatas','dado':'Unen la zapata con la columna','vc':'Amarran las zapatas entre sí','contrapiso':'Piso del primer nivel','vc2':'Cimentación de la zona de ropas','contrapiso2':'Piso de la zona de ropas','col':'Bajan las cargas a la cimentación','col2':'Confinan los muros de la zona de ropas','ve':'Sostienen la losa del segundo piso','vb':'Bordean el hueco de la escalera','losa':'Piso del segundo nivel, 20 cm','escalera_p':'Losa en U entre los dos pisos','escalera':'Cambios de nivel del segundo piso','va':'Coronan los muros y siguen la pendiente','vcu':'La línea más alta del techo','correa':'Perfiles metálicos bajo la teja','va2':'Coronan los muros de la zona de ropas','pa1':'Aluminio y policarbonato','teja':'Teja de barro, se ve transparente','muros':'Muros divisorios, como referencia'}
for k,d in ED.items():
    a=" {k:'%s',t:"%k;assert s.count(a)==1,k;s=s.replace(a," {k:'%s',d:'%s',t:"%(k,d))
i=s.index("box.innerHTML=T.map(");j=s.index("\n",s.index("box.querySelectorAll('.lay').forEach(el=>{const i=el.querySelector('input')"))
s=s[:i]+r"""const MORE=['solado','contrapiso2','vc2','col2','va2','pa1','escalera','muros'];
const row=l=>`<div class="lay${l.off?' off':''}" data-k="${l.k}"><span class="tx" role="button" tabindex="0" title="Resaltar en el modelo"><b><i class="dot" style="background:${l.c}"></i>${l.t}</b><span class="ds">${l.d}</span></span><input type="checkbox"${l.off?'':' checked'} aria-label="Mostrar ${l.t}"></div>`;
box.innerHTML=T.filter(l=>!MORE.includes(l.k)).map(l=>{const h=l.lv!==last?`<h2>${sect[l.lv]}</h2>`:'';last=l.lv;return h+row(l)}).join('')+`<details class="more"><summary>Más capas · zona de ropas y detalles</summary>${T.filter(l=>MORE.includes(l.k)).map(row).join('')}</details>`;
box.querySelectorAll('.lay').forEach(el=>{const i=el.querySelector('input'),def=T.find(t=>t.k===el.dataset.k);i.addEventListener('change',()=>{if(G[el.dataset.k])G[el.dataset.k].visible=i.checked;el.classList.toggle('off',!i.checked);if(!i.checked&&sel===def)setSel(null)});
  const tx=el.querySelector('.tx');const go2=()=>{if(def.k==='teja'||def.k==='muros'){i.click();return}setSel(sel===def?null:def)};tx.addEventListener('click',go2);tx.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();go2()}})});"""+s[j:]
s=s.replace('Toca o haz clic en un elemento para resaltar','Toca un elemento en el modelo, o su nombre en la lista, para resaltar')
open(p,'w').write(add_css(s))
print('ok')
