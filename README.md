# Moto Term

Carátula retro para el **Amazfit Active Max**, con estilo inspirado en Fallout y arte original.

![Vista previa en los cuatro colores](imagenes/vista_previa.png)

Muestra la hora, la fecha, la temperatura, el pulso, la batería y una moto animada. Los colores cambian con la batería: verde, amarillo, naranja y rojo. En la pantalla siempre encendida solo quedan la hora y la fecha.

- **ENTRENAR** abre la app de entrenamiento del reloj.
- **VER CRUCES** abre la app Cruces, que debe estar instalada en el reloj.

## Carpetas

| Ruta | Contenido |
| --- | --- |
| `codigo/` | Código, imágenes y programas que las dibujan |
| `imagenes/` | Cómo se ve, fija y animada |
| `instaladores/` | Respaldo del paquete compilado (`.zab`); no se abre en el teléfono ni en el reloj |

## Requisitos

- Node.js (probado con la versión 24)
- Cuenta de Zepp y modo de desarrollador activo en la app Zepp, para instalar en el reloj
- Solo para dibujar y simular: Windows y Python con Pillow (`pip install pillow`)

## Compilar

```powershell
cd codigo
npm ci
npx zeus build
```

El paquete queda en `codigo/dist/`.

## Instalar en el reloj

Desde `codigo`:

```powershell
npx zeus login
npx zeus preview -t "Amazfit Active Max"
```

Escanea el QR con la app Zepp.

## Dibujar y simular

Desde `codigo`:

```powershell
python herramientas/dibujar.py
node herramientas/previa.mjs salida.json
python herramientas/previa.py salida.json previa.png
```

El primero vuelve a crear las imágenes. Los otros dos simulan la bajada de la batería y guardan una vista previa en PNG y GIF; `previa.py` también actualiza el icono.
