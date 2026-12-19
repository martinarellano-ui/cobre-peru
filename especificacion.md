# Cobre peruano: ¿más dólares significan más toneladas?

Idea inicial: comparar el desempeño de las exportaciones mineras para orientar decisiones de transporte. Primera propuesta: distinguir valor y volumen de un solo metal, el cobre. El primer corte abarcaba nueve meses. Con la API ya es posible comparar enero a octubre en ambos años.

**Pregunta principal.** ¿El aumento del valor FOB de las exportaciones peruanas de cobre entre enero y octubre de 2026, frente al mismo periodo de 2025, vino acompañado de un aumento de las toneladas exportadas?

**Usuario y decisión.** El responsable de una empresa de transporte minero quiere decidir si corresponde revisar la capacidad de su flota. La información nacional da contexto, pero no reemplaza los contratos por ruta ni permite estimar viajes o pronosticar demanda.

| Pregunta de análisis | Cálculo | Figura |
|---|---|---|
| ¿Cuánto cambiaron el valor FOB, las toneladas y el valor por tonelada? | Tasas interanuales de acumulados comparables y de su cociente | Barras con eje común en porcentaje |
| ¿Qué mes cambió el signo del saldo de volumen? | Diferencias mensuales en toneladas y acumulado desde enero | Barras divergentes por mes |
| ¿Cómo se compara el valor por tonelada con los cuatro periodos previos? | Dólares FOB acumulados entre toneladas acumuladas | Serie de cinco puntos anuales |

**Plan.** Obtener dos series BCRPData, tipar y validar cada una, unir por mes, comparar los diez primeros meses de cinco años, exportar tablas y tres figuras, generar la página a partir de las salidas y publicar. No se ajusta un modelo causal o predictivo.

**Criterios.** 58 meses por serie con cobertura continua; una fila por mes al unir; 50 meses comparables; comprobación de totales con una segunda suma sobre el JSON; figuras con título, ejes y fuente; selector y descargas sin cálculos en JavaScript; acceso público a la página y al repositorio comprobado por separado.

Plan preparado con la guía [Inicia tu proyecto de datos](https://github.com/santiagozevallosq/inicia-tu-proyecto/tree/main/skills/inicia-tu-proyecto-datos).
