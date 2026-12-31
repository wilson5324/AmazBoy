"""Svartpilen 401 de perfil, dibujada a mano con formas simples. Coordenadas: 1500 de largo, el suelo en 994."""
import math
from PIL import Image, ImageDraw, ImageChops, ImageFont
K, E, ANCHO, ALTO, CUADROS = 6, .122, 190, 172, 16
VERDE, MEDIO, TENUE, NEGRO = (124, 255, 92), (66, 168, 54), (26, 82, 28), (3, 14, 5)
OSCURO = (14, 46, 16)

class Pincel:
    def __init__(s, d): s.d, s.dy = d, 0
    def p(s, l): return [((x*E + 3)*K, ((y + 340)*E + 2 + s.dy)*K) for x, y in l]
    def trazo(s, l, w, c):
        q = s.p(l); r = w*E*K/2; s.d.line(q, fill=c, width=max(1, round(r*2)), joint='curve')
        for x, y in q: s.d.ellipse((x-r, y-r, x+r, y+r), fill=c)
    def tubo(s, l, w, c, borde=20): s.trazo(l, w + borde*2, NEGRO); s.trazo(l, w, c)
    def forma(s, l, c, borde=None, w=12):
        s.trazo(l + l[:1], w + 22, NEGRO); s.d.polygon(s.p(l), fill=c)
        if borde: s.trazo(l + l[:1], w, borde)
    def disco(s, x, y, r, c): (a, b), = s.p([(x, y)]); r *= E*K; s.d.ellipse((a-r, b-r, a+r, b+r), fill=c)

def rueda(b, x, y, ang, disco):
    b.disco(x, y, 222, NEGRO)
    for i in range(20):                                              # tacos
        a = math.radians(ang + i*18); b.trazo([(x + 200*math.cos(a-.07), y + 200*math.sin(a-.07)), (x + 200*math.cos(a+.07), y + 200*math.sin(a+.07))], 24, VERDE)
    b.disco(x, y, 196, MEDIO); b.disco(x, y, 158, VERDE); b.disco(x, y, 143, NEGRO)
    for i in range(10):                                              # radios
        a = math.radians(ang + i*36); b.trazo([(x + 30*math.cos(a+.5), y + 30*math.sin(a+.5)), (x + 148*math.cos(a), y + 148*math.sin(a))], 11, VERDE)
    b.disco(x, y, disco, MEDIO); b.disco(x, y, disco - 22, NEGRO); b.disco(x, y, 34, VERDE); b.disco(x, y, 14, NEGRO)

def ciudad(d, corre):
    """Edificios y postes que se repiten cada 96 px."""
    s = 163.5
    for base in range(-96, ANCHO + 96, 96):
        o = base - corre
        for x, w, h in ((0, 15, 72), (17, 11, 104), (30, 18, 58), (56, 13, 90), (71, 20, 48)):
            d.rectangle(((o+x)*K, (s-h)*K, (o+x+w)*K, s*K), fill=(20, 66, 24, 255))
            for vy in range(int(s-h)+5, int(s)-6, 9):
                for vx in range(3, w-3, 5): d.rectangle(((o+x+vx)*K, vy*K, (o+x+vx+2)*K, (vy+3)*K), fill=(44, 120, 42, 255))

