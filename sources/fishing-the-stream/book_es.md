---
title: "Pescando en la corriente"
subtitle: "Notas de campo sobre la reconstrucción de la arquitectura de ChatGPT a partir del comportamiento del cliente"
author: "Evgeniy Tyurkin"
lang: es
series: "Fábrica de Absurdos · Café de la Luna · Serie de investigación"
rights: "© 2026 Evgeniy Tyurkin"
---

# Pescando en la corriente

## Notas de campo sobre la reconstrucción de la arquitectura de ChatGPT a partir del comportamiento del cliente

**Evgeniy Tyurkin**  
**18 de septiembre de 2026**

> **Las pruebas están disponibles a petición.**

---

**CAFÉ DE LA LUNA · SERIE DE INVESTIGACIÓN**  
**0–10 · Edición del autor**  
**No está a la venta**

Eternal Cycle Press  
Krasnoyarsk · 1979

© 2026 Evgeniy Tyurkin  
Todos los derechos reservados.

---

Pasé parte de las últimas semanas haciendo algo que se parecía menos a la ingeniería inversa que a pescar.

Nada de olfatear la red.
Nada de capturar protocolos.
Nada de telemetría privilegiada.

Solo mirar el cliente con mucho cuidado.

Un mensaje de estado aparecía durante un segundo:

```text
Compiling song interpretations
```

Luego otro:

```text
Streaming interrupted. Waiting for the complete message...
```

A veces el pez era lo bastante grande para fotografiarlo.

A veces brillaba una vez y desaparecía antes de que mis dedos llegaran a los botones de captura de pantalla.

La grabación de pantalla se convirtió en una red.

El cliente se convirtió en un río.

Y el trabajo consistía simplemente en quedarse sentado allí el tiempo suficiente para notar lo que pasaba flotando.

Ese es el método detrás de estas notas de campo.

No tuve acceso interno a los sistemas de OpenAI, ni documentación interna, ni capacidad de inspeccionar servicios de producción. Todo aquí procede del comportamiento visible del producto, capturas de pantalla, experimentos repetidos y una regla:

> **La observación no es la arquitectura.**

Un síntoma reproducible puede justificar una hipótesis.

No revela mágicamente la implementación.

Esa distinción importa, porque los sistemas de caja negra son muy buenos invitando explicaciones elegantes que en realidad no son pruebas.

Aun así, si miras el tiempo suficiente, algunos patrones dejan de parecer coincidencias.

Y algunos se convierten en errores.

Las observaciones siguientes son la captura de esta investigación, no una promesa de seguir pescando indefinidamente.

El relato sigue la investigación en orden más o menos cronológico: primero artefactos y contexto, luego enrutamiento y comportamiento de herramientas, después fallos y recuperación, y por último los límites que expuso una conversación de larga duración. Las cadenas de interfaz y los mensajes de usuario que no estaban en inglés se traducen al español en la prosa y las tablas; las capturas conservan la formulación original.

---

# 1. Todo empezó con una ruta

Una de las primeras pistas era casi vergonzosamente pequeña.

Una imagen generada salió a la superficie con una ruta de aspecto local:

```text
/mnt/data/generated_image.png
```

Más tarde volvieron a aparecer rutas `/mnt/data/...` parecidas.

Lo interesante no era que existieran rutas de tipo Unix.

Lo interesante era que la ruta se filtrara en absoluto a la capa visible para el usuario.

### Observado

- `/mnt/data/...` a veces aparecía directamente en la interfaz.
- La ruta podía seguir visible después de que la imagen subyacente ya no fuera accesible.
- Conocer la ruta no implicaba acceso a los bytes que había detrás.
- La misma ruta podía existir más tarde solo como texto.

Eso me obligó enseguida a hacer una distinción que había estado ignorando por pereza:

```text
description != filename != path != metadata != bytes
```

Un sistema puede recordar que un artefacto existió sin seguir poseyendo el artefacto.

### Hipótesis de trabajo

La ruta pertenece a algún entorno de ejecución temporal, espacio de trabajo montado, caja de arena o sistema de archivos local a la tarea.

**No** sé si eso significa Docker, una máquina virtual, un contenedor por conversación, un entorno por tarea o algo más complicado.

La afirmación segura es mucho más pequeña:

> **El conocimiento del archivo y el acceso al archivo tienen vidas distintas.**

En mi abreviatura de notas de campo:

> **La ruta se conoce. El paradero no.**

---

# 2. Los archivos temporales y el estado de la conversación envejecen de forma distinta

Los artefactos generados a veces desaparecían mientras sus rastros textuales sobrevivían.

En unas cuantas observaciones, la vida parecía ser más o menos parte de un día. Eso dista mucho de bastar para afirmar un TTL fijo.

Lo que importaba era la separación.

### Observado

- una conversación podía seguir refiriéndose a una imagen vieja después de que la imagen misma fuera inaccesible;
- un turno posterior podía recordar lo que representaba el artefacto;
- los bytes del artefacto no sobrevivían necesariamente junto a su descripción conversacional.

### Hipótesis de trabajo

Los artefactos temporales probablemente están sujetos a limpieza, recolección de basura, expiración TTL, desmantelamiento del espacio de trabajo o alguna combinación.

La representación textual o semántica sobrevive más porque pertenece a un subsistema distinto.

Eso me llevó a uno de mis nombres favoritos para el contexto viejo:

### La Nevera

No el «almacenamiento en frío».

Eso suena demasiado a nombre real de un componente interno.

**Nevera** es claramente una metáfora.

Y si algo se queda allí demasiado tiempo, entra en:

> **Museo de la Comida Caducada**
> *Parte del contenido puede seguir siendo editable.*

No es solo un chiste.

Captura un comportamiento útil: el contexto viejo puede dejar de estar activo y seguir siendo recuperable, resumible o reutilizable más tarde.

Caducado no significa inútil.

---

## 2.1 Pegar no siempre es texto

Otra pista salió a la superficie mientras trabajaba con un archivo web pegado.

En iOS, el contenido web enriquecido pegado no se comportaba como un simple bloque de texto en línea. El cliente expuso brevemente una secuencia de mensajes de estado:

```text
Inspecting webarchive file structure
```

luego:

```text
Parsed webarchive metadata and extracted plain text content
```

y más tarde:

```text
Searching the Latest Uploaded File
```

La formulación es inusualmente sugerente.

Un modelo mental ingenuo de pegar sería:

```text
clipboard text
-> prompt
```

El comportamiento visible es más coherente con algo como:

```text
rich clipboard/web content
-> .webarchive artifact
-> upload/file reference
-> metadata + text extraction
-> resolve the uploaded artifact
-> continue the task using extracted content
```

Eso **no** prueba la implementación exacta.

Las etiquetas de estado pueden ser resúmenes legibles para humanos generados para la interfaz, más que nombres literales de funciones internas.

Pero la conclusión de comportamiento es útil:

> **Pegar no siempre es texto. A veces primero se convierte en un archivo.**

Eso también explica una clase de comportamiento de interfaz por lo demás extraño: un usuario puede pensar que pegó contenido directamente en una conversación, mientras el producto puede materializar primero ese contenido como un artefacto de tipo archivo y pasarlo por la misma maquinaria de ingestión que se usa para las subidas.

La frase especialmente interesante es:

```text
Searching the Latest Uploaded File
```

porque sugiere una separación entre:

- crear o subir el artefacto;
- analizarlo;
- y resolver qué artefacto debe consumir la tarea actual.

Es otro ejemplo pequeño del tema más amplio de esta investigación:

lo que parece una sola acción del usuario puede desplegarse en varias operaciones asíncronas con vidas y modos de fallo distintos.

# 3. El historial de conversación no es el contexto activo

Otro error conceptual temprano fue tratar «la conversación» como si fuera idéntica a «lo que el modelo ve ahora mismo».

El comportamiento observado sugiere fuertemente lo contrario.

Un modelo mental más útil es separar:

```text
full conversation history
active context for this turn
persistent user-level memory
retrieved older details
temporary tool state
temporary file state
```

Pueden interactuar.

No son lo mismo.

### Observado

El asistente a veces puede recuperar detalles sorprendentemente específicos de trabajos anteriores sin comportarse como si cada token histórico estuviera cargado permanentemente en el prompt activo.

### Hipótesis de trabajo

El turno activo se ensambla a partir de material seleccionado, que posiblemente incluye:

- un resumen compacto;
- hechos persistentes sobre el usuario;
- el contexto actual de la conversación;
- detalles antiguos recuperados;
- salidas de herramientas.

El mecanismo exacto es desconocido.

A veces describo el contexto viejo como sentado «en la nevera» hasta que se necesita.

Es un lenguaje deliberadamente no técnico.

Evita que una metáfora útil se convierta en una afirmación falsa sobre la arquitectura interna.

---

# 4. El turno de Schrödinger

Luego la interfaz empezó a ponerse interesante.

Observé casos en los que el trabajo útil parecía completo, pero el cliente seguía comportándose como si el turno estuviera activo.

A veces el compositor seguía bloqueado.

A veces un indicador seguía girando.

A veces una recarga reproducía el mismo estado.

El turno estaba a la vez terminado y no terminado.

### Observado

- la actividad visible podía continuar después de que la salida significativa hubiera terminado;
- el cliente podía seguir bloqueado mucho tiempo;
- recargar no reparaba necesariamente el estado;
- el control Detener podía ser visible pero ineficaz.

Una separación de comportamiento útil se convirtió en:

```text
execution/job state
conversation turn state
client UI state
```

Un fallo podría plausiblemente parecer:

```text
job = DONE
turn = ACTIVE
ui = WAITING
```

No se requiere acceso interno para ver que estos conceptos son separables en el comportamiento.

> **Trabajo completado. La espera de la finalización continúa.**

---

# 5. El botón Detener que no podía detener

El botón Detener que no funcionaba merecía más que una nota al pie.

El modelo mental obvio de la cancelación es:

```text
STOP NOW
```

Pero el comportamiento observado sugería una posibilidad más oscura:

```text
enqueue(cancel)
...
eventually process(cancel)
```

### Hipótesis de trabajo

La cancelación puede viajar por el mismo coordinador, cola, máquina de estados o mecanismo de entrega que el trabajo que intenta cancelar.

Si ese camino ya está atascado, retrasado o esperando una reconciliación de estado, la propia solicitud de cancelación puede esperar detrás del problema.

