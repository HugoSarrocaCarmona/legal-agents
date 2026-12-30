---
name: cerrar-pliego
description: Cierra un pliego del paso 5 de la Fase 2 (lectura a mano de los 10 pliegos desiertos) — revisa las anotaciones de Hugo contra el PDF, las vuelca del anotador al corpus, recuenta y actualiza el estado. Úsala cuando Hugo diga «lee mis anotaciones», «actualiza» o «cierra el pliego N».
---

# Cerrar un pliego

Dos fases, **en dos turnos distintos**. Hugo anota; Claude revisa; Hugo entiende el error; solo
entonces se corrige. No corregir en el mismo turno en que se señala el error: el valor del paso 5
está en que Hugo aprenda a ver el riesgo, no en que la tabla quede limpia.

Anotador: https://claude.ai/artifact/H3afyd3hCcDHgxdwczhNgC · colección `anotaciones` ·
campo `pliego` = número de orden de `corpus/pliegos-a-leer.csv` (no el lote).

## Fase 0 — al retomar la lectura

Encargo de Hugo (22/12/2026): **cada vez que se retome la lectura de un pliego, antes de nada,
recordarle lo que debe tener claro y los errores que no puede volver a cometer.** Breve, sin
repetir la lista entera si no hace falta: los que ha cometido en el último pliego primero.

Errores ya cometidos más de una vez, por orden de frecuencia:

1. **Olvidar la etiqueta de tramo.** Si cuando se pierde el contrato «ya me habían elegido» →
   `admision` + `tramo propuesta→formalización` en notas. Pliegos 1, 3 y 8.
2. **`como_se_falla` con la consecuencia dentro, o abstracto** («no me da tiempo»). Tiene que
   ser una escena: qué día, qué documento, qué hace el licitador. Pliegos 3 y 8.
3. **Describir el umbral en vez del fallo** (anormalmente baja: quedar bajo la media no cuesta
   nada; lo que cuesta es no justificar). Pliegos 3 y 8.
4. **`quien_controla` incoherente entre pliegos.** Anormalmente baja = `organo`. Ante la duda,
   buscar cómo se anotó lo mismo en un pliego anterior.
5. **Cita que no coincide con el fallo**, o que no contiene la consecuencia.
6. **«cl.» por «cuadro»** y anexos que se quedan en notas en vez de en `clausula`.
7. **`que_exige` copiado de la cláusula** en vez de una frase propia.
8. **Severidad antes de leer la cláusula de resolución.**
9. **No cruzar datos del cuadro.** Leer cada apartado suelto: en el pliego 4 se escaparon el CPV de
   la solvencia frente al del objeto, los importes con y sin IVA y el plazo frente a la fecha tope.

Al dar el mapa de páginas, Claude incluye el PPT desde la primera página: en el pliego 4 dejó
fuera la p3, que contenía una causa de exclusión.

Lo que debe tener claro: sin consecuencia no hay fila; las remisiones se siguen (Ctrl+F) antes
de declarar un hueco; en los cuadros, las casillas marcadas solo se ven en el PDF.

## Fase 1 — «lee mis anotaciones»

Leer las filas del pliego (`ArtifactData query`, `where pliego == N`) y contrastar cada una con
el PDF. Para cada error: qué está mal, por qué y cómo detectarlo la próxima vez. Comprobar:

1. **Cita = la frase que contiene la consecuencia**, literal y contigua (se admite «(…)»),
   empezando por el sujeto. Si el cuadro dice «declaración responsable», la consecuencia está
   en el requerimiento («retirado su oferta»).
2. **Cita y `como_se_falla` describen el mismo incumplimiento.**
3. **`como_se_falla` es concreto** —grabable en vídeo— y **no contiene la consecuencia**.
4. **`que_exige`**: una frase, en palabras de Hugo.
5. **`momento`** = cuándo se pierde el contrato o el dinero. Pregunta: «¿ya me habían
   elegido?». Si sí y aún no hay contrato → `admision` + nota `tramo propuesta→formalización`.
   Esa etiqueta, literal, es la que cuenta `scripts/corpus/recuento.py`.
6. **`quien_controla`**: `licitador` si haciéndolo todo bien se evita; `organo` si depende de
   su discrecionalidad; `tercero` si de ninguno de los dos.
7. **Severidad, después de leer la cláusula de resolución**: alta si cabe resolución,
   exclusión o prohibición de contratar; media si el dinero en juego está acotado; baja si es
   una molestia.
8. **`clausula`**: «cuadro N» o «cl. N» —no confundirlos— más la página del PDF.
9. **Sin consecuencia, no hay fila.** Antes de declarar un hueco, seguir las remisiones (Ctrl+F).
10. Si puede contradecir la ley: nota «posible divergencia, verificar en anclaje».

Si Hugo repite un error ya corregido en pliegos anteriores, decirlo.

## Fase 2 — «actualiza» / «todo claro»

1. Corregir las filas en el anotador: `ArtifactData batch` de `update`, cada una con su
   `if_version`. Nunca `set` (borraría campos que Hugo haya añadido).
2. Exportar: `ArtifactData query` del pliego con `out_dir` en el scratchpad.
3. Añadir al corpus:
   `python3 scripts/corpus/anexa_anotaciones.py <out_dir> --pliego N`
   (ordena por `creado`; se niega si el pliego ya está en el CSV).
4. Rellenar la fila N de `corpus/pliegos-a-leer.csv`: `pcap_descargado`, `riesgos_anotados`
   (número de filas) y `notas` (lo que el pliego enseña que los anteriores no).
5. Recontar: `python3 scripts/corpus/recuento.py`. Debe salir con código 0; si informa de
   incoherencias, se arreglan antes de seguir.
6. Actualizar el bloque «Avance» de `progress/ESTADO.md` **copiando las cifras del recuento**,
   no calculándolas a mano: avance n de 10, momento, tramo por pliego, cautela de listas,
   severidad. Siguiente pliego.
7. Commit «Cerrar el pliego N: K riesgos anotados» y push a la rama de trabajo. Recordar a Hugo
   que haga `git pull` antes de tocar nada en su PC.

## Lo que esta skill no hace

No decide la rúbrica, no fusiona `momento` y no reabre pliegos cerrados. Si un pliego nuevo
contradice una decisión anterior, se anota en `notas` y se plantea a Hugo; no se corrige en
silencio.