def cuadro(n):
    im = Image.new('RGBA', (ANCHO*K, ALTO*K), (0, 0, 0, 0)); d = ImageDraw.Draw(im); b = Pincel(d)
    f = n/CUADROS; ciudad(d, f*96)
    for y, x, l, v in ((62, 8, 26, 4), (84, 30, 18, 2), (106, -4, 24, 4), (40, 40, 20, 2)):    # viento
        a = (x - f*96*v) % 192 - l; d.line((a*K, y*K, (a+l)*K, y*K), fill=MEDIO + (255,), width=int(1.4*K))
    d.rectangle((0, 163.5*K, ANCHO*K, 165*K), fill=VERDE + (255,))
    for i in range(-1, 8): a = i*32 - (n*8) % 32; d.rectangle((a*K, 168*K, (a+15)*K, 169.8*K), fill=MEDIO + (255,))
    cuerpo = math.sin(f*4*math.pi)*1.1; ang = n*9

    b.tubo([(1225, 600), (1293, 772)], 34, MEDIO)
    rueda(b, 280, 768, ang, 88); rueda(b, 1282, 772, ang, 106)
    b.tubo([(285, 768), (470, 690), (640, 660)], 40, MEDIO)                                      # basculante
    b.dy = cuerpo
    b.trazo([(640, 480), (760, 640), (1010, 640), (1130, 420)], 190, NEGRO)
    b.forma([(20, 455), (110, 415), (330, 405), (440, 500), (560, 545), (470, 560), (330, 450), (130, 440), (60, 480), (30, 560), (5, 545)], MEDIO)
    b.forma([(700, 520), (980, 490), (1000, 780), (720, 790)], TENUE)                              # motor
    for y in (500, 540, 580): b.trazo([(890, y), (1000, y-12)], 14, MEDIO)
    b.trazo([(690, 610), (850, 590), (1020, 470)], 30, VERDE)                                    # chasis tubular
    b.disco(808, 700, 98, NEGRO); b.disco(808, 700, 82, VERDE); b.disco(808, 700, 56, MEDIO); b.disco(808, 700, 22, NEGRO)
    b.forma([(1070, 475), (1140, 490), (1085, 645), (1012, 625)], TENUE, MEDIO)                  # radiador
    b.tubo([(1000, 640), (1010, 760), (900, 820), (700, 815)], 46, MEDIO)
    b.forma([(470, 790), (520, 765), (700, 790), (700, 842), (560, 842), (480, 830)], VERDE)      # escape bajo
    b.trazo([(515, 815), (550, 822)], 18, NEGRO)
    b.trazo([(560, 625), (690, 540)], 92, NEGRO)                                                 # amortiguador
    for i in range(5): x, y = 570 + i*29, 618 - i*19; b.trazo([(x-18, y-30), (x+18, y+28)], 15, VERDE)
    b.forma([(1140, 450), (1185, 440), (1290, 740), (1250, 750)], MEDIO)                          # horquilla
    b.tubo([(1065, 225), (1160, 460)], 34, MEDIO)
    b.dy = cuerpo*.4; b.forma([(1090, 655), (1130, 600), (1225, 545), (1300, 535), (1370, 552), (1360, 570), (1270, 572), (1180, 605), (1110, 690)], VERDE); b.dy = cuerpo
    b.forma([(1120, 300), (1200, 205), (1235, 330), (1150, 340)], TENUE, MEDIO)                  # cupula
    b.forma([(1130, 335), (1215, 330), (1236, 385), (1215, 440), (1150, 425)], VERDE)             # faro
    b.trazo([(1205, 345), (1218, 385), (1203, 425)], 14, NEGRO)
    b.forma([(340, 400), (640, 448), (535, 540), (480, 515)], TENUE, MEDIO)                      # lateral
    b.forma([(190, 345), (380, 340), (440, 360), (570, 372), (680, 345), (780, 288), (800, 310), (635, 448), (350, 400), (200, 385)], OSCURO, MEDIO)  # asiento
    b.tubo([(160, 290), (220, 380), (290, 390)], 26, VERDE)                                      # asa trasera
    b.forma([(545, 540), (790, 292), (880, 285), (1010, 305), (1060, 345), (1120, 360), (1118, 405), (1010, 415), (880, 452), (700, 505), (590, 552)], VERDE)  # deposito
    b.forma([(795, 265), (970, 270), (1000, 298), (800, 290)], MEDIO)
    d.polygon(b.p([(900, 330), (1125, 352), (1125, 412), (1000, 418), (915, 385)]), fill=NEGRO)
    t = ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf', int(8.4*K)); t.set_variation_by_name('Bold'); (x, y), = b.p([(1010, 378)]); d.text((x, y), '401', font=t, fill=VERDE, anchor='mm')
    b.tubo([(960, 238), (1060, 225), (1095, 290)], 28, MEDIO)                                    # manillar

    b.tubo([(1012, 215), (1000, 120)], 12, MEDIO, 12)                                            # espejo
    b.forma([(960, 25), (990, 5), (1003, 60), (985, 110), (955, 100)], VERDE)
    b.tubo([(945, 238), (1020, 232)], 40, VERDE, 14)                                             # puño
    b.tubo([(610, 735), (690, 735)], 22, VERDE, 14)                                              # estribera

    im = im.resize((ANCHO, ALTO), Image.LANCZOS)
    m = Image.new('L', im.size, 255); dm = ImageDraw.Draw(m); fila = Image.new('L', im.size, 255); df = ImageDraw.Draw(fila)
    for x in range(10): dm.line((x, 0, x, ALTO), fill=x*25); dm.line((ANCHO-1-x, 0, ANCHO-1-x, ALTO), fill=x*25)
    for y in range(0, ALTO, 3): df.line((0, y, ANCHO, y), fill=215)
    r, g, v, a = im.split(); return Image.merge('RGBA', [ImageChops.multiply(c, fila) for c in (r, g, v)] + [ImageChops.multiply(a, m)])
