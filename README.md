# Cobre peruano: más dólares, menos toneladas

¿El aumento del valor exportado se tradujo en más toneladas? De enero a octubre de 2026 el valor FOB creció **38,74 %** frente al mismo periodo de 2025. El volumen cayó **3,22 %** y el valor por tonelada aumentó **43,36 %**. La decisión de ampliar una flota requiere contrastar los contratos y la capacidad de cada ruta.

[Ver la página interactiva](https://cobre-peru-exportaciones-2026.pairedcarnation6.chatgpt.site) · [Fuente y variables](datos.md) · [Pregunta y plan](especificacion.md)

## Cómo reproducir el análisis

Descargar o clonar el repositorio. Abrir una terminal en la carpeta que contiene este README. Se probó con Python 3.12. Se recomienda usar un entorno virtual.

```sh
python -m pip install -r requirements.txt
python analysis/analisis.py
```

La ejecución usa la copia original de BCRPData incluida en el repositorio, sin conexión después de instalar las librerías. Abrir **docs/index.html** en el navegador. El selector solo alterna entre resultados que Python ya calculó. La web incluye los tres gráficos y permite descargar los CSV.

Para volver a consultar la API sin cambiar los datos usados en el informe:

```sh
python analysis/analisis.py --consultar
```

Este comando guarda las nuevas consultas en outputs/consulta_*.json, informa si coinciden con las copias y reproduce los resultados originales. Las revisiones del BCRP pueden generar diferencias. El corte del estudio permanece en octubre de 2026.

## Qué revisar

- **data/raw/**: respuestas originales de las series de cobre del [Banco Central de Reserva del Perú](https://estadisticas.bcrp.gob.pe/estadisticas/series/), PN38782BM (millones de US$ FOB) y PN38783BM (miles de toneladas). Consulta: 19/12/2026.
- **analysis/**: obtención, limpieza, cálculos, figuras y generación de la web en Python. La plantilla incluye estilos y el selector mensual.
- **data/clean/**: 58 meses con información de ambas series y un subconjunto de 50 meses comparables, enero a octubre de 2022 a 2026.
- **outputs/**: controles, tablas, cifras de resumen y gráficos en PNG. Las tablas CSV usan coma entre campos y punto para los decimales.
- **docs/**: página autónoma; también se puede publicar en GitHub Pages desde la carpeta /docs.
- **memory.md**: decisiones tomadas y verificación de los cálculos.

## Cómo comprobar la conclusión

En [meses.csv](outputs/meses.csv), el saldo de volumen era positivo en septiembre (+11 848 t). La diferencia de octubre (−84 496 t) llevó el saldo de los diez meses a −72 648 t. Los totales se calculan antes de redondear. El programa vuelve a sumar los números de los JSON con Decimal y compara los cuatro acumulados en [verificacion.csv](outputs/verificacion.csv). El valor unitario es el cociente de los dos acumulados, no un promedio simple de precios mensuales.

![Variaciones porcentuales de las exportaciones de cobre](outputs/01_variacion.png)
