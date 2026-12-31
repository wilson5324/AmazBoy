"""Dibuja las imagenes de la caratula. Todo el arte es original."""
import os, re, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import moto, figuras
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
ARRIBA = dict(h=137, p=101, d=238, s=196, b=352, moto=128, motero=128, ruta=128, casco=128, entrenar0=36, entrenar1=36, mapas0=388, mapas1=388, fondo=0)
def crt(im, nombre):
    """Filtro de tubo antiguo ya dibujado en cada imagen: resplandor, lineas de barrido y, en el fondo, reflejo y bordes oscuros."""
    clave = nombre[:-4]; y0 = ARRIBA.get(clave, ARRIBA.get(clave[0], 0)) if clave not in ('gradoC', 'gradoF', 'menos', 'sindato') else 101
    modo = im.mode; im = im.convert('RGBA'); w, h = im.size; radio = 5 if min(w, h) > 60 else 2.5
    negro = Image.new('RGBA', im.size, (0, 0, 0, 255)); negro.alpha_composite(im); luz = negro.convert('RGB').filter(ImageFilter.GaussianBlur(radio))
    a = im.getchannel('A'); halo = a.filter(ImageFilter.GaussianBlur(radio)).point(lambda v: v*.38)
    if clave in ('moto', 'motero', 'ruta', 'casco'): halo = ImageChops.multiply(halo, orilla(im.size))
    nitida = ImageChops.screen(im.convert('RGB'), luz.point(lambda v: v*.38))
    # Detras de los bordes queda el resplandor del fosforo
    base = Image.merge('RGBA', [Image.new('L', im.size, c) for c in VERDE] + [halo]); base.alpha_composite(Image.merge('RGBA', [*nitida.split(), a]))
    m = Image.new('L', im.size); d = ImageDraw.Draw(m)
    for y in range(h): d.line((0, y, w, y), fill=(140, 255, 226)[(y + y0) % 3])
    if clave == 'fondo':
        v = Image.radial_gradient('L').resize((680, 680)).crop((100, 100, 580, 580)).point(lambda v: 255 - max(0, v - 110)*1.15); m = ImageChops.multiply(m, v)
        brillo = Image.new('L', im.size, 0); ImageDraw.Draw(brillo).ellipse((60, -150, 420, 150), fill=26); brillo = brillo.filter(ImageFilter.GaussianBlur(30))
        c = Image.merge('RGB', [brillo.point(lambda v, k=k: v*k/255) for k in VERDE]); base = ImageChops.screen(base.convert('RGB'), c).convert('RGBA')
    r, g, b, a = base.split(); return Image.merge('RGBA', [ImageChops.multiply(c, m) for c in (r, g, b)] + [a]).convert(modo)
def orilla(tam):
    """Apaga el resplandor junto al borde de la imagen para que no se note el corte."""
    m = Image.new('L', tam, 0); ImageDraw.Draw(m).rectangle((8, 8, tam[0]-9, tam[1]-9), fill=255); return m.filter(ImageFilter.GaussianBlur(4))

for n in range(10):
    letra(str(n), 56, 96, 108, baja=6).save(f'h{n}.png')
    letra(str(n), 13, 24, 26).save(f'p{n}.png'); letra(str(n), 17, 32, 34).save(f'd{n}.png')
    im, d = lienzo(56, 96); d.text((28*K, 54*K), str(n), font=fuente(108*K), fill=(0, 0, 0, 255), stroke_width=2*K, stroke_fill=(96, 200, 76, 255), anchor='mm'); bajar(im).save(f'a{n}.png')
letra('°C', 22, 24, 26).save('gradoC.png'); letra('°F', 22, 24, 26).save('gradoF.png'); letra('-', 10, 24, 26).save('menos.png'); letra('--', 26, 24, 26).save('sindato.png')
for i, s in enumerate(('LUN', 'MAR', 'MIÉ', 'JUE', 'VIE', 'SÁB', 'DOM'), 1):
    im, d = lienzo(56, 32); d.rounded_rectangle((0, 0, 56*K-1, 32*K-1), 4*K, fill=VERDE); d.text((28*K, 17*K), s, font=fuente(25*K), fill=NEGRO, anchor='mm'); bajar(im).save(f's{i}.png')
for n in range(1, 11):
    im, d = lienzo(104, 18)
    for i in range(10): d.rectangle(((3+i*10)*K, 3*K, (11+i*10)*K, 15*K), fill=VERDE if i < n else TENUE)
    bajar(im).save(f'b{n}.png')

for n, f in dict(moto=lambda: moto.cuadro(0), motero=figuras.motero, ruta=figuras.en_ruta, casco=figuras.casco).items(): f().save(n + '.png')

def placa(d, x0, y0, x1, y1, abajo=False):
    c = 14; q = [(x0+c, y0), (x1-c, y0), (x1, y1), (x0, y1)] if not abajo else [(x0, y0), (x1, y0), (x1-c, y1), (x0+c, y1)]
    d.polygon([(x*K, y*K) for x, y in q], fill=TENUE)
def linea(d, l, c=VERDE, w=2.4): d.line([(x*K, y*K) for x, y in l], fill=c, width=int(w*K), joint='curve')
im, d = lienzo(480, 480, (0, 0, 0, 255))
brillo = Image.new('RGBA', im.size, (0, 0, 0, 255)); b = ImageDraw.Draw(brillo); b.ellipse((70*K, 70*K, 410*K, 410*K), fill=(10, 52, 14, 255))
im = brillo.resize((480, 480)).filter(ImageFilter.GaussianBlur(60)).resize(im.size); d = ImageDraw.Draw(im)
for x in (138, 342): d.rectangle(((x-3)*K, 68*K, (x+3)*K, 74*K), fill=VERDE)
linea(d, [(104, 140), (104, 132), (376, 132), (376, 140)])
# termometro
d.rounded_rectangle((117*K, 98*K, 127*K, 120*K), 5*K, fill=VERDE); d.ellipse((114*K, 110*K, 130*K, 126*K), fill=VERDE)
d.rounded_rectangle((119.5*K, 100.5*K, 124.5*K, 112*K), 2.5*K, fill=NEGRO); d.rectangle((121*K, 106*K, 123*K, 116*K), fill=VERDE)
for y in (101, 106, 111): d.rectangle((130*K, y*K, 135*K, (y+2)*K), fill=VERDE)
d.ellipse((342*K, 104*K, 354*K, 116*K), fill=VERDE); d.ellipse((351*K, 104*K, 363*K, 116*K), fill=VERDE); d.polygon([(x*K, y*K) for x, y in ((343, 113), (362, 113), (352.5, 125))], fill=VERDE)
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
base = [f for f in os.listdir('.') if f.endswith('.png') and f != 'icon.png']
for f in base:
    if not re.match(r'a\d', f): im = Image.open(f); im.load(); crt(im, f).save(f)          # la pantalla en reposo va sin filtro, para gastar menos
for tema, color in TEMAS.items():
    os.makedirs(tema, exist_ok=True)
    for f in base:
        im = Image.open(f); (im if color is None else tenir(im, color)).save(os.path.join(tema, f), optimize=True)
for f in base: os.remove(f)