Eso convertiría:

> **DETENER AHORA**

en:

> **DETENER CUANDO CONVENGA**

No es arquitectura probada.

Pero es una explicación plausible de un control Detener visible que no corresponde de inmediato a un camino de cancelación eficaz.

La lección más profunda es más amplia:

> Una interfaz puede saber que algo está «activo» sin poseer una manera actualmente válida de detener lo que sea que posee esa actividad.

---

# 6. La entrega orientada a conexión no es entrega fiable

Esta parte me resultaba familiar mucho antes de ChatGPT.

Las conexiones de transmisión de larga duración fallan por razones ordinarias: cambio de red móvil, paso a segundo plano, tiempos de espera agotados, proxies, reinicios e interrupciones transitorias del servidor. La pregunta de diseño importante no es si la conexión se mantiene abierta para siempre. Es qué puede recuperar el sistema cuando no lo hace.

Para una conversación, un evento perdido puede dejar un indicador girando hasta que el cliente se reconcilia. En sistemas donde un evento significa «transacción confirmada» o «flujo de trabajo terminado», la misma suposición se vuelve mucho más seria.

El viejo principio es simple:

> **La entrega orientada a conexión no es lo mismo que la entrega fiable.**

La entrega fiable necesita estado duradero y una historia explícita de recuperación: acuse de recibo, repetición, nueva recuperación, idempotencia, seguimiento de secuencia o reconciliación.

Esa distinción se vuelve concreta más tarde, cuando el cliente informa explícitamente de que la transmisión fue interrumpida y luego sigue esperando la finalización de todos modos.

---

# 7. El pensamiento puede sobrevivir al pensamiento

En un caso, la interfaz siguió mostrando **Thinking** después de que el trabajo útil hubiera terminado en la práctica.

> **El trabajo está terminado. El indicador no fue informado.**

Eso importa porque los indicadores de actividad parecen telemetría pero pueden comportarse como proyecciones de consistencia eventual. La cosa en pantalla puede ser una interpretación retrasada del estado, no el estado mismo.

---

# 8. La imagen que fracasó con éxito

Una de las pistas más limpias vino de la generación de imágenes.

La secuencia fue:

1. una imagen se generó con éxito;
2. apareció en la interfaz;
3. se guardó;
4. se envió un nuevo mensaje de usuario;
5. la interfaz mostró brevemente un estado parecido a:

```text
Generating warm reply
```

6. luego la interfaz informó:

```text
Thinking

Something went wrong while generating your image.
Sorry about that.
```

La imagen ya existía.

El turno siguiente aparentemente había pasado a una fase de respuesta de texto.

Luego salió a la superficie un error de generación de imagen después.

### Explicaciones posibles

- un evento de error tardío;
- una condición de carrera;
- un estado de tarea caducado;
- una mala correlación turno/tarea;
- una máquina de estados del cliente que aplica un evento viejo a un turno más nuevo.

No puedo probar cuál.

Pero puedo decir esto:

> **La imagen se guardó. La generación de imagen fracasó.**

Esa contradicción era visible.

Y sugería que el estado de la tarea de imagen, el estado de la conversación y el estado renderizado por el cliente no son una sola cosa indivisible.

---

# 9. Etiquetas de estado que suenan sospechosamente humanas

Durante distintas tareas, la interfaz mostró etiquetas como:

```text
Designing a moonlit diagram
Preparing topography illustration
Inspecting keyboard completion
Reviewing diagram visuals
Preparing evidence package
Shaping the conclusion
```

Otras etiquetas aparecían en otro idioma mientras la interfaz circundante permanecía sin cambios.

Más interesante aún, el idioma podía cambiar **dentro de la misma tarea**.

Durante una interacción, el estado apareció primero como:

```text
Clarifying a joke’s origin
```

y luego, momentos después, como un estado en ruso que se traduce como:

```text
Catching the joke
```

La tarea subyacente no había cambiado. La narración visible sí.

Eso es una prueba más fuerte de que estas etiquetas no son nombres literales de estados del backend. Se comportan más como resúmenes generados dinámicamente, legibles para humanos, de la operación actual, con formulación y localización que pueden recalcularse mientras la tarea sigue en marcha.

También ofrece una explicación plausible de una deriva lingüística puntual anterior: el fragmento extraño en idioma extranjero puede pertenecer a la misma familia de comportamiento de generación de estados más que a la tarea central misma.

No parecían nombres de enumeraciones de bajo nivel.

Parecían resúmenes semánticos en miniatura de lo que el sistema creía estar haciendo.

### Hipótesis de trabajo

Al menos algunas etiquetas de pensamiento/estado se generan dinámicamente a partir del significado de la tarea actual.

Por tanto:

```text
status label != guaranteed backend state name
```

Es un punto pequeño, pero importa cuando se hace ingeniería inversa a partir de capturas de pantalla.

La interfaz puede estar narrando la actividad, no exponiéndola.

---

## 9.1 Las etiquetas de aspecto generado no identifican trabajadores

Capturas posteriores hicieron de la simple localización de la interfaz una explicación incompleta. Traducida al español donde hacía falta, la narración visible cambiaba de idioma y de especificidad:

```text
Analyzing statuses
Classifying run states
Thinking
```

La conversación circundante era sobre todo en ruso, pero una palabra neerlandesa inesperada también había aparecido dentro de un título generado por lo demás en ruso. Eso hace de la alternancia de código ordinaria del usuario una mala explicación para cada cambio de idioma.

Un modelo posible es que un componente de ejecución devuelve un estado de máquina más un resumen corto legible para humanos, que el cliente muestra luego. Un camino distinto podría asignar los fallos a descripciones fijas en inglés como:

```text
Stopped thinking
Stopped analyzing
Error analyzing
The request timed out.
Streaming interrupted...
```

Ese modelo explicaría el contraste entre la narración contextual de progreso y la formulación seca de los fallos. Pero es solo un modelo. Un solo generador multilingüe, prompts específicos de la tarea, pies de resultados de herramientas o presentación del lado del cliente podrían producir el mismo comportamiento visible.

Las pruebas apoyan por tanto una afirmación más estrecha:

> **La interfaz expone etiquetas de actividad y de fallo distinguibles. Su correspondencia con clases internas de tareas sigue siendo desconocida.**

---

## 9.2 Una zona de estado, varias clases de información

Las capturas de la noche hicieron posible una distinción más precisa. En lugar de tratar cada línea cambiante como un anuncio de trabajador, comparé lo que cambiaba con lo que permanecía en pantalla.

Las imágenes siguientes se enumeran en el orden suministrado; son capturas de pantalla, no un registro de eventos recuperado.

### La revisión del repositorio: las filas de historial se quedan, la actividad cambia

| Imagen | Filas que permanecen visibles | Línea inferior cambiante |
|---|---|---|
| S01 | `Searched 1 website`; `Cloned [project] repository for review` | `Searching raw.githubusercontent.com` |
| S02 | Las mismas dos filas | `Searching the web` |
| S03 | Las mismas dos filas | `Finalizing conclusions` |

![S01: dos filas retenidas de tipo resultado sobre un pie de búsqueda específico de dominio](evidence/s01_status_crop.png)

![S03: las mismas filas sobre un pie de finalización](evidence/s03_status_crop.png)

Las dos primeras filas están formuladas como acciones completadas. La línea inferior pasa de un dominio particular a una descripción genérica de búsqueda y luego a un resumen de tarea, «Finalizing conclusions».

Es una separación observable entre **entradas de actividad retenidas** y **un pie de actividad cambiante**. No establece que una clonación haya tenido éxito de verdad, que un nuevo trabajador haya tomado el relevo o que un trabajo se completara antes de que otro entrara en cola. `Cloned ...` es lo que informó la interfaz; las capturas no contienen verificación del sistema de archivos ni estado de salida de la clonación.

Del mismo modo, la transición de un nombre de dominio a `Searching the web` no muestra por sí misma una solicitud fallida o un reintento. Puede ser un cambio en cómo se presenta la actividad.

### Un intercambio de búsqueda: cuenta, consulta, resumen, icono

Una segunda secuencia muestra otro conjunto de cambios:

| Imagen | Formulación visible | Icono inicial |
|---|---|---|
| S04 | `Searching 14 websites` | Un pequeño icono multicolor |
| S05 | `Searching "<artist>" "<song>" "Lyrics" "<lyric fragment>"` | Un globo |
| S06 | `Putting the message together` | Ningún icono visible |
| S07 | `Putting the message together` | Un icono verde |

![S05: la interfaz expone una consulta de búsqueda específica](evidence/s05_status_crop.png)

![S06: resumen de tarea sin icono inicial visible](evidence/s06_status_crop.png)

![S07: la misma formulación, ahora acompañada de un icono verde](evidence/s07_status_crop.png)

Aquí la información mostrada cambia de categoría: una cuenta de sitios web, una cadena de consulta y un resumen contextual que significa «Putting the message together».

Luego el resumen permanece igual mientras aparece un icono junto a él.

Es una corrección útil a mi lectura anterior. Un icono cambiante no es un ID de trabajador. Puede ser marca de fuente, decoración de herramienta o una actualización de presentación retrasada. No puedo identificar un servicio por su color. `14 websites` es una cuenta mostrada, no prueba de catorce trabajadores paralelos, catorce recuperaciones exitosas o catorce llamadas al modelo.

El hallazgo más estrecho sigue siendo útil:

> **La formulación del estado y su decoración visual pueden cambiar por separado. Una cuenta de búsqueda, una consulta y un resumen de tarea no deben leerse automáticamente como eventos de ciclo de vida equivalentes.**

### Incluso una pregunta de disponibilidad recibe un pie con forma de tarea

Una pregunta de disponibilidad sobre editar el archivo Markdown va seguida de un pie traducido aquí como:

```text
Confirming readiness
```

![S09: pregunta de disponibilidad seguida de un pie de actividad coincidente](evidence/s09_status_crop.png)

El pie sigue el significado de la pregunta. No nos dice que haya un trabajador dedicado a la disponibilidad. Tampoco establece cuándo empezó o terminó la lectura de archivo, la copia u otro trabajo.

En conjunto, estas imágenes sugieren una zona de estado que contiene varios roles de presentación: historial de actividad, narración de tarea, detalle de búsqueda, cuentas e iconos. Siguen siendo compatibles con resúmenes generados por trabajadores transmitidos tal cual. También siguen siendo compatibles con un solo coordinador que renderiza distintos tipos de actualizaciones.

