# 📍 ESTADO DEL PROYECTO

**Punto de entrada. Leer esto primero, antes que cualquier otro documento del repo.**
Actualizado: 17/09/2026.

Este fichero se mantiene **corto a propósito**: es lo que se carga al empezar cualquier
conversación, y si crece deja de cumplir su función. Los detalles viven en los ficheros que
enlaza. Si algo se puede consultar cuando haga falta, no va aquí.

---

## El proyecto tiene una sola línea activa

**Analizador de riesgo de ejecución de pliegos (LCSP).** Responde una pregunta concreta desde
la posición del licitador: *¿qué me puede costar dinero si gano este contrato público?*

Reorientado el 09/09/2026. Antes era un analizador de contratos genérico sobre tres regímenes.
El motivo del giro está en
[`research/02-oportunidad-mercado-espanol.md`](../research/02-oportunidad-mercado-espanol.md) y
se resume en cuatro condiciones que solo coinciden aquí: corpus **abierto** (PLACSP, frente a un
CENDOJ que prohíbe descarga masiva y uso comercial), **volumen real**, un **destinatario que
paga** que no es abogado, y **ausencia de datos de cliente** — lo que mantiene el proyecto fuera
del Anexo III del Reglamento de IA y de las obligaciones de la Circular 3/2026 del CGAE.

| Línea | Estado | Referencia |
|---|---|---|
| **Pliegos** (fase 2) | **Activa** — esquema, métrica y datos de PLACSP cerrados; falta la rúbrica | [`standards/contratos.md`](../standards/contratos.md) · [`corpus/metrica.md`](../corpus/metrica.md) · [`scripts/placsp/`](../scripts/placsp/) |
| **Sentencias** (fase 1) | **Aparcada**, no bloqueada — ver corrección abajo | [`standards/sentencias.md`](../standards/sentencias.md) |
| **Vigilancia normativa** (fase 3) | Transversal, ámbito cerrado | [`ROADMAP.md`](ROADMAP.md) |

---

## Lo que se decidió el 09/09/2026

**1. La métrica, que era el bloqueo de la fase.** `risk_flags` no es un campo homogéneo: son
dos. Los flags **`normativo`** afirman una divergencia respecto de la LCSP y se comprueban
contra la ley —métrica exacta, umbral F1 ≥ 0,95—. Los **`valorativo`** afirman desproporción
dentro de lo legal y son juicio —precisión y exhaustividad con F₂, que pondera doble no
omitir—. **Se reportan por separado; agregarlos está prohibido.** Detalle, unidad de medida,
regla de emparejamiento y tamaños mínimos en [`corpus/metrica.md`](../corpus/metrica.md).

**2. El esquema v2.** `risk_flags` incorpora `clase`, `base_normativa`, `clausula_ref` y
`materia`; `missing_clauses` solo admite ausencias que alguna norma exija; y hay un vocabulario
cerrado de **16 materias** con su ancla en la LCSP verificada contra el BOE.

---

## Lo que dijeron los datos el 17/09/2026

Paso 1 ejecutado. Todo 2025 de la sindicación de la PLACSP —12 ficheros, 1,7 GB, 933.611
publicaciones— procesado con [`scripts/placsp/`](../scripts/placsp/). Cifras sobre **207.145
resultados (expediente, lote) con fecha en 2025**:

| | |
|---|---|
| Declaraciones de desierto | **18.808** — 9,08 % de los resueltos |
| └ **nadie se presentó** (0 ofertas) | **13.542 — 72,0 %** |
| └ hubo ofertas y aun así desierto | 5.266 — 28,0 % |
| &nbsp;&nbsp;&nbsp;└ **un solo licitador, excluido** | **3.651** — 69,3 % de los anteriores, 19,4 % del total |
| &nbsp;&nbsp;&nbsp;└ todas las ofertas eran de pymes | 3.397 — 64,5 % |

**La premisa era falsa para dos de cada tres casos.** El informe 2 dio por «causa identificada»
que los concursos quedan desiertos porque las pymes no pueden con la complejidad del pliego. En
el 72 % de los desiertos **no se presentó nadie**: la causa es anterior al pliego —precio
inviable, plazo, mercado inexistente— y ninguna herramienta de lectura la toca.

