import * as hmUI from '@zos/ui'
import { launchApp, SYSTEM_APP_SPORT } from '@zos/router'
import { Battery, Weather } from '@zos/sensor'

const AMAZMAPS = 1099904
const { widget, align, data_type, show_level } = hmUI
const NORMAL = show_level.ONLY_NORMAL
const REPOSO = show_level.ONLY_AOD   // pantalla siempre encendida: solo la hora y la fecha

// Los colores siguen a la bateria, con los mismos niveles que Inventario 96
const temaDe = (n) => (n <= 20 ? 'rojo' : n <= 40 ? 'naranja' : n <= 60 ? 'amarillo' : 'verde')

const bateria = new Battery()
let tema = ''
let piezas = []

// Ciudad y estado del cielo: los da el pronostico que la app Zepp envia al reloj
const COLOR = { verde: 0x7cff5c, amarillo: 0xffdc3c, naranja: 0xff8e28, rojo: 0xff4a38 }
// [icono, texto] de cada codigo de clima de Zepp, del 0 al 28
const CIELO = [
  ['parcial', 'Nubes y sol'], ['lluvia', 'Chubascos'], ['nieve', 'Nevadas'], ['sol', 'Soleado'], ['nube', 'Nublado'],
  ['lluvia', 'Lluvia ligera'], ['nieve', 'Nieve ligera'], ['lluvia', 'Lluvia'], ['nieve', 'Nieve'], ['nieve', 'Nieve fuerte'],
  ['lluvia', 'Lluvia fuerte'], ['niebla', 'Arena'], ['nieve', 'Aguanieve'], ['niebla', 'Niebla'], ['niebla', 'Bruma'],
  ['rayo', 'Tormenta'], ['nieve', 'Ventisca'], ['niebla', 'Polvo'], ['lluvia', 'Diluvio'], ['nieve', 'Granizo'],
  ['rayo', 'Granizo'], ['lluvia', 'Diluvio'], ['niebla', 'Polvo'], ['niebla', 'Arena'], ['lluvia', 'Aguacero'],
  ['nada', 'Sin datos'], ['luna', 'Nubes'], ['lluvia', 'Chubascos'], ['luna', 'Despejado'],
]
let sensorClima = null
let ciudad = null
let cielo = null
let icono = null
try { sensorClima = new Weather() } catch (e) {}

function leerClima() {
  try {
    const datos = sensorClima.getForecast ? sensorClima.getForecast() : sensorClima.getForecastWeather()
    const hoy = datos.forecastData && datos.forecastData.data && datos.forecastData.data[0]
    return { ciudad: String(datos.cityName || '').split(',')[0].trim(), codigo: hoy ? hoy.index : 25 }
  } catch (e) { return { ciudad: '', codigo: 25 } }
}

function verClima() {
  const c = leerClima()
  const [dibujo, texto] = CIELO[c.codigo] || CIELO[25]
  ciudad.setProperty(hmUI.prop.MORE, { text: c.ciudad || 'Sin ciudad' })
  cielo.setProperty(hmUI.prop.MORE, { text: texto })
  icono.setProperty(hmUI.prop.MORE, { src: img('c_' + dibujo) })
}

const img = (nombre) => `${tema}/${nombre}.png`
const numeros = (letra) => Array.from({ length: 10 }, (_, i) => img(letra + i))
const crear = (tipo, nivel, opciones) => {
  const pieza = hmUI.createWidget(tipo, { ...opciones, show_level: nivel })
  piezas.push(pieza)
  return pieza
}
const hora = (letra) => ({
  hour_startX: 106, hour_startY: 100, hour_array: numeros(letra), hour_zero: 1, hour_space: 0, hour_align: align.LEFT,
  minute_startX: 106, minute_startY: 216, minute_array: numeros(letra), minute_zero: 1, minute_space: 0, minute_align: align.LEFT, minute_follow: 0,
})

// Al pasar de nivel se vuelve a dibujar todo con el otro color
function revisar() {
  const nuevo = temaDe(bateria.getCurrent())
  if (nuevo === tema) return
  const viejas = piezas
  tema = nuevo
  piezas = []
  dibujar()
  verClima()
  viejas.forEach((p) => hmUI.deleteWidget(p))
}