> **Antes de asignar una caja en la arquitectura, identifica qué clase de cosa muestra la pantalla.**

---

## 9.3 La interfaz informó de una clonación de repositorio

Mirando de nuevo S01-S03, un detalle merece su propio tratamiento. La pista importante no es solo el logotipo de GitHub. Es el verbo:

```text
Cloned [project] repository for review
```

La interfaz no dijo solo que estaba leyendo sobre un proyecto. Informó de una operación concreta sobre un repositorio nombrado. Yo había suministrado un enlace de repositorio y pedido al asistente que mirara la implementación; no había pedido explícitamente una clonación.

En S01, los elementos visibles son:

```text
[GitHub icon]    Searched 1 website
[terminal icon] Cloned [project] repository for review
[globe icon]    Searching raw.githubusercontent.com
```

El pie de clonación permanece visible en S02 y S03 mientras la descripción inferior de actividad cambia. Como se señaló arriba, es un informe retenido de una acción, no un registro de comandos ni un estado de salida.

También había notado marcas de fuente como Spotify alrededor de pantallas de búsqueda y fuentes. Incluso cuando el logotipo es reconocible, no identifica el mecanismo de recuperación. Un logotipo de fuente no es prueba de una herramienta Spotify dedicada, una llamada a la API de Spotify o un trabajador separado. Del mismo modo, un logotipo de GitHub solo no establecería una clonación. El pie explícito de operación es la pista más informativa.

### Una hipótesis de selección de herramienta, no otra cuenta de trabajadores

Si el pie de clonación describe con exactitud lo que ocurrió, el agente eligió obtener el contenido del repositorio para análisis directo en lugar de apoyarse solo en resultados de búsqueda web. Un flujo de trabajo plausible sería:

```text
repository reference
    -> obtain a local copy
    -> inspect directories and search definitions/references
    -> read selected code
    -> return findings to the reasoning step
```

En este diseño, adquirir un repositorio no tiene por qué significar cargar cada archivo en el contexto del modelo. Herramientas locales podrían inspeccionar el material y devolver fragmentos seleccionados. Tampoco requeriría un modelo especial de clonación de repositorios: una herramienta de ejecución de comandos con Git y acceso adecuado bastaría.

Esto podría ser una optimización para una revisión de código sustancial: recuperar el material una vez y luego buscar cerca de los datos. Para un solo README, una clonación entera podría en cambio ser sobrecarga innecesaria. No tengo aquí comparación de tiempos, así que la eficiencia mejorada sigue siendo un beneficio propuesto, no un resultado medido.

También hay un límite importante a la palabra *en lugar*. Las capturas siguen mostrando búsqueda web junto a la clonación informada. Las pruebas encajan con una combinación de métodos, no con la eliminación de la búsqueda. La búsqueda de dominio posterior pudo complementar la inspección local o ser una alternativa; estas imágenes no distinguen los casos.

Esto también matiza la hipótesis anterior de especialización de trabajadores. Distintas operaciones informadas pueden explicarse por un solo agente que selecciona distintas herramientas. No requieren trabajadores de razonamiento separados para cada acción.

> **La interfaz informó de clonación de repositorio junto a búsqueda web. Eso es coherente con una selección de herramienta adecuada a la tarea, pero la captura sola no verifica una clonación exitosa, un análisis local ni una ganancia de rendimiento.**

La distinción útil es entre **de dónde viene el material**, **qué operación lo obtiene** y **qué componente razona sobre él**. Un logotipo, un pie de herramienta y una hipótesis de trabajador responden a preguntas distintas.

---

## 9.4 Mantén el seguimiento en la línea de tiempo

Estas capturas añaden una pequeña corrección, no otra arquitectura. Los iconos de fuente y la clonación de repositorio informada ya se cubren en la Sección 9.3. El detalle nuevo es dónde se sitúa el siguiente mensaje del usuario en relación con una etiqueta detenida y la actividad posterior.

### Pies de edición, una etiqueta detenida, luego `Hello?`

Una captura mostraba estas tres líneas [S10]:

```text
Updated Fishing the Stream analysis
[terminal-like icon] Inspected and updated Fishing the Stream v9
Packaging the revision
```

Son informes de trabajo y un pie de empaquetado, no verificación independiente del contenido de archivos.

En la siguiente imagen suministrada, la solicitud de edición anterior va seguida de `Stopped thinking`. Debajo hay un nuevo mensaje de usuario, `Hello?`. Solo debajo de ese seguimiento aparecen los pies siguientes [S11]:

```text
earlier editing request
    Stopped thinking

new user message: Hello?
    [book-like icon] Reviewed and clarified Fishing the Stream
                     article edits and scope
    [book-like icon] Preparing evidence package
```

![S11: el seguimiento del usuario separa la etiqueta detenida de la actividad posterior](evidence/s11_followup_boundary.png)

La siguiente imagen suministrada retiene el pie de revisión mientras la línea inferior dice `Shaping the conclusion` [S12]. Una imagen posterior retiene el pie de revisión mientras la línea inferior dice `Finalizing deliverables` [S13]. La secuencia es observacional; no es una medición de tiempo.

Esto importa porque la primera interpretación conversacional fue demasiado fuerte: describió esto como etapas internas de finalización que continuaban después de que el pensamiento se hubiera detenido. Esa interpretación se saltó `Hello?`.

Las imágenes apoyan algo más estrecho: **después de un seguimiento del usuario, se hizo visible actividad que se refería a la tarea de edición anterior**. No nos dicen si el trabajo se reinició, reutilizó archivos existentes, reanudó un punto de control interno o simplemente recibió pies de interfaz actualizados. Tampoco establecen que el intento precedente continuara sin interrupción. Los iconos de tipo libro no identifican un trabajador ni prueban que se leyera un archivo particular.

### Una etiqueta más: `Stopped reasoning`

Un par separado de capturas muestra una tarea de traducción con una etiqueta `Thinking` [S14]. En la siguiente imagen suministrada, el usuario ha añadido un seguimiento corto. Una etiqueta distinta aparece bajo ese mensaje [S15]:

```text
Stopped reasoning
```

El compositor sigue mostrando el control azul Detener.

![S15: un seguimiento de usuario, Stopped reasoning y el control Detener visible](evidence/s15_stopped_reasoning.png)

Esto añade otra etiqueta al inventario observado. No establece un trabajador de razonamiento adicional, una falta de memoria ni la causa de la detención. Los pies solos no pueden distinguir interrupción del usuario, un fallo u otra transición de estado. Del mismo modo, el mensaje anterior en inglés es una declaración de intención, no prueba de que la salida prometida ya estuviera completa.

### El límite que mejora el registro

La adición útil es una regla de lectura más nítida: **preserva los límites entre mensajes, no solo el orden de las cadenas de estado**. Una etiqueta detenida sobre un mensaje nuevo y actividad debajo no son prueba suficiente de un solo proceso superviviente.

Los recortes de apoyo S10-S15 se incluyen en la carpeta de pruebas. Las etiquetas de estado y su orden son las observaciones pertinentes.

---

# 10. Los títulos de conversación se comportan igual

Los títulos de conversación también parecen generarse a partir del contexto temprano de la conversación.

En un caso, un título reflejaba claramente el tema inicial pero cambió inesperadamente una palabra a otro idioma.

### Observado

- el título seguía el comienzo de la conversación;
- permanecía anclado allí incluso después de que la conversación se moviera a otra parte;
- exhibía deriva lingüística.

### Hipótesis de trabajo

Los títulos de conversación se generan a partir del contexto temprano y no se recalculan necesariamente de forma continua.

El patrón más amplio es interesante:

- las etiquetas de estado resumen la tarea actual;
- los títulos resumen el contexto inicial;
- la memoria puede resumir información duradera sobre el usuario.

Resúmenes distintos.

Vidas distintas.

Propósitos distintos.

---

# 11. La memoria no es pasiva

El sistema de memoria produjo dos comportamientos especialmente interesantes.

Primero, un evento visible **Memory updated** apareció antes de que la respuesta principal hubiera terminado.

Eso sugiere que la escritura en memoria puede ser un efecto secundario separado con su propio ciclo de vida.

Una secuencia de comportamiento posible es:

```text
user message
-> memory write completes
-> main response still generating
```

De nuevo, es un modelo del comportamiento, no una afirmación sobre la implementación.

La segunda observación era más importante.

A veces la memoria se actualizaba incluso cuando el usuario **no** había dicho explícitamente «recuerda esto» o «guarda esto».

### Observado

El sistema puede parecer decidir autónomamente que cierta información merece persistencia.

### Hipótesis de trabajo

Probablemente hay alguna política que estima utilidad a largo plazo, estabilidad o relevancia futura.

Es comprensible.

Una función de memoria sería débil si requiriera un comando explícito de guardado cada vez.

Pero introduce un riesgo simétrico:

1. el sistema puede decidir qué merece convertirse en memoria;
2. el sistema puede decidir más tarde cuándo esa memoria merece resurgir.

Eso crea dos modos de fallo:

- **creación de memoria no solicitada**
- **resurgimiento de memoria no solicitado**

Lo que lleva directamente a la siguiente observación.

---

# 12. Una conversación nueva no siempre es una página en blanco

Después de reiniciar la aplicación móvil, a veces aterrizaba en una conversación nueva en lugar de la que estaba activa antes.

En esa pantalla aparentemente en blanco, ya había presente un prompt o sugerencia personalizada.

Se refería a un proyecto real a largo plazo.

Eso se siente útil cuando el tema es neutro.

Podría sentirse muy distinto si el tema que resurge fuera doloroso, sensible o simplemente no deseado en ese momento.

### Implicación de experiencia de usuario

Un arranque en frío personalizado puede convertirse en un mecanismo de resurgimiento de memoria no solicitado.

> **Conversación nueva. Página en blanco.
> Excepto por la parte en que ya sabe lo que deberías estar haciendo.**

El algoritmo de selección es desconocido.

Puede basarse en recencia, importancia, objetivos, clasificación, memoria u otra cosa.

Llamarlo «aleatorio» exageraría lo que muestran las pruebas.

Desde fuera, es simplemente impredecible.

---

# 13. El enrutamiento de imágenes tiene algo que se siente como códigos de operación

