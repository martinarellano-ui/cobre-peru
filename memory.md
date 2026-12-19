# Decisiones y verificación

**19 de diciembre de 2026.** El punto de partida fue analizar el cobre para orientar una decisión de transporte. La IA ayudó a formular las preguntas, preparar el código, elaborar los gráficos y redactar las interpretaciones. Se usaron los documentos iniciales de planificación para definir la unidad de análisis y la comparación.

- Se mantuvo la distinción entre valor FOB y volumen. Se amplió el primer corte de septiembre a octubre para ambos años y se usó la API con sus decimales originales.
- Con pandas se revisaron dos series de 58 meses, sin faltantes ni duplicados. Se conservaron las 116 observaciones y se unieron por mes. De las 58 fechas, 50 pertenecen a enero–octubre. El resto se conserva en el histórico.
- Se contrastaron las cuatro sumas de 2025 y 2026 con Decimal aplicado a los JSON originales. Se verificó que las diferencias mensuales sumen la diferencia acumulada y que el volumen por el valor unitario reproduzca el valor FOB.
- La inclusión de octubre cambió el signo del saldo de volumen. Por eso se evita traducir montos en flota requerida. El nivel nacional no permite calcular los viajes de una empresa.
- La página pública se comprobó en el navegador. El selector permite contrastar septiembre con octubre. Al revisar una copia del repositorio se debe confirmar que estén las carpetas analysis, data, docs y outputs.