**Pero dentro del 28 % restante hay una población mejor definida de lo que se esperaba.** En
3.651 licitaciones se presentó **exactamente una empresa y fue excluida**. Ahí sí hay un fallo
observable ligado al documento, y es el único sitio donde una herramienta de lectura produce un
efecto medible en los datos abiertos.

**Consecuencia sobre el rumbo.** La línea activa se enunció como *riesgo de ejecución*: «¿qué
asumo si gano?». Los datos apuntan a un dolor anterior y más agudo, el **riesgo de admisión**:
«¿por qué han tirado mi oferta?». **La decisión entre los dos encuadres está abierta y es de
Hugo**, y se toma después de leer los diez pliegos, no antes.

**Tres cosas más que salieron, y que corrigen el histórico:**

- **El titular de 9.819 concursos era casi correcto en magnitud**: son **11.088 expedientes
  desiertos por completo** en 2025. Lo que no era correcto era la causa. El presupuesto de esos
  expedientes suma 2.880 M€, no los 4.011 M€ citados.
- **PLACSP no publica el motivo de cada desierto.** El consejo lo dio por hecho y no es cierto:
  falta en el 55 %. Lo que sí está en el 100 % es `ReceivedTenderQuantity`, y por suerte es el
  campo que decide. Todo el análisis se apoya en él.
- **Patrimonial (31,2 %), concesión de servicios (26,3 %) y administrativo especial (25,2 %)
  tienen tasas de desierto tres veces superiores a obras (12,1 %), servicios (8,4 %) y
  suministros (7,3 %).** Quedan fuera del corpus porque se rigen en todo o en parte por la LPAP
  y no por la LCSP — pero la anomalía queda registrada aquí.

---

## Siguiente tarea: los diez pliegos, y son de Hugo