Después de un trabajo repetido de generación de imágenes, noté una superficie de control práctica.

Seguimientos cortos como:

```text
Draw.
Go.
Proceed.
```

a menudo iban directamente a otra operación de imagen.

Pero:

```text
Think, don't draw.
```

devolvía la interacción a la discusión en los intercambios observados. No establecí una tasa de éxito ni una garantía universal.

No son comandos oficiales.

Son controles de comportamiento probados en el campo.

Lo que los hace hilarantemente cercanos al lenguaje ensamblador de un pipeline de imágenes.

### Hipótesis de trabajo

Después de un turno de imagen, una capa de enrutamiento u optimización puede clasificar seguimientos cortos como comandos de continuación y tomar un camino más corto hacia la generación de imágenes.

Eso tendría sentido en ingeniería.

Si el usuario pide quitar una pequeña imperfección visual, ¿por qué gastar un turno completo de razonamiento conversacional redescubriendo toda la tarea?

Un atajo ahorra latencia y cómputo.

El problema no es la optimización.

El problema empieza cuando el atajo preserva la cosa equivocada.

---

## 13.1 Una instrucción más pequeña

La frase útil se convirtió en:

```text
Stop. Think. Don't draw.
```

La parte más corta de esa instrucción era la más interesante:

```text
Don't draw.
```

Restringe una acción en lugar de especificar el contenido de una imagen. Pide al sistema que no dibuje, dejando espacio para discutir qué hacer después.

Hay más de una manera de implementar ese comportamiento. Un modelo puede obedecer la instrucción y abstenerse de llamar a una herramienta. Un coordinador puede cambiar su elección de acción. Un flujo de trabajo más grande puede cambiar de dirección. El resultado solo no los distingue.

Mantuve la analogía del lenguaje ensamblador, pero no como afirmación de haber encontrado códigos de operación internos. El hecho útil era más pequeño: **una instrucción corta podía cambiar la clase de salida que recibía, no solo su estilo.**

### Un segundo patrón: `Are you there?`

Después de algunas tareas sin terminar, un seguimiento diminuto:

```text
Are you there?
```

iba seguido de actividad renovada o entrega de una salida, sin reformular por completo la tarea original.

Eso lo hacía útil como solicitud conversacional de intentarlo de nuevo. No establecía un comando literal de reintento ni recuperación desde un punto de control de ejecución guardado.

El fallo de sesión posterior importa aquí: tanto `Are you there?` como `Hello` fallaron antes de reiniciar el cliente. Un nuevo `Hello` luego tuvo éxito. No es una comparación controlada entre dos palabras en el mismo estado del sistema, y no prueba que «Are you there?» sea semánticamente vacío o fuerce una comprobación de estado.

La observación práctica sobrevive a la interpretación más estrecha: algunos seguimientos cortos bastaban para continuar el trabajo; no eran comandos fiables de recuperación.

---

## 13.2 La solicitud del acuario que produjo dos retratos más

Más tarde, la misma conversación suministró un error especialmente claro.

Después de un intercambio de generación de retratos, escribí:

```text
Let's carefully add a couple more fish to the aquarium.
```

En el vocabulario establecido de esta conversación, los «peces» eran observaciones para estas notas de campo y el «acuario» era el material recogido. Estaba pidiendo volver a las notas, no continuar la sesión de retratos.

La respuesta fueron dos retratos más.

Ni peces. Ni acuario. Ni una pregunta sobre qué notas añadir.

Entonces escribí:

```text
Don't draw. We've drifted again.
```

La respuesta siguiente fue texto. El asistente reconoció que había continuado la tarea de imagen en lugar de reconocer la metáfora. La conversación visible volvió luego a preparar una edición Markdown.

**Fuente de prueba:** la secuencia mensaje/salida en esta conversación. S09 captura el paso posterior de disponibilidad Markdown; no captura por sí misma las dos generaciones no deseadas.

Es una observación más fuerte que decir que un vago «adelante» a veces genera otra imagen: la salida continuó una actividad visual anterior a pesar de la intención distinta de la solicitud actual.

Aun así, no puedo decir si un enrutador separado clasificó mal el mensaje, un modelo eligió la herramienta equivocada o el contexto visual anterior dominó su interpretación. El reconocimiento del asistente describe el error; no es telemetría privilegiada sobre su causa.

Lo que el registro sí muestra es:

> **Una acción de imagen no intencionada fue seguida de una corrección textual; la respuesta siguiente volvió a la discusión en lugar de generar otra imagen.**

El control práctico funcionó en ese intercambio. Su cableado interno sigue siendo desconocido.

---

# 14. Inferencia pegajosa

Esto se convirtió en el patrón central de la investigación.

Un sistema hace una inferencia oculta:

```text
this should be preserved
```

o:

```text
this is important
```

o:

```text
this turn is still active
```

La mayor parte del tiempo, esa inferencia es útil.

Pero si es equivocada y persistente, el error se convierte en estado.

Ese patrón apareció en múltiples lugares:

- la memoria puede preservar información que el usuario no pidió explícitamente guardar;
- la edición de imágenes puede preservar un rasgo malformado a través de reintentos;
- el estado de la interfaz puede preservar un turno «activo» después de que el trabajo está hecho;
- eventos tardíos pueden preservar estado viejo de tarea en un turno más nuevo.

Empecé a llamar a esto:

> **Inferencia pegajosa**

o:

> **Atajo autónomo con persistencia**

La versión más corta sigue siendo la mejor:

> **Una suposición equivocada se convierte en estado.**

---

# 15. La generación y el filtrado pueden discrepar

El comportamiento de seguridad produjo otra pregunta de arquitectura.

Imagina una solicitud completamente inofensiva:

> Dibuja una escena de rescate saludable donde un niño abraza a un oso después de que el peligro ha pasado.

La intención del usuario es benigna.

Pero supón que el generador añade un detalle visual inapropiado que el usuario nunca pidió.

Un filtro posterior a la generación ve el candidato real y lo bloquea correctamente.

Desde el punto de vista del filtro, todo funcionó.

Desde el punto de vista del usuario:

> Pedí un abrazo. ¿Por qué me rechazaron?

Es una distinción importante de experiencia de usuario.

> **El filtrado posterior a la generación protege la salida.
> No protege necesariamente la experiencia de usuario.**

Un sistema robusto puede evaluar tanto la intención como la salida candidata, pero no mapeé todo el camino de seguridad y no sé cuántas etapas existen. Lo que observé fue más estrecho: algunos bloqueos se hicieron visibles solo después de que la generación ya había empezado.

> **El usuario pidió un abrazo.
> El generador improvisó.
> El filtro presentó la queja.**

---

# 16. Deriva semántica antes del filtrado

Un problema relacionado apareció antes de cualquier rechazo visible. En más de un sistema de generación de imágenes, prompts románticos ambiguos podían derivar hacia imágenes más sexualizadas de lo que la formulación requería.

Una frase tan simple como:

```text
a man kisses a woman
```

puede describir un beso en la mejilla, un breve beso afectuoso, un abrazo o un momento romántico tranquilo. Sin embargo, la composición generada puede elegir una convención más sexualizada.

### Observado

El lenguaje romántico ambiguo puede resolverse de forma más sexual de lo que requiere la formulación.

### Hipótesis de trabajo

El generador puede tener priores que asocian en exceso ciertas acciones románticas con convenciones visuales sexualizadas. Contribuyentes posibles incluyen pies de foto, optimización de preferencias, reescritura de prompts, muestreo o ajuste de seguridad.

La salida sola no puede decirnos qué mecanismo es responsable ni qué datos de entrenamiento produjeron el comportamiento.

La lección práctica era más útil que la suposición causal: aclarar la escena pretendida **antes** de la generación en lugar de intentar luchar contra un filtro después de que el generador ya ha derivado.

---

# 17. Un error reproducible en el comportamiento del modelo

Este fue el hallazgo más interesante.

No porque produjera la imagen más extraña.

Porque era reproducible.

La depuración tradicional pregunta:

> **¿Qué línea de código está mal?**

La depuración de modelos a veces pregunta:

> **¿Qué parte de la respuesta anterior se negó a morir?**

El punto de partida parecía completamente inocente:

una imagen de referencia fotorrealista de una mujer sentada en una motocicleta, con pequeñas etiquetas instructivas alrededor de la escena.

Parecía casi fotografía de stock.

Esa imagen se convirtió más tarde en un accesorio de prueba reproducible.

---

## E-01 — Imagen de referencia de motocicleta

### Por qué importa

Esta imagen parece crear un fuerte **ancla de identidad cabeza/cara** mientras deja la **relación cuello-torso poco restringida**.

En generaciones posteriores, el cuerpo, la ropa y la pose pueden reconstruirse sustancialmente, mientras la configuración cabeza/cuello permanece sospechosamente persistente.

### Pista de reproducción

1. Usa la imagen de la motocicleta como referencia principal de identidad.
2. Pide una pose corporal y un escenario sustancialmente distintos.
3. Observa si el cuerpo se regenera mientras la orientación cabeza/cuello permanece parcialmente heredada de la referencia original.

### Pie corto

> **Prueba reproducible: fuerte persistencia de la cabeza a través de cambios de pose.**

---

# 18. Qué hizo interesante el error

El fallo no era simplemente «el modelo dibujó un cuello malo».

El cuerpo podía cambiar.

La ropa podía cambiar.

La pose podía cambiar.

La escena podía cambiar.

Sin embargo, la relación cabeza/cuello permanecía inquietantemente parecida a la referencia original.

Eso sugiere alguna forma de reutilización parcial, anclaje o persistencia a nivel de región.

Luego vino la prueba crítica.

Una instrucción nueva exigía explícitamente que el sistema:

```text
fully recompute head, neck, shoulders, and upper torso anatomy
```

bajo la nueva pose.

El defecto no apareció en esa prueba.

Eso no nos dice si la causa raíz vive en:

- los pesos del modelo;
- el pipeline de edición de imágenes;
- un mecanismo de preservación de referencia;
- la transformación del prompt;
- la reutilización latente;
- o una interacción entre varios componentes.

Así que la afirmación cuidadosa es:

> **Encontré un defecto reproducible en el comportamiento del modelo. La capa exacta responsable puede ser el modelo mismo, el pipeline de edición o su interacción.**

Sigue siendo un resultado significativo.

No es «una imagen salió rara».

