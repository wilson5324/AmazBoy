// Ejecuta la caratula con widgets simulados, baja la bateria y guarda lo que queda en pantalla en cada nivel
import { existsSync, readFileSync, writeFileSync } from 'fs'
let vivos = [], avisar, delegado, carga = 100, id = 0
const lanzados = [], guion = [100, 86, 61, 60, 55, 41, 40, 35, 21, 20, 12, 0, 86], fotos = {}
const nombre = new Proxy({}, { get: (_, k) => k })
globalThis.hmUI = { widget: nombre, align: nombre, data_type: nombre, prop: nombre, event: nombre, show_level: nombre,
  createWidget: (t, o) => { const w = { id: ++id, t, ...o, addEventListener(e, f) { this.toque = f }, setProperty(p, v) { Object.assign(this, v) } }; if (t === 'WIDGET_DELEGATE') delegado = o; else vivos.push(w); return w },
  deleteWidget: (w) => { const n = vivos.length; vivos = vivos.filter((v) => v.id !== w.id); if (vivos.length !== n - 1) throw Error('borra una pieza que no existe') } }
globalThis.launchApp = (o) => lanzados.push(o); globalThis.SYSTEM_APP_SPORT = 'ENTRENAMIENTO'
globalThis.Battery = class { getCurrent() { return carga } onChange(f) { avisar = f } offChange(f) { if (f !== avisar) throw Error('offChange'); avisar = null } }
const memoria = {}
let falla = false
globalThis.LocalStorage = class { constructor() { if (falla) throw Error('sin memoria') } getItem(k, d) { return k in memoria ? memoria[k] : d } setItem(k, v) { memoria[k] = v } }
globalThis.WatchFace = (c) => { globalThis.cara = c; c.build() }
const abrir = () => { vivos = []; new Function(readFileSync(new URL('../watchface/index.js', import.meta.url), 'utf8').replace(/^import.*$/gm, ''))() }
const dibujo = () => vivos.find((w) => w.toque)
const cual = () => dibujo().src.split('/')[1]
abrir()
const total = vivos.length
for (const n of guion) {
  const antes = id; carga = n; (n % 2 ? avisar : delegado.resume_call)()
  const temas = new Set(JSON.stringify(vivos).match(/(verde|amarillo|naranja|rojo)(?=\/)/g))
  if (vivos.length !== total || temas.size !== 1) throw Error('quedaron piezas de mas o colores mezclados en ' + n)
  console.log(String(n).padStart(3) + ' %', [...temas][0], id === antes ? '(sin redibujar)' : '(redibuja)')
  fotos[n] = JSON.parse(JSON.stringify(vivos))
}
for (const w of vivos) if (w.click_func) w.click_func()
// Cada toque pasa a la siguiente imagen, con el color de ese momento, y al volver a abrir se recuerda
fotos.figuras = []
const vistas = []
for (let i = 0; i < 5; i++) { vistas.push(cual()); if (!existsSync(new URL('../assets/default.r/' + dibujo().src, import.meta.url))) throw Error('falta ' + dibujo().src); if (i < 4) fotos.figuras.push(JSON.parse(JSON.stringify(vivos))); dibujo().toque() }
if (new Set(vistas).size !== 4 || vistas[0] !== vistas[4]) throw Error('las imagenes no dan la vuelta: ' + vistas)
const elegida = cual(); carga = 30; delegado.resume_call(); if (cual() !== elegida || !dibujo().src.startsWith('naranja/')) throw Error('al cambiar de color pierde la imagen')
cara.onDestroy(); abrir(); if (cual() !== elegida) throw Error('no recuerda la imagen')
cara.onDestroy(); falla = true; abrir(); dibujo().toque(); if (cual() !== 'motero.png') throw Error('sin memoria no cambia'); console.log('imagenes:', vistas.join(' '))
if (vivos.some((w) => w.t === 'IMG_ANIM')) throw Error('queda una animacion')
cara.onDestroy(); console.log('piezas:', total, 'botones:', JSON.stringify(lanzados))
writeFileSync(process.argv[2], JSON.stringify(fotos))
