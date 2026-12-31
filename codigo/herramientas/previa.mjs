// Ejecuta la caratula con widgets simulados, baja la bateria y guarda lo que queda en pantalla en cada nivel
import { readFileSync, writeFileSync } from 'fs'
let vivos = [], avisar, delegado, carga = 100, id = 0
const lanzados = [], guion = [100, 86, 61, 60, 55, 41, 40, 35, 21, 20, 12, 0, 86], fotos = {}
const nombre = new Proxy({}, { get: (_, k) => k })
globalThis.hmUI = { widget: nombre, align: nombre, data_type: nombre, anim_status: nombre, show_level: nombre,
  createWidget: (t, o) => { const w = { id: ++id, t, ...o }; if (t === 'WIDGET_DELEGATE') delegado = o; else vivos.push(w); return w },
  deleteWidget: (w) => { const n = vivos.length; vivos = vivos.filter((v) => v.id !== w.id); if (vivos.length !== n - 1) throw Error('borra una pieza que no existe') } }
globalThis.launchApp = (o) => lanzados.push(o); globalThis.SYSTEM_APP_SPORT = 'ENTRENAMIENTO'
globalThis.Battery = class { getCurrent() { return carga } onChange(f) { avisar = f } offChange(f) { if (f !== avisar) throw Error('offChange'); avisar = null } }
globalThis.WatchFace = (c) => { globalThis.cara = c; c.build() }
new Function(readFileSync(new URL('../watchface/index.js', import.meta.url), 'utf8').replace(/^import.*$/gm, ''))()
const total = vivos.length
for (const n of guion) {
  const antes = id; carga = n; (n % 2 ? avisar : delegado.resume_call)()
  const temas = new Set(JSON.stringify(vivos).match(/(verde|amarillo|naranja|rojo)(?=\/)/g))
  if (vivos.length !== total || temas.size !== 1) throw Error('quedaron piezas de mas o colores mezclados en ' + n)
  console.log(String(n).padStart(3) + ' %', [...temas][0], id === antes ? '(sin redibujar)' : '(redibuja)')
  fotos[n] = vivos.slice()
}
for (const w of vivos) if (w.click_func) w.click_func()
cara.onDestroy(); console.log('piezas:', total, 'botones:', JSON.stringify(lanzados))
writeFileSync(process.argv[2], JSON.stringify(fotos))