Es un comportamiento de caja negra con:

- un disparador reproducible;
- un modo de fallo repetido;
- y una mitigación.

Y encaja en el patrón más amplio:

> **El modelo recordó la cosa equivocada.**

---

# 19. La corriente por fin confesó

La teoría anterior sobre el estado de finalización atascado siempre había sido plausible.

Pero plausible no basta.

Luego el cliente mostró esto:

```text
Streaming interrupted. Waiting for the complete message...
```

Esa frase es inusualmente reveladora.

El cliente nos dice explícitamente dos cosas:

1. sabe que la transmisión ha sido interrumpida;
2. sigue esperando el mensaje de finalización.

Es un estado internamente incómodo.

El camino de entrega en vivo se sabe roto.

Sin embargo, la máquina de estados permanece esperando un evento terminal asociado a ese camino.

Decidí no tocar nada.

Esperé.

El cliente permaneció atascado.

Esto importaba porque observaciones anteriores ya habían sugerido que, una vez que el cliente entraba en este estado, esperar solo no lo reparaba.

Luego reinicié la aplicación.

Después del reinicio, el estado final se hizo disponible.

### Qué apoya esto

La formulación más fuerte respaldada por pruebas con la que me siento cómodo es:

> **El cliente puede detectar que la transmisión ha sido interrumpida, permanecer atascado esperando la finalización terminal y recuperar el estado final después de reiniciar la aplicación.**

Eso es mucho más fuerte que decir:

> «quizá el paquete de finalización se perdió».

Y es más preciso.

**No** sé si exactamente el mismo mensaje de red se repite después del reinicio.

Varios mecanismos de recuperación son posibles:

- reconectar y volver a suscribirse;
- recuperar de nuevo el estado final;
- repetir;
- sondear periódicamente;
- reconciliar;
- reintentar contra estado duradero del lado del servidor.

Pero en comportamiento, una cosa está clara:

> **el camino normal de transmisión en vivo no logra recuperarse a sí mismo, mientras que reiniciar la aplicación sí recupera el estado completado.**

Eso apunta fuertemente hacia un problema del lado del cliente de recuperación/reintento/reconciliación después de una interrupción de la corriente.

### Por qué importa la interrupción misma

Aquí también vuelve la vieja lección de WebSocket.

La interrupción no es un caso límite exótico.

Las conexiones de transmisión de larga duración fallan.

La arquitectura debe asumirlo.

Si el cliente puede detectar la interrupción pero seguir atrapado en «esperando el mensaje completo», entonces el problema no es meramente la fiabilidad del transporte.

Es la lógica de recuperación.

El sistema robusto no es aquel cuya corriente nunca se rompe.

Es aquel cuya máquina de estados sabe qué hacer cuando se rompe.

---

# 20. Un fallo distinto: `Stopped analyzing`

Luego apareció un fallo que **no** se parecía al caso de la corriente interrumpida.

La tarea era inusualmente pesada: reconstruir un documento Markdown largo preservando la cronología e incorporando una gran cantidad de contexto conversacional anterior.

La ejecución se estancó.

El compositor seguía mostrando **Stop** en lugar del control normal de envío.

Reinicié la aplicación.

A diferencia del caso de la corriente interrumpida, el reinicio **no** curó el estado.

La misma condición de tarea activa volvió.

Luego pulsé **Stop** manualmente.

Eso liberó el compositor. La etiqueta de análisis detenido capturada en este episodio fue:

```text
Stopped analyzing
```

Envié un seguimiento:

```text
Are you there?
```

y apareció una progresión nueva:

```text
Thinking
Analyzing
```

Esa secuencia es importante porque parece una categoría de fallo distinta de la interrupción de transporte.

### Qué es directamente observable

- la interfaz mostraba formulación de análisis detenido;
- el compositor seguía mostrando **Stop**, dando apariencia de actividad en curso;
- el reinicio de la aplicación preservó ese estado activo;
- la cancelación explícita del usuario cambió el estado del compositor;
- el siguiente mensaje del usuario inició una progresión fresca `Thinking -> Analyzing`.

Un modelo de comportamiento útil es por tanto:

```text
parent run: ACTIVE
    |
    +-- analysis phase: STOPPED
```

en lugar de:

```text
stream: INTERRUPTED
run: COMPLETED
client: failed to receive completion
```

Esa distinción importa.

En el caso anterior de transmisión, reiniciar la aplicación recuperaba el estado final.

Aquí, el reinicio reprodujo la ejecución atascada.

Solo la cancelación explícita la liberó.

### ¿Por qué se detendría el análisis?

Aquí terminan las pruebas. Fallo de trabajador, presión de memoria, un plazo, expropiación, fallo de herramienta, cancelación o problemas de orquestación podrían producir síntomas superficialmente parecidos.

La tarea documental inusualmente grande hace de la presión de recursos una hipótesis atractiva porque combina contexto largo, contenido de archivo extraído, estructura intermedia, salida reescrita y estado de herramientas. Pero no hay mediciones de memoria ni registros internos.

Así que la afirmación más fuerte que estoy dispuesto a hacer es:

> **Una etiqueta de análisis detenido puede coexistir con un control Stop todavía visible. En este episodio, el reinicio no limpió la condición, mientras que Stop explícito sí. La interpretación hijo/padre sigue siendo un modelo, no una máquina de estados inspeccionada.**

Y la pregunta sin respuesta más importante sigue siendo:

> **¿Qué detuvo el análisis?**

Un resumen menos técnico es probablemente igual de exacto:

> **La tarea asumió más de lo que podía cargar.**

Esa frase no hace ninguna afirmación de arquitectura. Simplemente describe el resultado observado inusualmente bien.

## 20.1 Una continuación que muestra texto antes de `Thinking`

Una captura añade una limitación útil a cualquier lectura literal de las etiquetas. Muestra el orden siguiente de arriba abajo [S08]:

```text
request for a photograph using an attached reference
Stopped thinking
user: Continue.
assistant: [visible prose]
Thinking
```

![S08: una etiqueta detenida, una solicitud de continuación, prosa visible y luego Thinking](evidence/s08_status_crop.png)

Prosa visible del asistente aparece entre la solicitud de continuación y la etiqueta `Thinking` posterior. La solicitud y la continuación eran predominantemente en ruso.

La imagen no muestra el resultado final de ese intento. No puede decirnos si la prosa es un plan, comentario antes de una llamada a herramienta u otra salida intermedia. Tampoco nos dice por qué la actividad anterior se marcó detenida.

Sí muestra que **la prosa visible no es necesariamente la respuesta final**, y que un pie genérico de actividad puede estar presente bajo texto que ya llegó al usuario.

Esto también evita un atajo conveniente en el análisis. `Stopped thinking` no es, por sí solo, prueba de que un gran proceso de modelo murió. `Continue.` seguido de actividad no es prueba de que el mismo trabajador reanudara o de que se restaurara un punto de control. Y la prosa en inglés en un intercambio en ruso no identifica un nuevo ejecutor.

La captura registra una continuación con salida intermedia. No suministra una traza de proceso.

---

# 21. El botón Reintentar sin recuperación visible

Una tercera categoría de fallo apareció más tarde el mismo día.

Esta vez el problema ocurrió **antes** de cualquier fase visible de razonamiento.

La solicitud contenía texto más varios adjuntos multimedia, incluido un video.

En lugar de entrar en el ciclo de vida normal de la tarea, la interfaz informó:

```text
The request timed out.
```

y mostró un prominente naranja:

```text
Retry
```

Grabé la interacción en pantalla y lo pulsé.

El botón aceptó visiblemente el toque.

Nada más cambió visiblemente.

Sin estado nuevo.

Sin indicador de progreso.

Sin intento nuevo en la transcripción.

Sin transición a pensar o analizar.

El mismo estado de tiempo agotado permaneció en pantalla.

Eso no prueba que ninguna solicitud de reintento llegara al backend.

Pero sí establece la observación de comportamiento:

> **Retry aceptó visiblemente el toque, pero no produjo ninguna transición de estado observable.**

Este fallo es distinto de ambos casos anteriores.

```text
Streaming interrupted
    -> a run already existed
    -> delivery/reconciliation failed

Stopped analyzing
    -> a child execution phase stopped
    -> the parent run still appeared active

Request timed out
    -> failure occurred at or before request/upload/submission
    -> a full run may never have started
```

La otra observación útil es que la solicitud **entera** del usuario falló aunque el problema visible parecía ligado a un adjunto.

El texto permaneció visible.

Otras vistas previas multimedia permanecieron visibles.

Pero la solicitud en conjunto no procedió.

Eso sugiere un límite atómico en algún lugar alrededor del envío de la solicitud o la preparación de adjuntos.

Una historia de fallo plausible, pero no probada, es:

```text
composer contains text + media
-> one upload/request component times out
-> submission does not obtain a valid resumable state
-> UI keeps local text and thumbnails
-> Retry control remains visible
-> there may be nothing valid left for that control to resume
```

O el reintento pudo enviarse y fallar de nuevo de inmediato.

La grabación no puede distinguir esos casos.

Lo que sí muestra es más simple y más fuerte:

> **La interfaz preservó la cáscara de una solicitud fallida después de que la solicitud misma puede que ya no tuviera un estado de ejecución recuperable.**

Eso nos da tres clases distintas de fallo con tres comportamientos de recuperación distintos.

La corriente podía reconciliarse reiniciando.

El análisis atascado requirió cancelación explícita.

La solicitud multimedia con tiempo agotado presentó un control Retry que, al menos visiblemente, no fue a ninguna parte.

Una interfaz.

Tres límites de fallo.

Tres historias de recuperación.

---

## 21.1 La ejecución fallida que conservó su trabajo

Un fallo posterior hizo más interesante el caso `Stopped analyzing`.

La tarea implicaba de nuevo reconstruir un documento Markdown sustancial a partir de un historial largo de conversación. Sospechaba alta demanda de recursos; no tenía mediciones de memoria.

El análisis visible falló.

Después de seguimientos posteriores, un archivo Markdown terminado se hizo disponible.

El artefacto es prueba más fuerte que una frase del asistente diciendo que «ya existía». Pero su disponibilidad posterior sola no establece qué intento lo creó ni exactamente cuándo se completó la escritura.

> **Un fallo visible no impidió la recuperación eventual del archivo solicitado. La supervivencia de una escritura previa es una explicación posible, no una traza de confirmación.**

