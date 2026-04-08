"""
Prueba best.pt con cámara en vivo o con imágenes de una carpeta.

Carga el archivo best.pt junto a este script.

Uso:
  python webcam_yolo.py
  python webcam_yolo.py --camera 1
  python webcam_yolo.py --images-dir
  python webcam_yolo.py --images-dir "C:/ruta/imagenes"
  python webcam_yolo.py --video "C:/ruta/video.mp4"
  python webcam_yolo.py --videos-dir
  python webcam_yolo.py --videos-dir "C:/ruta/videos"
  python webcam_yolo.py --video "C:/ruta/video.mp4" --show
"""
from __future__ import annotations

import argparse
from pathlib import Path

from ultralytics import YOLO

# Rutas dentro del repositorio
BASE_DIR = Path(__file__).resolve().parent
WEIGHTS_PT = BASE_DIR / "best.pt"
DEFAULT_IMAGES_DIR = BASE_DIR / "entrada_imagenes"
DEFAULT_VIDEOS_DIR = BASE_DIR / "entrada_videos"


def main() -> None:
    parser = argparse.ArgumentParser(description="YOLO + webcam/carpeta (pesos en WEIGHTS_PT)")
    parser.add_argument(
        "--camera",
        type=int,
        default=0,
        help="Índice de cámara (0 = predeterminada)",
    )
    parser.add_argument("--imgsz", type=int, default=640, help="Tamaño de inferencia")
    parser.add_argument(
        "--conf",
        type=float,
        default=0.25,
        help="Umbral mínimo de confianza",
    )
    parser.add_argument(
        "--images-dir",
        type=Path,
        default=None,
        nargs="?",
        const=DEFAULT_IMAGES_DIR,
        help="Carpeta de imágenes para inferencia por lote. Si no pasas ruta, usa ./entrada_imagenes.",
    )
    parser.add_argument(
        "--video",
        type=Path,
        default=None,
        help="Archivo de video para inferencia (ej: .mp4, .avi).",
    )
    parser.add_argument(
        "--videos-dir",
        type=Path,
        default=None,
        nargs="?",
        const=DEFAULT_VIDEOS_DIR,
        help="Carpeta de videos por lote. Si no pasas ruta, usa ./entrada_videos.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=BASE_DIR / "predicciones",
        help="Carpeta donde guardar resultados anotados del modo por lote.",
    )
    parser.add_argument(
        "--show",
        action="store_true",
        help="Muestra una ventana con las detecciones (video/carpeta).",
    )
    args = parser.parse_args()

    if not WEIGHTS_PT.is_file():
        raise SystemExit(
            f"No está el modelo esperado.\n"
            f"  Buscado: {WEIGHTS_PT.resolve()}\n"
            f"  Colocá el .pt entrenado junto a webcam_yolo.py o ajustá WEIGHTS_PT en el script."
        )

    weights = WEIGHTS_PT.resolve()
    print(f"Modelo en uso: {weights}")
    print(f"imgsz={args.imgsz} | conf={args.conf}")

    model = YOLO(str(weights))
    print(f"Checkpoint (ckpt_path): {model.ckpt_path}")

    names = model.names
    label_list = list(names.values())
    print(f"Clases en este .pt: {len(label_list)} → {label_list}")
    if len(label_list) > 10:
        print(
            "\n  Aviso: muchas clases suelen ser modelo COCO genérico (80 objetos). "
            "Si entrenaste solo armas/cuchillos, usá runs/.../weights/best.pt "
            "(debería listar solo 2 clases o las que definiste en data.yaml).\n"
        )

    if args.video is not None:
        if not args.video.is_file():
            raise SystemExit(f"El video no existe: {args.video}")

        out_dir = args.output_dir.resolve()
        out_dir.mkdir(parents=True, exist_ok=True)
        print(f"\nModo video: {args.video.resolve()}")
        print(f"Guardando resultados en: {out_dir}\n")

        model.predict(
            source=str(args.video.resolve()),
            save=True,
            show=args.show,
            project=str(out_dir),
            name="detecciones_video",
            exist_ok=True,
            imgsz=args.imgsz,
            conf=args.conf,
            verbose=False,
        )
        print("Video procesado.")
    elif args.videos_dir is not None:
        if not args.videos_dir.is_dir():
            raise SystemExit(f"La carpeta de videos no existe: {args.videos_dir}")

        out_dir = args.output_dir.resolve()
        out_dir.mkdir(parents=True, exist_ok=True)
        print(f"\nModo carpeta de videos: {args.videos_dir.resolve()}")
        print(f"Guardando resultados en: {out_dir}\n")

        results = model.predict(
            source=str(args.videos_dir.resolve()),
            save=True,
            show=args.show,
            project=str(out_dir),
            name="detecciones_videos",
            exist_ok=True,
            imgsz=args.imgsz,
            conf=args.conf,
            verbose=False,
        )
        print(f"Procesados: {len(results)} videos/streams")
    elif args.images_dir is not None:
        if not args.images_dir.is_dir():
            raise SystemExit(f"La carpeta no existe: {args.images_dir}")

        out_dir = args.output_dir.resolve()
        out_dir.mkdir(parents=True, exist_ok=True)
        print(f"\nModo carpeta: {args.images_dir.resolve()}")
        print(f"Guardando resultados en: {out_dir}\n")

        results = model.predict(
            source=str(args.images_dir.resolve()),
            save=True,
            show=args.show,
            project=str(out_dir),
            name="detecciones",
            exist_ok=True,
            imgsz=args.imgsz,
            conf=args.conf,
            verbose=False,
        )
        print(f"Procesadas: {len(results)} imágenes")
    else:
        print(f"Cámara {args.camera}")
        print("Cierra la ventana de vídeo o Ctrl+C para salir.\n")
        for _ in model.predict(
            source=args.camera,
            stream=True,
            show=True,
            imgsz=args.imgsz,
            conf=args.conf,
            verbose=False,
        ):
            pass


if __name__ == "__main__":
    main()
