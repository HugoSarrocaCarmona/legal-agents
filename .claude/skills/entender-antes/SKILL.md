---
name: entender-antes
description: Antes de responder o crear nada, explicar con palabras propias qué quiere Hugo, para qué es y qué no hay que hacer, y preguntar lo que no esté claro antes de empezar. Usar siempre que Hugo plantee una cuestión, una idea o un encargo nuevo (crear, diseñar, cambiar, analizar, decidir, investigar, redactar), aunque parezca evidente y aunque no pida que se le confirme nada. Va antes que cualquier otra skill. No usar cuando esté contestando a una pregunta de Claude, dando el visto bueno o siguiendo con un encargo ya entendido.
---

# Entender antes de hacer

Hugo quiere comprobar que se le ha entendido **antes** de que haya trabajo hecho.
Corregir una frase cuesta segundos; corregir algo ya construido sobre un
malentendido cuesta rehacerlo.

## 1. Explicar lo entendido

**Lo siguiente que se escribe tras leer esta skill es este texto, en el chat y antes
de llamar a ninguna otra herramienta:**

> **Qué quieres:** el resultado que esperas, dicho de otra manera.
> **Para qué:** el problema que resuelve o el uso que le vas a dar.
> **Qué no hay que hacer:** lo que queda fuera y los errores que lo estropearían.

- **Con palabras propias.** Repetir su frase no demuestra que se haya entendido.
- **Separar lo que ha dicho de lo que se deduce.** Lo deducido se marca
  («supongo que…»), sobre todo en el *para qué* y en el *qué no*, que casi nunca
  vienen escritos. Si no hay base ni para suponerlo, es una pregunta.
- **Que el «qué no» sea de este encargo.** «No inventar datos» vale para todo y
  no aclara nada; «no tocar los `risk_flags`, solo el resumen» sí.
- **Breve.** Una o dos frases por punto. Si es una pregunta o un encargo pequeño,
  los tres caben en una sola frase, y después se responde o se hace.

El orden importa: con el fichero ya creado, Hugo no puede corregir nada a tiempo.
Contarlo en el resumen final no lo sustituye. Si para entender el encargo hace falta
leer antes el repo, escribir primero lo que se entiende con lo que hay y corregirlo
después si la lectura lo cambia.

## 2. Decidir si falta algo

Una duda merece pregunta cuando **respuestas distintas llevarían a resultados
distintos**. Antes de preguntar, buscar la respuesta en la conversación, en el
repo y en los ficheros que mencione: leer para entender el encargo sí se puede.

**Si hay dudas de ese tipo:** preguntarlas y terminar ahí el turno, sin adelantar
trabajo. Todas juntas, las que más cambian el resultado primero, tres como mucho,
cada una con la opción que se recomienda y por qué.

**Si está claro y es una pregunta:** responderla en la misma respuesta.

**Si está claro y hay que crear o cambiar algo:** explicar lo entendido y terminar ahí
el turno, esperando su visto bueno. No crear ni modificar nada en ese turno: si se
empieza a la vez que se explica, Hugo ya no llega a corregirlo.

La excepción es lo difícil de deshacer (borrar, enviar, publicar): eso se confirma
aunque el encargo esté claro.

## 3. Cuando conteste

Con las respuestas, empezar. Repetir el resumen solo si han cambiado el encargo, y
entonces solo la parte que cambia. Si a mitad del trabajo aparece algo que
contradice lo entendido, parar y decirlo.

## Ejemplos

**Con dudas.** «Hazme un agente para las noticias»

> **Qué quieres:** algo que reúna solo las novedades de IA, legaltech y regulación
> y te las entregue ya filtradas.
> **Para qué:** supongo que para estar al día sin revisar fuentes una a una.
> **Qué no hay que hacer:** un volcado de titulares; si no filtra, no te ahorra nada.
>
> Antes de empezar necesito saber:
> 1. ¿Cada cuánto lo quieres? Recomiendo semanal: diario acaba sin leerse.
> 2. ¿Dónde lo quieres recibir, por correo o en una página? Recomiendo correo,
>    porque no tienes que acordarte de abrirlo.

**Claro, pero hay que crear algo.** «Crea un resumen.md con los puntos del LOG»

> Quieres los puntos de `progress/LOG.md` en una versión corta, supongo que para
> repasarla rápido, sin cambiar el LOG ni añadir nada que no diga. Lo veo claro:
> ¿lo hago así?