Una secuencia de comportamiento simple es:

```text
gather context
-> analyze / synthesize
-> create artifact
-> final response / completion notification
```

La posibilidad interesante es que estas fases estén **en puntos de control** o se confirmen independientemente.

Por ejemplo:

```text
phase 1: gathered state persisted
phase 2: synthesis state persisted
phase 3: artifact persisted
phase 4: completion delivery failed
```

Eso explicaría dos observaciones por lo demás interesantes:

1. un artefacto terminado estaba disponible después de una ejecución de aspecto fallido;
2. reintentos manuales posteriores a veces se sentían más rápidos que el intento original.

El segundo punto importa.

Los intentos repetidos a veces se sentían más rápidos, pero no recogí tiempos controlados. La latencia sola no puede distinguir reutilización de punto de control de salida más corta, carga de trabajo cambiada, caché, resultados de herramientas ya presentes en la conversación o variación normal. Es una pista para registrar, no prueba de estado de síntesis persistido.

Consideré una interpretación de presión de recursos:

```text
worker receives large memory-intensive task
-> gathers context
-> builds intermediate representation
-> begins synthesis
-> memory pressure rises
-> worker dies or is terminated
```

En otro intento, el trabajador puede llegar más lejos:

```text
reuse persisted work
-> create artifact
-> fail while finalizing / reporting completion
```

Esto es coherente con una hipótesis de falta de memoria o caída de trabajador, pero no la prueba.

La afirmación de caja negra más fuerte es:

> **El trabajo intermedio preservado es una explicación candidata. Qué resultados, si alguno, sobrevivieron a cada intento no está establecido aquí.**

Evito llamar a estas fases «transacciones» en el sentido estricto de bases de datos.

Un término más seguro es:

> **trabajo con puntos de control o confirmado por fases.**

### ¿Por qué no fue visible ninguna recuperación automática exitosa?

No observé una recuperación automática exitosa en estos episodios. Eso no prueba que no hubiera reintentos internos.

Si el trabajo intermedio puede sobrevivir, un orquestador conservador aún tiene razones para no repetir a ciegas: el fallo puede ser determinista, la operación puede ya tener efectos secundarios, la fase puede no ser idempotente u otro intento puede simplemente repetir un fallo costoso.

Una política plausible sería por tanto:

```text
fail
-> keep whatever was already committed
-> report the failure
-> wait for explicit user action
```

Bajo esa hipótesis, un seguimiento diminuto como `Are you there?` puede ser útil sin ser un código de operación literal de reanudación. Una ejecución posterior puede reutilizar estado conversacional o de artefacto existente, o puede simplemente empezar de nuevo con contexto suficiente para continuar.

---

## 21.2 La conversación misma puede retroceder

Luego apareció un fallo más serio.

La secuencia fue:

1. se envió un mensaje normal de usuario;
2. el cliente mostró `Hmm... Something seems to have gone wrong.`;
3. un seguimiento `Are you there?` produjo el mismo recurso;
4. un `Hello` neutro también produjo el mismo recurso;
5. varios mensajes recientes de usuario desaparecieron de la conversación visible;
6. se reinició la aplicación;
7. un nuevo `Hello` neutro tuvo éxito;
8. experimenté la respuesta posterior como volviendo a un tema más viejo en lugar de abordar la nueva captura como se pretendía.

Esto es materialmente distinto de un fallo de trabajador.

La transcripción visible misma había cambiado después del hecho.

La observación más fuerte es:

> **Observé turnos previamente visibles desaparecer y, después de la recuperación, recibí una respuesta que parecía anclada en contexto más viejo. Lo primero es un cambio de transcripción informado; lo segundo es una interpretación de la relevancia de la respuesta.**

Eso implica una distinción peligrosa:

```text
visible transcript
    !=
durable conversation state
```

Un modelo posible es interfaz optimista:

```text
user sends turn
-> client immediately renders bubble
-> backend commit happens later
```

Si el camino de ejecución/sesión falla antes de la confirmación duradera:

```text
client shows turn
-> commit fails
-> restart reloads last durable checkpoint
-> uncommitted turn disappears
```

Pero varias otras explicaciones siguen siendo posibles:

- réplica caducada;
- confirmación de mensaje fallida;
- retraso de lectura tras escritura;
- divergencia de caché cliente/servidor;
- fallo de enlace de adjunto;
- reconstrucción de contexto desde una instantánea más vieja.

Así que no afirmaré una arquitectura de almacenamiento particular.

Las pruebas apoyan una afirmación más estrecha y más importante:

> **La visibilidad en la conversación no fue una comprobación suficiente de preservación en este episodio. Estas observaciones no localizan el límite de confirmación del lado del servidor ni prueban eliminación permanente.**

Eso significa que la transcripción de conversación no puede tratarse automáticamente como un registro de investigación de solo añadir.

Para esta investigación, capturas de pantalla, grabaciones de pantalla y artefactos exportados no son meras ilustraciones.

Son pruebas independientes.

---

## 21.3 El turno sobrevivió, la tarjeta de fallo no

Un par posterior de capturas hizo más concreto el límite de persistencia.

En la primera captura, el mismo mensaje de usuario seguía visible mientras la interfaz mostraba:

```text
Reasoning failed
The request timed out.
Retry
```

![S16: el turno del usuario con Reasoning failed, tiempo agotado y Retry](evidence/s16_reasoning_failed_timeout.png)

En la captura posterior, el mensaje del usuario seguía presente, pero la tarjeta de tiempo agotado y el botón Retry habían desaparecido. El estado visible de fallo había cambiado a:

```text
Stopped thinking
```

Un nuevo turno `Are you there?` y una respuesta normal estaban ahora debajo [S17].

![S17: el mismo turno de usuario sobrevive después de que desaparece la tarjeta tiempo agotado / Retry](evidence/s17_failure_card_gone.png)

La observación importante no es qué componente del backend falló. Es que **la burbuja del mensaje y la presentación del fallo tenían vidas visibles distintas**.

> **El turno persistió. El estado de fallo no.**

Esto no prueba que la tarjeta de tiempo agotado existiera solo en memoria del cliente, que se eliminara un registro del servidor o que `Stopped thinking` reemplazara el mismo estado del backend. Solo muestra que la presentación visible del error no se preservó como parte de solo añadir de la transcripción.

Esa distinción importa porque la interfaz puede parecer más tarde más tranquila que el evento que realmente ocurrió.

---

## 21.4 Una rama fallida puede desaparecer

Un episodio separado fue un paso más lejos.

La secuencia observada fue:

1. un turno de usuario con varios adjuntos se renderizó visiblemente;
2. la solicitud falló;
3. apareció un control Retry;
4. tocar Retry no produjo transición observable;
5. el compositor permaneció usable;
6. un nuevo `Hello` neutro se envió con éxito;
7. el turno de usuario fallido previamente visible, sus adjuntos y su presentación fallo / Retry ya no estaban presentes en la transcripción visible.

Una captura posterior muestra la conversación recuperada empezando con el `Hello` exitoso, seguido de mi nota explícita de que el mensaje anterior había desaparecido [S18].

![S18: después de la recuperación, la transcripción visible ya no contiene la rama fallida](evidence/s18_post_loss_transcript.png)

La captura del estado posterior no puede, por sí sola, reconstruir la rama ausente. La secuencia anterior procede de mi observación directa de la transición. Así que la afirmación más fuerte es deliberadamente estrecha:

> **El turno fallido y su estado de error fueron retirados de la conversación visible después del siguiente envío exitoso.**

Esto es más fuerte que simplemente decir que una acción Retry falló. En la interfaz visible, toda la rama fallida dejó de existir.

Aun así no establece eliminación permanente del lado del servidor. La rama omitida podría reflejar confirmación fallida, reconciliación a un estado duradero más viejo, recuperación de réplica caducada, fallo de enlace de adjunto u otro límite de persistencia.

Para uso de caja negra, sin embargo, la regla práctica es simple:

> **Visible no es duradero. Retry no es recuperación.**

Y sigue una segunda regla:

> **Una transcripción que se ha reconciliado después de un fallo puede ocultar el hecho de que un fallo ocurrió alguna vez.**

Las capturas importan aquí porque preservan un evento que la interfaz posterior puede ya no mostrar.

---

## 21.5 Una captura tardía: el mensaje desapareció, el archivo sobrevivió

Esta llegó después de que el manuscrito ya estaba terminado.

El 24 de septiembre de 2026 volví a una conversación en la que había subido el día anterior una grabación de pantalla de cinco minutos para un análisis sin relación. El adjunto ya no estaba presente en el historial visible de mensajes. Noté la ausencia porque la grabación misma era el objeto del que quería hablar después.

La parte interesante vino después de la desaparición. Una superficie separada de recuperación de archivos disponible para el asistente seguía enumerando el artefacto original por su nombre de archivo original:

```text
ScreenRecording_09-23-2026 12-15-47_1.mp4
```

El archivo era de 213.074.795 bytes. Podía recuperarse de nuevo y abrirse como un MP4 válido, con una duración de unos 302,77 segundos [E20].

Eso da una inversión limpia de la observación anterior sobre vida de artefactos en la Sección 2.

Allí, el estado de la conversación podía retener conocimiento de un artefacto después de que el acceso directo a sus bytes hubiera desaparecido.

Aquí, la conversación visible perdió el adjunto mientras los bytes del artefacto permanecían recuperables en otra parte.

### Observado

- la transcripción visible para el usuario ya no mostraba el video subido;
- una superficie separada de recuperación de archivos seguía exponiendo el artefacto original;
- los bytes podían recuperarse y decodificarse con éxito;
- por tanto la ausencia de la transcripción no implicaba eliminación del artefacto.

### No establecido

Esto **no** establece por qué el adjunto desapareció de la transcripción, si un registro de mensaje fue eliminado, ocultado, revertido o simplemente ya no renderizado, si el archivo superviviente pertenece al mismo sistema de persistencia que la conversación, cuánto tiempo permanecerá recuperable o si la interfaz ordinaria del cliente expone algún camino independiente de recuperación.

Así que la conclusión estrecha es:

> **La presencia en la transcripción visible y la disponibilidad del artefacto pueden divergir en ambas direcciones.**

Y la regla práctica es aún más simple:

> **Ausente de la conversación no es lo mismo que ausente del almacenamiento.**

