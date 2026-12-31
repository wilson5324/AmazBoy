// Ejecuta la caratula con widgets simulados, baja la bateria y guarda lo que queda en pantalla en cada nivel
import { existsSync, readFileSync, writeFileSync } from 'fs'
let vivos = [], avisar, delegado, carga = 100, id = 0
const lanzados = [], guion = [100, 86, 61, 60, 55, 41, 40, 35, 21, 20, 12, 0, 86], fotos = {}
const nombre = new Proxy({}, { get: (_, k) => k })
globalThis.hmUI = { widget: nombre, align: nombre, text_style: nombre, data_type: nombre, prop: nombre, event: nombre, show_level: nombre,
  createWidget: (t, o) => { const w = { id: ++id, t, ...o, setProperty(p, v) { Object.assign(this, v) } }; if (t === 'WIDGET_DELEGATE') delegado = o; else vivos.push(w); return w },
  deleteWidget: (w) => { const n = vivos.length; vivos = vivos.filter((v) => v.id !== w.id); if (vivos.length !== n - 1) throw Error('borra una pieza que no existe') } }
globalThis.launchApp = (o) => lanzados.push(o); globalThis.SYSTEM_APP_SPORT = 'ENTRENAMIENTO'
globalThis.Battery = class { getCurrent() { return carga } onChange(f) { avisar = f } offChange(f) { if (f !== avisar) throw Error('offChange'); avisar = null } }
let clima = { cityName: 'Bogotá, Colombia', forecastData: { data: [{ high: 21, low: 9, index: 0 }], count: 1 } }
globalThis.Weather = class { getForecast() { if (!clima) throw Error('sin clima'); return clima } }
globalThis.WatchFace = (c) => { globalThis.cara = c; c.build() }
new Function(readFileSync(new URL('../watchface/index.js', import.meta.url), 'utf8').replace(/^import.*$/gm, ''))()
const falta = (o) => (JSON.stringify(o).match(/[a-z]+\/\w+\.png/g) || []).filter((f) => !existsSync(new URL('../assets/default.r/' + f, import.meta.url)))
const textos = () => vivos.filter((w) => w.t === 'TEXT').map((w) => w.text)
const icono = () => vivos.find((w) => w.t === 'IMG' && w.src.includes('/c_')).src
const total = vivos.length
for (const n of guion) {
  const antes = id; carga = n; (n % 2 ? avisar : delegado.resume_call)()
  const temas = new Set(JSON.stringify(vivos).match(/(verde|amarillo|naranja|rojo)(?=\/)/g))
  if (vivos.length !== total || temas.size !== 1) throw Error('quedaron piezas de mas o colores mezclados en ' + n)
  console.log(String(n).padStart(3) + ' %', [...temas][0], id === antes ? '(sin redibujar)' : '(redibuja)')
  if (falta(vivos).length) throw Error('faltan imagenes: ' + falta(vivos))
  if (textos().join('|') !== 'Bogotá|Nubes y sol') throw Error('clima perdido al redibujar: ' + textos())
  fotos[n] = JSON.parse(JSON.stringify(vivos))
}
for (const w of vivos) if (w.click_func) w.click_func()
// Los 29 codigos de clima tienen icono y texto; sin datos no se rompe, y al volver los datos se actualiza
fotos.climas = []
const iconos = new Set()
for (let i = 0; i < 29; i++) {
  clima = { cityName: 'San Cristóbal de las Casas', forecastData: { data: [{ index: i }] } }; delegado.resume_call(); iconos.add(icono())
  if (falta(vivos).length || !textos()[1] || (i !== 25 && textos()[1] === 'Sin datos')) throw Error('clima ' + i)
  if ([3, 7, 15, 28].includes(i)) fotos.climas.push(JSON.parse(JSON.stringify(vivos)))
}
for (const c of [null, {}, { cityName: '', forecastData: {} }, { cityName: 'Cali', forecastData: { data: [{ index: 99 }] } }]) { clima = c; delegado.resume_call(); console.log('clima raro:', textos().join(' | ')); if (!icono().includes('c_nada')) throw Error('icono sin datos') }
console.log('iconos de clima:', iconos.size)
if (vivos.some((w) => w.t === 'IMG_ANIM')) throw Error('queda una animacion')
cara.onDestroy(); console.log('piezas:', total, 'botones:', JSON.stringify(lanzados))
writeFileSync(process.argv[2], JSON.stringify(fotos))
