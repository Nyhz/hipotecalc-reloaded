# Revisión fiscal y legal — 1 de enero de 2027

Fecha normativa de corte: **01/01/2027** (`REVIEWED` en `src/fiscal/sources.ts`). Revisión de todo lo publicado desde la auditoría del 06/09/2026: motor fiscal, guías ES/EN, calculadoras, hubs, FAQs, mapas y gráficos.

## 1. Normas nuevas incorporadas

| Territorio | Norma | Cambio aplicado (motor y guías) |
|---|---|---|
| Estado | RDL 29/2026, de 6 de octubre (BOE-A-2026-20823), convalidado el 12/11/2026 (BOE-A-2026-23755) | Coeficientes máximos de plusvalía desde 01/12/2026 (art. 10); IVA 4 % para vivienda protegida con calificación permanente o indefinida entregada por promotor desde 01/12/2026 (art. 7); IVA 10 % en alquileres turísticos de ≤30 noches y recargo de IBI a viviendas turísticas en zonas tensionadas; escala 1,1/1,5/2/3 % de imputación de rentas desde 2027; préstamo TU CASA (art. 19). |
| Andalucía | Ley 5/2026 (Presupuesto 2027), DF 5.ª, BOJA ext. 25 de 30/12/2026 | ITP general 7 → 6,75 %; límites de los tipos reducidos 150.000 → 200.000 € y 250.000 → 300.000 €; AJD reducido con los mismos límites. Fin del régimen de borrascas (31/12/2026). Citas de artículos corregidas. |
| Aragón | Ley 1/2026 (Presupuestos 2027), art. 67, BOA 250 de 30/12/2026 | AJD 1,45 % persona física; bonificación AJD 50 % (<36 primera vivienda, discapacidad ≥65 %, violencia de género, ≤225.000 €); familia numerosa: renta 55.000 €, sin requisito de superficie, venta 2+2 años, AJD 70 %. Añadida la bonificación AJD 30 % de 2026 que faltaba. |
| Asturias | Ley 10/2026 (Presupuestos 2027), art. 37, BOPA 251 de 31/12/2026 | ITP y AJD 0 % sobre los primeros 150.000 € de la primera vivienda habitual ≤300.000 €; recargos 10/12/14 % (ITP) y 1,5/2 % (AJD) con 2/3/4+ viviendas; edificios turísticos 25/30 %; corrección de salto de tramo. |
| Castilla-La Mancha | Ley 10/2026, DA única, DOCM 236 de 10/12/2026 | Régimen de la Ley 1/2026 retroactivo a 01/01/2026 (una sola versión desde esa fecha). Corregida la prioridad joven (3 %) frente a despoblación intensa (4 %). |
| Castilla y León | Ley 1/2026 de Medidas Tributarias, BOCYL 249 de 29/12/2026 | Reducido 4 → 3,75 % con víctimas de violencia contra la mujer; primera vivienda para todos (excepción FN/discapacidad/víctimas); 0,01 % rural sin límite de edad, ≤20.000 hab. y ≤200.000 €. |
| Cataluña | Ley 11/2026 (en vigor 14/07/2026) y criterio ATC (Resolución DGTJ 2/2026) | Definición de gran tenedor (inmuebles urbanos, zonas tensionadas sumadas); exclusión del 20 % si el gran tenedor compra su vivienda habitual; segunda lista rural PRE/3375/2026. |
| C. Valenciana | — | DANA y Campanar terminaron el 31/12/2026; guías actualizadas. |
| Extremadura | Ley 3/2026 (Presupuestos 2027), DF 2.ª, DOE 250 de 31/12/2026 | Art. 41: 4 → 3,5 % (jóvenes, familia numerosa, discapacidad) con prioridad sobre el 4 % rural y VPO. |
| Galicia | Lei 8/2026 de medidas fiscais, DOG 250 de 31/12/2026 | AJD general 1,2 % (1,5 % si precio >350.000 € u otra vivienda); deducción 100 % AJD en primera transmisión de VPO no exenta; monoparental sin inscripción registral. |
| Madrid | Ley 12/2026 (Presupuestos 2027), DF 2.ª, BOCM 311 de 29/12/2026 | ITP 4 % / AJD 0,4 % para menores de 40 en vivienda habitual ≤450.000 €; incendios Sierra Oeste 100 % (23/07/2026–23/07/2029); corrección del art. 37 en AJD. |
| Navarra | Ley Foral 22/2026, BON 263 de 31/12/2026 | Vivienda habitual 3 % (2 % en despoblación) en pleno dominio, ≤250.000 € (350.000 € en zona tensionada) y ≤35 % de otra vivienda; desaparece el 5 % familiar. |
| País Vasco | NF 28/2026 Álava (BOTHA 148, desde 23/12/2026); NF 7/2026 Gipuzkoa (BOG 246, desde 29/12/2026); NF de medidas tributarias de Bizkaia (desde 01/01/2027) | Escala por viviendas tras la compra (Álava/Gipuzkoa 5/7/10 %; Bizkaia 5/6/7 %) en lugar del 6 %; 1,75 % para menores de 36 en los supuestos del 2,5 %; Álava admite la venta en dos años. |
| Canarias | Decreto ley 13/2026, BOC 260 | La Palma 0 % ITP-AJD hasta devengos de 31/12/2027. |
| Cantabria, Murcia, Baleares, La Rioja, Ceuta, Melilla | Presupuestos prorrogados o sin cambios de vivienda | Solo actualización de año y fuentes. Cantabria: AJD 0,1 % de VPO no exenta sin exigir vivienda habitual. |

