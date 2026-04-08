# Análisis completo del modelo (100 epochs)

## 1) Qué se analizó

Este informe se construye a partir de:

- `results (1).csv` (evolución por época de pérdidas y métricas).
- `args (1).yaml` (configuración de entrenamiento).

Objetivo: explicar de forma clara cómo rindió el modelo de detección, qué significa cada métrica y qué conclusiones prácticas se pueden sacar.

---

## 2) Resumen ejecutivo (en simple)

El modelo **aprendió bien** durante las 100 épocas:

- Arranca con métricas medias y termina con métricas altas.
- La precisión final es muy alta (casi 96%).
- El recall final también es alto (casi 90%), aunque algo menor que la precisión.
- El mAP@50 final ronda 0.96 (muy buen nivel global).
- El mAP@50-95 final ronda 0.72 (bueno; métrica más exigente).

En términos simples: el modelo detecta muy bien en general, comete pocos falsos positivos, y también encuentra la mayoría de objetos reales, aunque todavía puede escapar una parte.

---

## 3) Configuración del entrenamiento (contexto)

Según `args (1).yaml`:

- Modelo base: `yolov8n.pt` (versión liviana/rápida).
- Tarea: detección (`task: detect`).
- Épocas: `100`.
- Tamaño de imagen: `640`.
- Batch: `16`.
- Preentrenado: sí (`pretrained: true`).
- Validación activada: sí (`val: true`).

Tiempo total aproximado (columna `time` última época): **12667.3 s** (~**3.52 horas**).

---

## 4) Explicación de cada métrica (no técnica)

### Precision (Precisión)

- **Qué mide:** de todo lo que el modelo dijo “esto es un objeto”, cuántas veces tuvo razón.
- **Traducción simple:** si la precisión es alta, hay pocos “falsos alarmas”.
- **Resultado final:** `0.9599` (95.99%).
- **Lectura:** muy buena; cuando detecta, casi siempre acierta.

### Recall (Exhaustividad / Sensibilidad)

- **Qué mide:** de todos los objetos reales que sí estaban en la imagen, cuántos encontró.
- **Traducción simple:** qué tanto “se le escapan” objetos.
- **Resultado final:** `0.8967` (89.67%).
- **Mejor valor:** `0.9503` (época 64).
- **Lectura:** bueno/alto, pero algo menor que la precisión; todavía hay algunos objetos reales que no detecta.

### mAP@50

- **Qué mide:** calidad global de detección considerando aciertos en distintas confianzas, con criterio de solapamiento IoU >= 0.50.
- **Traducción simple:** nota global “general” del detector.
- **Resultado final:** `0.9595`.
- **Mejor valor:** `0.9643` (época 90).
- **Lectura:** desempeño global muy alto.

### mAP@50-95

- **Qué mide:** igual idea que mAP, pero promediando umbrales IoU más estrictos (0.50 a 0.95).
- **Traducción simple:** nota global “difícil/exigente”, especialmente en calidad fina de las cajas.
- **Resultado final:** `0.7245`.
- **Mejor valor:** `0.7270` (época 87).
- **Lectura:** buen resultado; más bajo que mAP@50 porque esta métrica es bastante más dura.

### Losses (pérdidas)

Hay pérdidas de entrenamiento (`train/*`) y de validación (`val/*`):

- `box_loss`: error de ubicación de cajas.
- `cls_loss`: error de clasificación de clase.
- `dfl_loss`: error fino de regresión de caja (calidad del borde/ajuste).

**Regla general:** mientras más baja la loss, mejor.

En este entrenamiento:

- Las losses de entrenamiento bajan de forma clara de inicio a fin.
- Las losses de validación también bajan fuerte al principio y luego se estabilizan.
- No se ve una señal grave de colapso; hay oscilaciones normales.

---

## 5) Evolución del entrenamiento (cómo cambió con las épocas)

Comparando primera vs última época:

- Precision: `0.4989 -> 0.9599` (**+92.4%**).
- Recall: `0.4951 -> 0.8967` (**+81.1%**).
- mAP@50: `0.4618 -> 0.9595` (**+107.8%**).
- mAP@50-95: `0.2621 -> 0.7245` (**+176.4%**).

