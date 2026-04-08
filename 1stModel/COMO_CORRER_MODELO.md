# Cómo correr el modelo (imágenes, videos y cámara)

Este proyecto usa el script `webcam_yolo.py` para ejecutar inferencia con YOLO.

## 1) Requisitos

- Python 3.9+ (recomendado).
- Dependencia principal: `ultralytics`.
- Tener el archivo de pesos `best.pt` en la misma carpeta que `webcam_yolo.py`.

## 2) Instalación rápida

Desde la carpeta `1stModel/`:

```bash
pip install ultralytics
```

## 3) Estructura esperada

Dentro de `1stModel/`:

- `webcam_yolo.py`
- `best.pt`
- `imagenes_entrada/` (opcional, para lote de imágenes)
- `videos_entrada/` (opcional, para lote de videos)

## 4) Ejecución

Abrí una terminal en `1stModel/` y ejecutá:

### A) Cámara en vivo

```bash
python webcam_yolo.py
```

Para elegir otra cámara (por ejemplo, índice 1):

```bash
python webcam_yolo.py --camera 1
```

### B) Imágenes (carpeta)

Usa la carpeta por defecto `imagenes_entrada/`:

```bash
python webcam_yolo.py --images-dir
```

O indicando una ruta específica:

```bash
python webcam_yolo.py --images-dir "C:/ruta/a/mis_imagenes"
```

### C) Video (archivo único)

```bash
python webcam_yolo.py --video "C:/ruta/video.mp4"
```

Para mostrar ventana mientras procesa:

```bash
python webcam_yolo.py --video "C:/ruta/video.mp4" --show
```

### D) Videos por carpeta

Usa la carpeta por defecto `videos_entrada/`:

```bash
python webcam_yolo.py --videos-dir
```

O indicando una ruta específica:

```bash
python webcam_yolo.py --videos-dir "C:/ruta/a/mis_videos"
```

## 5) Dónde se guardan los resultados

Por defecto, se guardan en:

- `1stModel/predicciones/`

Podés cambiar la salida con:

```bash
python webcam_yolo.py --images-dir --output-dir "C:/ruta/salida"
```

## 6) Parámetros útiles

- `--imgsz 640` : tamaño de inferencia (por defecto 640).
- `--conf 0.25` : umbral de confianza mínimo.
- `--show` : muestra la ventana con detecciones en video/carpeta.

Ejemplo:

```bash
python webcam_yolo.py --video "C:/ruta/video.mp4" --conf 0.35 --imgsz 640 --show
```

## 7) Errores comunes

- **"No está el modelo esperado"**: falta `best.pt` en `1stModel/`.
- **No abre la cámara**: probá `--camera 1` o cerrá apps que estén usando la webcam.
- **Ruta no existe**: revisá comillas y que el archivo/carpeta realmente exista.

