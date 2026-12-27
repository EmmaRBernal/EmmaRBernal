# Inflación y poder de compra en Lima Metropolitana

[English summary](EN.md) · [Volver a la portada](../../README.md)

**Pregunta.** ¿Cuánto poder de compra conservó en diciembre de 2025 un monto de S/ 1 000 que permaneció fijo desde diciembre de 2021?

**Respuesta.** Conservó un 86,29 % de su poder de compra inicial. En promedio, ese dinero compraba en 2025 lo que costaba S/ 862,89 en 2021. Para comprar el equivalente a la canasta inicial de S/ 1 000 se necesitaban S/ 1 158,90 en 2025.

![Inflación y poder de compra](comparacion.svg)

## Qué miden los datos

Se comparan cinco cierres de diciembre. El índice de precios al consumidor (IPC) mide el nivel de precios de la canasta de referencia. La inflación anual mide cuánto cambió ese índice respecto del diciembre anterior. Una tasa positiva más baja indica que los precios siguieron creciendo a menor ritmo.

| Diciembre | IPC | Inflación anual oficial | Costo equivalente en soles | Poder de compra en soles de 2021 |
| --- | ---: | ---: | ---: | ---: |
| 2021 | 100,00 | Año base | 1 000,00 | 1 000,00 |
| 2022 | 108,46 | 8,46 % | 1 084,60 | 922,00 |
| 2023 | 111,97 | 3,24 % | 1 119,70 | 893,10 |
| 2024 | 114,17 | 1,97 % | 1 141,70 | 875,89 |
| 2025 | 115,89 | 1,51 % | 1 158,90 | 862,89 |

Se usa diciembre de 2021 como referencia y se omite su variación anual. Se eligió 2025 para comparar cuatro años completos desde la base del índice.

## Cómo se obtiene el resultado

1. El nivel de precios aumentó un 15,89 % entre ambos extremos. El factor acumulado fue 115,89 ÷ 100 = 1,1589.
2. La canasta que costaba S/ 1 000 pasó a costar 1 000 × 1,1589 = S/ 1 158,90.
3. Para expresar S/ 1 000 de 2025 en soles de 2021 se divide entre el mismo factor. El resultado es S/ 862,89.
4. La pérdida porcentual fue 100 × (1 − 100 ÷ 115,89) ≈ 13,71 %. La subida de precios y la caída del poder de compra tienen bases distintas.

## Comprobación de las cifras

El gráfico usa la tasa publicada para cada diciembre. El programa también la aproxima con los niveles del IPC disponibles a dos decimales. Para 2024, 100 × (114,17 ÷ 111,97 − 1) se redondea a 1,96 %. La serie oficial indica 1,97 %. Esta diferencia de 0,01 puntos porcentuales es compatible con la precisión limitada de los índices. Las dos cifras quedan visibles en [resultados.csv](resultados.csv).

## Alcance

Este ejercicio describe el promedio de la canasta del IPC de Lima Metropolitana. Cada hogar tiene gastos distintos. Las cifras no miden cambios en salarios reales ni determinan las causas de la inflación. El monto fijo es un supuesto ilustrativo.

## Datos y reproducción

Se utilizaron dos series públicas de [BCRPData](https://estadisticas.bcrp.gob.pe/estadisticas/series/), consultadas el 26 de diciembre de 2026.

- [PN38705PM · IPC de Lima Metropolitana, diciembre de 2021 = 100](https://estadisticas.bcrp.gob.pe/estadisticas/series/mensuales/resultados/pn38705pm/html). Se seleccionaron los cierres de diciembre de 2021 a 2025.
- [PN01272PM · Variación acumulada del IPC en el año](https://estadisticas.bcrp.gob.pe/estadisticas/series/mensuales/resultados/PN01272PM/html). Se eligieron únicamente los cierres de diciembre de 2022 a 2025, cuando la tasa acumulada corresponde al año completo.
- [INEI · Informe de precios de enero de 2026](https://www.gob.pe/institucion/inei/informes-publicaciones/7577889-informe-de-precios-n-1-enero-2026-variacion-de-los-indicadores-de-precios-de-la-economia). Referencia adicional para el cierre de 2025.

Desde la raíz del repositorio, con Python 3.9 o superior, ejecuta este comando.

```bash
python casos/ipc-lima/analisis.py
```

En Windows también puedes usar `py` en lugar de `python`. El programa lee [ipc.csv](ipc.csv) y regenera [resultados.csv](resultados.csv) y [comparacion.svg](comparacion.svg) sin paquetes externos. El cálculo funciona sin conexión. La gráfica está diseñada para los cinco cierres indicados.

## Comprobaciones

Desde la raíz, ejecuta `python casos/ipc-lima/test_analisis.py`. Las [cinco pruebas](test_analisis.py) comprueban el año base, el resultado de 2025, el redondeo de 2024, la detección de una tasa incompatible y la concordancia de la tabla exportada. No sustituyen el contraste con las series originales.

**Autoría.** Ejemplo didáctico preparado con asistencia de IA en la selección de datos, el código, la visualización y la redacción. Las cifras originales pertenecen a sus respectivas fuentes.