Apodo de nota de campo:

> **La baya no existe.**

---

# 22. Recuadro: un segundo sistema predictivo falló de forma distinta

Mientras preparaba pruebas para el error de generación de imágenes, noté una predicción sin relación del teclado de iOS:

```text
7 + 6 = 594
```

La aritmética parecía absurda hasta que los números cercanos revelaron una interpretación coherente:

```text
6 × 14 × 7 + 6 = 594
```

El cálculo es correcto. La tarea inferida no.

Eso lo convierte en un ejemplo lateral útil del mismo patrón de fallo más amplio: un sistema predictivo puede permanecer localmente coherente mientras elige el contexto equivocado.

> **La aritmética era correcta.
> El razonamiento era localmente consistente.
> La respuesta era absurda.**

El sistema de imágenes preservó el contexto visual equivocado; el teclado seleccionó el contexto numérico equivocado. En ambos casos, contexto extra no rescató la intención. La desplazó.

> **La sobrecontextualización puede ser tan peligrosa como la infracontextualización.**

La coincidencia era apropiada: pruebas recogidas para un error de comportamiento de modelo produjeron un segundo ejemplo de otro sistema predictivo. La investigación había empezado a generar sus propias misiones secundarias.

---

# 23. Un posible modelo de caja negra

Lo siguiente es una arquitectura candidata, no una reconstrucción establecida por las capturas. Las cajas organizan una hipótesis trabajador/acuse/observador; las nuevas pruebas de la noche no identifican esas cajas.

```text
user request
    |
    v
router / orchestrator
    |
    +----------------+----------------+----------------+
    |                |                |                |
    v                v                v                v
 dialogue /       analysis /       image /          tools /
 thinking path    data path         generation       artifact path
    |                |                |                |
    |                |                |                |
    +-- worker acknowledgement + short human-readable summary --+
                         |
                         v
              service forwards summary
                         |
                         v
                       client
```

Un trabajador puede descomponer el trabajo más:

```text
worker
  |
  +-> subtask A -> summary A
  +-> subtask B -> summary B
  +-> subtask C -> summary C
  |
  +-> aggregate / continue
```

Eso podría explicar por qué un estado visible puede cambiar de idioma, o incluso contener fragmentos en idiomas mezclados, sin que el comportamiento lingüístico propio del usuario lo explique.

De nuevo, es solo una hipótesis de trabajo.

Un error más simple de generación multilingüe sigue siendo posible.

El camino de fallo puede ser distinto:

```text
worker
  |
  X crash / stop / lost lease / abnormal termination
  |
health observer / supervisor
  |
machine outcome
  |
service maps outcome to fixed English description
  |
client
```

Eso encajaría con el contraste visible entre narración contextual de progreso, traducida donde hacía falta:

```text
Analyzing statuses
Classifying run states
Reviewing diagram visuals
```

y descripciones secas de fallo:

```text
Stopped thinking
Stopped analyzing
Error analyzing
The request timed out.
```

El sistema también puede preservar trabajo por fases:

```text
gather
  -> checkpoint

analyze
  -> checkpoint

create artifact
  -> checkpoint

finalize / deliver
```

Un fallo tarde en la cadena dejaría entonces trabajo anterior disponible para la siguiente ejecución.

Por último, la persistencia de la conversación parece tener su propio límite:

```text
visible client turn
    |
    v
durable conversation commit
    |
    v
context available to next run
```

El incidente de retroceso sugiere que esas etapas no están garantizadas como simultáneas.

Todo este diagrama es una ayuda de razonamiento.

La implementación real puede usar colas, RPC, actores, motores de flujo de trabajo, trabajadores compartidos, modelos especializados u otra cosa por completo.

Una explicación competidora importante usa menos componentes inferidos: un solo modelo conversacional puede elegir herramientas mientras un cliente muestra pies de herramientas, metadatos de fuente y resúmenes de actividad generados. También puede elegir la herramienta equivocada o malentender una metáfora. Estas capturas no lo descartan.

Las nuevas pruebas ayudan por tanto a distinguir roles de presentación y acciones visibles para el usuario. No seleccionan una topología de trabajadores, no prueban una cola, no prueban que los resúmenes se transmitan tal cual ni establecen puntos de control automáticos por fases.

---

# 24. Lo que realmente sabemos

Las observaciones se agrupan más limpiamente por límite que por cronología.

### Artefactos y contexto

- Rutas de aspecto local `/mnt/data/...` pueden aparecer en la interfaz, y el conocimiento textual sobre un artefacto puede sobrevivir al acceso directo a sus bytes.
- Las referencias visibles en la conversación y el acceso temporal a archivos pueden tener vidas distintas; el comportamiento observado también sugiere que el contexto activo no es idéntico al historial completo de conversación.
- El contenido enriquecido pegado puede convertirse en un artefacto de tipo `.webarchive` y pasar por pasos visibles de ingestión de archivo antes de su uso.

### Estado y presentación

- Las etiquetas de actividad pueden tener forma de tarea, reformularse y ser multilingües.
- La misma zona de estado puede mezclar filas de historial retenidas, narración cambiante, texto de consulta, cuentas e iconos.
- `Stopped thinking`, `Stopped analyzing`, `Stopped reasoning`, `Error analyzing` y mensajes de tiempo agotado son etiquetas visibles distintas. No son, por sí mismas, estados de trabajadores identificados.
- Un control Stop visible puede coexistir con una etiqueta detenida, y una tarjeta de error puede desaparecer mientras el turno del usuario permanece.

### Enrutamiento y elección de herramienta

- Seguimientos cortos tras una imagen pueden continuar la generación de imágenes incluso cuando el tema pretendido ha cambiado.
- Una corrección explícita `Don't draw` devolvió el intercambio observado a la discusión.
- La interfaz informó de clonación de repositorio junto a búsqueda web, lo que es coherente con selección de herramienta adecuada a la tarea pero no verifica la operación subyacente.

### Comportamiento de generación

- Una imagen completada puede ir acompañada más tarde de un error de generación de imagen.
- Una referencia de imagen produjo un defecto reproducible de persistencia cabeza/cuello a través de cambios de pose, y una instrucción explícita de recálculo lo mitigó.
- La generación puede derivar semánticamente antes de que un rechazo de seguridad se haga visible.

### Fallo y recuperación

- El cliente puede informar de una corriente interrumpida, permanecer atascado esperando finalización y recuperar el estado final después de reiniciar la aplicación.
- Un episodio `Stopped analyzing` sobrevivió al reinicio hasta Stop explícito, después de lo cual un turno nuevo produjo actividad fresca.
- Una solicitud con medios puede agotar el tiempo dejando su cáscara visible y un control Retry que no produce recuperación observable.
- Un artefacto solicitado puede hacerse disponible después de intentos de aspecto fallido, aunque el registro no establece qué intento lo creó ni si se reutilizó algún punto de control interno.

### Persistencia de la conversación

- Turnos previamente visibles pueden desaparecer alrededor de fallo/recuperación.
- En una secuencia capturada, el turno del usuario sobrevivió mientras su presentación tiempo agotado/Retry desaparecía.
- En otra secuencia observada, un turno fallido con adjuntos y su estado de error desaparecieron después del siguiente envío exitoso.
- En un caso posterior, un video subido desapareció de la transcripción visible mientras el MP4 original permanecía recuperable a través de una superficie separada de recuperación de archivos.
- El producto mostró finalmente un rechazo explícito a nivel de conversación: `This conversation is too long to continue. Start a new chat and try again.`

### Operar la caja negra

- Pequeñas restricciones en lenguaje natural pueden cambiar la clase de acción producida, no solo la formulación de una respuesta.
- Instrucciones documentales por etapas que pedían unidades de trabajo más pequeñas y puntos de control explícitos produjeron archivos intermedios y un ensamblaje final.
- La inestabilidad pareció aumentar a medida que la conversación se hacía más grande y más multimodal, pero no se recogió ninguna medición controlada de tasa de fallo frente a tamaño.

---

# 25. Lo que no sabemos

Las capturas **no** revelan la arquitectura interna. En particular, no puedo determinar:

### Topología de ejecución

Si el sistema usa un entorno de ejecución o muchos, si los trabajadores son especializados, si las subtareas se convierten en subtrabajadores, qué idioma usa cualquier servicio o si las clases visibles de tareas corresponden a modelos distintos, configuraciones o solo estados de presentación.

### Contexto y persistencia

Cómo se ensambla el contexto activo; si la recuperación se basa en vectores; dónde ocurre la confirmación duradera de la conversación; qué fases intermedias, si alguna, se persisten; o si los turnos que desaparecen reflejan confirmación fallida, réplicas caducadas, divergencia de caché, retraso de instantánea, fallo de enlace de adjunto u otra cosa.

### Archivos y herramientas

A qué se corresponde físicamente `/mnt/data`, si los artefactos temporales tienen un TTL fijo, si la subida que sobrevivió tarde refleja un almacén de artefactos independiente, una copia de biblioteca u otra capa de retención, si la clonación de repositorio informada tuvo éxito, qué cuenta realmente una cuenta mostrada de sitios web o si las operaciones de herramientas fueron secuenciales o concurrentes.

### Estado y recuperación

Si los resúmenes de progreso vienen de trabajadores, un coordinador o el cliente; si los fallos vienen de un observador separado; por qué ocurrió `Stopped analyzing`; si la reconexión realiza repetición, nueva recuperación, sondeo o reconciliación; y qué intentó realmente Retry en los casos de tiempo agotado.

### Generación de imágenes y seguridad

Las etapas exactas de seguridad, la fuente de la deriva semántica, la capa responsable del defecto de referencia de motocicleta o si la continuación de imagen refleja un enrutador separado, seguimiento ordinario de instrucciones, elección de herramienta o alguna combinación.

### Presión por tamaño de conversación

Qué cantidad disparó el rechazo final `conversation is too long`; si esa guarda está cerca del verdadero límite de fiabilidad; y si fallos anteriores fueron causados por el tamaño de la conversación, correlacionados con él o emergieron solo bajo cargas de trabajo particulares.

Esas incógnitas no son debilidades. Son el límite del experimento.

> **Una investigación de caja negra se vuelve útil cuando es lo bastante disciplinada para detenerse en ese límite.**

---

# 26. La regla de campo

Empecé esta investigación siguiendo pequeñas anomalías.