## 2. Motor y calculadoras

- `REVIEWED = 2027-01-01`; el aviso de fecha posterior a la revisión ya no lleva la fecha fija.
- Nuevos campos: `calificacionPermanente`, `viviendasTrasCompra`, `zonaTensionada` y el supuesto `sierra-oeste-2026`.
- Tarifas por valor total con corrección de salto (`smoothBands`): AJD de Madrid (art. 37) y escalas de Asturias desde 2027.
- Plusvalía: tabla del art. 10 del RDL 29/2026.
- Calculadora de préstamo: la regla del 35 % ya no se atribuye como recomendación del Banco de España.

## 3. Contenido, mapas y gráficos

- 36 guías regionales, hubs ES/EN, plantillas regionales, guías de gastos, no residentes, aval ICO, blog de hipoteca sin entrada, calculadoras de ITP, gastos y plusvalía.
- Mapas nacional y regionales regenerados con el motor (caso de 200.000 €, revisión 01/01/2027); ficheros `itp-mapa-espana-2027.*` y `itp-map-spain-by-region-2027.*`.
- Gráfico de ahorro necesario regenerado con `scripts/charts/make_savings_chart.py` (Andalucía 6,75 %).
- Para reproducir las imágenes con la tipografía original: `MATPLOTLIBRC` apuntando a un fichero con `font.sans-serif: DejaVu Sans`.

## 4. Verificación

- `npm test`: 342 pruebas, 0 fallos. `npm run lint` y `npm run typecheck:fiscal`: correctos.
- `npm run build`: 149 páginas. `node scripts/qa-fiscal-build.mjs`: 36 regionales, 660 JSON-LD, 0 imágenes ausentes.

## 5. Puntos pendientes de confirmar en la próxima revisión

- Navarra (LF 22/2026) y Bizkaia: el BON y el BOB no eran accesibles desde el entorno; condiciones tomadas del texto aprobado y de varias fuentes coincidentes. Contrastar con el boletín.
- Bizkaia: no se aplica un posible 3 % para menores de 36 fuera de los supuestos del 2,5 % (informaciones contradictorias).
- Navarra: los tipos del 8/10/15 % para titulares de varias viviendas se explican en la guía, pero no están automatizados.
- Asturias: interacción de los recargos por número de viviendas con los tipos reducidos (el motor aplica el recargo).
- Murcia: AJD 0,1 % del Plan de Vivienda Joven (art. 7.3) no modelado.
- Ceuta: IPSI de la vivienda nueva sin verificar en ordenanza.
- Avales autonómicos de «hipoteca sin entrada»: la tabla es una foto de julio de 2026.
- Galicia: el tipo general anterior a 2024 que cita la guía (10 %) podría ser el 9 %.
- Hacienda aún no ha publicado «Tributación Autonómica. Medidas 2027».
