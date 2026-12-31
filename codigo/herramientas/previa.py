import json, sys, os
from PIL import Image, ImageDraw
ent, sal = sys.argv[1:3]; A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'default.r')
F = json.load(open(ent)); V = dict(WEATHER_CURRENT='18', HEART='76')
def img(n): return Image.open(os.path.join(A, n)).convert('RGBA')
def cara(nivel, cuadro=0, carga=86):
    L = F[str(carga)]; V['BATTERY'] = str(carga)
    o = Image.new('RGBA', (480, 480), (0, 0, 0, 255))
    def num(t, x, y, a):
        for c in t: i = img(a[int(c)]); o.alpha_composite(i, (x, y)); x += i.width
    for w in L:
        if w['show_level'] != nivel: continue
        t = w['t']
        if t == 'IMG': o.alpha_composite(img(w['src']), (w['x'], w['y']))
        elif t == 'IMG_TIME':
            for k, v in (('hour', '10'), ('minute', '08'), ('second', '26')):
                if k+'_startX' in w: num(v, w[k+'_startX'], w[k+'_startY'], w[k+'_array'])
        elif t == 'IMG_WEEK': o.alpha_composite(img(w['week_en'][2]), (w['x'], w['y']))
        elif t == 'IMG_DATE': num('16', w['day_startX'], w['day_startY'], w['day_en_array'])
        elif t == 'TEXT_IMG':
            v = V[w['type']]; a = img(w['font_array'][0]).width*len(v); num(v, w['x'] + (w['w']-a if w['align_h'] == 'RIGHT' else 0), w['y'], w['font_array'])
            if 'unit_en' in w: o.alpha_composite(img(w['unit_en']), (w['x'] + a, w['y']))
        elif t == 'IMG_LEVEL': o.alpha_composite(img(w['image_array'][min(9, carga//10)]), (w['x'], w['y']))
        elif t == 'IMG_ANIM': o.alpha_composite(img(f"{w['anim_path']}/{w['anim_prefix']}_{cuadro}.png"), (w['x'], w['y']))
        elif t == 'BUTTON': o.alpha_composite(img(w['normal_src']), (w['x'], w['y']))
    m = Image.new('L', (1920, 1920), 0); ImageDraw.Draw(m).ellipse((0, 0, 1919, 1919), fill=255); f = Image.new('RGBA', (480, 480), (70, 70, 70, 255)); f.paste(o, (0, 0), m.resize((480, 480))); return f
n, r = cara('ONLY_NORMAL'), cara('ONLY_AOD')
luz = sum(max(p[:3]) > 30 for p in r.crop((70, 70, 410, 410)).getdata())/(3.14159*240*240); print('reposo encendido: %.1f%%' % (luz*100))
n.resize((240, 240), Image.LANCZOS).convert('RGB').save(os.path.join(A, 'icon.png'))
C = (86, 55, 35, 12)
o = Image.new('RGB', (1960, 984), (70, 70, 70))
for k, c in enumerate(C):
    for fila, nivel in enumerate(('ONLY_NORMAL', 'ONLY_AOD')): o.paste(cara(nivel, 0, c).convert('RGB'), (k*492 + 2, fila*492 + 6))
o.save(sal)
f = [cara('ONLY_NORMAL', i, c).convert('RGB') for c in C for i in list(range(16))*2]
f[0].save(sal.replace('.png', '.gif'), save_all=True, append_images=f[1:], duration=70, loop=0)
