"""Marca invisible y metadatos de autor.
  python3 marca.py marcar archivo1.jpg archivo2.webp ...   (reduce a <=1600 px y marca)
  python3 marca.py verificar archivo.jpg                    (muestra la marca escondida)"""
import sys, cv2, numpy as np
from PIL import Image
from imwatermark import WatermarkEncoder, WatermarkDecoder
MARCA = b'DRL-2026'  # David Rodriguez Levy, 2026
AUTOR = 'Arq. David Rodriguez Levy'
COPY = '(c) 2026 Arq. David Rodriguez Levy. Todos los derechos reservados. Casa Ospina Duarte.'
def marcar(p):
    im = Image.open(p)
    alfa = im.mode in ('RGBA', 'LA', 'P') and 'A' in im.convert('RGBA').getbands()
    im = im.convert('RGBA' if alfa else 'RGB')
    if max(im.size) > 1600:
        s = 1600 / max(im.size); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    a = im.getchannel('A') if alfa else None  # se conserva la transparencia (p. ej. img/frente.webp)
    im = im.convert('RGB')
    bgr = cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR)
    if min(bgr.shape[:2]) >= 256:
        enc = WatermarkEncoder(); enc.set_watermark('bytes', MARCA); bgr = enc.encode(bgr, 'dwtDctSvd')
    out = Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB))
    if a is not None: out.putalpha(a)
    ex = Image.Exif(); ex[0x013B] = AUTOR; ex[0x8298] = COPY; ex[0x010E] = COPY
    if p.lower().endswith('.webp'): out.save(p, 'WEBP', quality=86, alpha_quality=100, method=6, exif=ex)
    else: out.save(p, 'JPEG', quality=86, optimize=False, exif=ex)
def verificar(p):
    bgr = cv2.imread(p); dec = WatermarkDecoder('bytes', len(MARCA) * 8)
    m = dec.decode(bgr, 'dwtDctSvd'); ex = Image.open(p).getexif()
    ok = sum(8 - bin(a ^ b).count('1') for a, b in zip(m, MARCA)) / (len(MARCA) * 8)
    return f'marca {ok:.0%}', ex.get(0x8298)
if __name__ == '__main__':
    op, *fs = sys.argv[1:]
    for f in fs:
        if op == 'marcar': marcar(f)
        print(f, verificar(f))
