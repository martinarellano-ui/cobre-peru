# Origen y diccionario

Banco Central de Reserva del Perú, BCRPData. Consulta del 19 de diciembre de 2026. Descarga directa de conjuntos de datos vía API, sin credenciales ni extracción de páginas. Las [condiciones de uso](https://estadisticas.bcrp.gob.pe/estadisticas/series/ayuda/condiciones-de-uso) permiten su reproducción con atribución. No hay datos personales.

- [PN38782BM](https://estadisticas.bcrp.gob.pe/estadisticas/series/api/PN38782BM/json/2022-1/2026-12/esp): valor de las exportaciones mineras de cobre, millones de dólares FOB.
- [PN38783BM](https://estadisticas.bcrp.gob.pe/estadisticas/series/api/PN38783BM/json/2022-1/2026-12/esp): volumen de cobre exportado, miles de toneladas.

La consulta solicitó enero de 2022 a diciembre de 2026. Al descargar, el último mes devuelto por ambas series fue octubre de 2026. Cada JSON conserva la respuesta con sus decimales originales. No se completaron noviembre y diciembre de 2026 con ceros. Los datos del BCRP pueden revisarse.

| Campo | Tipo | Significado |
|---|---|---|
| name / fecha | texto / fecha | Período de la fuente, p. ej. Ene.2022. El día 1 identifica el mes, no un embarque. |
| anio, mes | enteros | Año y mes para filtrar periodos equivalentes. |
| fob_millones | decimal | Valor FOB mensual en millones de US$. No es utilidad. |
| miles_t | decimal | Miles de toneladas exportadas; no representan la carga bruta de la flota. |
| toneladas | decimal | miles_t × 1 000. |
| usd_t | decimal | fob_millones × 1 000 000 / toneladas. Para el periodo se dividen sumas; no es la cotización diaria. |
| dif_t, saldo_t | decimal | Diferencia mensual de toneladas frente al mismo mes de 2025 y suma acumulada desde enero. |

**Controles.** Limpiar espacios y fechas; convertir cadenas a números. Quitar repeticiones idénticas y detener el proceso ante meses contradictorios, faltantes, huecos o magnitudes no positivas. Conservar extremos verificados. Comparar la misma ventana en todos los años y no redondear antes de sumar.