> **Avance: 9 de 10.** Pliego 1 (ASEPEYO, CP00004/2025), 8 filas. Pliego 6 (Llíria, 1401Q/2025),
> 9 filas. Pliego 9 (Briviesca, 922/2025, obras), 15 filas. Pliego 10 (Gijón, 73234W/2024,
> servicios, repartido en CCP, pliego modelo y PPT), 11 filas. Pliego 2 (TRAGSA, TSA0079889,
> servicios de limpieza en altura), 18 filas. Pliego 7 (Junta de Castilla y León, A2025/010638,
> obras con fondos europeos y tramitación urgente), 10 filas. Pliego 3 (Puerto del Rosario, SS
> 35/25, lote 8 de vídeo proyección de un contrato mixto de 8 lotes), 8 filas. Pliego 8 (Zaragoza 2,
> SAS_Z2_2025_PA_141, lote 37 de mercaptopurina), 14 filas, cerrado el 26/12/2026. Pliego 4 (Intendencia de Asuntos
> Económicos Centro, 2025/ETSAE0038/00003080E, lote 1 de electrodomésticos), 12 filas, leído en
> frío y cerrado el 30/12/2026. Las 105 están en `corpus/anotaciones-pliegos.csv`. Siguiente y
> último: **pliego 5** (Mutual Midat Cyclops, N202500478, 158 págs), **en frío** (ver abajo). Método y marcadores en
> `corpus/PROTOCOLO-LECTURA.md`. El cierre de cada pliego sigue `.claude/skills/cerrar-pliego/SKILL.md`,
> y las cifras de este bloque salen de `python3 scripts/corpus/recuento.py`, no de contar a mano.
> **Al retomar, empezar por la Fase 0 de esa skill** (lo que Hugo debe tener claro y los errores
> que no puede repetir), por encargo suyo.
>
> **Pliego 8 (lote 37, una sola oferta y desierto, motivo no publicado).** Lo que enseña: el
> anexo VIII de precios máximos al que remite la cl. 2.1.4 está en blanco y el PPT da el precio
> con IVA; el PCAP calla la penalidad del 3 % del art. 150.2 LCSP; el contrato queda sin efecto,
> sin indemnización, si el SALUD adjudica de forma centralizada (`organo`, no `tercero`: es la
> misma Administración); los tres primeros días de demora en pedidos ordinarios no tienen
> penalidad; los «márgenes de calidad» cuyo incumplimiento resuelve el contrato no se definen en
> ningún sitio; el anexo XVI de causas de resolución está vacío y las causas hay que reunirlas de
> cinco sitios; y los sobrecostes por desabastecimiento no son penalidad, así que no tienen tope.
> Las casillas de los anexos (XII, XIII, XIV, cuadro Q) solo se leen en el PDF renderizado.
>
> **Hallazgo del pliego 8 — hipótesis del desierto del lote 37.** El criterio 1.1 del grupo 3
> (anexo XI, p62) excluye la oferta «si la muestra aportada es en frasco». Comprobado en CIMA
> (AEMPS, sección 6.5 de cada ficha técnica, 26/12): de las tres mercaptopurinas 50 mg
> comprimidos comercializadas, **Aspen y Qualix van en frasco de vidrio y Silver Pharma en
> blíster**. El pliego excluye 2 de los 3 productos del mercado: restricción fuerte de la
> competencia, pero no explica por sí sola el desierto (el motivo no está publicado; sería la causa
> si la única oferta era de un producto en frasco). Es el primer caso del corpus en que **el riesgo
> se detecta antes de licitar cruzando el pliego con un registro público**, y la respuesta del
> licitador afectado no es leer mejor sino impugnar el pliego (cuadro V: recurso especial ante el
> TACPA) o pedir aclaración. Apunta a una capacidad del producto que ningún pliego anterior
> sugería: **contrastar el pliego con registros públicos**, no solo leerlo.
>
> **Decidido el 24/12: los pliegos 4 y 5 se leen en frío.** Los mapas con preguntas guiadas de
> los pliegos 1–3 y 6–10 contaminan el patrón: parte de lo anotado se encontró porque Claude
> señaló dónde mirar. En el 4 y el 5 Claude da solo los rangos de página, sin preguntas, y hace
> su propia lectura por separado sin enseñarla. Al cerrar se compara: lo que solo ve Hugo (lo que
> aporta la lectura humana), lo que solo ve Claude (margen de aprendizaje) y lo común (la base
> fiable de la rúbrica).
>
> **Resultado del pliego 4 en frío** (detalle en `corpus/lectura-en-frio.csv`): 22 riesgos
> distintos, **7 vistos por los dos, 5 solo por Hugo y 10 solo por Claude**. Hugo encuentra los
> riesgos que una cláusula enuncia con palabras y se le escapan los que salen de **cruzar dos
> datos** (el CPV de la p46 con el de la p53, importes con y sin IVA, plazo y fecha tope). Claude
> buscó anomalías, se saltó cláusulas corrientes y **no leyó la p3 del PPT**, donde está la regla
> de exclusión más cercana al motivo publicado; además retiró un riesgo propio (marcas «tipo») que
> esa página desmiente. Ninguna de las dos lecturas basta sola. Los 10 de Claude **no** entran en
> `corpus/anotaciones-pliegos.csv`: dejaría de ser una lectura independiente. Es un solo pliego.
>
> **Pliego 5 en frío: lectura de Claude hecha y guardada el 31/12/2026**, antes de que Hugo
> anotara nada, en la colección `lectura_claude` (documento `p5`) del anotador. No se le enseña
> ni se le resume hasta que diga que ha terminado. Esta vez cubre el PPT entero.
>
> **La señal aguanta, con n = 9:** `momento` sale **62 de admisión, 42 de ejecución y 1 de
> valoración**. De las 62 de admisión, **26 caen entre la propuesta de adjudicación y la
> formalización** (4 del pliego 1, 5 del 2, 3 del 3, 2 del 4, 3 del 6, 2 del 7, 2 del 8, 3 del 9 y
> 2 del 10). Los pliegos 4 y 8 tienen tantas filas de ejecución como de admisión (6 y 6, 7 y 7). En el
> pliego 3 la garantía definitiva **no se puede subsanar**, y el pliego lo apoya en una resolución
> del tribunal de contratos de Canarias: primera cita de doctrina en el corpus. En el pliego 7
> la **urgencia reduce a la mitad** los plazos de ese tramo: 5 días hábiles para el requerimiento y
> la mitad de 15 para formalizar. En el pliego 2 el requerimiento pide **una póliza que no aparece
> en la solvencia**: el requisito solo se descubre al ganar. La única fila de `valoracion` (pliego
> 10, umbral mínimo de juicio de valor) tiene como consecuencia la exclusión: funciona como un riesgo
> de admisión.
>
> **El pliego 7 es el primero cuyo motivo publicado coincide con una fila anotada**: la única oferta
> llegó fuera de plazo (cl. 17). Y es el primero en que el cuadro remite a la consecuencia solo con
> un artículo («Atribución del compromiso adscripción art. 211.1.f: Sí»): la cita lleva esa línea.
>
> **Primer contrato de régimen privado** (pliego 2): Tragsa es medio propio, y efectos y extinción
> se rigen por el derecho privado (cl. 23). Aparece un riesgo que ningún pliego anterior tenía: el
> contrato cae si la Administración retira el encargo a Tragsa (`quien_controla` = `tercero`).
>
> **Cautela de recuento:** 5 filas de admisión del pliego 9 salen de una sola lista (cl. 14). Si
> se cuentan como una, la admisión baja a 58 de 101.
>
> **Cautela de método:** en el pliego 9, Claude redactó el criterio de 5 filas; en el pliego 10,
> Claude reescribió `como_se_falla` en 8 de las 11 filas y rehízo la de la garantía; en el pliego
> 2, Claude añadió 5 filas de ejecución (lo dicen sus `notas`) y reescribió `como_se_falla` en 9
> de las 13 de Hugo; en el pliego 7, las 10 filas las detectó Hugo, y Claude reescribió
> `como_se_falla` en 9 tras explicarle cada corrección; en el pliego 3, las 8 las detectó Hugo y
> Claude corrigió citas y `como_se_falla` tras explicárselo; en el pliego 8, las 14 las detectó
> Hugo con un mapa de preguntas guiadas, y Claude reescribió `como_se_falla` en 10 tras explicárselo
> y comprobó las casillas en el PDF renderizado; en el pliego 4, las 12 las detectó Hugo sin guía, y
> Claude corrigió citas, `que_exige` y notas (las contradicciones internas de tres filas son de
> Claude) y reescribió `como_se_falla` en la de salarios. Al agrupar hay que tenerlo presente: por
> eso el 4 y el 5 se leen en frío.
>
> **Regla de severidad fijada el 20/10/2026**: pierdes el contrato o te prohíben contratar =
> `alta`; pierdes dinero acotado = `media`; molestia = `baja`. **90 de 105 filas son `alta`**: la
> columna ya no discrimina. En el pliego 3 la demora se marcó `baja` (3 € al día) y hubo que
> volver a `alta` al leer la cláusula de resolución: la severidad no se fija antes de leer la
> resolución. El pliego 8 destapa un hueco: **dinero sin tope** (sobrecostes por desabastecimiento)
> no cabe en ninguna de las tres. Se revisa al inducir la rúbrica, no antes.

