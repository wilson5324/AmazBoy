"""Dibuja las imagenes de la caratula. Todo el arte es original."""
import math, os, re
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'default.r'))
K = 4
VERDE, MEDIO, TENUE, NEGRO = (124, 255, 92), (62, 160, 52), (24, 74, 26), (3, 12, 4)
def fuente(px, estilo='Bold Condensed'):
    f = ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf', px); f.set_variation_by_name(estilo); return f
def lienzo(w, h, c=(0, 0, 0, 0)):
    im = Image.new('RGBA', (w*K, h*K), c); return im, ImageDraw.Draw(im)
def bajar(im): return im.resize((im.width//K, im.height//K), Image.LANCZOS)
def letra(t, w, h, px, color=VERDE, baja=0):
    im, d = lienzo(w, h); d.text((w*K/2, (h/2 + baja)*K), t, font=fuente(px*K), fill=color, anchor='mm'); return bajar(im)
LINEAS = (58, 205, 255, 190)                                  # luz de cada fila: se repite cada 4, siempre en el mismo sitio de la pantalla
ARRIBA = dict(h=100, p=218, d=238, s=196, b=352, t=132, c=132, g=218, m=218, sindato=218, entrenar0=36, entrenar1=36, mapas0=388, mapas1=388, fondo=0)
def crt(im, nombre):
    """Filtro de tubo antiguo ya dibujado en cada imagen: resplandor, lineas de barrido, rejilla y, en el fondo, reflejo, franja de barrido y bordes oscuros."""
    clave = nombre[:-4]; y0 = ARRIBA.get(clave, ARRIBA.get(clave[0], 0)); fondo = clave == 'fondo'
    modo = im.mode; im = im.convert('RGBA'); w, h = im.size; radio = 8 if fondo else 6 if min(w, h) > 48 else 3
    negro = Image.new('RGBA', im.size, (0, 0, 0, 255)); negro.alpha_composite(im); luz = negro.convert('RGB').filter(ImageFilter.GaussianBlur(radio))
    a = im.getchannel('A'); halo = a.filter(ImageFilter.GaussianBlur(radio)).point(lambda v: v*.5)
    nitida = ImageChops.screen(im.convert('RGB'), luz.point(lambda v: v*.7))
    # Detras de los bordes queda el resplandor del fosforo
    base = Image.merge('RGBA', [Image.new('L', im.size, c) for c in VERDE] + [halo]); base.alpha_composite(Image.merge('RGBA', [*nitida.split(), a]))
    m = Image.new('L', im.size); d = ImageDraw.Draw(m)
    for y in range(h): d.line((0, y, w, y), fill=LINEAS[(y + y0) % 4])
    if fondo:
        capa = Image.new('L', im.size, 0); b = ImageDraw.Draw(capa); b.ellipse((60, -150, 420, 150), fill=38); capa = capa.filter(ImageFilter.GaussianBlur(28))
        franja = Image.new('L', im.size, 0); ImageDraw.Draw(franja).rectangle((0, 196, 480, 262), fill=26); capa = ImageChops.add(capa, franja.filter(ImageFilter.GaussianBlur(14)))
        c = Image.merge('RGB', [capa.point(lambda v, k=k: v*k/255) for k in VERDE]); base = ImageChops.screen(base.convert('RGB'), c).convert('RGBA')
        v = Image.radial_gradient('L').resize((680, 680)).crop((100, 100, 580, 580)).point(lambda v: 255 - max(0, v - 95)*1.45); m = ImageChops.multiply(m, v)
        d = ImageDraw.Draw(m)
        rejilla = Image.new('L', im.size, 255); d = ImageDraw.Draw(rejilla)
        for x in range(0, w, 3): d.line((x, 0, x, h), fill=196)
        m = ImageChops.multiply(m, rejilla)
    r, g, b, a = base.split(); return Image.merge('RGBA', [ImageChops.multiply(c, m) for c in (r, g, b)] + [a]).convert(modo)

for n in range(10):
    letra(str(n), 66, 112, 126, baja=7).save(f'h{n}.png')
    letra(str(n), 13, 24, 26).save(f'p{n}.png'); letra(str(n), 17, 32, 34).save(f'd{n}.png'); letra(str(n), 28, 52, 58, baja=3).save(f't{n}.png')
    im, d = lienzo(66, 112); d.text((33*K, 63*K), str(n), font=fuente(126*K), fill=(0, 0, 0, 255), stroke_width=2*K, stroke_fill=(96, 200, 76, 255), anchor='mm'); bajar(im).save(f'a{n}.png')
for g in 'CF': letra('°' + g, 32, 52, 34, baja=-7).save(f'tg{g}.png')
letra('-', 20, 52, 58, baja=3).save('tmenos.png'); letra('--', 44, 52, 58, baja=3).save('tsindato.png'); letra('°', 9, 24, 26).save('grado.png'); letra('-', 10, 24, 26).save('menos.png'); letra('--', 26, 24, 26).save('sindato.png')
for i, s in enumerate(('LUN', 'MAR', 'MIÉ', 'JUE', 'VIE', 'SÁB', 'DOM'), 1):
    im, d = lienzo(56, 32); d.rounded_rectangle((0, 0, 56*K-1, 32*K-1), 4*K, fill=VERDE); d.text((28*K, 17*K), s, font=fuente(25*K), fill=NEGRO, anchor='mm'); bajar(im).save(f's{i}.png')
for n in range(1, 11):
    im, d = lienzo(104, 18)
    for i in range(10): d.rectangle(((3+i*10)*K, 3*K, (11+i*10)*K, 15*K), fill=VERDE if i < n else TENUE)
    bajar(im).save(f'b{n}.png')

def nube(d, x, y, e=1, c=VERDE, borde=0):
    """Nube con la base en y; el borde negro la separa de lo que tiene detras."""
    f = NEGRO if borde else c
    for cx, cy, r in ((-13, -8, 8), (-2, -15, 12), (12, -9, 9)): d.ellipse([k*K for k in (x+(cx-r)*e-borde, y+(cy-r)*e-borde, x+(cx+r)*e+borde, y+(cy+r)*e+borde)], fill=f)
    d.rounded_rectangle([k*K for k in (x-21*e-borde, y-10*e-borde, x+21*e+borde, y+borde)], 5*e*K, fill=f)
    if borde: nube(d, x, y, e, c)
def sol(d, x, y, r, c=VERDE):
    d.ellipse([k*K for k in (x-r, y-r, x+r, y+r)], fill=c)
    for i in range(8): a = i*math.pi/4; d.line([((x+math.cos(a)*q)*K, (y+math.sin(a)*q)*K) for q in (r+4, r+10)], fill=c, width=round(3.4*K))
def cielo(n):
    im, d = lienzo(64, 52)
    if n == 'sol': sol(d, 32, 26, 13)
    elif n == 'luna': d.ellipse([k*K for k in (13, 6, 53, 46)], fill=VERDE); d.ellipse([k*K for k in (25, 0, 61, 36)], fill=(0, 0, 0, 0))
    elif n == 'parcial': sol(d, 42, 19, 9, MEDIO); nube(d, 27, 45, 1.05, borde=2.5)
    elif n == 'nube': nube(d, 42, 32, .85, MEDIO); nube(d, 27, 45, 1.05, borde=2.5)
    elif n == 'niebla':
        for y, a, b in ((8, 16, 50), (18, 6, 44), (28, 14, 58), (38, 6, 48), (47, 18, 54)): d.rounded_rectangle([k*K for k in (a, y-2.4, b, y+2.4)], 2.4*K, fill=VERDE if y % 20 == 8 else MEDIO)
    elif n == 'nada': d.text((32*K, 28*K), '?', font=fuente(46*K), fill=MEDIO, anchor='mm')
    else:
        nube(d, 32, 32, 1.1)
        if n == 'lluvia': [d.line([((x+3)*K, 37*K), ((x-2)*K, 48*K)], fill=VERDE, width=round(3.4*K)) for x in (18, 32, 46)]
        if n == 'nieve': [d.ellipse([k*K for k in (x-3, y-3, x+3, y+3)], fill=VERDE) for x, y in ((18, 40), (32, 46), (46, 40))]
        if n == 'rayo': d.polygon([(x*K, y*K) for x, y in ((36, 26), (24, 40), (32, 40), (27, 52), (42, 36), (34, 36))], fill=NEGRO); d.polygon([(x*K, y*K) for x, y in ((35, 29), (27, 39), (34, 39), (29, 50), (40, 37), (33, 37))], fill=VERDE)
    return bajar(im)
for n in ('sol', 'luna', 'parcial', 'nube', 'niebla', 'lluvia', 'nieve', 'rayo', 'nada'): cielo(n).save(f'c_{n}.png')

def placa(d, x0, y0, x1, y1, abajo=False):
    c = 14; q = [(x0+c, y0), (x1-c, y0), (x1, y1), (x0, y1)] if not abajo else [(x0, y0), (x1, y0), (x1-c, y1), (x0+c, y1)]
    d.polygon([(x*K, y*K) for x, y in q], fill=TENUE)
def linea(d, l, c=VERDE, w=2.4): d.line([(x*K, y*K) for x, y in l], fill=c, width=int(w*K), joint='curve')
im, d = lienzo(480, 480, (0, 0, 0, 255))
brillo = Image.new('RGBA', im.size, (0, 0, 0, 255)); b = ImageDraw.Draw(brillo); b.ellipse((70*K, 70*K, 410*K, 410*K), fill=(10, 52, 14, 255))
im = brillo.resize((480, 480)).filter(ImageFilter.GaussianBlur(60)).resize(im.size); d = ImageDraw.Draw(im)
for x in (138, 342): d.rectangle(((x-3)*K, 68*K, (x+3)*K, 74*K), fill=VERDE)
# panel: marca de la ciudad, maxima y minima, y pulso
d.ellipse((257*K, 105*K, 271*K, 119*K), fill=VERDE); d.polygon([(x*K, y*K) for x, y in ((258, 114.5), (270, 114.5), (264, 126))], fill=VERDE); d.ellipse((261*K, 109*K, 267*K, 115*K), fill=NEGRO)
d.text((258*K, 231*K), 'MÁX', font=fuente(22*K), fill=VERDE, anchor='lm'); d.text((354*K, 231*K), 'MÍN', font=fuente(22*K), fill=VERDE, anchor='lm')
linea(d, [(258, 251), (436, 251)], MEDIO, 2); linea(d, [(56, 274), (92, 274)], MEDIO, 2)
d.ellipse((257*K, 268*K, 281*K, 292*K), fill=VERDE); d.ellipse((276*K, 268*K, 300*K, 292*K), fill=VERDE); d.polygon([(x*K, y*K) for x, y in ((259.5, 287), (297.5, 287), (278.5, 309))], fill=VERDE)
d.polygon([(x*K, y*K) for x, y in ((278.5, 276), (283, 285), (274, 285))], fill=VERDE)
d.line([(x*K, y*K) for x, y in ((259, 287), (270, 287), (275, 278), (281, 297), (286, 287), (298, 287))], fill=NEGRO, width=round(2.6*K), joint='curve')
d.text((436*K, 297*K), 'PPM', font=fuente(22*K), fill=VERDE, anchor='rm')
linea(d, [(40, 178), (34, 178), (34, 296), (40, 296)]); linea(d, [(448, 178), (454, 178), (454, 296), (448, 296)])
d.rounded_rectangle((98*K, 345*K, 382*K, 377*K), 4*K, fill=TENUE)
d.polygon([(x*K, y*K) for x, y in ((116, 349), (107, 363), (114, 363), (111, 374), (121, 359), (114, 359))], fill=VERDE)
d.text((127*K, 362*K), 'BAT', font=fuente(24*K), fill=VERDE, anchor='lm'); d.rectangle((170*K, 350*K, 278*K, 372*K), fill=NEGRO)
d.text((372*K, 362*K), '%', font=fuente(24*K), fill=VERDE, anchor='rm')
fondo = bajar(im)
m = Image.new('L', (960, 960), 0); ImageDraw.Draw(m).ellipse((2, 2, 957, 957), fill=255)
Image.composite(fondo, Image.new('RGBA', (480, 480), (0, 0, 0, 255)), m.resize((480, 480))).convert('RGB').save('fondo.png')
for nombre, f, t in (('entrenar0', TENUE, VERDE), ('entrenar1', VERDE, NEGRO)):
    im, d = lienzo(176, 50); placa(d, 2, 2, 174, 40); d.polygon([(x*K, y*K) for x, y in ((16, 2), (160, 2), (174, 40), (2, 40))], fill=f)
    d.text((88*K, 22*K), 'ENTRENAR', font=fuente(29*K), fill=t, anchor='mm'); linea(d, [(3, 34), (3, 46), (173, 46), (173, 34)]); bajar(im).save(nombre + '.png')
for nombre, f, t in (('mapas0', TENUE, VERDE), ('mapas1', VERDE, NEGRO)):
    im, d = lienzo(196, 48); d.polygon([(0, 0), (196*K, 0), (180*K, 48*K), (16*K, 48*K)], fill=f + (255,))
    d.text((98*K, 25*K), 'AMAZMAPS', font=fuente(29*K), fill=t, anchor='mm'); bajar(im).save(nombre + '.png')

# Cuatro juegos de imagenes segun la bateria. El original es verde; los demas conservan su luz y cambian el tono
TEMAS = dict(verde=None, amarillo=(255, 220, 60), naranja=(255, 142, 40), rojo=(255, 74, 56))
def tenir(im, color):
    r, g, b, a = im.convert('RGBA').split(); t = Image.merge('RGBA', [g.point(lambda v, c=c: round(v*c/255)) for c in color] + [a])
    return t if im.mode == 'RGBA' else t.convert('RGB')
im = Image.new('RGBA', (194, 32)); d = ImageDraw.Draw(im)
for y in range(32): d.line((0, y, 194, y), fill=(0, 0, 0, 255 - LINEAS[y % 4]))
im.save('velo.png')
base = [f for f in os.listdir('.') if f.endswith('.png') and f != 'icon.png']
for f in base:
    if not re.match(r'a\d|velo', f): im = Image.open(f); im.load(); crt(im, f).save(f)          # la pantalla en reposo va sin filtro, para gastar menos
for tema, color in TEMAS.items():
    os.makedirs(tema, exist_ok=True)
    for f in base:
        im = Image.open(f); (im if color is None else tenir(im, color)).save(os.path.join(tema, f), optimize=True)
for f in base: os.remove(f)