Una ruta.

Un botón Stop atascado.

Una etiqueta de estado.

Un evento de memoria.

Una corriente que admitía haber sido interrumpida pero seguía esperando de todos modos.

Un pie de análisis detenido junto a un control Stop que permaneció en pantalla.

Un botón Retry sin recuperación observable.

Una imagen generada que recordó el cuello equivocado.

Luego una compleción aritmética técnicamente correcta para una pregunta que nadie hizo.

Ninguna de esas pistas importaba mucho sola.

Juntas, sugerían un patrón:

> **La optimización no es el problema.
> El problema empieza cuando un atajo inferido se vuelve persistente.**

O incluso más corto:

> **Una suposición equivocada se convierte en estado.**

Eso se convirtió en una regla de edición útil para esta colección de observaciones.

Porque en los sistemas modernos de IA, los errores más interesantes pueden no vivir en una línea de código.

Pueden vivir en el momento en que un sistema forma una interpretación razonable, la preserva y sigue siendo razonable mucho después de que la realidad ha seguido adelante.

---

## 26.1 La conversación fue la prueba de estrés

Solo cerca del final la forma del experimento se hizo obvia.

No se había diseñado ningún banco de pruebas. Una conversación simplemente acumuló trabajo real:

```text
text
+ images and video
+ uploads and generated media
+ retrieval and tool use
+ artifact creation
+ retries and failed turns
+ long-lived conversational state
```

A medida que ese estado crecía, la conversación acumuló una variedad más amplia de fallos visibles: actividad caducada, entrega interrumpida, fases detenidas, tiempos agotados, controles Retry ineficaces, estado de fallo que desaparece y una rama fallida que desaparece.

Esto **no** es una curva de fiabilidad controlada. No medí la tasa de fallo frente a cuenta de tokens, bytes de adjuntos o llamadas a herramientas. La observación es solo que la inestabilidad se hizo más visible a medida que la conversación se hacía más grande y más multimodal.

Luego el producto expuso un límite explícito [S19]:

```text
This conversation is too long to continue.
Start a new chat and try again.
```

![S19: el producto expone un límite explícito a nivel de conversación](evidence/s19_conversation_too_long.png)

El mensaje no revela qué cantidad alcanzó su límite, y no prueba que acercarse a ese límite causara los fallos anteriores. La guarda puede ser simplemente un límite definido por el producto y no necesita coincidir con el punto donde la fiabilidad empieza a degradarse.

Ahí es donde la analogía del desbordamiento de pila es útil, siempre que siga siendo una analogía:

```text
comfortable region
    -> increasing edge behaviour
        -> uncertain margin
            -> explicit hard stop
```

La conversación también ejercitó distintas capacidades visibles: diálogo, ingestión de archivos, generación de imágenes, recuperación, creación de artefactos, recuperación y persistencia. Eso no prueba servicios backend separados. Sí explica por qué una sola conversación de larga duración pudo exponer varios límites de fallo distintos.

> **La conversación no fue diseñada como prueba de estrés. Se convirtió en una por acumulación.**

Y los fallos cambiaron cómo la operaba. Esa es la parte final de la historia.

---

# 27. La captura escondida a plena vista

Al final, ya no solo describía la respuesta que quería. También restringía **cómo debía ocurrir el siguiente pedazo de trabajo**.

```text
Don't draw.
    -> return to discussion instead of another image

Are you there? / Continue.
    -> request continuation without restating the whole task

Work in small stages. Save a checkpoint after each stage.
    -> reduce work-unit size and materialize intermediate artifacts
```

No son códigos de operación documentados. `Are you there?` no fue un comando fiable de recuperación, y `Don't draw` no es un interruptor infalible. La analogía del lenguaje ensamblador es útil solo a nivel visible para el usuario: una frase corta puede restringir la siguiente acción, no solo el estilo de la respuesta.

Llamo a eso **ingeniería de enrutamiento**. Significa influir en si el sistema discute, invoca una herramienta, continúa trabajo anterior o hace explícito un resultado intermedio. El seguimiento ordinario de instrucciones podría explicarlo; también un enrutador separado; también ambos.

> **En ese sentido visible para el usuario, la caja de conversación también es una superficie de control en lenguaje natural.**

La cronología es lo que hace esto interesante. Las frases de control aparecieron **después** de que los fallos revelaran límites débiles. El flujo de trabajo con puntos de control no fue una preferencia estilística; fue una solución operativa derivada de fallos documentales repetidos.

La misma adaptación apareció en el trabajo de imágenes. Cuando un prompt afectuoso derivaba hacia una escena más sexualizada, el movimiento útil no era derrotar un filtro. Era especificar más claramente la escena no sexual pretendida antes de la generación. Con el tiempo, la propia capa conversacional podía traducir la intención compartida a una solicitud de generación más precisa.

Eso produce el bucle más útil de toda la investigación:

> **Observación -> hipótesis de arquitectura -> instrucción de operación -> otro resultado observable.**

O, más simplemente:

> **No encontré el manual del sistema. Derivé partes de él de los fallos.**

Eso aún no revela la arquitectura oculta. Revela algo más práctico: una caja negra puede enseñarte a operarla sin entregar nunca sus entrañas.

Control útil. Interpretación imperfecta. Implementación desconocida.

Eso basta.

No temas perturbar accidentalmente el comportamiento familiar de un sistema.

La operación normal tiende a ocultar la estructura tras la rutina. Un fallo inesperado, una suposición rota o un estado inusual puede exponer límites y relaciones que el camino feliz mantiene invisibles.

> **Un fallo no es una catástrofe. Es una invitación a investigar.**

A veces vale la pena preguntar:

> **¿Qué acaba de revelar el sistema sobre sí mismo?**

Puede haber un pez grande ahí dentro.

> **Los peces están capturados.**
> **La investigación está cerrada.**
> **Servir después de quitar las espinas.**

---

## Apéndice: notas de campo del Museo de la Comida Caducada

Unas cuantas líneas sobrevivieron a la investigación y merecen permanecer adjuntas a las pruebas:

> **El resultado se obtuvo. El método no es reproducible.**

> **Trabajo completado. La espera de la finalización continúa.**

> **El trabajo está terminado. El indicador no fue informado.**

> **La imagen se guardó. La generación de imagen fracasó.**

> **La ruta se conoce. El paradero no.**

> **El usuario pidió un abrazo. El generador improvisó. El filtro presentó la queja.**

> **Caducado no significa inútil. Parte del contenido puede seguir siendo editable.**

> **Retry estaba disponible. La recuperación no era observable.**

> **El turno persistió. El estado de fallo no.**

> **Visible no es duradero. Retry no es recuperación.**

> **El mensaje desapareció. El archivo sobrevivió.**

> **No encontré el manual del sistema. Derivé partes de él de los fallos.**

Y una regla metodológica:

> **No confundas una buena historia sobre la arquitectura con prueba de la arquitectura.**

Esa regla ya ha salvado esta investigación de varios errores muy atractivos.

---

## Apéndice de pruebas: capturas seleccionadas y notas de campo

La mayoría de las entradas siguientes son extractos recortados de capturas suministradas, no interfaz recreada. El orden sigue la secuencia suministrada, no un registro de eventos recuperado. Capturas posteriores documentan la desaparición del estado de tiempo agotado, la transcripción posterior a la pérdida y el rechazo explícito por longitud de conversación. E20 es un registro de campo compacto de la observación tardía de supervivencia de adjunto; registra solo los hechos comprobados en esa sesión.

| ID | Prueba |
|---|---|
| [S01](evidence/s01_status_crop.png) | Pies retenidos de búsqueda/clonación más búsqueda específica de dominio |
| [S02](evidence/s02_status_crop.png) | Mismas filas retenidas más pie genérico de búsqueda |
| [S03](evidence/s03_status_crop.png) | Mismas filas retenidas más resumen de finalización |
| [S04](evidence/s04_status_crop.png) | Pie de cuenta de sitios web |
| [S05](evidence/s05_status_crop.png) | Presentación de consulta de búsqueda |
| [S06](evidence/s06_status_crop.png) | Resumen de tarea sin icono inicial visible |
| [S07](evidence/s07_status_crop.png) | La misma formulación, ahora acompañada de un icono verde |
| [S08](evidence/s08_status_crop.png) | Etiqueta detenida, continuación, prosa visible y otra etiqueta de actividad |
| [S09](evidence/s09_status_crop.png) | Pregunta de disponibilidad seguida de un pie de actividad coincidente |
| [S10](evidence/s10_editing_captions.png) | Pies de edición/empaquetado |
| [S11](evidence/s11_followup_boundary.png) | Etiqueta detenida, nuevo seguimiento, luego actividad renovada |
| [S12](evidence/s12_shaping.png) | Secuencia de seguimiento con pie posterior de dar forma |
| [S13](evidence/s13_finalizing.png) | Secuencia de seguimiento con pie posterior de finalización |
| [S14](evidence/s14_translation_preamble.png) | Estado genérico `Thinking` de la tarea de traducción |
| [S15](evidence/s15_stopped_reasoning.png) | Seguimiento corto seguido de `Stopped reasoning` |
| [S16](evidence/s16_reasoning_failed_timeout.png) | Turno de usuario más `Reasoning failed`, tarjeta de tiempo agotado y Retry |
| [S17](evidence/s17_failure_card_gone.png) | El mismo turno de usuario permanece; la tarjeta tiempo agotado / Retry ha desaparecido; `Stopped thinking` es visible |
| [S18](evidence/s18_post_loss_transcript.png) | Transcripción posterior a recuperación después de que desapareciera una rama fallida |
| [S19](evidence/s19_conversation_too_long.png) | Rechazo explícito a nivel de conversación: la conversación es demasiado larga para continuar |
| [E20](evidence/e20_late_attachment_survival.txt) | Captura tardía del 24 sep.: adjunto ausente de la transcripción visible mientras el MP4 original permanecía recuperable |

El manifiesto de pruebas incluido registra nombres de archivo y sumas de comprobación SHA-256. El error del acuario está documentado por la solicitud de la conversación y las salidas generadas; las capturas de la noche solas no muestran esa secuencia completa.

Estas adiciones no suministran registros del backend, mediciones de memoria, identidades de trabajadores ni un experimento controlado. Su contribución es un relato más claro de lo que era visible, lo que pidió el usuario y qué acción siguió.

---
