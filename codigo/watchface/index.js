import * as hmUI from '@zos/ui'
import { launchApp, SYSTEM_APP_SPORT } from '@zos/router'
import { Battery } from '@zos/sensor'

const CRUCES = 1099904
const { widget, align, data_type, show_level } = hmUI
const NORMAL = show_level.ONLY_NORMAL
const REPOSO = show_level.ONLY_AOD   // pantalla siempre encendida: solo la hora y la fecha

// Los colores siguen a la bateria, con los mismos niveles que Inventario 96
const temaDe = (n) => (n <= 20 ? 'rojo' : n <= 40 ? 'naranja' : n <= 60 ? 'amarillo' : 'verde')

const bateria = new Battery()
let tema = ''
let piezas = []

const img = (nombre) => `${tema}/${nombre}.png`
const numeros = (letra) => Array.from({ length: 10 }, (_, i) => img(letra + i))
const crear = (tipo, nivel, opciones) => piezas.push(hmUI.createWidget(tipo, { ...opciones, show_level: nivel }))
const hora = (letra) => ({
  hour_startX: 112, hour_startY: 137, hour_array: numeros(letra), hour_zero: 1, hour_space: 0, hour_align: align.LEFT,
  minute_startX: 112, minute_startY: 235, minute_array: numeros(letra), minute_zero: 1, minute_space: 0, minute_align: align.LEFT, minute_follow: 0,
})

// La animacion no admite cambiar de imagenes: al pasar de nivel se vuelve a dibujar todo
function revisar() {
  const nuevo = temaDe(bateria.getCurrent())
  if (nuevo === tema) return
  const viejas = piezas
  tema = nuevo
  piezas = []
  dibujar()
  viejas.forEach((p) => hmUI.deleteWidget(p))
}

function dibujar() {
  crear(widget.IMG, NORMAL, { x: 0, y: 0, w: 480, h: 480, src: img('fondo') })

  crear(widget.IMG_TIME, NORMAL, {
    ...hora('h'),
    second_startX: 228, second_startY: 308, second_array: numeros('p'), second_zero: 1, second_space: 0, second_align: align.LEFT, second_follow: 0,
  })
  crear(widget.IMG_TIME, REPOSO, hora('a'))

  const SEMANA = [1, 2, 3, 4, 5, 6, 7].map((i) => img('s' + i))
  for (const nivel of [NORMAL, REPOSO]) {
    const d = numeros('d')
    crear(widget.IMG_WEEK, nivel, { x: 46, y: 196, week_en: SEMANA, week_sc: SEMANA, week_tc: SEMANA })
    crear(widget.IMG_DATE, nivel, { day_startX: 57, day_startY: 238, day_en_array: d, day_sc_array: d, day_tc_array: d, day_zero: 1, day_space: 0, day_align: align.LEFT, day_is_character: false })
  }

  const p = numeros('p')
  // Temperatura de tu ciudad segun el clima que la app Zepp envia al reloj
  crear(widget.TEXT_IMG, NORMAL, {
    x: 144, y: 101, w: 90, h: 24, type: data_type.WEATHER_CURRENT, font_array: p, h_space: 0, align_h: align.LEFT,
    unit_sc: img('gradoC'), unit_tc: img('gradoC'), unit_en: img('gradoC'),
    imperial_unit_sc: img('gradoF'), imperial_unit_tc: img('gradoF'), imperial_unit_en: img('gradoF'),
    negative_image: img('menos'), invalid_image: img('sindato'),
  })
  crear(widget.TEXT_IMG, NORMAL, { x: 276, y: 101, w: 58, h: 24, type: data_type.HEART, font_array: p, h_space: 0, align_h: align.RIGHT })
  crear(widget.TEXT_IMG, NORMAL, { x: 296, y: 350, w: 60, h: 24, type: data_type.BATTERY, font_array: p, h_space: 0, align_h: align.RIGHT })
  crear(widget.IMG_LEVEL, NORMAL, { x: 172, y: 352, w: 104, h: 18, image_array: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map((i) => img('b' + i)), image_length: 10, type: data_type.BATTERY })

  // La moto rueda siempre que la pantalla esta encendida; en reposo no se dibuja
  crear(widget.IMG_ANIM, NORMAL, {
    x: 256, y: 128, anim_path: `${tema}/anim`, anim_prefix: 'moto', anim_ext: 'png',
    anim_fps: 15, anim_size: 16, repeat_count: 0, anim_repeat: true, anim_status: hmUI.anim_status.START, display_on_restart: true,
  })

  crear(widget.BUTTON, NORMAL, {
    x: 152, y: 36, w: 176, h: 50, text: '', normal_src: img('entrenar0'), press_src: img('entrenar1'),
    click_func: () => launchApp({ appId: SYSTEM_APP_SPORT, native: true }),
  })
  crear(widget.BUTTON, NORMAL, {
    x: 142, y: 388, w: 196, h: 48, text: '', normal_src: img('cruces0'), press_src: img('cruces1'),
    click_func: () => launchApp({ appId: CRUCES, url: 'page/index', params: '' }),
  })
}

WatchFace({
  build() {
    revisar()
    bateria.onChange(revisar)
    // Por si el nivel cambio con la pantalla apagada
    hmUI.createWidget(widget.WIDGET_DELEGATE, { resume_call: revisar })
  },
  onDestroy() {
    bateria.offChange(revisar)
  },
})
