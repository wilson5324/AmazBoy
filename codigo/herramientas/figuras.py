"""Las otras imagenes que se pueden elegir. Personaje original: un motero con bigote y gafas de aviador."""
import math
from PIL import Image, ImageDraw
from moto import K, ANCHO, ALTO, VERDE, MEDIO, TENUE, NEGRO
SUELO, PANTALON = 163.5, (44, 118, 42)

def curva(p, cerrada=True, n=14):
    """Curva suave que pasa por todos los puntos."""
    m = len(p); g = (lambda i: p[i % m]) if cerrada else (lambda i: p[max(0, min(m-1, i))]); o = []
    for i in range(m if cerrada else m-1):
        a, b, c, d = (g(i+j) for j in (-1, 0, 1, 2))
        for k in range(n):
            t = k/n; o.append(tuple(.5*(2*b[z] + (c[z]-a[z])*t + (2*a[z]-5*b[z]+4*c[z]-d[z])*t*t + (3*b[z]-a[z]-3*c[z]+d[z])*t**3) for z in (0, 1)))
    return o if cerrada else o + [p[-1]]

class Tinta:
    def __init__(s): s.im = Image.new('RGBA', (ANCHO*K, ALTO*K)); s.d = ImageDraw.Draw(s.im)
    def linea(s, p, w, c):
        q = [(x*K, y*K) for x, y in p]; r = w*K/2; s.d.line(q, fill=c, width=max(1, round(w*K)), joint='curve')
        for x, y in q: s.d.ellipse((x-r, y-r, x+r, y+r), fill=c)
    def trazo(s, p, w, c): s.linea(curva(p, False), w, c)
    def tubo(s, p, w, c, borde=2): s.trazo(p, w + borde*2, NEGRO); s.trazo(p, w, c)
    def masa(s, p, c, w=2, suave=True):
        q = curva(p) if suave else p; s.linea(q + q[:1], w*2, NEGRO); s.d.polygon([(x*K, y*K) for x, y in q], fill=c)
    def ovalo(s, x, y, rx, ry, c, w=2):
        if w: s.d.ellipse(((x-rx-w)*K, (y-ry-w)*K, (x+rx+w)*K, (y+ry+w)*K), fill=NEGRO)
        s.d.ellipse(((x-rx)*K, (y-ry)*K, (x+rx)*K, (y+ry)*K), fill=c)
    def fin(s, escala=1):
        w, h = round(ANCHO*escala), round(ALTO*escala); o = Image.new('RGBA', (ANCHO, ALTO)); o.paste(s.im.resize((w, h), Image.LANCZOS), ((ANCHO-w)//2, ALTO-h)); return o

def suelo(t): t.d.rectangle((6*K, SUELO*K, (ANCHO-6)*K, (SUELO+1.5)*K), fill=VERDE)

def cabeza(t, x, y, puestas):
    """puestas: las gafas en los ojos, para conducir; si no, sobre el casco."""
    p = lambda *l: [(x+a, y+b) for a, b in l]
    t.ovalo(x, y+4, 24, 24, VERDE)
    t.masa(p((-27, 8), (-30, -8), (-22, -27), (0, -36), (22, -27), (30, -8), (27, 8), (21, 6), (19, -7), (0, -11), (-19, -7), (-21, 6)), MEDIO)
    t.trazo(p((-4, -34), (-5, -14)), 3, VERDE); t.trazo(p((4, -34), (5, -14)), 3, VERDE)                       # franjas del casco
    gy = 1 if puestas else -17
    t.trazo(p((-28, gy-2), (0, gy-4), (28, gy-2)), 6, NEGRO)
    for s in (-1, 1):
        t.ovalo(x+s*11, y+gy, 10, 8, TENUE if puestas else MEDIO, 1.5); t.ovalo(x+s*11, y+gy, 8, 6, NEGRO if puestas else VERDE, 0)
        t.linea(p((s*11-4, gy+2), (s*11+1, gy-4)), 1.8, VERDE if puestas else NEGRO)
    if not puestas:
        for s in (-1, 1):
            t.ovalo(x+s*9, y+1, 3, 4.8, NEGRO, 0); t.ovalo(x+s*9+1, y-1, 1.1, 1.5, VERDE, 0)
            t.trazo(p((s*5, -6), (s*10, -8), (s*15, -5)), 1.8, NEGRO)
    t.masa(p((-11, 17), (0, 15), (11, 17), (7, 24), (0, 26), (-7, 24)), NEGRO, .5); t.trazo(p((-7, 18.5), (0, 18), (7, 18.5)), 2.4, VERDE)  # sonrisa
    for s in (-1, 1):                                                                                          # bigote
        t.masa(p((0, 12), (s*8, 10), (s*16, 14), (s*22, 9), (s*20, 16), (s*12, 19), (s*3, 17)), NEGRO, .4)
    t.ovalo(x, y+8, 4.5, 4, VERDE, 1.3)
    t.trazo(p((-25, 8), (-20, 21)), 2.4, NEGRO); t.trazo(p((25, 8), (20, 21)), 2.4, NEGRO)

def motero():
    t = Tinta(); suelo(t)
    t.masa([(78, 70), (60, 62), (44, 66), (28, 58), (32, 70), (24, 76), (44, 78), (62, 74), (80, 80)], VERDE)   # bufanda al viento
    t.tubo([(75, 80), (52, 94), (71, 108)], 14, MEDIO); t.ovalo(72, 107, 7, 6.5, VERDE)
    t.tubo([(85, 112), (82, 148)], 17, PANTALON); t.tubo([(106, 112), (110, 148)], 17, PANTALON)
    for x, s in ((80, -1), (112, 1)): t.masa([(x-9, 143), (x+9, 143), (x+9, 154), (x+9+(s > 0)*9, 162), (x-9-(s < 0)*9, 162), (x-9, 154)], VERDE, suave=False)
    t.masa([(74, 72), (95, 68), (116, 72), (121, 92), (119, 116), (95, 119), (71, 116), (69, 92)], MEDIO)       # chaqueta
    t.linea([(96, 82), (92, 117)], 1.8, NEGRO); t.linea([(103, 98), (113, 95)], 1.8, NEGRO); t.linea([(77, 95), (86, 98)], 1.8, NEGRO)
    t.masa([(71, 110), (95, 113), (119, 110), (119, 116), (95, 119), (71, 116)], NEGRO, .3); t.ovalo(95, 115.5, 4.5, 3.5, VERDE, 0)
    t.masa([(80, 74), (95, 80), (84, 94)], VERDE, 1.4, False); t.masa([(110, 74), (95, 80), (108, 94)], VERDE, 1.4, False)
    t.tubo([(114, 80), (138, 88), (147, 60)], 14, MEDIO)
    for a, b in ((139, 33), (147, 28), (156, 30), (163, 38)): t.tubo([(149, 47), (a, b)], 5.6, VERDE, 1.4)       # mano que saluda
    t.tubo([(146, 50), (136, 45)], 5.6, VERDE, 1.4); t.ovalo(149, 48, 8.5, 8, VERDE, 0); t.tubo([(141, 58), (155, 60)], 5, VERDE, 1.6)
    t.masa([(74, 68), (95, 64), (116, 68), (113, 77), (95, 81), (77, 77)], VERDE)
    cabeza(t, 95, 40, False); return t.fin(.94)

def en_ruta():
    t = Tinta(); d = t.d; q = lambda l: [(x*K, y*K) for x, y in l]
    d.polygon(q([(80, 96), (110, 96), (176, 171), (14, 171)]), fill=(16, 52, 18))
    for s in (-1, 1): t.linea([(95+s*15, 96), (95+s*81, 171)], 1.6, VERDE)
    for y, l, x in ((104, 5, 26), (120, 8, 44), (142, 12, 62)):
        for s in (-1, 1): t.linea([(95+s*x, y), (95+s*(x+l*.6), y+l)], 2, MEDIO)
    t.masa([(112, 66), (130, 56), (146, 62), (164, 54), (160, 66), (170, 72), (148, 74), (130, 70), (112, 76)], VERDE)
    t.masa([(68, 74), (95, 66), (122, 74), (128, 98), (118, 116), (72, 116), (62, 98)], MEDIO)
    t.masa([(80, 74), (95, 80), (84, 92)], VERDE, 1.4, False); t.masa([(110, 74), (95, 80), (106, 92)], VERDE, 1.4, False)
    t.ovalo(95, 141, 11, 25, TENUE)                                                                          # rueda
    for y in range(120, 166, 6): t.linea([(86.5, y), (95, y+3), (103.5, y)], 2, VERDE)
    for s in (-1, 1):
        t.tubo([(95+s*70, 66), (95+s*62, 82)], 2.5, MEDIO, 1); t.ovalo(95+s*71, 62, 9, 6.5, VERDE)              # espejos
        t.tubo([(95+s*17, 92), (95+s*17, 146)], 6, VERDE, 1.6)                                                # horquilla
        t.tubo([(95+s*30, 78), (95+s*46, 98), (95+s*58, 86)], 14, MEDIO)
    t.tubo([(33, 86), (62, 92), (95, 95), (128, 92), (157, 86)], 5, VERDE, 1.6)
    for s in (-1, 1): t.ovalo(95+s*58, 86, 9, 8, VERDE); [t.linea([(95+s*58+a, 81), (95+s*58+a, 91)], 1.4, NEGRO) for a in (-3, 1, 5)]
    t.masa([(78, 116), (95, 110), (112, 116), (110, 128), (95, 122), (80, 128)], MEDIO)
    t.ovalo(95, 103, 16, 16, VERDE); t.ovalo(95, 103, 12.5, 12.5, NEGRO, 0); t.ovalo(95, 103, 11, 11, VERDE, 0); t.linea([(88, 107), (99, 95)], 2, NEGRO); t.linea([(93, 110), (103, 99)], 1.4, NEGRO)
    t.masa([(74, 68), (95, 64), (116, 68), (113, 77), (95, 81), (77, 77)], VERDE)
    cabeza(t, 95, 40, True); return t.fin(.94)

def casco():
    t = Tinta(); d = t.d; suelo(t)
    t.masa([(40, 146), (28, 110), (30, 68), (54, 32), (96, 18), (134, 28), (160, 60), (166, 92), (162, 122), (150, 146), (120, 156), (80, 156)], MEDIO, 2.5)
    t.trazo([(60, 32), (44, 62), (39, 100), (47, 142)], 7, VERDE); t.trazo([(72, 27), (57, 60), (52, 100), (59, 148)], 3, VERDE)
    v = curva([(84, 66), (112, 58), (146, 62), (163, 78), (166, 96), (158, 112), (124, 116), (92, 110), (80, 90)])
    t.linea(v + v[:1], 7, NEGRO); m = Image.new('L', t.im.size); ImageDraw.Draw(m).polygon([(x*K, y*K) for x, y in v], fill=255)
    r = Image.new('RGBA', t.im.size, (12, 40, 14, 255)); e = ImageDraw.Draw(r); z = lambda l: [(x*K, y*K) for x, y in l]   # la carretera reflejada en la visera
    e.ellipse((112*K, 66*K, 142*K, 96*K), fill=VERDE)
    for y in (82, 87, 91): e.rectangle((108*K, y*K, 146*K, (y+1.6)*K), fill=(12, 40, 14, 255))
    e.polygon(z([(76, 96), (92, 82), (104, 92), (114, 84), (126, 96)]), fill=TENUE); e.polygon(z([(122, 96), (140, 80), (152, 90), (170, 84), (170, 96)]), fill=TENUE)
    e.rectangle((70*K, 95*K, 172*K, 120*K), fill=(20, 66, 24)); e.polygon(z([(124, 95), (130, 95), (152, 120), (102, 120)]), fill=NEGRO); e.line(z([(127, 97), (127, 118)]), fill=VERDE, width=int(1.6*K))
    t.im.paste(r, (0, 0), m); t.d = ImageDraw.Draw(t.im)
    t.linea([(92, 72), (108, 66)], 3, VERDE); t.ovalo(80, 90, 7, 7, VERDE); t.ovalo(80, 90, 2.5, 2.5, NEGRO, 0)
    for i in range(4): t.linea([(124+i*8, 128), (122+i*8, 142)], 3, NEGRO)
    t.masa([(48, 146), (84, 152), (120, 152), (146, 144), (142, 158), (112, 163), (74, 163), (52, 158)], TENUE)
    return t.fin()