function dibujar() {
  crear(widget.IMG, NORMAL, { x: 0, y: 0, w: 480, h: 480, src: img('fondo') })

  crear(widget.IMG_TIME, NORMAL, {
    ...hora('h'),
    second_startX: 61, second_startY: 278, second_array: numeros('p'), second_zero: 1, second_space: 0, second_align: align.LEFT, second_follow: 0,
  })
  crear(widget.IMG_TIME, REPOSO, hora('a'))

  const SEMANA = [1, 2, 3, 4, 5, 6, 7].map((i) => img('s' + i))
  for (const nivel of [NORMAL, REPOSO]) {
    const d = numeros('d')
    crear(widget.IMG_WEEK, nivel, { x: 46, y: 196, week_en: SEMANA, week_sc: SEMANA, week_tc: SEMANA })
    crear(widget.IMG_DATE, nivel, { day_startX: 57, day_startY: 238, day_en_array: d, day_sc_array: d, day_tc_array: d, day_zero: 1, day_space: 0, day_align: align.LEFT, day_is_character: false })
  }

  const p = numeros('p')
  const grandes = numeros('t')
  const grados = (letra) => ({
    unit_sc: img(letra + 'C'), unit_tc: img(letra + 'C'), unit_en: img(letra + 'C'),
    imperial_unit_sc: img(letra + 'F'), imperial_unit_tc: img(letra + 'F'), imperial_unit_en: img(letra + 'F'),
  })
  const texto = { color: COLOR[tema], align_h: align.LEFT, align_v: align.CENTER_V, text_style: hmUI.text_style.ELLIPSIS }

  // Clima de tu ciudad
  ciudad = crear(widget.TEXT, NORMAL, { x: 276, y: 100, w: 154, h: 30, text_size: 23, text: '', ...texto })
  icono = crear(widget.IMG, NORMAL, { x: 254, y: 132, src: img('c_nada') })
  crear(widget.TEXT_IMG, NORMAL, {
    x: 326, y: 132, w: 120, h: 52, type: data_type.WEATHER_CURRENT, font_array: grandes, h_space: 0, align_h: align.LEFT,
    ...grados('tg'), negative_image: img('tmenos'), invalid_image: img('tsindato'),
  })
  cielo = crear(widget.TEXT, NORMAL, { x: 258, y: 186, w: 184, h: 28, text_size: 21, text: '', ...texto })
  for (const [x, type] of [[295, data_type.WEATHER_HIGH], [390, data_type.WEATHER_LOW]]) {
    crear(widget.TEXT_IMG, NORMAL, {
      x, y: 218, w: 52, h: 24, type, font_array: p, h_space: 0, align_h: align.LEFT,
      unit_sc: img('grado'), unit_tc: img('grado'), unit_en: img('grado'), imperial_unit_sc: img('grado'), imperial_unit_tc: img('grado'), imperial_unit_en: img('grado'),
      negative_image: img('menos'), invalid_image: img('sindato'),
    })
  }
  // Las letras de la ciudad y del cielo las escribe el reloj: este velo les pone las lineas del filtro
  crear(widget.IMG, NORMAL, { x: 252, y: 100, src: img('velo') })
  crear(widget.IMG, NORMAL, { x: 252, y: 184, src: img('velo') })

  // Frecuencia cardiaca
  crear(widget.TEXT_IMG, NORMAL, { x: 312, y: 260, w: 84, h: 52, type: data_type.HEART, font_array: grandes, h_space: 0, align_h: align.LEFT, invalid_image: img('tsindato') })

  crear(widget.TEXT_IMG, NORMAL, { x: 296, y: 350, w: 60, h: 24, type: data_type.BATTERY, font_array: p, h_space: 0, align_h: align.RIGHT })
  crear(widget.IMG_LEVEL, NORMAL, { x: 172, y: 352, w: 104, h: 18, image_array: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map((i) => img('b' + i)), image_length: 10, type: data_type.BATTERY })

  crear(widget.BUTTON, NORMAL, {
    x: 152, y: 36, w: 176, h: 50, text: '', normal_src: img('entrenar0'), press_src: img('entrenar1'),
    click_func: () => launchApp({ appId: SYSTEM_APP_SPORT, native: true }),
  })
  crear(widget.BUTTON, NORMAL, {
    x: 142, y: 388, w: 196, h: 48, text: '', normal_src: img('mapas0'), press_src: img('mapas1'),
    click_func: () => launchApp({ appId: AMAZMAPS, url: 'page/index', params: '' }),
  })
}

WatchFace({
  build() {
    revisar()
    bateria.onChange(revisar)
    // Por si el nivel o el clima cambiaron con la pantalla apagada
    hmUI.createWidget(widget.WIDGET_DELEGATE, { resume_call() { revisar(); verClima() } })
  },
  onDestroy() {
    bateria.offChange(revisar)
  },
})