**Paso 2 — la rúbrica, inducida.** `corpus/rubrica-riesgos-lcsp.md` es un catálogo **cerrado**
—la métrica empareja por `id`— pero **se induce, no se deduce**: leer diez pliegos a mano,
anotar todo riesgo que aparezca, y **solo entonces** anclar cada uno a su artículo de la LCSP
verificado contra el BOE.

> Un catálogo deducido de la ley recoge lo que la ley regula. Uno inducido de documentos recoge
> **lo que los pliegos hacen**. Solo el segundo sirve para medir nada.

**Los diez pliegos ya no se eligen al azar.** `scripts/placsp/selecciona_pliegos.py` los saca de
la población «un solo licitador, excluido», restringidos a obras, servicios y suministros en
procedimiento abierto u abierto simplificado, y estratificados **un órgano por pliego** —que es
la mitigación del bloqueo nº 2—. La pregunta que hay que hacerle a cada documento es concreta:
**¿qué exigía este pliego que fuera razonablemente fácil de incumplir?**

---

## Dos bloqueos abiertos

**0. La premisa de la línea activa.** ✅ **CERRADO el 17/09/2026 con datos.** Ver más abajo: la
premisa quedó **parcialmente falsada**, y la línea activa sigue en pie pero apuntando a otra
población. Se conserva el enunciado del bloqueo porque su cierre cambió el rumbo.

