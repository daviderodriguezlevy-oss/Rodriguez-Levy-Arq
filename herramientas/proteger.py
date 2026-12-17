"""Cifra los datos de los visores. Uso:
  python3 proteger.py cifrar  entrada.json salida.txt [decimales]
  python3 proteger.py descifrar entrada.txt salida.json
El navegador los descifra con la funcion LD() de cada visor (misma clave)."""
import sys, json, gzip, base64
K = 0x4C657679  # 'Levy'
def ks(n):
    s = (0x9E3779B9 ^ K) & 0xFFFFFFFF
    out = bytearray(n)
    def i32(x):
        x &= 0xFFFFFFFF
        return x - (1 << 32) if x & 0x80000000 else x
    s = i32(s)
    for i in range(n):
        s = i32(s ^ (s << 13)); s = i32(s ^ ((s & 0xFFFFFFFF) >> 17)); s = i32(s ^ (s << 5))
        out[i] = s & 255
    return out
def xor(b):
    k = ks(len(b)); return bytes(x ^ y for x, y in zip(b, k))
def rnd(o, d):
    if isinstance(o, float): return round(o, d)
    if isinstance(o, list): return [rnd(v, d) for v in o]
    if isinstance(o, dict): return {k: rnd(v, d) for k, v in o.items()}
    return o
if __name__ == '__main__':
    op, a, b = sys.argv[1:4]
    if op == 'cifrar':
        d = json.load(open(a));
        if len(sys.argv) > 4: d = rnd(d, int(sys.argv[4]))
        raw = gzip.compress(json.dumps(d, separators=(',', ':'), ensure_ascii=False).encode(), 9)
        open(b, 'w').write(base64.b64encode(xor(raw)).decode())
    else:
        raw = xor(base64.b64decode(open(a).read()))
        open(b, 'w').write(gzip.decompress(raw).decode())