Interpretación:

- El mayor salto ocurre al principio y mitad del entrenamiento.
- En las últimas épocas, las métricas mejoran poco pero se vuelven más estables (comportamiento esperado cuando el modelo ya está cerca de su techo).

Estabilidad en últimas 10 épocas:

- Precision promedio: `0.9480` (min `0.9325`, max `0.9599`).
- Recall promedio: `0.9058` (min `0.8967`, max `0.9158`).
- mAP@50 promedio: `0.9606` (min `0.9595`, max `0.9635`).
- mAP@50-95 promedio: `0.7194` (min `0.7146`, max `0.7245`).

Esto sugiere que el modelo terminó en una zona estable.

---

## 6) Lectura práctica para alguien no experto

Si pensás el modelo como un “inspector”:

- **Precision alta**: casi no acusa de más (pocos falsos positivos).
- **Recall alto pero menor**: a veces se le escapa algo real.
- **mAP@50 muy alto**: globalmente detecta bien.
- **mAP@50-95 bueno**: cuando exigís cajas muy precisas, sigue funcionando bien, aunque hay margen de mejora.

Conclusión simple:

- El modelo está **bien entrenado y usable**.
- Si tu prioridad es no perder objetos reales, conviene ajustar umbral de confianza y validar en videos/cámara reales para subir recall sin disparar falsos positivos.

---

## 7) Riesgos y límites del análisis

- Este análisis usa métricas agregadas globales.
- No hay aquí detalle por clase (ejemplo: rendimiento separado por “arma” vs “cuchillo”).
- Las métricas del `csv` no reemplazan prueba en entorno real (iluminación, ángulos, movimiento, oclusiones).

---

## 8) Tabla final consolidada de métricas

| Métrica | Qué significa (simple) | Inicio (época 1) | Final (época 100) | Mejor valor | Época del mejor valor | Interpretación final |
|---|---|---:|---:|---:|---:|---|
| Precision (B) | De lo detectado, cuánto era correcto | 0.4989 | 0.9599 | 0.9599 | 100 | Muy alta, pocos falsos positivos |
| Recall (B) | De lo real, cuánto encontró | 0.4951 | 0.8967 | 0.9503 | 64 | Alto, pero con objetos que aún se escapan |
| mAP@50 (B) | Calidad global de detección (criterio más flexible) | 0.4618 | 0.9595 | 0.9643 | 90 | Muy alto desempeño global |
| mAP@50-95 (B) | Calidad global con criterio más estricto | 0.2621 | 0.7245 | 0.7270 | 87 | Bueno; hay margen en precisión fina de cajas |
| train/box_loss | Error de ubicación de cajas en entrenamiento | 1.2709 | 0.5457 | 0.5457 (mín) | 100 | Mejora clara de localización |
| train/cls_loss | Error de clasificación en entrenamiento | 2.6350 | 0.3124 | 0.3124 (mín) | 100 | Gran mejora de clasificación |
| train/dfl_loss | Error fino de caja en entrenamiento | 1.4379 | 0.9430 | 0.9418 (mín) | 98 | Mejora sostenida |
| val/box_loss | Error de ubicación en validación | 1.5656 | 1.0412 | 1.0045 (mín) | 92 | Mejora y luego estabilización |
| val/cls_loss | Error de clasificación en validación | 3.2630 | 0.5683 | 0.5455 (mín) | 96 | Mejora fuerte y estable |
| val/dfl_loss | Error fino de caja en validación | 1.5901 | 1.2076 | 1.1531 (mín) | 59 | Mejoró, luego osciló levemente |

---

## 9) Recomendaciones concretas

1. Probar el modelo en datos reales (videos/cámara) y medir casos de falla.
2. Ajustar `conf` según objetivo:
   - subir `conf` para menos falsos positivos,
   - bajar `conf` para capturar más objetos (más recall).
3. Generar análisis por clase para identificar si alguna clase rinde peor.
4. Si necesitás más recall o mejor caja fina, considerar:
   - más datos difíciles,
   - balance de clases,
   - modelo un poco más grande (por ejemplo, variante no tan “n”).