**1. La `base_normativa` inventada.** Es el riesgo que introduce el giro y el más grave del
proyecto: un flag que cite un artículo de la LCSP que no dice lo que se le atribuye es la
versión contractual de la sentencia inventada. Tratado como **fallo duro con cero tolerancia**
—un solo caso bloquea la versión—. La mitigación es de proceso: cada `base_normativa` se
transcribe del texto consolidado del BOE al redactar la rúbrica, nunca de memoria.

**2. El sesgo por órgano de contratación.** Los pliegos se redactan sobre plantillas de cada
órgano. Un corpus concentrado en pocos órganos mide rendimiento sobre sus plantillas, no sobre
la contratación pública española. El inventario ya registra el órgano; falta estratificar por él
al muestrear.

---

## Alcance del corpus tras el giro

- **Vía A — PLACSP.** Única vía de evaluación. Es el producto. Objetivo: **30–40 pliegos
  anotados**, 15–20 por partición ciego-1 / ciego-2.
- **Vía B — CNMV.** **Cerrada en esta iteración.** Ya no es «diferida».
- **Vía C — condiciones generales.** Degradada a **fuente de criterios valorativos**. Las 9
  resoluciones aportan los cinco criterios transferibles; los 8 documentos de adhesión dejan de
  ser material anotable.

Ningún documento se depura por el giro: cambian de función, no de estado. Criterios de inclusión
en [`corpus/alcance.md`](../corpus/alcance.md); inventario con hashes en
[`corpus/inventario-contratos.csv`](../corpus/inventario-contratos.csv).

> **Corrección del 15/09/2026 — el TACRC es un corpus abierto.** El informe 2 dio por cerrada
> «la ley» como fuente de datos sin distinguir jurisdicción de doctrina administrativa. Las
> resoluciones del **Tribunal Administrativo Central de Recursos Contractuales** y de los
> tribunales autonómicos **se publican sin las restricciones del CENDOJ y sin prohibición de uso
> comercial**, y tratan exactamente de qué cláusulas de pliego se anulan. Eso es una fuente de
> verdad para los flags `valorativo` mucho mejor que las 9 resoluciones de consumo: en vez de
> opinar que una cláusula es desproporcionada, se cita que cláusulas de esa forma fueron
> anuladas. **Incorporar al redactar la rúbrica.**

---

## Corrección sobre la línea de sentencias

Se congeló el 09/09 con el argumento de que el CENDOJ hace inexplotable ampliar su corpus. **El
argumento estaba mal aplicado.** El aviso legal prohíbe la **descarga masiva y el uso
comercial**; no prohíbe leer. Medir generalización exige veinte o treinta sentencias leídas a
mano, que es precisamente lo permitido.

Consecuencia: el bloqueo histórico —el conjunto de test gastado— **sigue siendo reparable con
trabajo manual**. La línea se aparca por prioridad, no porque sea imposible medirla. Decir lo
contrario fue una racionalización cómoda y queda corregido aquí.

---

## La advertencia que condiciona todo el diseño

**`risk_flags` tiene que ser consciente del régimen.** El control de abusividad (arts. 82 y ss.
TRLGDCU) es derecho de **consumo** y solo opera frente a consumidores. Un adherente empresario
(Ley 7/1998) solo tiene control de incorporación y transparencia. Y nada de eso rige en un
contrato administrativo (LCSP).

**Una cláusula declarada abusiva por un juez no es una etiqueta transferible a un pliego.** De
la jurisprudencia se transfieren los *criterios* (desequilibrio, falta de reciprocidad,
opacidad, desproporción de la penalización, facultades unilaterales), nunca las
*calificaciones*. Por eso `risk_flags` lleva `regimen`, y por eso importar vocabulario de
consumo a un pliego es fallo duro.

**Corolario propio del régimen administrativo:** la desigualdad entre las partes no es un
defecto, es el régimen. La Administración tiene prerrogativas que la ley le atribuye. Señalar su
mera existencia como riesgo sería no entender el contrato.

---

## Regla operativa del corpus

**Nada se borra.** Todo documento excluido se mueve a `Inputs/_depurados/` con su motivo en el
inventario. `Inputs/` está en `.gitignore` y seguirá estándolo: contiene datos personales reales
que no deben entrar en un histórico inmutable. La protección es la copia externa (`robocopy` a
OneDrive) más los `sha256` del inventario.
