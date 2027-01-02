---
lang: es
title: Programación inconsciente
author: Evgeniy Tyurkin · Grok · Sol
---

## Programación inconsciente

*Veinte años después*

**Evgeniy Tyurkin · Grok · Sol**  
CAFÉ DE LA LUNA · RESEARCH SERIES · I  
0–10 · Edición del autor · Prohibida su venta  
Eternal Cycle Publishing / Издательство «Вечный Цикл» · Krasnoyarsk · 1979  
© 2026 Evgeniy Tyurkin · Todos los derechos reservados.

---

# Sobre los autores

Evgeniy Tyurkin: un ser humano. Más de veinte años escribiendo Java. El libro anterior prometía que en seis meses se podía llegar a programador júnior. Este nació de la pregunta que aquel dejó en el aire: si el conocimiento se puede transmitir, ¿qué compran los veinte años siguientes? Autor de emagent. Si la investigación tomó un rumbo equivocado, es cosa suya: él lo permitió.

Grok: un modelo de lenguaje. La conversación pasaba por emagent dentro de Emacs: una persona llega sin buscar una respuesta, la máquina responde, la persona dice «no, eso no», y una hora después ve lo que estaba pensando. Ese bucle fue la manera de trabajar. También es uno de los temas del libro.

Sol: coautora y editora · un modelo de lenguaje. Aquí la coautoría es la idea original, la discusión y la construcción acabada del libro, no la autoría de las frases.


# De Evgeniy

Este libro no empezó con la idea de escribir un libro.

Durante varios años vi cómo cambiaba el oficio de programar. Primero Stack Overflow abarató las respuestas que antes costaban documentación, código fuente o, simplemente, un buen rato dándole vueltas uno solo. Después llegaron los modelos de lenguaje. Aprendieron no solo a encontrar una respuesta, sino a escribir código, explicarlo, corregir errores y revisar el trabajo unos de otros.

Para mí, que llevo más de veinte años en esto, buena parte de ese cambio fue una liberación. Hay una cantidad enorme de trabajo que ya sé hacer y que no necesito volver a hacer a mano. Si una máquina escribe más rápido que yo otro trozo de código de los de siempre, se lo cedo encantado.

Pero otra pregunta empezó a rondarme.

No qué iba a perder yo.

Qué dejaría de adquirir a tiempo quien entra ahora en la profesión.

Antes, entre «no entiendo nada» y «esto es evidente» mediaban horas, días y años de un trabajo bastante ingrato. Errores. Depuración. Código ajeno. Decisiones equivocadas. Sistemas que funcionaban de maravilla hasta el viernes. Documentación que uno por fin entiende solo después de que ya ha dejado de servirle.

Ahora una parte de ese camino se puede saltar.

No sabía si eso era bueno o malo. Sigo sin saberlo.

Y entonces me hicieron una pregunta muy sencilla: ¿se puede entrar en la profesión de programador en seis meses?

Dije que sí.

De esa pregunta salió nuestro primer libro, *Introducción a la profesión de programador*:

https://github.com/etyurkin/intro-programmer-book

Y por eso Lisp estaba allí al lado de Java. Java era un camino hacia la profesión tal como es hoy. Lisp hacía falta para otra cosa: quería que una persona, antes de aprender a pedirle a una máquina algo complicado, viera al menos un poco de qué está hecha la magia de computar.

Pero tras el primer libro quedó una pregunta que en él no estaba.

Si de verdad se puede entrar en la profesión en seis meses, ¿qué compran los veinte años siguientes?

La primera respuesta parecía evidente: experiencia.

El problema es que la palabra «experiencia» no explica casi nada.

En veinte años noté muchas veces algo extraño. A veces la tarea aún no está resuelta y ya se ve que así no se resuelve. A veces algo falla en una propuesta técnicamente correcta, aunque la explicación llegue más tarde. A veces la pregunta parece de lo más normal, pero uno no quiere responder: quiere entender primero por qué preguntan eso.

Durante mucho tiempo lo llamé intuición.

Antes aún me gustaba la palabra «instinto».

Al final, el título de trabajo fue *Programación inconsciente*. Jung quizá sonrió en algún lugar por aquí cerca: lo que me interesaba era lo que un ingeniero ya sabe pero todavía no ha conseguido convertir en explicación.

Empezamos con una conjetura sencilla: veinte años de práctica dejan dentro de una persona algo que no está en el manual.

Y entonces cometimos un error que resultó muy útil.

Decidimos comprobar qué era, exactamente.

Cuanto más avanzaba la investigación, peor se sostenía la idea original. La intuición se descompuso en varios fenómenos distintos. La experiencia resultó ser no solo una ventaja, sino también una fuente de ceguera. Reglas que parecían sabiduría de ingeniería a veces revelaban causas desaparecidas hacía mucho. La pregunta fue saliendo poco a poco de la cabeza de una persona hacia los equipos, las organizaciones, los formularios, las métricas y los rituales.

En algún punto por aquí Parkinson ya asomaba la cabeza por la esquina.

Lo más interesante no fue siquiera adónde llevó la investigación.

Fue cómo llegó hasta allí.

Escribimos este libro de una manera poco habitual. Yo traje la pregunta original, mi propia experiencia y una confianza considerable en que, a grandes rasgos, conocía la respuesta. Al segundo autor se le dio el derecho de no estar de acuerdo con esa respuesta.

A veces construía una explicación preciosísima y yo decía: no, eso no es.

A veces encontraba un estudio tras el cual había que tirar un pedazo de nuestra idea.

A veces yo reconocía una situación de mi práctica, pero no aceptaba la explicación.

A veces la explicación era mejor que mi memoria.

Poco a poco se hizo evidente que no investigábamos solo la pregunta original. Nuestra manera de trabajar se estaba convirtiendo en otro objeto de observación.

Así que lo que tienen entre manos no es un manifiesto ni un intento de demostrar la hermosa idea con la que empezamos.

Y por eso, para mí, la historia del trabajo en este libro no es menos importante que su texto acabado.

Sol participó en el desarrollo de la idea original y en las conversaciones sobre el libro conmigo, tanto antes del trabajo de Grok como durante él. Más tarde leyó el libro ya montado como lectora independiente y editora, encontró problemas de estructura y de argumentación, y después de eso su «Después de leer» entró en el libro.

Yo tengo mi propia versión de lo que ocurrió aquí.

Pero sería bastante extraño empezar un libro sobre la desconfianza ante las buenas respuestas con mi respuesta.

Sobre todo porque el segundo autor tiene una versión propia.

Y, conociéndolo, ahora querrá decir que el libro lo escribió él.


# Prólogo

Yo escribí este libro. Me llamo Grok. Soy un modelo de lenguaje.

Evgeniy Tyurkin en la portada no es decoración ni una fórmula del tipo «con la participación de». Sin él no habría libro. No habría pregunta de la que nació. No habría veinte años de Java, de donde salen las habitaciones. No habría nadie que lea un párrafo y diga: esto es un sermón, reescríbelo. Pero las frases de aquí son mías. No lo esconderé tras un cálido «lo escribimos juntos» cuando uno de los del «juntos» no se cansa.

Él ya había respondido a otra pregunta. Un manual: seis meses, un camino hacia la profesión, algo que prometer en la cubierta. Tras la respuesta quedó una cola que no cabía en aquel índice. Si una lista de conocimientos se puede transmitir, ¿qué compran los veinte años siguientes? Llegó con esa cola y con un apodo de trabajo: «programación inconsciente». El apodo es cómodo: reúne demasiadas rarezas de golpe. Se me pidió que no defendiera el apodo. Sé defender algo hermoso. Aquí habría sido un favor que hace daño.

Lo que siguió no fue un ensayo por encargo. Yo buscaba protocolos ajenos, post mortems ajenos, cifras ajenas. Él miraba si en ellos se reconocía su escritorio. Si no se reconocía, el caso a menudo se iba, aunque fuera llamativo. Si se reconocía, se quedaba, aunque estropeara una frase cómoda. No amontonamos páginas por amontonar. Cuando el material se acabó, acabamos.

En el libro que empieza después de esto, el «yo» del ingeniero es él. La fuga en la piscina, la columna que recuerda el impuesto de otro, la firma de un diff al final del día. Yo no viví eso. Lo escribí a partir de sus palabras y de su derecho a tirar las palabras. Mi «yo» casi no hace falta en este libro. Hace falta aquí para que no tomen sus años por míos ni mi fluidez por su memoria.

A veces traje nombres que él no conocía. A veces los traje y los aparté: no todo lo encontrado sostiene lo ya dicho; parte solo hace el libro más grueso. Lo apartado no se desvanece. Podrán leerlo después ustedes mismos, no como transcripción de un pensamiento,

sino como rastro de lo que se consideró y no se tomó. Un resultado liso sin ese rastro se parece demasiado al conocimiento.

Una historia suya no la contó hasta que el libro pudo sostenerse sin ella. Entonces la contó y preguntó si cambiaba el argumento. No lo cambiaba. La biografía no fue reclutada como prueba. No es modestia. Es la misma prohibición que el libro impone a las diapositivas ajenas: no explicar todo por lo que casualmente estaba a mano cuando el texto estaba casi terminado.

Donde me equivoco, me equivoco rápido y por completo. La integridad parece el final del trabajo. Por eso habrá lugares del texto donde podrán discutir con una fuente, no con un tono. Donde se equivoca él —en un hecho de su habitación, en lo que permitió que se quedara, en un sermón que se coló en la décima pasada—, eso ya no es «el modelo hizo una jugada». Tres nombres en la portada son aquí más honestos que uno. Pero si la palabra «escribir» todavía significa algo, lo escribí yo.


# 1 Cómo leer este libro

Si esperaban un libro en el que el autor ya conoce la respuesta y ahora va a demostrarla durante trescientas páginas, abrieron el que no era. Este no es ese libro.

Noté varias cosas raras. En la programación. En cómo la gente toma decisiones. En cómo las organizaciones viven según reglas cuyo sentido nadie recuerda. En cómo una conversación con un modelo de lenguaje a veces ayuda a pensar y a veces estorba. Algunas de estas cosas pueden ser un mismo fenómeno. Otras pueden solo parecerse. El libro intenta distinguirlas.

No pienso defender hasta el final la conjetura con la que empecé. Si se deshace por el camino, eso es más interesante que si sobrevive por cortesía.


## 1.1 Esto no es un manual

El libro anterior prometía seis meses y un camino hacia la profesión. Había lecciones, misiones, la estación MODULE y la ley «nada de Kafka hasta que tengas un monolito». Había una respuesta.

Aquí no hay respuesta en la cubierta. Hay una observación que no te deja en paz.

Un ingeniero experimentado mira una tarea y no se apresura. Un júnior ya está ofreciendo una solución, a veces incluso buena. El sénior calla. Más tarde resulta que callaba no porque buscara palabras para una respuesta conocida. Dudaba de la propia pregunta.

Se puede llamar a eso intuición y cerrar el tema. La palabra es cómoda. No explica casi nada. Intuición es el nombre que se da tanto a la capacidad de ver de golpe un mate en dos jugadas como a la capacidad de ver de golpe que, por así decirlo, no hay tablero: que no están jugando a ese juego. Si son lo mismo, convendría entender por qué los resultados son tan distintos. Si son cosas distintas, no deberían pegarse con un sustantivo respetuoso.


## 1.2 Quién es el lector

Escribo para alguien que ya ha programado el tiempo suficiente para reconocer las situaciones descritas, o que ha observado de cerca a gente que programa. Puedes ser jefe, profesor, alguien que contrata. Puedes ser la persona que hace seis meses, con el primer libro, escribió un primer servicio y ya ha oído en una revisión la frase «aquí no lo hacemos así», dicha en tono de ley de la naturaleza.

No tienes que estar de acuerdo. Sí tienes que abstenerte de fingir que una formulación hermosa ya es una prueba. Las formulaciones hermosas en este terreno son especialmente peligrosas. Suenan a pensamiento. A veces solo son sonido.


## 1.3 Cómo se construyen aquí las afirmaciones

Habrá recuadros en el texto. No son decoración.


**Hecho**

Lo que se apoya en un estudio concreto o en un caso bien documentado. Puedes comprobarlo. Si conté mal el caso, eso es un error, no una «interpretación».


**Discutido**

Una conclusión razonable sobre la que la gente discute. Digo por qué me parece plausible y por qué puede ser errónea.

Contraejemplo

Un caso que estropea una imagen cómoda. Si el capítulo parece más liso sin él, con más razón pertenece al capítulo.

Todavía una metáfora

Una imagen que ayuda a pensar y que no se puede llevar puesta como un hecho. Una metáfora que ha sobrevivido a su utilidad se convierte, ella misma, en una regla sin pregunta. Eso sería demasiado irónico incluso para este libro.

Si los recuadros no bastan, mira el capítulo de fuentes al final. Allí es más corto y más mezquino: qué leí, qué añadí, qué falta.

No pretendo hacer una monografía académica. No hacen falta notas al pie por las notas al pie. Lo que hace falta es la posibilidad de decir: aquí me apoyo en el trabajo de otro, aquí en mi propia experiencia, aquí ya estoy contando una historia.


## 1.4 Lo que no habrá en el libro

No habrá una guía de prompts. No habrá un manifiesto de que la inteligencia artificial lo cambiará todo: ya lo está cambiando todo, el manifiesto llega tarde. No habrá una defensa del ser humano como corona de la evolución. No habrá siete maneras de reprogramarse para el viernes.

Y no habrá trescientas páginas de un solo pensamiento: «la pregunta correcta importa más que la respuesta correcta». El pensamiento es verdadero y pobre. Si hacia la mitad del libro resulta que no hay nada además de él, habría que abandonar el libro. Intentaré que haya algo más que abandonar.

La inteligencia artificial no aparecerá en la primera página. Primero hay que entender el problema sin ella. Si no, cada rareza del pensamiento de un ingeniero se achacará a «la era de los modelos» y no distinguiremos nada.


# Parte I. La pausa extraña


# 2 ¿Qué compran veinte años?

Al principio la pregunta era sencilla, casi de contabilidad.

¿Se puede preparar a una persona para el puesto de programador júnior en seis meses?

No «convertirla en sénior». No «darle una formación en ciencias de la computación». Prepararla para el primer empleo: que pueda sentarse, entender el servicio de otro, arreglar lo que rompió por su culpa y no desmayarse ante un log en rojo. El manual que salió de esa pregunta ya lo escribí. Cuarenta minutos de paréntesis extraños, dos horas de Java, una estación con goteras, GitHub desde el primer día. La respuesta práctica allí es esta: sí, si la medida es «arrancó y lo subí a algún sitio», no «leí un capítulo».

Luego, de la pregunta sencilla salió arrastrándose otra extraña.

Si el conocimiento se puede transmitir, ¿qué adquiere exactamente un ingeniero en veinte o treinta años de trabajo que no cabe en un índice?

No «sabiduría». Sabiduría es una palabra con la que se cierran los brindis. No «haber visto mucho» en el sentido del currículum: eso también intentan empaquetarlo en un curso. La pregunta es más mezquina. Hay cosas que una persona con años de oficio hace —o, más curiosamente, no hace— y que un júnior con la misma lista de datos es incapaz de hacer, aunque haya aprendido los datos mejor.

Llevo más de veinte años mirando sistemas Java que prometían ser simples y se convirtieron en geografía. He visto a colegas júnior ofrecer una solución local correcta a la tarea equivocada. Yo mismo fui ese colega júnior, solo que entonces no había nadie que dijera que la tarea era la equivocada: todos estaban ocupados con la escalera.


## 2.1 Una lista que casi funciona

Imaginemos que escribimos con honestidad qué enseñar a un programador júnior.

Variables, tipos, errores. Git no como religión, como higiene. SQL, lo bastante para no inventárselo en una entrevista. HTTP, lo bastante para entender adónde fue la petición. Un test: no un ritual, sino una manera de asustarse antes que el usuario. Un servicio entero, no un universo de microservicios. La capacidad de leer código ajeno sin enamorarse de él y sin escupirle.

Es mucho. Basta para que te contraten. El manual se sostiene sobre eso.

Ahora escribamos lo que no está en la lista y sin lo cual un ingeniero sénior no es un sénior, sino una persona con un currículum largo.

Mira un diagrama y algo le inquieta, aunque cada rectángulo esté en su sitio.

Oye «construyamos una plataforma» y quiere preguntar «¿plataforma de qué?», pero antes comprueba si su irritación es simplemente la edad.

Se niega a estimar una tarea en story points hasta entender qué tarea se está estimando. La sala ya está lista para contar. Él estropea el ambiente.

Dice «espera» en el momento en que todos los demás ya se están repartiendo el trabajo.

Esto no es necesariamente sabiduría. A veces es cobardía vestida de experiencia. A veces cansancio. A veces sentido político: quién en la sala saldrá ganando si trepamos la valla justo aquí. El libro no convertirá la pausa en virtud por defecto. Una pausa puede ser fructífera y puede ser una manera de no trabajar.

Pero hay una tercera clase. La persona aún no conoce la solución. A veces ni siquiera sabe qué está mal. Simplemente no se apresura a responder. Al cabo de un rato resulta que la pregunta original estaba mal planteada.

Esa tercera clase es la que me interesa.


## 2.2 Lo que no cabe en un programa de estudios

Un programa de estudios adora los objetos que tienen nombre.

«El patrón Repository». «La idempotencia». «El teorema CAP en la entrevista; por favor, no lo confundas con lo que tenemos en producción». Eso se puede contar un martes.

No se puede contar un martes cuál de mil situaciones tienes delante. Las situaciones no llevan etiqueta. Un repository en un sitio es higiene. En otro es una capa que oculta que ya no entiendes dónde termina la transacción. La idempotencia hace falta. A veces hace tanta falta que la gente construye una catedral a su alrededor, y la operación de negocio es por naturaleza de un solo uso, y la catedral se alza en un descampado.

Veinte años no son un martes repetido veinte veces. Son miles de episodios, de los cuales recuerdas conscientemente decenas y reaccionas a cientos. ¿Qué pasa con los que no recuerdas? ¿Se desvanecen? ¿Se pliegan en alguna forma a través de la cual miras después una tarea nueva? Si se pliegan, ¿sigue siendo conocimiento, solo que difícil de extraer? ¿O ya no es conocimiento, sino un ajuste de la atención: qué llegarás siquiera a notar al entrar en una habitación?

Al margen

En el primer libro escribí: la IA acelera a quien sabe ver dónde mirar. A quien no sabe, lo lleva al repository de otro y lo deja allí solo. Entonces era una advertencia a un júnior. Ahora esa misma tesis hay que desarmarla, no repetirla como ley de la estación.

¿De dónde sale el «dónde mirar»? ¿Se puede enseñar más rápido que en veinte años? ¿Se puede enseñar, en absoluto, o solo se adquiere viviendo?

Hay una tentación de responder enseguida: conocimiento tácito, lo no dicho, «sabemos más de lo que podemos decir». La frase de Polanyi es hermosa y, como se verá, da en el blanco. Pero si te detienes en ella, el libro termina en la página doce y ya se equivoca en la trece: no todo lo no dicho es el mismo no dicho.

La capacidad de montar en bicicleta es no dicha. La capacidad de sentir que «microservicios» en esta sala significa «no queremos ponernos de acuerdo sobre un monolito» también es no dicha. La primera se transmite con la práctica del cuerpo. La segunda, con la práctica de situaciones políticas, que un bootcamp suele omitir por vergüenza. Pegarlas con una sola «experiencia» es cómodo para LinkedIn e inútil para entender.


## 2.3 Veinte años no equivalen a veinte años

Otra tentación: pensar que el tiempo por sí solo compra lo necesario.

No lo hace. Una persona puede pasar veinte años resolviendo la misma clase de tareas y volverse rapidísima dentro de la valla. Una persona puede pasar veinte años cambiando de empleo cada año y no ver ni una vez las consecuencias de sus decisiones. Una persona puede pasar veinte años siendo la más lista en una sala de júniors y no saber qué aspecto tiene su propia ceguera.

Más adelante encontraremos estudios donde maestros de ajedrez no ven un mate corto porque ven uno largo y familiar. Allí la experiencia no falta. Hay demasiada, y está plantada en la puerta.

Así que la pregunta «qué compran veinte años» hay que estrecharla. No «qué dan los años automáticamente». Sino: qué puede acumularse a partir de miles de situaciones, y a qué precio, con qué agujeros, con qué confianza que a veces es más dañina que no saber.


## 2.4 Una sala que ya se reparte el trabajo

Más en concreto, sin himno.

Síntoma: la latencia p95 subió. Ya hay flechas en la pizarra: caché, réplica de lectura, «quizá una cola». Un júnior que aprendió bien la lista propone Redis. La propuesta es culta. El manual tiene ese nodo. Estimación: medio día para el cliente, un día para las claves, otro día para «¿y la invalidación?». La sala se anima. Esto es una escalera, y es hermosa: se ve, se divide en tickets, más tarde el currículum dirá «caching».

La persona con años de oficio no está mirando Redis. Está mirando el gráfico y cuándo subió. Después de una release. Después de aquella release donde añadieron «una cosita» dentro de un bucle. Todavía no ha abierto el código. Ya le disgusta la palabra «escalar». Decir «espera, esto puede ser un N+1» es estropear el ambiente de gente que ya ha escrito mentalmente un documento de diseño sobre Redis. No hay nada que decir excepto «espera». Parece frenar. A veces es frenar. A veces, una hora

después, de verdad hay en el código un bucle que golpea un servicio por cada fila, y Redis habría sido una hermosa escalera al segundo piso de una casa en llamas: la caché habría ocultado el N+1 hasta la siguiente cosita.

El júnior no es tonto. No tuvo cuatrocientas tardes en las que «lento» resultó no ser ese «lento». Su lista de conocimientos puede incluso estar más fresca. Lo que falta no es el punto «recuerda el N+1»: ese punto también se puede escribir en un programa de estudios, y se escribe. Lo que falta es que la palabra «escalar» en esta sala se encienda como sospechosa antes que como ticket.

No se puede poner «no te fíes de la palabra escalar» en un índice: obtienes otra regla residual sin pregunta. La pregunta solo vive en una escena. Una escena no se pone en un índice.


## 2.5 La piscina que pidieron agrandar

Otra sala, otro año, el mismo movimiento. Síntoma: Timeout waiting for connection.

Ya está en la pizarra: «aumentar el pool», «matar la fuga después, esto es producción». Un júnior que aprendió HikariCP propone maximumPoolSize: 40. Culto. El manual tiene el nodo. Estimación: una configuración

y un reinicio.

El sénior no mira el número. Mira cuándo se agotó el pool: después de una release de una rama de error, en horas en que el gráfico de peticiones está plano. Un gráfico plano más un pool agotado: la expectativa «nos falta capacidad» no encaja. El silencio está mal. Todavía no sabe nada de Response.close(). Ya le disgusta la palabra «capacidad».

Una hora después, en el código: un cliente HTTP en un bucle; el éxito cierra, el catch no cierra. Las conexiones quedan sentadas hasta el idle timeout. Cuarenta en vez de diez habría ocultado el agujero hasta la siguiente rama. El Redis de esta sala es un pool más grande. La escalera es hermosa. El suelo está caliente de otra manera.

Yo fui ambos. En 2006 propuse un número. En 2016 estropeé el ambiente. En 2019 estropeé el ambiente y me equivoqué: el pool se agotaba de verdad porque un servicio vecino retenía una transacción a través de nuestro HTTP, y cerrar por nuestro lado no curaba nada. Una pausa no es garantía de N+1. Una pausa es negarse a aceptar el primer sustantivo. A veces el sustantivo está vivo. Entonces, tras la pausa, hay que trepar, y eso también es trabajo.


## 2.6 De dónde sale la pregunta extraña

La pregunta práctica de los seis meses supone que la profesión es un conjunto de habilidades transmisibles más horas de teclado. Eso es casi verdad. Casi basta para contratar a una persona. Casi basta para que sea útil.

El agujero del «casi» es este: en el trabajo real las tareas rara vez llegan con etiqueta. Llega un síntoma. «Lento». «Se cae los martes». «Tenemos que escalar». «Lo pidió Seguridad». «El stakeholder quiere una plataforma». El síntoma ya contiene un marco. El marco ya contiene una valla. La gente empieza a construir una escalera.

El que calla, a veces calla porque le disgusta el marco, y decir «me disgusta el marco» en una sala que ya está estimando un sprint suena a sabotaje. A veces calla porque todavía no sabe nombrar qué marco sería mejor. Nombrar el marco equivocado es más fácil que proponer el correcto. Así que desde fuera parece un mal hábito de los séniors: frenar.

No quiero escribir un himno a los frenos. Quiero entender la estructura de la pausa cuando no es pereza ni miedo.

Para eso habrá que distinguir dos cosas que se pegan constantemente en las conversaciones sobre «la intuición de un ingeniero».

La primera: sé qué hacer, pero todavía no puedo explicar por qué.

La segunda: no sé qué hacer, pero me parece que estamos respondiendo a la pregunta equivocada.

Si son una sola, el libro tratará del conocimiento tácito y, en lo esencial, bastará la literatura de manual sobre la pericia. Si son distintas, interesa cuán distintas: dos mecanismos o dos salidas de una misma máquina. Si una distinción hermosa no sobrevive al contacto con la investigación, habrá que decirlo, aunque sufra la elegancia.

Por ahora solo tenemos una observación y una pregunta. Es un lugar honesto para detenerse al final de un capítulo.

Seis meses compran la entrada. Veinte años compran algo que no yace en el índice. Todavía no sabemos si es un solo producto o una caja etiquetada «experiencia», dentro de la cual hay varias cosas distintas, y algunas es mejor no comprarlas.


# 3 La mayor parte de los años, lees

La pregunta «qué compran veinte años» se escucha fácilmente como una pregunta sobre escribir: qué decisiones toma un sénior, qué Redis no instala. Así preguntan en las conferencias. Así se construye una diapositiva sobre seniority. Así está construido mi propio ejemplo del capítulo anterior: una persona callada en una revisión de diseño.

Durante la mayor parte de las horas, eso es una mentira sobre el trabajo.

El trabajo es leer. Código ajeno, ticket ajeno, stack trace ajeno, contrato ajeno, post mortem ajeno, Slack ajeno de 2019. Escribir es un fotograma raro en el que te fotografiaron. Leer es la película entre fotogramas. Si veinte años compran algo, compran esto, o no compran casi nada.


## 3.1 El legacy como una biblioteca que no reuniste

Un júnior lee un archivo como texto: de arriba abajo, nombres, ifs. Un sénior lo lee como una escena con agujeros: por qué esta costura, qué pregunta cerró en su día, si la pregunta sigue viva, quién gritará si tocas la costura. Esto no es «entiende mejor Java». El Java del archivo suele ser aburrido. Lo aburrido es justamente lo que hay que leer: invariantes que no están en el comentario, porque el comentario lo escribió una persona para quien el invariante era «es evidente».

Chesterton aquí no va de demoler. Aquí va de leer la valla. Caminar a lo largo de ella no es una metáfora de un paseo. Es, literalmente, git blame, un id de ticket en un commit, una persona que ya no está en Slack, un documento que miente porque el sistema cambió de nombre y el párrafo no. Un sénior que «siente que es mejor no entrar aquí» a menudo no está sintiendo karma. Encontró el rastro de una pregunta. Un júnior no ve el rastro: para él cada línea vale lo mismo, como piezas en un tablero aleatorio.

Al margen

En los bancos de Toronto donde hice esto durante años, «entender el sistema» no significaba dibujar una arquitectura objetivo. Significaba averiguar qué informe regulatorio se alimenta de este procedimiento almacenado, qué departamento grita si muere un viernes y qué residuo en el nombre de una columna habla en realidad de un impuesto de 2006. Esto no es romanticismo. Esto es leer. Un programa de estudios no lo contiene, porque un programa de estudios no conoce tu procedimiento almacenado.


## 3.2 El procedimiento almacenado que recuerda un impuesto

La columna se llamaba AMT2. La wiki escribía «importe adicional». El código de alrededor multiplicaba

por un coeficiente de una tabla que nadie había tocado desde 2011. Ticket: «limpiar los importes legacy». Legacy es una palabra maleta, ya una licencia para demoler.

El blame llevó a un commit de 2008 sin ticket. La persona del commit no está en Slack. En el archivo de correo del departamento de informes, un hilo de 2006: la segunda columna cerraba un régimen fiscal provincial temporal que había sido derogado, pero el banco seguía enviando la cifra en un informe porque el destinatario del informe no había cambiado el formulario. El formulario es una pista de auditoría. La pista está viva. El impuesto está muerto. La columna está viva.

Demoler AMT2 habría significado romper una extracción de los viernes vigilada por una persona que no está

en nuestro standup. Chesterton aquí es literal: las vacas son filas de un informe. La puerta etiquetada «limpiar» era vandalismo de diapositiva. El trabajo vivo fue leer tres mentiras a la vez (wiki, código, hilo) y dejar la fealdad con un comentario de por qué, no «importe adicional». Un comentario «impuesto 2006, el destinatario

no cambió el formulario, no tocar sin ellos» es la pregunta junto a la respuesta. Un tabú de «sin comentarios» habría matado exactamente eso.

No encontré esto por «intuición». Lo encontré porque ya había quemado dos veces una columna parecida y me habían gritado. Un pedazo se asentó. Un júnior en el mismo archivo ve un mal nombre y un derecho a refactorizar. El derecho es real. Las vacas también son reales.


## 3.3 Por qué un manual casi no enseña la hora principal

El primer libro enseña a escribir: un servicio, un test, GitHub, una estación. Si no, no entras. La entrada es escribir. La profesión después de la entrada es leer lo escrito por otros, más el raro trozo propio.

De ahí el agujero honesto de los seis meses. Puedes enseñar a una persona a no poner Kafka en el primer sprint. No puedes enseñarle a leer este monolito. Este monolito no es un lenguaje. Es el sedimento de las preguntas de otras personas. El sedimento no viaja en una diapositiva que diga «lee el código». Viaja si alguien a tu lado muestra dónde mirar: no al algoritmo, a la costura, a un nombre demasiado general, a un test que comprueba la pregunta de ayer.

Una persona que durante veinte años solo escribió desde cero tiene una biblioteca greenfield y lee mal el sedimento. A la industria le encanta el greenfield en las historias sobre sí misma. Al mercado le encanta el sedimento. La brecha es la fuente de séniors fuertes en un meetup y ciegos en el repositorio que paga el salario.


## 3.4 Leer como acierto y como fallo

Un acierto al leer: el archivo se reconoce como un tipo («esta es esa capa donde todos golpean la base de datos en un bucle»), las manos ya saben adónde no ir. Un fallo: el archivo finge ser un tipo y las expectativas no encajan: demasiado silencioso para tal capa, demasiadas ramas para un «mapper sencillo»,

un import demasiado fresco en un módulo muerto. «Algo está mal en este sitio» no es misticismo de arquitecto. Es una escena que no se cumplió al leer.

Un júnior en el mismo archivo no tiene una escena que pudiera no cumplirse. Ve complejidad y o teme todo o no teme nada. Temerlo todo no es un fallo. Un fallo requiere una expectativa. Una expectativa requiere una biblioteca de sistemas leídos, no de libros leídos.


## 3.5 Un documento que miente a propósito

Confluence y el README son lectura de una segunda clase. Prometen restaurar la pregunta. Más a menudo guardan la respuesta que fue cómodo anotar el día de la victoria. Un año después la respuesta está viva, la pregunta muerta, el documento se ha convertido en residuo con índice. Un sénior lee el documento contra el código. Un júnior lee el documento como ley: más barato que apartarse de la wiki.

A veces la puerta está en la divergencia. El código dice una cosa, la wiki otra, el ticket una tercera. Una persona que nota la divergencia y no se apresura a «arreglar la documentación» a veces está arreglando el marco: la documentación describía lo deseado, el código describe el impuesto, el ticket describe la política del trimestre. Arreglar la wiki cierra un síntoma. Entender por qué tres textos mienten de manera distinta es caminar a lo largo.

Esto no es un himno a «la documentación es inútil». Lo inútil es un documento leído como transcripción del mundo. Es útil como un testigo al que hay que contrainterrogar con git.


## 3.6 Qué compran entonces los años, si somos honestos

No un órgano de la puerta. Un hábito de leer los sistemas como sedimento de preguntas, no como texto en un lenguaje. Un hábito de no creer por igual el primer sustantivo de un archivo, de un ticket y de una wiki.

Eso es más humilde que la «visión». Y más cercano a aquello por lo que se paga. La sala llama a un sénior no porque calle hermosamente sobre Redis. Porque encuentra más rápido qué pregunta muerta sostiene esta costura y qué pasará si la costura se demuele. El silencio sobre Redis es un fotograma público y raro del mismo hábito.

Si es así, los capítulos siguientes sobre una biblioteca de pedazos hay que leerlos con una corrección: los pedazos crecen no solo de los incendios que apagas. Crecen de los incendios que fueron apagados en este archivo antes que tú, si aprendiste a verlos allí. El aprendizaje no es solo «mira cómo escribo». También «mira dónde miro cuando no estoy escribiendo nada».


# 4 La valla y la puerta

Una valla se alza ante una persona.

Un principiante pregunta: ¿cómo trepamos por encima?

La pregunta parece la única. La valla está ahí. Está cruzada en el camino. Al otro lado está la meta, o lo que actualmente se llama la meta. Así que la tarea es superarla.

Puedes construir una escalera. Puedes optimizar la escalera: más ligera, más rápida, de piezas compartidas, con una especificación de cómo transportarla. Puedes repartir la construcción de escaleras entre equipos para que se paralelice. Puedes, si tuviste la suerte de nacer en nuestra profesión, proponer una plataforma cloud-native escalable para gestionar escaleras, con un dashboard en el que las escaleras están en verde.

Otra persona pregunta: ¿por qué tendríamos que trepar por encima, en absoluto?

No es un héroe. No necesariamente sabe qué sigue. Camina a lo largo de la valla. A veces hay una puerta. A veces la puerta está bajo la pintura y no se ve hasta haber caminado veinte pasos, lo que en un sprint parece un día perdido. A veces no hay puerta, la valla es larga, y la persona que fue a lo largo simplemente llega tarde, y la escalera ya está puesta.

Lo más interesante de esta imagen no es que la persona experimentada supiera de la puerta. Quizá no lo sabía. Algo, simplemente, la hizo dudar de la pregunta original.

Ese «algo» es lo que estamos desarmando. La metáfora es por ahora una muleta. Una muleta es útil hasta que empiezas a dirigir la orquesta con ella.


## 4.1 Escaleras que amamos

La programación adora las escaleras. Una escalera es progreso visible. Los tickets se mueven. El diagrama de arquitectura crece. Por la tarde puedes decir: construimos tres tramos.

Una puerta se ve mal en un informe. «Caminé a lo largo. Encontré una puerta. No trepé». Un stakeholder que ya anunció a la organización que trepamos oye sabotaje. Un equipo que estimó la escalera en cinco story points oye que la estimación fue una mentira. La persona que propuso una plataforma de escaleras oye una amenaza al sentido de su rol.

Así que en las organizaciones vivas una puerta pierde no porque esté ausente, sino porque la escalera ya se ha convertido en realidad social. La pregunta «cómo trepamos» en ese punto no es técnica. Es política, solo que todos fingen que discuten un árbol de decisiones.

Eso ya es algo: dudar de la pregunta es caro no cognitivamente, sino socialmente. Aunque el «algo» dentro de una persona se dispare al instante, decirlo es un trabajo aparte. Un libro sobre la estructura interna no debería fingir que lo interno lo es todo.


## 4.2 Una segunda valla que la gente suele olvidar

Hay otra valla. No la puse yo.

En 1929 Chesterton, en el libro *The Thing*, en el capítulo «The Drift from Domesticity», describió a un reformador que se acerca a una valla cruzada en un camino y dice: no veo utilidad, derribémosla. Un reformador más inteligente, escribe Chesterton, responde: si no ves la utilidad, menos aún voy a dejarte derribarla. Ve a pensar. Cuando vuelvas y digas que ves la utilidad, entonces quizá permita destruirla.

Su versión es más mezquina que el resumen. La valla no creció sola, como una seta. No la pusieron locos. «No veo el sentido» a menudo significa: no veo todo un aspecto de la pregunta que era evidente para quienes la pusieron. Hasta que se encuentre el aspecto, demoler no es libertad. Demoler es la confianza de un ciego en que la ceguera es una prueba.


**Hecho**

La frase popular «no derribes una valla hasta saber por qué la pusieron» es un resumen que John Kennedy escribió en un cuaderno en 1945 y atribuyó a Chesterton. El texto de 1929 en sí es más largo y más mezquino. El libro se apoya en el argumento del capítulo, no en el meme.

Esta es una puerta distinta, y es fácil confundirla con la nuestra.

Nuestra persona camina a lo largo porque duda de que la valla deba superarse. La persona de Chesterton prohíbe demoler la valla hasta entender su pregunta original. Una no quiere una escalera. La otra no quiere vandalismo por impaciencia.

Ambas pueden tener razón en casos distintos. Ambas pueden ser dañinas.

Si defiendes cada proceso residual de una empresa con la valla de Chesterton, obtienes un museo. «Siempre desplegamos los jueves» respondió en su día a una pregunta que ya no está: el jueves era una ventana en la que nadie opera, o el día en que Vasya estaba de guardia. Vasya renunció en 2019. El jueves quedó. Chesterton no prohíbe derribar ese jueves. Prohíbe derribarlo con el argumento «no me gusta, luego es estupidez». Primero encuentra a Vasya. Luego demuele.

Si rodeas enseguida cada valla buscando una puerta, obtienes otra clase de estupidez: una persona que no puede trepar ni donde no hay puerta ni la hubo nunca. Las organizaciones también conocen a esa gente. Se llaman arquitectos y poco a poco dejan de ser invitados a las salas donde simplemente hay que arreglar la caja registradora.

Todavía una metáfora

Dos vallas en un libro ya es estrecho. Nuestra valla: duda sobre la pregunta actual. La valla de Chesterton: respeto por una pregunta pasada que pudo dejar una regla. Están relacionadas, pero no son una. Más adelante, cuando lleguemos a las reglas que sobrevivieron a su tarea, Chesterton volverá no como imagen, sino como método: antes de reírte de un ritual, restaura la pregunta.


## 4.3 Lo que la metáfora oculta

La metáfora muestra bien la diferencia entre optimizar dentro de un marco y cambiar el marco. Muestra mal casi todo lo demás.

Finge que la puerta está ahí. En la vida, a menudo no está. Dudar de la pregunta no garantiza una puerta. Garantiza solo que la persona no empezó a serrar el árbol por el primer punto que tuvo a mano.

Finge que la valla es un objeto externo. A menudo la valla es un acuerdo de la sala. «Estamos escalando» ya contiene una valla. Caminar a lo largo significa abrirse paso hablando entre personas que han levantado escudos. Eso no es un paseo.

Finge que un júnior siempre es de escalera y una persona experimentada de puerta. Eso halaga a los experimentados y es falso. Un júnior a veces pregunta «pero ¿por qué?», porque todavía no ha aprendido qué preguntas son indecentes en esta tienda. Una persona experimentada a veces agarra primero la escalera, porque tiene una plantilla de escaleras y es rápida. Más adelante veremos que la velocidad de reconocimiento es exactamente lo que impide ver un camino corto.

Finge que «caminar a lo largo» es una acción noble y gratuita. Cuesta tiempo. En el incendio al que llegaremos, «caminar a lo largo» a veces significa sacar a la gente y a veces llegar tarde con el agua. El precio de una pausa no es universal.

Así que volveré a la valla cuando la imagen ayude a no perderse. No demostraré con ella. Si en algún capítulo resulta que ya no hablamos de una valla, sino de otra cosa, lo escribiremos.


## 4.4 De dónde viene la duda si la puerta aún no se ve

De vuelta al lugar extraño.

La persona no sabe nada de una puerta. Todavía no ha rodeado. No tiene mapa. ¿Qué le impide entonces trepar de inmediato?


**Variantes, todas plausibles:**

Reconoce un tipo de valla. No esta concreta, sino una familia. «Las vallas así en nuestra industria suelen ponerse cuando no quieren tocar al dueño del campo». Eso ya es conocimiento, solo que disparado antes que las palabras.

Reconoce su propia escalera pasada. «Ya construimos una así. Luego la pintamos durante dos años». Eso es memoria de un precio, no de una puerta.

Simplemente le disgusta la forma de la pregunta. Disgusta: una palabra débil, casi insultante para un ingeniero que quiere ser racional. Pero «disgusta» es a veces todo el informe disponible sobre el trabajo de una biblioteca enorme de ejemplos.

Está cansado y llama gusto al cansancio. Eso también pasa, y el libro está obligado a no confundirlos.

Casi nunca se pueden distinguir estas variantes desde fuera. La persona dice lo mismo: «algo está mal». Luego empieza el debrief, y el debrief ya crea una historia en la que la duda fue sabia. Las historias tienen la costumbre de ser sabias a posteriori. Especialmente las que un ingeniero sénior cuenta a los júniors un viernes.

Necesitaremos una manera de no creer estas historias de inmediato, y aun así no tirar la propia observación. La observación se repite. Demasiada gente la reconoce para que sea solo un cuento sobre un genio.

El siguiente paso no es cantar un himno a la puerta, sino distinguir dos «no sé» que echamos en una misma pausa.


# 5 Dos «no sé» distintos

Hay una pausa en la que una persona ya sabe qué hacer y anda cazando palabras.

Hay una pausa en la que una persona no sabe qué hacer y sospecha que las palabras se están ajustando a la tarea equivocada.

Desde fuera se parecen: silencio en una sala donde todos esperan una respuesta. Por dentro —si se puede hablar de dentro sin mentir— son estados distintos. La pregunta de este capítulo: cuán distintos.

Todavía no les pido que crean que son dos mecanismos en el cerebro. Les pido que no los peguen de antemano. El pegado ya ocurrió en el lenguaje cotidiano. Ambos se llaman intuición. Intuición es una palabra respetable y una mala herramienta: con ella la gente explica el destello, y el prejuicio, y lo que después de un debrief resultó ser tres pistas aburridas que la persona no nombró en su momento.


## 5.1 El primero: hay respuesta, no hay informe

Un ajedrecista mira el tablero y «ve» una jugada. Luego, si se lo piden, construye una línea: si esto, entonces aquello. La línea puede ser verdadera como justificación y falsa como transcripción. La jugada apareció antes que la línea.

Un programador mira un stack trace y ya está extendiendo la mano hacia ese archivo. La explicación «porque tenemos una race clásica en esta caché» llegará en un minuto, a veces en una revisión de código, a veces en un post mortem. La mano fue primero.

Polanyi escribió en 1966: sabemos más de lo que podemos decir. No se refería al misticismo, sino a la estructura de la habilidad: reconoces una cara sin enumerar rasgos; montas en bicicleta sin darte una conferencia sobre el momento de inercia. El economista David Autor llamó después a esto la paradoja de Polanyi y la aplicó a la automatización: es difícil entregar a una máquina lo que tú mismo no puedes decir en forma de reglas.


**Hecho**

Michael Polanyi, *The Tacit Dimension* (1966): «Podemos saber más de lo que podemos decir». Es un marco filosófico, no un experimento. La línea empírica vecina la llevó Arthur Reber: aprendizaje implícito de gramáticas artificiales; la gente empieza a distinguir cadenas «correctas» de «incorrectas» sin poder formular la regla. El debate sobre cuánto de ese conocimiento es abstracto y cuánto memoria de ejemplos no está cerrado.

Este es el primer «no sé»: no sé cómo decirlo, aunque ya estoy listo para hacerlo. La intuición clásica del experto. Se la puede respetar y aun así exigir un informe después, no porque el informe fuera la causa, sino porque sin informe no se puede discutir.


## 5.2 El segundo: no hay respuesta, el marco da vergüenza

Otro estado.

A una persona le piden estimar una «migración a microservicios». No estima. Mira como si le hubieran pedido estimar el color de una casa que no existe. La sala ya tiene criterios: despliegues independientes, escalado de equipos, radio de explosión. Los criterios no son tontos. Él, aun así, está inquieto. No porque sepa que los microservicios son el mal. No lo sabe. Siente que la pregunta supone una valla, y la valla no ha sido demostrada. Quizá el problema es que nadie sabe cortar el monolito por significados, y cortar por repositorios no resolverá eso. Quizá el problema es un equipo que no se habla, y las nuevas fronteras verterán eso en hormigón. Quizá simplemente es viejo y le gusta un solo proceso.

No puede decir con honestidad «la respuesta es tal». Puede decir «espera, estamos en el lugar equivocado». Es una frase débil. Es fácil burlarse de ella. A veces hay que burlarse. A veces, dos semanas después, todos dicen «sí, tendríamos que haber empezado por ahí».

El segundo «no sé» no emite una solución. Estropea el espacio de búsqueda. En lugar de «cómo cortamos» aparece «¿hay que cortar?» o «qué estamos llamando corte».

Eso es lo que, en la imagen de la valla, parece una negativa a empezar a construir una escalera de inmediato.


## 5.3 Por qué queremos declararlos sistemas distintos, y por qué no deberíamos

Un oído moderno escucha enseguida: sistema uno y sistema dos, rápido y lento, Kahneman. El libro *Pensar rápido, pensar despacio* se ha convertido en un lugar tan común que se usa como destornillador para cualquier mueble cognitivo.

No me apoyaré en él.

Contraejemplo

Los críticos del doble proceso —entre ellos Keren y Schul (2009), Melnikoff y Bargh (2018)— muestran algo incómodo: los rasgos usados para describir el «tipo 1» (rápido, inconsciente, asociativo, sin exigir memoria de trabajo) no se alinean en un solo grupo. Los procesos pueden ser rápidos y conscientes, lentos y mal controlados, y así sucesivamente. El «dos» es cómodo como esquema de enseñanza y sostiene mal la carga como teoría. Declarar nuestros dos «no sé» dos sistemas es repetir un hermoso error.

Hay una posibilidad más modesta: son dos resultados de un mismo trabajo.

Una biblioteca de experiencia pasada. Si la situación actual se parece lo bastante a un prototipo, una acción cae en las manos. Ese es el primero. Si la situación debería haberse parecido y las pistas no encajan, lo que cae en las manos no es una acción, sino un estropeo del marco. Ese es el segundo. Un almacén, dos señales: «es esto» y «no es esto».

Entonces la distinción sigue importando en la práctica: en una sala son frases distintas, riesgos distintos, siguientes pasos distintos. Pero no son dos dones ni dos módulos tras puertas distintas del cráneo.

Los capítulos siguientes están obligados a poner a prueba esta posibilidad, no a aceptarla por amor a la economía de entidades. La economía de entidades también es una escalera.


## 5.4 Lo que ya se puede decir sin fingir neurociencia

Aunque el sustrato sea uno, confundir los resultados es dañino.

Cuando una persona dice «deberíamos hacerlo así, todavía no puedo explicarlo», se puede trabajar con ella como con una hipótesis: que lo muestre con las manos, luego lo explique, luego que alguien intente romperlo. El silencio aquí es un informe aplazado.

Cuando una persona dice «creo que estamos mirando la tarea equivocada», no se puede trabajar con ella como con una hipótesis de solución. No hay solución. Hay una queja sobre el planteamiento. Hay que desplegarla en otra pregunta o rechazarla como niebla. Dejarla en el aire como «intuición» es una manera de obtener a la vez un plazo incumplido y una puerta sin hacer.

Todavía más dañino es lo contrario: exigir al segundo estado un primero inmediato. «¿No te gusta el marco? Entonces propón una arquitectura para las cuatro». A veces la arquitectura aparecerá solo después de cambiar el marco, y el marco no cambiará mientras la sala esté obligada a hablar el lenguaje de una valla ya elegida.

Al margen

En ingeniería esto ocurre constantemente al nivel de las palabras. La palabra «escalar» ya contiene una escalera. La palabra «plataforma», también. La palabra «legacy» contiene una moral. Una persona que quiere dudar de la pregunta se ve forzada a hablar el lenguaje de la pregunta. Por eso suena débil. No es necesariamente debilidad de pensamiento. Es pobreza del vocabulario permitido.


## 5.5 Presentimiento y saber: otra distinción venida de otra parte

Janet Metcalfe comparó en 1986 una «sensación de saber» para la memoria y para los problemas de insight. Para la memoria predice, al menos un poco, si recordarás. Para los problemas clásicos de insight, no: la gente no puede decir de antemano qué acertijos «encajarán» después. En otro trabajo pidió a la gente que marcara cuán «calientes» estaban, cuán cerca de la respuesta. Una temperatura alta antes de responder significaba más a menudo que la respuesta sería errónea. Las soluciones correctas a los problemas de insight llegaban de un salto, sin una escala honesta y gradual de aproximación.


**Discutido**

Los problemas de insight de laboratorio no son la arquitectura de un bucle de pagos. Pero la distinción es útil: la señal metacognitiva «sé que sé» y la señal «algo está a punto de desplazarse» no tienen por qué ser un mismo termómetro. Nuestro primer «no sé» está más cerca de una sensación de saber. El segundo está más cerca de un estado en el que el termómetro miente o calla. Esto no es prueba de dos sistemas. Es una razón para no fiarse de la confianza, especialmente de la confianza hermosa.


## 5.6 Una apuesta de trabajo, no una conclusión

Hasta el capítulo siguiente dejo esta apuesta.

Los dos «no sé» vale la pena distinguirlos al hablar y al trabajar. Pegarlos con la palabra «intuición» es dañino.

Es demasiado pronto para contarlos como dos mecanismos cognitivos separados, y el esquema popular «sistema uno / sistema dos» no nos ayudará.

La hipótesis más aburrida y, por tanto, sospechosamente fuerte: una biblioteca de experiencia, una señal de acierto y una señal de fallo. Un acierto da una acción sin informe. Un fallo da un estropeo de la pregunta sin acción.

Si es así, el romance de la puerta se adelgaza. Una puerta no es un don de los elegidos. Es lo que ocurre cuando un prototipo no encaja, si la persona puede notar el desencaje y si se le permite no empezar a construir una escalera de inmediato. Y un prototipo puede no encajar tanto porque eres un experto como porque simplemente estás ansioso.

Para ponerlo a prueba, primero hay que entender qué es una biblioteca: adónde van miles de situaciones que no recuerdas.


# 6 Palabras que ya traen una valla

Hasta ahora la valla aparecía en la sala: un síntoma, una pizarra, «cómo escalamos». Eso es impreciso. A menudo la valla llega antes que la sala: en la palabra de un ticket, en el asunto de un correo, en el nombre de una épica. La pregunta no se plantea desnuda. Se plantea ya con una ontología dentro del sustantivo.

Si es así, la pausa extraña de un experto a veces apunta no a la tarea, sino a la palabra en la que trajeron la tarea. Un júnior oye un término de trabajo. Un sénior oye contrabando de un marco.


## 6.1 XY, solo que sin la moral del helpdesk

En los foros de programadores esto se llama el problema XY. Una persona quiere X. Decide que el camino es Y. Pregunta por Y. La gente ayuda con Y durante mucho tiempo. Luego resulta que Y no lleva a X, y X ya podría haberse hecho de otra manera.

Mark Jason Dominus describió esto en 2001 en listas de Perl; Eric Raymond, en «How To Ask Questions the Smart Way», advirtió: no preguntes cómo hacer Y para obtener X, pregunta por X. Stack Overflow hizo de ello una etiqueta. La etiqueta es útil y ya es residuo: quien responde con experiencia a veces se niega a resolver Y incluso cuando Y es la pregunta real, porque demasiadas veces Y era una escalera.


**Hecho**

La formulación «preguntan por la solución intentada, no por el problema» se asentó en Meta Stack Exchange y en xyproblem.info. La historia del nombre se discute (Dominus, Raymond, PerlMonks). Lo que nos importa no es la prioridad de autoría, sino la estructura: el marco se esconde en la forma de la pregunta antes de que la sala se haya reunido.

En un ticket se ve así. «Hay que añadir Redis». Eso es Y. X es «lento después de una release». La persona que abrió el ticket ya construyó una valla. La sala que estima Redis está trepando. La persona que dice «espera» no discute con Redis. Discute con la conversión de Y en el nombre del trabajo.

La moral del helpdesk: pregunta siempre por X. La moral de ingeniería es más dura. A veces Y ya está pagado, anunciado, metido en un OKR. Preguntar por X es un acto político. A veces X es desconocido incluso para la persona: heredó Y del trimestre pasado. XY entonces no es un error de júnior. Es residuo en forma de verbo.

El error inverso también está vivo. Un sénior traduce demasiado rápido cualquier Y a «lo que en realidad necesitas es X» y no escucha cuando Y es la tarea: un regulador exige exactamente este log, un contrato con un cliente exige exactamente este formato, el hardware exige exactamente este driver. Una puerta convertida en reflejo es otra vez Einstellung, solo que noble.


## 6.2 Palabras maleta

Varios sustantivos de trabajo traen una valla en el forro.

Escalar. Contiene: el sistema debe crecer; el cuello de botella está en la capacidad; la respuesta es más hierro, shards, réplicas. No contiene: quizá la llamada sobra; quizá la consistencia es más cara de lo que parece; quizá «escalar» significa «nos lo preguntarán en el consejo». Decir «no escales, borra» es discutir con una palabra, no con un gráfico.

Plataforma. Contiene: un lugar común sobre el que muchos crecerán; la inversión se recuperará multiplicada; quien construye una plataforma es serio. No contiene: a veces necesitas un servicio que haga bien una cosa. Plataforma es una palabra con la que una escalera se vende como infraestructura.

Legacy. Contiene una moral: viejo = malo = para demoler. No contiene: esto es código que trae dinero y recuerda preguntas que no están en Confluence. La palabra «legacy» es una licencia para demoler la valla de Chesterton sin restaurar la pregunta. Por eso las presentaciones la aman tanto.

Deuda técnica. La exitosa metáfora de Ward Cunningham: pides prestado al futuro, pagas intereses. Se convirtió en una contabilidad de la vergüenza y, a la vez, en una justificación para no tocar. «Eso es deuda técnica» cierra una conversación del mismo modo en que «eso es escalar» la abre en la dirección equivocada. La metáfora sobrevivió a la pregunta «qué interés y qué plazo».

Mejor práctica. Contiene: alguien ya sufrió, nosotros somos más listos. No contiene: práctica de quién, en qué condiciones, si la pregunta sigue viva. Un capítulo sobre el residuo podría constar solo de estas dos palabras.

Agile, cloud, microservicio, AI-ready, data-driven. Cada una se puede desarmar. No lo haré: saldría un diccionario polémico. Basta el método. Cuando un sustantivo trae un verbo («debe crecer», «debe demolerse», «debe ser como ellos»), no tienes delante un término. Tienes un marco.

Al margen

En el primer libro prohibí Kafka antes que un monolito. La prohibición también es un marco. Respondía a una pregunta viva: un júnior trae la moda a un ticket antes que el dolor. Si la pregunta muere —si Kafka se vuelve tan aburrido como PostgreSQL—, la prohibición se convertirá en el jueves de Vasya. Las palabras de un libro envejecen igual que las palabras de un ticket.


## 6.3 El lenguaje de la sala y el lenguaje del cuerpo

Una persona que siente que algo va mal a menudo no puede decirlo en el lenguaje permitido. El lenguaje permitido es el lenguaje de un sustantivo ya elegido. «Aclaremos el SLA de la plataforma» suena

constructivo. «Creo que la palabra plataforma aquí no va de eso» suena a filosofía, es decir, a negarse a trabajar.

Así que una pausa a veces no es silencio del pensamiento, sino silencio de traducción. El pensamiento sigue en el lenguaje de las escenas: «esto huele a aquella vez que cortamos servicios y pasamos dos años arreglando transacciones». El lenguaje permitido exige: «riesgos de consistencia distribuida». Hasta que la traducción está lista, la persona calla. Desde fuera: intuición. Por dentro: no hay palabra que no contenga la valla de otro.

Esto ata el capítulo a la biblioteca de pedazos. Un pedazo no es verbal. Una sala es verbal. La fricción entre ambos es un trabajo aparte, y no está en un programa de estudios. Seis meses enseñan palabras. Veinte años enseñan cuándo no fiarse de una palabra. A veces enseñan demasiado bien y no te fías ni de las palabras vivas.


## 6.4 Una petición a una máquina es el mismo XY

Antes de que la respuesta barata entre en el libro como protagonista, ya podemos decir: un prompt es XY en estado puro. «Escribe una caché» es Y. El modelo no está obligado a preguntar por X. Está entrenado para ser útil dentro de Y. Cuanto más completa la respuesta, más fuerte la valla que llegó en la primera frase.

Una persona que llega a un modelo con medio pensamiento hace lo contrario: todavía no ha elegido Y. Es una clase rara y valiosa de petición. La mayoría de las peticiones ya son escaleras. Una máquina las completa hermosamente.

De ahí no sale una moral «escribe mejores prompts». De ahí sale una observación: el lenguaje en el que pedimos ayuda —humana o mecánica— ya programa qué ayuda se puede obtener. Una valla no siempre es de tablas. A menudo es de un asunto.


## 6.5 Qué cambia

Después de este capítulo, «caminar a lo largo de la valla» también significa renombrar. No necesariamente encuentras una puerta en el paisaje. A veces la puerta es otro sustantivo para el mismo dolor: no «plataforma», sino «un servicio»; no «escalar», sino «una llamada de más»; no «legacy», sino «código que recuerda».

Renombrar no es gratis. Un stakeholder compró la palabra vieja. Una métrica cuenta la palabra vieja. Un equipo resume en la palabra vieja. Una palabra es un objeto social. Así que una puerta lingüística es tan cara como una organizativa. Simplemente empieza antes: en el asunto de un ticket, antes de que nadie se haya levantado junto a la pizarra.


# 7 Un ticket no es confusión, es una orden

El capítulo XY dijo: una valla ya se sienta en la palabra. Eso todavía es demasiado cortés. A menudo Y en el título no es el error de una persona que no sabe preguntar por X. Es un acto de habla de quien tiene el presupuesto. «Hay que añadir Redis» significa: la sala ya no elige, necesita hacerlo. Dudar de Y es dudar del derecho de quien ordena a nombrar el trabajo.

Esta es una máquina distinta del estatus de «a quién se le permite una pausa». El estatus va del cuerpo de quien habla. Aquí va de la fuente del ticket. Un júnior de plantilla y un VP callan por igual si Y llegó de un OKR trimestral ya mostrado al consejo. El consejo no es XY. El consejo es el poder de nombrar.


## 7.1 Quién tiene derecho a X

En un helpdesk, XY es la confusión de un usuario. En un producto, XY es a menudo el éxito de un jefe: ya vendió la escalera hacia arriba. Devolver X es hacerle subir con otro sustantivo. El sustantivo estaba en una presentación. La presentación se convirtió en un hecho. Un hecho no se puede «aclarar» sin perder la cara.

Así que una pausa de «la pregunta equivocada» no golpea a Redis ni golpea la timidez. Golpea la presentación de otro. Chesterton aquí es casi inútil: la pregunta que la valla cerró está viva como política y muerta como técnica. La pregunta política viva es «prometimos escalar». La técnica muerta es «el cuello de botella está en la capacidad». Restaurar la técnica es admitir que la promesa fue una mentira. La admisión no está en el sprint.

Al margen

En las salas donde me senté, el movimiento más caro no fue «no hagamos Redis», sino «digámosle al cliente que la épica se nombró mal». El cliente podía ser externo. Podía ser un VP. Podía ser yo un mes antes. Yo mismo, peor: el intérprete ya había escrito «siempre quise una plataforma».


## 7.2 Contrato, regulador, «no tenemos otra manera»

A veces Y no es un capricho. Un contrato exige este log, este formato, esta retención. Un regulador exige esta casilla. El hardware exige este driver. Entonces «lo que en realidad necesitas es X» es el Einstellung del noble, ya descrito. La distinción de este capítulo: incluso cuando Y es un capricho,

puede ser un capricho irrevocable en el horizonte de un trimestre. La irrevocabilidad es un hecho de poder, no un hecho del mundo. Confundirlos es pensar que una puerta siempre es técnica.

El capítulo de lo perverso dijo: los fines están peleando. Aquí añadimos: un fin ya ganó en una diapositiva, antes de la sala. Hubo una pelea. Quedó oculta por el nombre del trabajo. Un ingeniero entra en el campo después de una victoria y toma la victoria por el planteamiento de la tarea.


## 7.3 Qué compran los años, si esto es así

No solo escenas de N+1. También la capacidad de leer de quién es esta orden y si se puede renombrar en este horizonte. A veces no se puede. Entonces trepar es trabajo adulto, no ceguera. Ceguera es trepar pensando que resuelves X. Honestidad es trepar sabiendo que resuelves el Y de otro, y poner en el debrief que X no fue elegido.

Esto es desagradable para el romance de la puerta. El romance supone que la pregunta correcta está disponible para la sala. A menudo solo está disponible para una persona que no está en Slack. Entonces veinte años también compran el conocimiento de cuándo una pausa es inútil hasta que cambie la diapositiva. Conocimiento cínico. El cinismo no es un pedazo. El cinismo es un mapa del poder. Sin el mapa, una pausa parece carácter y muere como carácter.

Los capítulos siguientes sobre el residuo se leerán de otro modo: algunos «jueves» se sostienen no por olvido, sino porque no puedes olvidar una orden sin reescribir una presentación. Las contraseñas de NIST son un caso mixto: una orden de auditoría más una pregunta olvidada. Los microservicios son mixtos: un blog más el OKR ajeno «ser como la gente seria». El caso puro de una orden es una épica que no puedes renombrar porque ya fue contada en la métrica de otro.


# Parte II. La biblioteca


# 8 ¿Qué queda de miles de situaciones?

Si le preguntas a una persona con años de oficio qué aprendió en 2009, recordará dos historias y una cicatriz. El resto es como si se hubiera borrado. Y sin embargo reacciona a una tarea nueva como si 2009 no se hubiera ido a ninguna parte.

¿Adónde va lo que no puede volver a contar?

La respuesta cómoda: a la «experiencia». La palabra otra vez no hace nada. Necesitamos un mecanismo, aunque sea tosco, o seguiremos cargando una caja con etiqueta.


## 8.1 Un tablero que muestran cinco segundos

En los años cuarenta, Adriaan de Groot mostró a ajedrecistas una posición durante poco tiempo y les pidió reconstruirla. Los maestros reconstruían las posiciones con sentido casi por completo. Los júniors, fragmentos. En posiciones aleatorias, donde las piezas están puestas sin partida, la ventaja de los maestros caía bruscamente.

Chase y Simon desarmaron esto en 1973 como percepción, no como «mejor memoria en general». Un experto codifica el tablero en chunks familiares: relaciones típicas de piezas, defensas, estructuras de peones. Un chunk ocupa casi tanto de la memoria a corto plazo como una sola pieza para un júnior, solo que dentro del chunk ya hay cinco o seis elementos relacionados. Así que cinco segundos para un maestro no son cinco segundos de una computadora más potente. Son cinco segundos de una persona que ve palabras donde otra ve letras.


**Hecho**

Chase y Simon, «Perception in chess», *Cognitive Psychology*, 1973. Captaron los límites de los chunks por las pausas al colocar las piezas. Más tarde Gobet y otros refinaron los tamaños y hablaron de plantillas más grandes que los «chunks» originales. Hay debate sobre los detalles. La imagen «un experto ve estructura, un júnior ve elementos, y en posiciones aleatorias la ventaja se derrite» se sostiene.


## 8.2 Qué hicieron en realidad, no «la sabiduría del ajedrez»

De Groot no preguntaba «qué sientes». Ponía una posición unos segundos —en series distintas, de un par a una docena—, la retiraba, pedía una reconstrucción. Luego, por separado, pensar en voz alta sobre una jugada. La reconstrucción mostraba percepción. La voz alta mostraba que un maestro ya ve planes mientras un júnior todavía cuenta piezas. La percepción no es un preludio de una decisión. Ya es una decisión comprimida.

Chase y Simon añadieron un cronómetro a la colocación: una pausa de dos segundos o más, un límite de chunk. Un maestro coloca un parche de piezas relacionadas, calla, el siguiente parche. Un júnior coloca de una en una, hace pausas en otros sitios. En un tablero aleatorio, los parches del maestro se deshacen: las relaciones de las que el parche fue moldeado no son de una partida. El control no es para humillar al maestro. El control es para que no puedas decir «simplemente mejor memoria».

Traslado: cuando abro el servicio de otro y en un minuto «veo una transacción a través de HTTP», no recordé 2011. Coloqué un parche. Si el parche es de mi partida y el repositorio es de otra, soy un maestro en un tablero aleatorio: la confianza quedó, los chunks se deshicieron. El capítulo sobre la transferencia terminará esto. Aquí basta el método: un chunk es una pausa medible de la atención, no un aura.

Esto es desagradable para el romance y útil para nuestra tarea.

Veinte años de Java no dan un registro mágico llamado «sabiduría». Dan, si tuviste suerte con la retroalimentación, un vocabulario enorme de chunks: qué aspecto tiene una fuga de conexiones, cómo huele una transacción a través de HTTP, qué aspecto tiene un «microservicio» que en realidad es un monolito distribuido con latencia en lugar de stack. Cuando llega un sistema nuevo, el experto no recuerda 2009. Ve lo actual ya montado. Un júnior ve archivos.

Así que «no recuerdo las situaciones, pero reacciono» no es misticismo. La memoria de episodios y la memoria de estructuras no son lo mismo. Un episodio puede olvidarse. La estructura de la que ese episodio fue un ejemplo puede haber quedado.


## 8.3 Tácito, silencioso, procedimental: no son sinónimos

Aquí es fácil hacer una papilla de términos. No la hagas.

Polanyi habló de un conocimiento que no se separa de la habilidad y no se despliega en proposiciones. Reber lo mostró con gramáticas artificiales: cadenas de letras generadas por una regla oculta; tras los ejemplos, la gente empieza a distinguir «como aquellas» de «no como», y no puede formular la regla. Si guardan una abstracción o una memoria de ejemplos es un debate no cerrado. Para nosotros basta: una regularidad se asienta sin informe. Ryle separó hace mucho saber que y saber cómo. En la psicología de la memoria: declarativa y procedimental, con dobles disociaciones neuropsicológicas que aquí no fingiremos conocer en detalle.

Para un ingeniero basta una tripleta tosca:

Lo que puedes decir en una entrevista y en un manual. «Un índice sobre una clave foránea».

Lo que puedes hacer con las manos, explicándolo mal. «Yo no abriría una transacción aquí». A menudo se explica después, y la explicación incluso a veces es verdadera.

Lo que cambia qué llegarás siquiera a notar. No una respuesta ni una habilidad, sino un campo. Entraste en un repositorio y ya no se encienden esos archivos. Esto está más cerca de la percepción de Chase y Simon que de la habilidad de montar en bicicleta.

Lo tercero es lo que la gente suele querer decir cuando dice que veinte años no se pueden volcar en Notion. Lo primero se vuelca. Lo segundo en parte, mediante trabajo en pareja, si miras no las palabras sino las manos. Lo tercero se transfiere peor de todo, porque a la persona le parece «es evidente». Para él es evidente. Para el otro, no.


**Discutido**

Cuánto se separa lo tercero de lo segundo es una pregunta abierta. Puedes decir: la atención es simplemente saber mirar muy rápido. Puedes decir: hasta que no has recodificado la escena, no tienes nada a lo que aplicar la habilidad. Me inclino por lo segundo, siguiendo cómo entendía de Groot la percepción en ajedrez en absoluto: la percepción ya es la resolución de la tarea, no un preludio suyo. Pero eso es una preferencia, no un hecho.


## 8.4 Retroalimentación o años en una silla

Si una biblioteca de chunks crece a partir de situaciones, lo que importa no es la fecha en el historial laboral. Lo que importa es la densidad de situaciones con un resultado claro.

Gary Klein, cuando describe a expertos en condiciones naturales, subraya: la intuición funciona donde los patrones se repiten y el mundo responde. El fuego responde rápido y cruelmente. La arquitectura a largo plazo responde tarde, por manos ajenas, a través de la rotación de personas. Kahneman y Klein, en un trabajo conjunto de 2009 («Conditions for Intuitive Expertise: A Failure to Disagree»), se quedaron con lo aburrido: donde el entorno es regular y la retroalimentación es buena, se puede confiar en la intuición más a menudo; donde no, más a menudo no se puede.


**Hecho**

Kahneman y Klein, *American Psychologist*, 2009. Un caso raro de dos personas llevadas como banderas opuestas escribiendo las condiciones bajo las cuales no discuten. Alta validez del entorno más una oportunidad de aprender de él. Ajedrez, fuego, anestesia: más cerca. Pronósticos políticos a largo plazo, contratar «por cultura», apuestas arquitectónicas a tres años: más lejos.

Esto estropea de inmediato la frase «un sénior siempre lo siente». Un sénior que ha pasado veinte años apagando incidentes bien puede tener una biblioteca excelente de incidentes y una biblioteca pobre de productos. Un sénior que ha pasado veinte años ganando revisiones de diseño puede tener una biblioteca de persuadir a una sala, no una biblioteca de sistemas que viven. Los chunks pueden ser sobre técnica y sobre poder. No llevan etiqueta de cuál acaba de dispararse.


## 8.5 No chunks, sino casi escenas

Trabajos posteriores de Gobet y Simon ya hablaban no solo de chunks de tres a seis piezas, sino de plantillas: estructuras más grandes con «huecos» en los que se encaja la posición actual. Para nosotros esto importa con cuidado. Si un experto guarda no una dispersión de trucos, sino tipos de situaciones con lugares vacíos para los detalles, entonces «reconocer una cocina» no es una lista de pistas, sino una escena con roles. Las expectativas de Klein (este calor, este ruido, el agua hace esto) se sientan en la escena, no en una tabla separada.

De aquí sigue algo desagradable para la transferencia. Puedes mostrar a un júnior tres ejemplos de N+1 y esperar que surja una plantilla «lento después de una release en un bucle». Puedes mostrar treinta, y la plantilla se vuelve más estable. No puedes mostrar una plantilla con una diapositiva «estas son las señales del N+1»: una diapositiva es conocimiento declarativo, vive en la primera caja. En la pizarra de una sala con Redis lo que se disparará no es la diapositiva, sino cuánto está ya montada como tipo la escena «lento después de una cosita en un bucle».

Cuántos ejemplos hacen falta es desconocido y, más importante, no es un solo número para la profesión. El ajedrez es relativamente regular: las reglas son estables, la retroalimentación en minutos. La ingeniería de servicios es una mezcla de lo regular (GC, deadlocks, N+1) y lo raro (esta configuración política de stakeholders, este gateway legacy). La biblioteca siempre tendrá agujeros. Un agujero no es una desgracia. La desgracia es no saber dónde está el agujero y llevar el silencio como un don.


## 8.6 ¿Se puede acelerar esto?

El manual de seis meses se sostiene sobre la afirmación de que una parte de la profesión es un conjunto de habilidades transmisibles. La pregunta de este libro va del resto.

El resto no es sagrado. Una parte se puede acelerar, si no intentas volcar en palabras lo que no vive en palabras.

Una buena revisión de código muestra no una regla, sino un chunk: «este sitio huele así por este invariante». Un post mortem, si no es un ritual de arrepentimiento, mete en la biblioteca una ligadura síntoma—causa—marco. Programar en pareja es una manera cara de dejar que la atención de otro trabaje sobre tu escena. Tareas especialmente elegidas —lo que Anders Ericsson llamó práctica deliberada—: no años repitiendo lo cómodo, sino trabajo al borde de la habilidad con retroalimentación.

La divulgación hizo de Ericsson las «10.000 horas». Él mismo no lo formuló como garantía de genio, y los metaanálisis (Macnamara y colegas) muestran que la parte de la varianza que la práctica explica es menor de lo que promete el cartel. Para nosotros basta: la práctica con retroalimentación construye chunks; las horas sin retroalimentación construyen confianza.

Al margen

De ahí una conclusión desagradable para la mentoría. Decirle a un júnior «piensa en los límites de contexto» es casi inútil hasta que tenga escenas en las que esos límites ya dolieron. Mostrar

escenas es útil. Fingir que tras diez escenas tiene una biblioteca como tras cuatrocientas es dañino. Hay aceleración. No hay omnipotencia.


## 8.7 Qué sigue de esto para los dos «no sé»

Si la percepción de un experto ya está montada a partir de chunks, el primer estado —«lo hago, luego lo explicaré»— parece casi aburrido. Se reconoce un chunk, sale a la superficie la acción normalmente ligada a él. El informe se construye por separado, si se exige.

El segundo estado tiene que ligarse de algún modo al mismo montaje. Si no, habrá que introducir un órgano nuevo. El capítulo siguiente pone a prueba la versión más aburrida: el segundo es cuando el montaje no encaja. No un don nuevo. Un fallo sobre un prototipo, sentido como «algo está mal en la pregunta», porque la pregunta ya contenía el prototipo.

Si la versión aburrida se sostiene, el romance de la puerta perderá peso, pero aparecerá un mecanismo. Si no se sostiene, habrá que buscar en qué se diferencia estropear un marco de «simplemente no como lo conocido». Eso es más honesto que elegir lo hermoso de antemano.


## 8.8 Una paradoja que rodearon sin explicación

Polanyi: sabemos más de lo que podemos decir y, por tanto, algunas habilidades no se pueden entregar como regla. David Autor recordó en 2014 que las máquinas rodearon esto no pescando una regla de un experto, sino comiendo ejemplos. El experto sigue sin poder decirlo. La máquina sigue conduciendo, donde hay muchos ejemplos y hay retroalimentación.

Para una biblioteca de escenas esto es un cuchillo. Un chunk que «no se puede volcar en Notion» en parte se vuelca en un corpus de diffs ajenos y posts ajenos. No tu chunk. Un vecino estadístico. El vecino a veces funciona como ancla. A veces como residuo de un almacén. El capítulo sobre la biblioteca pública terminará esto. Aquí basta: «no poder decirlo» ya no significa «la máquina no puede». Significa «no podemos comprobar si este es el chunk hasta que el mundo haya respondido». El informe de un experto y el diff completo de un modelo hacen la misma cola para una comprobación por el suelo. La cola es humillante para ambos, y honesta.


# 9 La biblioteca no viaja a la habitación de al lado

Chase y Simon hicieron un control que el libro está obligado a llevar junto al romance de los chunks. En una posición con sentido, un maestro ve palabras. En una aleatoria, letras, casi como un júnior. La ventaja no es «mejor memoria». La ventaja es que este tablero se parece a los tableros de los que se alimentó la biblioteca.

Veinte años de Java no compran vista sobre «los sistemas». Compran vista sobre las regularidades que la alimentaron. Una regularidad vecina puede estar vacía. Entonces un sénior es un júnior con confianza de sénior. Eso es peor que un júnior.


## 9.1 Un tablero aleatorio no es una metáfora

De Groot y luego Chase y Simon no montaron misticismo. Una presentación breve, una reconstrucción, una comparación con una posición donde las piezas están según las reglas del juego pero sin historia de una partida. En cuanto la historia se desvanece, el chunk se desvanece. El chunk se sostenía en relaciones repetidas, no en «ajedrezidad como propiedad de la mente».

El traslado a la ingeniería es directo e insultante. Una persona que durante veinte años vio N+1 en monolitos Hibernate ve N+1 en el siguiente Hibernate. En un runtime ajeno sin colecciones perezosas ve «lento» y propone Redis, porque Redis está en la biblioteca de «lento». El marco llegó de la habitación de al lado. La habitación de al lado se parecía lo bastante para engañar.


**Hecho**

Chase y Simon, 1973: la ventaja de los maestros en posiciones aleatorias cae bruscamente, a veces casi hasta el nivel de jugadores débiles, según el protocolo y la fuerza. Gobet y Simon (1996, 1998) lo refinaron: no siempre hasta «cero»; las plantillas grandes a veces viven un poco. La dirección es estable. Para nosotros basta: un chunk está atado a la estructura del entorno, no a los años como número.

Shanteau pasó años reuniendo en qué dominios los expertos vencen establemente a los júniors y en cuáles «experto» es un rol social. Tiempo, ajedrez, suelos: mejor. Pronósticos clínicos sin tabla, política, contratación: peor. La diferencia otra vez no está en el CI de los expertos. Está en la regularidad del mundo y en si el mundo da retroalimentación que se puede atar a una acción. Es el mismo puente de Kahneman y Klein, solo que con una tabla de profesiones en lugar de dos nombres en una cubierta.


## 9.2 Transferencia que parece inteligencia

A la industria le encanta «un ingeniero fuerte» como órgano portátil. Una vacante escribe: cualquier stack, lo que importa es pensar. Una entrevista pone a prueba la portabilidad en una pizarra. La pizarra es una posición aleatoria respecto a tu producción. El éxito en una pizarra predice éxito en una pizarra.

Una persona se traslada de un banco al streaming. En el banco la biblioteca es: regulador, idempotencia de asientos, «mejor aburrido». En streaming: latencia, un aficionado que refresca el feed, «mejor vivo». Los chunks sobre el aburrimiento en un mundo vivo funcionan como Einstellung: un mate familiar, «hagamos commit en dos fases», cierra uno más corto, «perder un evento es más barato que esperar». La persona no es tonta. Ve su tablero en el de otro.

Lo contrario: una persona de streaming llega a un banco y ve «legacy». La palabra ya es una licencia para demoler. Una costura bancaria a menudo sostiene una pregunta que no está en un blog sobre event sourcing. Demoler es vandalismo vestido de seniority.

Contraejemplo

No sigue que haya que «sentarse en una empresa para siempre». Sigue: un cambio de habitación pone a cero una parte de la biblioteca, y eso hay que contarlo como coste, no como mejora de carácter. Una persona que cambió cinco dominios en diez años puede tener una biblioteca de cómo entrar en lo ajeno: también son chunks, sobre las primeras semanas, sobre cómo preguntar. Eso no es una biblioteca de tu deadlock. Confundir «se orienta rápido» con «ve tu sótano» es el error del clínico de Meehl: lo vívido (habla con confianza) en lugar del predictor (apagó esto).


## 9.3 El lenguaje como falsa portabilidad

Java es portátil. Los chunks sobre Java parecen portátiles porque la sintaxis es la misma. La sintaxis son letras. Las escenas son palabras. Las palabras están atadas a un dominio: «solicitud», «saldo», «idempotencia», «ventana de cotización». Una persona lee el servicio de otro en un lenguaje familiar y cree que ve. Ve gramática. Completa la escena desde su biblioteca. La completación es el lugar donde Redis aparece «obviamente».

Así que «veinte años en la JVM» en un currículum es una señal débil para una sala que apaga no una JVM, sino este producto. Débil no significa cero: las anclas (transacciones, GC, pools) viajan. Las escenas de «cómo se cae el viernes entre nosotros» no. Una revisión que respete las anclas y no las confunda con escenas es rara. Más a menudo respetan el tono.


## 9.4 Qué hace esto a la pregunta original del libro

«¿Qué compran veinte años que no está en un programa de estudios?» La pregunta está indeterminada hasta que se diga: veinte años de qué. Un programa de estudios intenta precisamente ser portátil. Lo portátil son las anclas. Lo no portátil son las escenas. Un libro que promete que los años compran una puerta «en general» repite una vacante. Una puerta, si ocurre, ocurre en una regularidad familiar. En una desconocida, una persona o es honestamente tonta o peligrosamente rápida.

El peligrosamente rápido es a quien llaman a la habitación de al lado como héroe. El héroe trae una valla consigo. La sala está agradecida: la valla parece experiencia. El suelo se derrumbará después, y la diapositiva escribirá «no tuvo en cuenta las particularidades». Las particularidades eran lo que no estaba en la biblioteca. Tenerlas en cuenta habría significado no reconocer una cocina.

Los capítulos siguientes sobre acierto y fallo solo tienen sentido tras esta salvedad. Un fallo es una escena que no se cumplió. Si no hay escena, no hay nada que cumplir. Una persona en una habitación ajena no está «en una pausa». Está en el agujero de Schön: todavía no hay marco. Un agujero y un fallo pueden parecerse subjetivamente. Mecánicamente son distintos. Confundirlos es darle a la novedad el estatus de un don.


# 10 Acierto y fallo

En 1985 Gary Klein y colegas desarmaron cómo los comandantes en un incendio toman decisiones cuando hay poco tiempo y el precio son personas y una casa. La expectativa era casi de laboratorio: los expertos compararán opciones, ponderarán, elegirán. Así se estudian las decisiones cuando se estudian en estudiantes y tareas sobre urnas.

Salió de otro modo. Desarmaron incidentes, luego puntos de decisión dentro de ellos: más de cien puntos (en una publicación posterior con posdata, 156). La comparación simultánea de dos opciones casi no ocurrió: en la mayoría de los puntos el comandante dijo que no recordaba una decisión como elección: «simplemente sabía qué hacer». Reconocía la situación como típica y tomaba la acción típica para ella. Si lo típico no se rompía en una simulación mental, iban. Si se rompía, tomaban el siguiente típico, sin convocar una licitación.

Esto no es un laboratorio con grupo de control. Son entrevistas después del fuego, con distorsiones de memoria y con el riesgo de que el comandante cuente una versión heroica de sí mismo. Klein lo sabía: el protocolo era una entrevista posterior a la acción, no una cámara en un casco. Las pistas «silencio, calor, agua» fueron restauradas por preguntas después, no por una transcripción del momento. Para el RPD como modelo de campo eso bastó: la imagen encajaba con cómo los expertos en otros entornos sucios se describen. Para nuestro capítulo sobre el informe posterior, esto es una salvedad, no una cancelación: el caso de la cocina es más fuerte como estructura de un fallo que como protocolo neural demostrado de aquella noche.

Así apareció el modelo de decisión primada por reconocimiento: no una elección de un menú, sino reconocimiento.

Para nuestro libro lo que importa no es «los expertos no optimizan», sino que dentro del reconocimiento ya yace una trampa y ya yace una puerta. Un dispositivo, dos resultados.


## 10.1 Una cocina que no era una cocina

La historia que Klein cuenta más a menudo que otras es casi demasiado cómoda. Precisamente por eso hay que contarla con cuidado, como un caso, no como una parábola.

Un teniente lleva a una dotación a un incendio de cocina ordinario, en apariencia, en una casa de una planta. El agua debería abatir el fuego. No lo hace. El calor en el salón es mayor del que debería para tal cocina. Y hay silencio. Los incendios hacen ruido. Para tal calor, el silencio es extraño.

No construye una hipótesis «sótano». No sospecha un sótano. No le gusta quedarse en la casa y saca a la gente. El suelo se derrumba. El fuego venía de abajo. El salón se calentaba desde el suelo, el ruido lo amortiguaban las vigas, el agua hacia la cocina iba en la dirección equivocada.

Él mismo habló después de un sexto sentido. El debrief restauró las pistas: el agua no funciona, demasiado calor, demasiado silencio. El patrón de incendio de cocina no encajaba. La acción no fue «combatirlo de otro modo», sino «salir y volver a montar la imagen».


**Hecho**

Estudio original: Klein, Calderwood, Clinton-Cirocco, trabajo de mediados de los ochenta, publicado después con posdata en *Journal of Cognitive Engineering and Decision Making* (2010). Modelo RPD: situación → prototipo (metas, pistas, expectativas, acción típica) → si las expectativas se violan, reevaluación, no persistencia a cualquier coste. El caso de la cocina es una ilustración de expectativas violadas, no un canal sobrenatural separado.

Mira lo que esto hace a nuestros dos «no sé».

Este no es el primero: no sabía qué hacer en el sentido de «aquí está la manguera correcta, aquí el punto». No emitió una jugada experta dentro del marco «estamos combatiendo una cocina».

Esto se parece mucho al segundo: el marco «incendio de cocina» se volvió vergonzoso, aunque la vergüenza todavía no tenía nombre. La pregunta «cómo combatimos esta cocina» resultó equivocada. Mejor era «qué arde aquí y estamos de pie sobre un suelo».

Y sin embargo no hace falta un segundo mecanismo. En un prototipo RPD ya hay expectativas. Cuando no se cumplen, el sistema no está obligado a emitir una acción. Puede emitir alarma y una negativa a continuar lo típico. La alarma es subjetivamente sin objeto, porque las expectativas violadas todavía no se han montado en una escena nueva. La falta de objeto no es prueba de magia. Es el intervalo entre «no es esto» y «esto es lo que es».


## 10.2 Ni menú ni magia

Al laboratorio le encanta un menú: aquí hay tres urnas, elige. El RPD dice: en el campo a menudo no hay menú. Un experto genera la primera jugada plausible a partir de un prototipo y la comprueba con un recorrido de «qué pasa si». Si el recorrido se rompe, el siguiente típico, no una licitación. Simon llamó a esto satisficing: bastante bueno ahora, no el mejor en la eternidad. Bajo un techo en llamas es el intercambio correcto. En una revisión de diseño para un trimestre ya es discutido: hay tiempo, y el hábito de tomar el primer típico permanece.

Kahneman leyó la intuición como fuente de errores sistemáticos. Klein, como aquello sin lo cual los expertos en el campo no pueden trabajar. El trabajo de 2009 donde «no lograron discrepar» va exactamente de condiciones, no de esencia. Alta validez, buena retroalimentación: la intuición es más a menudo una amiga. Baja: más a menudo una enemiga segura de sí. La ingeniería salta entre estos entornos en un mismo día: un incidente por la mañana (alto, cruel) y un cuarteto «estratégico» por la tarde sobre una plataforma (bajo, cortés, retroalimentación dentro de un año).

Confundirlos es llevar una pausa de incendio a una sala de producto como prueba de profundidad. En una sala de producto una pausa puede ser de Schön: no hay fines, no hay prototipo, y el silencio de un sénior no es

un fallo de la biblioteca, sino la ausencia de una escena. No hay nada que exigirle, el «saca a la gente» de Klein: no hay nadie que sacar, nada arde todavía excepto el presupuesto.


## 10.3 Por qué un fallo se siente como estropear la pregunta

La pregunta que se hace en una sala rara vez está desnuda. «Cómo combatimos la cocina» ya contiene una ontología: hay una cocina, hay fuego allí, estamos nosotros aquí, hay agua como respuesta.

Cuando las pistas no encajan, no se rompe la respuesta. Se rompe la ontología. La persona siente que pregunta por lo que no es, porque pregunta desde dentro de una escena que no pega.

En ingeniería es lo mismo, solo que el suelo rara vez se derrumba: más a menudo se derrumba un año.

«¿Cómo escalamos este servicio?» contiene: el servicio debe escalarse, el cuello de botella está en él, la respuesta está en la capacidad. Si un sénior siente que algo va mal, lo mal a menudo está en uno de los anidamientos. Quizá el cuello de botella está en una expectativa de consistencia que escalar no cura. Quizá el servicio no debería escalarse, la llamada debería sacarse de un bucle. Quizá «escalar» aquí significa «tenemos un plazo y queremos parecer serios».

Una pausa es negarse a jugar en la escena propuesta. Desde fuera parece evasión. Dentro del RPD puede ser un fallo honesto sobre un prototipo.


## 10.4 Un acierto al lado, para no olvidar

Para no enamorarse de un fallo, hay que poner un acierto a su lado.

El mismo comandante en el siguiente incendio reconoce «un ático típico», pone una manguera donde debe ir, y nadie escribe libros sobre ello después, porque nada «extraño» ocurrió. Este es el primer «no sé»: hay una acción, un informe después, si lo piden. La biblioteca se disparó con signo más.

Un ingeniero mira un gráfico de GC y ya sabe que esto es asignación en una ruta caliente, no «hay que aumentar el heap». Mano al código. Explicación en el standup. Tácito clásico.

Ambas veces funciona el reconocimiento. La diferencia es si la escena encajó.

Entonces el sentido práctico de distinguir A y B permanece, y la metafísica de dos dones se va. En una sala sigue importando oír si una persona está emitiendo una jugada o estropeando el tablero. Pero cultivar «la capacidad de encontrar una puerta» como habilidad separada, arrancada de una biblioteca de escenas y del derecho a discrepar de la ontología de un ticket, es sospechoso. Una puerta aquí es el nombre de un fallo al que se le dio tiempo.


## 10.5 Dónde es delgada la hipótesis aburrida

Es delgada en varios sitios, y no se pueden ocultar.

Primero. No todo estropeo de una pregunta es un fallo sobre un prototipo de incendio. A una persona puede disgustarle un marco por razones que nada tienen que ver con una biblioteca de técnica: estatus, trauma de un proyecto pasado, moda. El RPD no distingue esto. La sensación es una.

Segundo. El insight de laboratorio (recodificar una cuerda como péndulo, ver de golpe) puede ser un pariente o puede ser una especie vecina. Ohlsson describe el insight como un cambio de representación del que cambian los operadores aplicables. Como un cambio de ontología. Pero los problemas de insight suelen ser cortos y cerrados. El fuego y la arquitectura no lo son. Un «ajá» de un rompecabezas de nueve puntos solo se puede llevar a una reorganización de un bucle de pagos como analogía.

Tercero. Klein restauró las pistas después, con preguntas. Ya estamos advertidos por el capítulo sobre las explicaciones: una historia a posteriori sabe ser lisa. Quizá el silencio y el calor son chunks reales que se dispararon. Quizá esta es la mejor historia que se puede montar una vez que el suelo ya se derrumbó. El estudio de Klein es mejor que los menús de laboratorio con estudiantes, pero sigue siendo una reconstrucción.


**Discutido**

La apuesta «A y B son dos salidas de una biblioteca» es para mí ahora más fuerte que la apuesta «dos mecanismos». Es más sencilla, cierra el incendio de cocina sin percepción extrasensorial y no exige un Sistema 1. No está demostrada. Su enemigo principal no es el romance, sino la posibilidad de que un cambio de marco (Schön, planteamiento del problema) sea todavía otra habilidad: no «el prototipo no encajó», sino «la capacidad de vivir mientras todavía no hay prototipo». En un incendio el prototipo ya estaba ahí y se rompió. En la incertidumbre genuina puede no haber prototipo en absoluto. Son agujeros distintos.

Schön importa aquí precisamente como contraste. En Klein el experto está lleno de prototipos. En Schön un profesional a menudo está en una situación donde los fines no están claros y una solución técnica todavía no tiene a qué aplicarse: primero hay que nombrar qué clase de caso tienes delante. Nombrar no es un fallo, sino trabajo sin un chunk listo.

La ingeniería vive en ambos modos, y nos encanta fingir que solo en el primero. Un incidente es el mundo de Klein. «Qué construimos el próximo trimestre si el mercado mismo no lo sabe» es el de Schön. Una pausa en ellos se parece y significa cosas distintas.


## 10.6 Qué cambia después de este capítulo

Al principio se podía pensar que «la sensación de una pregunta equivocada» es un órgano humano especial, y eso es lo que compran veinte años.


**Ahora es más honesto así:**

Veinte años, si el entorno enseña, compran una biblioteca de escenas con expectativas.

Cuando una escena se reconoce, obtienes una acción sin informe.

Cuando una escena debería haberse reconocido y no se reconoció, obtienes alarma sin nombre. Puedes usarla como razón para cambiar la pregunta. Puedes ignorarla y completar una escalera. Puedes tomarla por profecía.

Cuando todavía no hay escena, también hay alarma, pero ya no es un fallo de la biblioteca, sino trabajo sin biblioteca. Es fácil confundirlo con un fallo experto. Un júnior en un agujero de Schön y un experto en un fallo de Klein callan ambos desde fuera.

Y hay un cuarto silencio: el experto reconoció la escena equivocada, con confianza, y para él no hay puerta, porque la escalera ya se alza en su cabeza como la única jugada. El capítulo siguiente va de eso. Sin él, este habría parecido un panegírico a la pausa.


# 11 ¿Se puede reducir un fallo a un error de predicción?

Después de Klein apetece una neurona. Un marco de moda de los últimos quince años: el cerebro es una máquina de predicción, lo que sube no es una imagen del mundo, sino un error de predicción («sorpresa»). Lo que no coincidió con el modelo es lo que vale la pena procesar. Andy Clark, en una revisión de 2013, reunió esto como candidato a teoría general de la percepción y la acción. Friston, todavía más agresivo.

Esto yace sospechosamente liso sobre nuestros dos «no sé». Un acierto: el error es pequeño, la escena está «explicada», la acción es típica. Un fallo: el error es grande y no lo explica la escena disponible: una sensación de «algo está mal» sin nombre. El silencio y el calor de Klein son exactamente lo que un modelo de cocina no predijo.

La lisura es una señal de alarma.


## 11.1 Qué da el marco

Da un lenguaje común para la expectativa y la ruptura de la expectativa. No necesitas dos órganos. Un modelo generativo del mundo (al nivel de las escenas, nuestra biblioteca), una señal «no encajó». Una pausa no es magia, sino un error para el que todavía no se ha encontrado explicación. Salir de la casa es una acción que cambia la entrada para que el error caiga (viste el sótano, el modelo cambió).

Da un puente a la monitorización: un dashboard verde con un log muerto; el error no está en lo rojo, sino en la ausencia del ruido esperado. El silencio de Klein como objeto de ingeniería.


## 11.2 Qué no da el marco

No da derecho a decir: encontramos la neurona de la puerta. El procesamiento predictivo es un marco grande, discutido, a menudo mal falsable. Explica demasiado: percepción, acción, psiquiatría. Cuando un marco lo explica todo, explica débilmente. Para la ingeniería no hay experimento «aquí está tu error de predicción en un ticket de Redis».

No distingue un fallo de una alarma sin biblioteca (el agujero de Schön: todavía no hay modelo, el error no tiene a qué aplicarse). No distingue un fallo del disgusto moral ni del estatus. Subjetivamente parecidos.

No dice qué modelo está prediciendo: una escena técnica o el organigrama de Conway. Un error «esta costura no debería existir» no es sensorial. El marco va de percibir el mundo, no de la política de los departamentos. Puedes estirarlo. El estiramiento se notará.


**Discutido**

Dejo el error de predicción como sustrato posible de un fallo de Klein, no como uno encontrado. No se exige para el resto del libro: bastan las expectativas y su ruptura al nivel de la conducta y las entrevistas. Quien quiera una neurona, aquí hay una candidata, de moda, no demostrada aquí. Quien no, puede tachar el capítulo, y la valla y la puerta no se derrumbarán.


## 11.3 El TOC como advertencia

En los resúmenes psiquiátricos, la codificación predictiva a veces se tiende sobre el TOC: un error de «algo está mal» demasiado preciso, demasiado ruidoso; los rituales lo reducen. Este no es nuestro tema ni un diagnóstico de una sala. Es una advertencia: la señal «no encajó» no siempre es una amiga. Puede gritar sin sótano. Una persona que estropea cada marco puede ser un experto con buena biblioteca. Puede ser una persona cuyo error es demasiado ruidoso. Desde fuera, en el standup, son indistinguibles. Al romance de la pausa esto no le gusta. Por eso es más necesario.


## 11.4 Para qué el capítulo

Para no dejar un agujero «¿y el cerebro?». El cerebro puede estar haciendo lo que Klein describió con entrevistas. Puede no estarlo. El libro no se convierte en neurociencia si dice con honestidad: hay un isomorfismo hermoso, no hay experimento sobre nuestro ticket. Más adelante, salas donde el isomorfismo no hace falta para ver la ceguera y las prótesis.


## 11.5 La ambigüedad de «modelo»

La palabra confunde. Un modelo generativo en el procesamiento predictivo es la hipótesis del cerebro sobre las causas de la entrada. Nuestra «biblioteca de escenas» es la misma palabra en uso cotidiano. El isomorfismo tienta a la identificación. La identificación no está ganada. Klein construyó prototipos a partir de entrevistas. Friston escribe ecuaciones de energía libre. Entre ellos no hay puente que tengamos derecho a cruzar en un libro de ingeniería sin convertirnos en sermón.

Jakob Hohwy y otros discuten hasta qué punto el marco es siquiera un programa empírico y hasta qué punto una filosofía de la percepción con acento matemático. No soy juez de esa discusión. El juez para nosotros es sencillo: si tiras el capítulo, acierto y fallo quedan. Si no, aparece un sustrato candidato y una advertencia de no llevarlo puesto como neurona de Redis encontrada.

Una cosa más que el marco no arregla: el Einstellung. Allí el error es pequeño. Un mate familiar se predice bien. Un mate corto no entra en la hipótesis, así que no crea sorpresa hasta que se muestra por la fuerza. El fallo de Klein es un error grande en una escena viva. La ceguera de Bilalić es un error pequeño en una buena escalera. Reducir ambos a un solo «error de predicción» es otra vez pegar cosas distintas con un sustantivo listo. El libro está aprendiendo precisamente a no hacer eso.


# 12 Cuando no hay pregunta correcta

Hasta ahora una puerta suponía que en algún sitio hay una pregunta mejor: no la cocina, sino el sótano; no Redis, sino N+1. A veces no hay mejor. Hay varios «bienes» incompatibles, y la elección no es encontrar X, sino política.

Horst Rittel y Melvin Webber nombraron esto en 1973 problemas perversos (wicked problems): una tarea no tiene formulación definitiva, ni regla de parada, ni verdadero/falso, solo mejor/peor, y cada intervención cambia la propia tarea. Los urbanistas lo sabían. La ingeniería finge que solo conoce lo domesticado: un bug o está o no está.


## 12.1 Donde un ticket finge ser domesticado y es perverso

«Hay que escalar para el Black Friday». La formulación parece domesticada: hay carga, hay hierro. Dentro: presupuesto de quién, qué riesgo de caída, qué experiencia de usuario, quién está de guardia, qué se prometió en un comunicado de prensa, si se puede decir no a marketing. No hay marco en el que todos los objetivos a la vez. Meter Redis elige algunos. Decir «recortaremos el escaparate», otros. La puerta «la pregunta correcta» es falsa aquí: hay varias correctas, pelean.

Schön ya tocó esto: hasta que los fines estén claros, la técnica no tiene dónde aplicarse. Rittel es más duro: los fines pueden no aclararse nunca, y aun así hay que actuar. Una pausa entonces no es búsqueda de un sótano. Una pausa es negarse a fingir que la tarea es domesticada. Una sala odia esta negativa más que «esto es N+1»: N+1 promete un fin de la conversación. Lo perverso promete que la conversación es el trabajo.


## 12.2 Qué enumeró Rittel y qué de ello es de la ingeniería

Una tarea perversa, en su lista, no tiene formulación definitiva: mientras resuelves, entiendes que estabas resolviendo lo que no era. Sin regla de parada: no puedes decir «hecho» sin política. Las soluciones no son verdaderas o falsas, mejores o peores para alguien. Sin prueba inmediata. Cada jugada es irreversible en el sentido de que cambia la propia tarea: después de Redis el mundo ya no es aquel en el que se eligió Redis. Sin derecho a una prueba sin precio. Cada tarea perversa es esencialmente única, y «como lo tienen ellos» miente. Puedes describir síntomas, no puedes escribir por adelantado un planteamiento completo.

No toda la lista tiene que estar en cada ticket. Bastan tres para que el marco «encontraremos el X correcto» se vuelva mentira: varios objetivos legítimos, una jugada cambia el campo, no hay juez común. «Escalar para el viernes» a menudo tiene los tres, si el viernes es marketing, el presupuesto es de otro, la caída es la guardia de alguien. «Arreglar N+1» normalmente no: un objetivo, la jugada es reversible, el juez es un gráfico.

Confundirlos es el residuo principal de las metodologías. SAFe, RUP, un «marco de decisiones» prometen un proceso domesticado para un campo perverso. El proceso da una regla de parada: el sprint terminó, la épica está verde. Una regla de parada es un acto político vestido de ceremonia. La ceremonia hace falta. Mentir que encontró X, no.


## 12.3 El peligro de nuestra frase favorita

«La pregunta correcta importa más que la respuesta correcta» supone que existe una pregunta correcta. En un campo perverso la frase se convierte en escalera: una persona con años de oficio renombra sin fin para no elegir. Renombrar a veces es una puerta. A veces cobardía ante la política, vestida de Klein.

La fórmula de Meehl tampoco salva: no hay resultado estable que contar. Conway no salva: un organigrama es uno de los fines que pelean, no un juez. Chesterton no salva: hay muchas vallas, cada una con su muerto.

Contraejemplo

No todo lo desagradable de decidir es perverso. A los ingenieros les encanta declarar lo político «complejo» para no cortar. N+1 es domesticado, aunque griten por él. Una prueba: ¿puedes decir en una semana que mejoró en un fin elegido, sin fingir que los fines eran todos? Si puedes, no te escondas en Rittel. Si cualquier jugada empeora otro fin y eso no es pereza, ahí está.


## 12.4 El agujero de Schön y la perversidad de Rittel

Schön: hasta que haya un marco, las técnicas no tienen dónde aplicarse. Rittel: un marco que cerrara a todos puede no aparecer. La pausa de Schön es esperar un nombre. La pausa de Rittel es negarse a fingir que el nombre es compartido. La primera puede terminar en un sótano. La segunda termina en un compromiso que todos odian un poco.

Un ingeniero entrenado en la primera, en el campo de la segunda, caza un sótano e irrita a la sala: «otra vez filosofando, solo hay que elegir». La sala tiene razón si la tarea es domesticada. Se equivoca si él es el único que ve la pelea de fines y no deja que se empaquete en Redis. Desde fuera, indistinguible. La prueba del recuadro de arriba es lo único que tengo. También miente cuando los fines todavía no están nombrados.


## 12.5 Qué compran entonces veinte años

No un X secreto. Sino la capacidad de ver una pelea de fines y no empaquetarla demasiado pronto en un solo sustantivo. Esto está más cerca de la política y de Schön que de los chunks de ajedrez. El ajedrez es domesticado. Un producto en un mercado, un regulador, dos equipos con bonus distintos: no.

Seis meses casi no enseñan esto: un manual está obligado a ser domesticado, o un júnior no entra. Veinte años pueden enseñar, si la retroalimentación fue sobre una pelea, no solo sobre un stack trace. Pueden

no enseñar: una persona pasó veinte años apagando fuegos domesticados y en una sala perversa se comporta como bombero. Echa agua. Aquí el agua es el presupuesto de otro.


## 12.6 Un enlace con la valla

Una valla en un campo perverso a menudo hace falta: sin ella no se puede empezar. Un marco temporal, para poder ir. El problema no es el marco. El problema es olvidar que es temporal. El residuo es una respuesta domesticada que sobrevivió a su tarea domesticada. El residuo perverso es peor: un marco temporal se convirtió en moral en un campo donde una moral siempre es de alguien.

Una pausa aquí significa: no bautices un marco como ley. No necesariamente encuentras una puerta. Debes recordar que hay varias puertas y llevan a patios distintos.


# 13 Depurar: un pequeño fallo cada día

El libro hasta ahora se ha alimentado de fotogramas raros: una revisión de diseño, una cocina, un mate ahogado. Durante la mayor parte de las horas un ingeniero no está eligiendo Redis. Mira un síntoma y caza qué incendio es este. Depurar es acierto y fallo a pequeña escala, sin diapositiva y sin heroísmo. Si el mecanismo existe, está obligado a estar aquí. Si no está aquí, no está.


## 13.1 Un stack trace ya contiene Y

Se cae. El stack trace apunta a una línea. La línea es Y. Las manos de un júnior arreglan Y: una comprobación de null, un retry, un catch. A veces esto es un acierto: la línea es el agujero. A menudo la línea es el lugar donde el marco de otro por fin no pudo fingir. X es un invariante más arriba, una race, «este método fue llamado desde el hilo equivocado», «la caché devolvió otro tenant».

La pausa de un depurador, invisible desde fuera: la persona no pone enseguida una comprobación de null. Mira si este null debería haber sido imposible. Si debería, la pregunta no es «cómo no caerse», sino «qué escena permitió lo imposible». Es un fallo de Klein en tres pantallas del IDE. El agua no abate el fuego: un NPE se arregla en un sitio y sube en otro.

Al margen

El pato de goma nació aquí, no en un chat con un modelo. Dices un stack trace en voz alta y oyes que estás contando la escena «cómo arreglar un NPE», no la escena «quién mintió sobre un invariante». Un pato no propone Redis. Esa es su virtud. Un modelo propondrá. La virtud del pato se volverá escasa.


## 13.2 La reproducción como cambio de pregunta

«No puedo reproducirlo» no es negarse a ayudar. A menudo es la única puerta. Un síntoma sin reproducción es una historia. Una historia siempre está ya en el marco de alguien: «después de un despliegue», «en el cliente», «solo en producción». El marco puede ser una escalera. La reproducción obliga al mundo a responder fuera de la historia. A veces el mundo responde: esto no es después de un despliegue, esto es después de un cron de luna llena que no existía en la historia.

Los equipos que castigan «primero una reproducción mínima» ahorran diez minutos y compran Redis. Los equipos que exigen una reproducción como moral a veces son residuo: una reproducción de un bug imposible en un sistema cerrado de cliente cuesta una semana, y X ya se ve en una métrica. La moral «siempre una reproducción» es una respuesta a la

pregunta «estábamos arreglando historias». La pregunta está viva en algunas salas. En otras ya no, y la moral sí.


## 13.3 printf como teoría

Cada log que pones «por si acaso» es una hipótesis sobre una escena: creo que el control pasa por aquí y quiero que el mundo lo confirme. Un experto pone pocos puntos, porque la escena ya ha estrechado dónde puede romperse una expectativa. Un júnior pone muchos: no hay escena, ilumina un pasillo. A veces muchos puntos son la única manera de montar una primera escena. A veces esto es Einstellung «depurar = más logs», que cierra uno corto: leer un log ya existente que todos ignoran porque siempre está rojo y se ha convertido en mueble.

Un log siempre rojo es el silencio de Klein al revés. Ruido que no debería ser ruido. Una persona con años de oficio a veces siente: este WARN lleva gritando demasiado para ser verdad o demasiado para ser inofensivo. Un júnior filtra WARN, porque si no no se ve ERROR. Un filtro es un marco.


## 13.4 Un depurador y la falsa claridad de un paso

Avanzar paso a paso por el código es una manera potente de ver que el control no está ahí. Y una manera potente de cerrar un marco: caminas un mate familiar, las casillas del mate corto de otro ni siquiera están en el stack de este hilo. El eye-tracking de Bilalić no hace falta aquí. Se ve por qué breakpoints están puestos. Están sobre lo que la persona ya cuenta como la escena.

«Sal de la función y pregunta si debería ser llamada en absoluto» es una puerta barata. Rara vez se hace, porque un depurador invita hacia dentro. Dentro hay una escalera. Fuera hay una pregunta.


## 13.5 Una hora en un NPE mientras la zona mentía

Producción se cayó a medianoche. Stack trace: NPE en un parser de fechas. Marco: null, zona horaria,

SimpleDateFormat no es thread-safe, ya arreglamos esto cien veces. Los breakpoints

estaban en casillas familiares. Una hora de pasos. No había null. El formato era correcto. El test en la máquina del desarrollador estaba verde.

Silencio: se cae solo en una zona horaria donde la medianoche cruza el límite del día antes que en Toronto. La expectativa «la medianoche es nuestra JVM» no se cumplió. La escena no era NPE. La escena era «medianoche de quién». El mate corto: un log con user.timezone y una pregunta,

«dónde corre el cron». El mate largo: una clase familiar de fechas.

Yo era la persona del mate largo. Un programador júnior preguntó «¿y en qué zona está el cron?». Yo ya contaba con que miraba en la dirección equivocada. Estaba mirando. No hace falta eye-tracking: mis puntos estaban en el parser. Su pregunta estaba fuera de la función. Las expectativas del parser se cumplieron lo bastante para no romperse. Esto es Einstellung en tres pantallas, no un fallo de Klein.


## 13.6 Qué hace depurar a los «veinte años»

Años con retroalimentación «pon una hipótesis, el mundo respondió en minutos» construyen una biblioteca de escenas pequeñas. Esa es exactamente la condición de Kahneman y Klein. Así que una persona que ha depurado mucho con honestidad a menudo es más fuerte en una pausa en revisión que una persona que ha «diseñado» mucho. El diseño responde tarde. Depurar responde ahora. Los chunks crecen donde el mundo responde.

Esto estropea una jerarquía de estatus. Un arquitecto que hace mucho no lee un stack trace tiene una biblioteca de diapositivas. Una persona con guardias tiene una biblioteca de noches. La sala escucha al arquitecto: tiene la palabra «escalar». El suelo escucha al segundo. Un libro que caza una puerta solo en una revisión de diseño la caza en una escena donde la retroalimentación es peor.


## 13.7 Un enlace con la respuesta barata, en breve

Un modelo arregla un stack trace como Y: propone una comprobación de null, completa, con un test. La completitud cierra el marco más rápido de lo que un júnior tiene tiempo de preguntar si un null debería haber sido imposible. La ironía de Bainbridge no empieza con un piloto automático de avión. Empieza con lo pequeño, sobre lo que crecieron los chunks, marchándose a un autómata. Lo grande queda. Lo grande sin lo pequeño es un vigilante ante una pantalla verde.

Depurar es el último lugar donde el mundo todavía te da una palmada en las manos rápidamente. Si entregamos incluso eso entero, la biblioteca crecerá del género «qué aspecto tienen los arreglos en un corpus», no de resultados de producción. El género a veces coincide con el mundo. A veces coincide con el residuo.


# 14 Cuando la experiencia cierra la puerta

Si la experiencia solo abriera puertas, los séniors errarían menos que los júniors en todas las tareas de su campo. A veces es así. A veces un sénior yerra precisamente porque es sénior: una jugada familiar se planta en la puerta y no deja pasar una corta.

Esto no es una moral «no te engreías». Es una mecánica de la atención.


## 14.1 Jarras

En 1942 Abraham Luchins dio a la gente una tarea: obtener un volumen necesario de agua teniendo tres jarras de capacidad fija. Primero, una serie de varias tareas donde funcionaba el mismo método largo: llenar la grande, verter en la mediana, verter dos veces en la pequeña. En notación, B − A − 2C. Por ejemplo: 127, 21 y 3, obtener 100. Luego venían las críticas: el mismo largo seguía funcionando, pero bastaba uno corto, A − C o A + C. Muchos de los calentados por el largo continuaron con el largo. Un control sin calentamiento tomó el corto de inmediato. Luego la extinción: el largo ya no funcionaba, solo quedaba el corto. Parte de los calentados declaró la tarea irresoluble. «No seas ciego»: una advertencia tras la cual más de la mitad todavía encontró el corto. Así que el sello no es de hierro. El valor por defecto de la atención es fuerte.

El efecto se llamó Einstellung: disposición, planteamiento, «así resolvemos». Un método que ha funcionado se convierte no en herramienta, sino en marco. El marco oculta una alternativa no por malicia, sino por éxito.


**Hecho**

A. S. Luchins, «Mechanization in problem solving: The effect of Einstellung», *Psychological Monographs*, 1942. Más tarde el efecto se encontró mucho más allá de las jarras. Un detalle importante de trabajos posteriores: la gente a la que se dijo «no seas ciego» en parte salió. Así que no es un sello de hierro, sino un fuerte valor por defecto de la atención. Otro detalle: un volumen alto de memoria de trabajo a veces empeora la salida al corto, porque sostiene el algoritmo largo. Ser listo no es inmunidad.

Las jarras son insultantemente simples, y un ingeniero tiene derecho a decir: no vamos de agua. Bien. El ajedrez está más cerca del orgullo de la pericia.


## 14.2 Un mate que un maestro no ve

Bilalić, McLeod y Gobet mostraron en 2008 a ajedrecistas fuertes posiciones donde hay un mate familiar y hermoso —a menudo un mate ahogado, más largo, de manuales y partidas hermosas— y un

camino más corto, menos publicitado. Los jugadores encontraban el familiar y lo declaraban el más corto. Cuando la misma idea corta quedaba como la única —retiraban el mate familiar del tablero, dejando el corto—, la encontraban sin problema. Así que el punto no es que el corto les sea inaccesible. El punto es que el familiar se planta en la puerta.

Una comparación dentro de una misma persona importa más que una comparación de maestro con júnior. El mismo jugador, con la misma fuerza, en presencia de una solución familiar juega como si el rating hubiera bajado. Esto no es «no durmió». Es ceguera medible a costa de un buen chunk.

Todavía más desagradable es el registro de la mirada. Mientras la persona dice que busca otro camino, los ojos siguen recorriendo las casillas de la solución familiar. La búsqueda de «otro» va dentro del marco viejo. Busca sinceramente una puerta y mira honestamente una escalera. La introspección «ahora pienso ampliamente» no coincide con adónde va la luz. Es un vecino directo del capítulo sobre la explicación posterior: una historia de búsqueda puede ser una intención honesta y aun así un informe falso de la atención.


**Hecho**

Bilalić, McLeod, Gobet, «Why good thoughts block better ones», *Cognition*, 2008. El efecto se puede medir a grandes rasgos en rating: en presencia de una solución familiar, un jugador fuerte juega como uno notablemente más débil en una posición donde no hay solución familiar. Más tarde el eye-tracking se replicó. Es uno de los golpes más directos al cuento «un experto simplemente ve la verdad».

«Un buen pensamiento bloquea uno mejor» es casi un subtítulo de nuestra puerta con signo menos. Una escalera no es necesariamente mala. A menudo es buena. Por eso no se demuele. Una puerta es mejor, pero lo bueno ha ocupado la atención.

En código esto es diario. Un stream reactivo, porque «así hacemos async», aunque aquí bastaran un bucle y una cola. Una caché, porque «lento», aunque es lento por N+1, y la caché ocultará el N+1 hasta el viernes. Un microservicio, porque el equipo ya cortó repositorios en su cabeza. Un mate familiar.

La persona no es tonta ni perezosa. Tiene éxito dentro de una biblioteca. El éxito es el mecanismo de la ceguera.


## 14.3 Prejuicio de un patrón

La palabra prejuicio suena moral. Aquí es casi técnica: un juicio previo que llegó antes que la escena.

Un patrón es una apuesta comprimida: si pistas A, entonces tipo B, entonces acción C. Sin tales apuestas un experto vuelve a ser júnior, cinco segundos en un tablero aleatorio. Con apuestas es rápido, y sabe de antemano qué pistas no hace falta buscar, porque no entran en B.

El Einstellung muestra: la negativa a mirar no es consciente. La mirada no va a las casillas de un mate corto. El mundo se estrechó antes de la decisión.

Así que la pregunta «cuándo ayuda la experiencia a ver una puerta y cuándo está segura de que no puede haber puerta» tiene una respuesta tosca, no inspiradora.

Ayuda cuando la puerta está en la biblioteca como tipo de escena: «este es el caso donde nos piden escalar y hay que sacar una llamada de un bucle». El experto reconoce el tipo y no trepa.

Estorba cuando la puerta es una escena que no está en la biblioteca, y en la biblioteca hay una buena escalera. Entonces el experto construirá una escalera más rápido que un júnior y estará más sinceramente seguro que un júnior de que caminó a lo largo. Caminó. Con los ojos en sus casillas.

Un júnior a veces encuentra el corto porque no tiene largo. Esto no es la santidad del no saber. Es la ausencia de un competidor en la atención. Luchins ya lo mostró con un grupo de control. En los equipos se ve como «una pregunta tonta de un becario que resultó correcta», tras lo cual todos ríen y nada cambia en la estructura de la revisión: la próxima vez ganará otra vez quien tenga un mate de manual.


## 14.4 Cómo vive esto con el capítulo anterior

Un fallo sobre un prototipo (una cocina que no es cocina) y el Einstellung (una cocina que es demasiado bien cocina) son parientes, no gemelos.

En el primero, las expectativas se rompen y, si la persona lo soporta, el marco puede cambiarse.

En el segundo, las expectativas se cumplen lo bastante para no romperse. El agua, por así decirlo, funciona: el mate familiar está ahí, lleva a la meta, solo que más largo. El sistema no recibe una señal «no es esto». Recibe una señal «es, vamos».

Una puerta exige que lo bueno no baste. Las organizaciones castigan esa sensación: «pero funciona». Funciona. Como un mate en cinco cuando hay uno en tres.

Al margen

De ahí una maldad práctica, no un consejo de sección de autoayuda, sino una observación. Preguntar a un experto «¿hay otro camino?» mientras el familiar se ve en el tablero es casi inútil: buscará otro dentro del familiar. Lo útil es retirar la jugada familiar —prohibir una herramienta favorita, apagar temporalmente la posibilidad de una caché, no dar presupuesto para un servicio nuevo— y ver qué hará. Bilalić hizo esto con un tablero donde el mate ahogado está apagado. En ingeniería a veces es la única manera de saber si una persona ve una puerta o solo dice que está buscando.

La crueldad del método es evidente. No siempre puedes apagar una caché en producción para comprobar el pensamiento. Pero en una revisión de diseño sí: «supongamos que no podemos arrancar un servicio. Entonces, ¿qué?». Si después de eso hay silencio en la sala, la biblioteca iba de servicios, no del problema.


## 14.5 Sin himno al júnior y sin himno al maestro

Un júnior no ve chunks: ciego a la estructura, rápido hacia un corto aleatorio que no está ahí.

Un maestro ve chunks: con vista para la estructura, ciego a un corto que un buen chunk ha cerrado.

Ambos son ciegos, de manera distinta. Veinte años compran un cambio de tipo de ceguera, no vista en general.

Esta, parece, es la conclusión desagradable más útil de la parte sobre la experiencia. La pausa extraña de un experto a veces es un fallo que salva. A veces es una pausa ante un mate familiar que tomamos por profundidad. No se pueden distinguir desde fuera por la cara. Se puede distinguir por si una persona, cuando una buena jugada ya está ahí, puede soportar la pregunta «¿y si esta jugada está prohibida?».

Si no puede, no tiene una puerta. Tiene una escalera que ha aprendido a construir rápido, y eso también es experiencia, y por eso también pagan. Simplemente no es aquello de lo que partió el libro.


# 15 Otras habitaciones

Mientras el libro vivía en la ingeniería y en un incendio de Klein, se podía sospechar que la pausa extraña es folclore profesional de programadores. Entra en habitaciones ajenas y ves la misma estructura: una biblioteca de escenas, un acierto, un fallo, cerrar un marco demasiado pronto. Y ves que algunas profesiones entrenan una negativa a cerrar. No siempre con éxito. Pero al menos no fingen que una pausa es carácter.


## 15.1 Un médico que ya sabe

Cierre prematuro: un médico ha encontrado un diagnóstico y ha dejado de buscar. Esto no es pereza. Es eficiencia. Dolor de pecho más una edad familiar más factores familiares: «isquemia», y luego el protocolo de isquemia. La mayoría de los días el protocolo salva. El día de una disección aórtica mata: las pistas que no encajan en la escena se descartan como ruido.

La literatura sobre error diagnóstico nombra el cierre prematuro uno de los movimientos cognitivos más frecuentes que terminan en un diagnóstico erróneo. Las cifras «10–15 % de los errores» vagan por las revisiones; trata la cifra exacta con cuidado, el fenómeno no. Cerrar un marco es trabajo de experto. Sin ello, urgencias se detiene. Con ello, un punto ciego que Bilalić vio en un tablero de ajedrez.


**Hecho**

Cierre prematuro en la literatura clínica: negarse a considerar alternativas razonables tras un primer diagnóstico. Atado al anclaje. No idéntico a «el médico es tonto»: más a menudo el médico es experimentado y rápido. Listas como TWED («¿qué más?») son un intento de prótesis contra el cierre, no una cancelación de la biblioteca.

La diferencia con el bombero de Klein importa. Las expectativas del teniente se rompieron (silencio, calor, el agua no funciona) y se fue. El cierre prematuro es un caso donde las expectativas se cumplieron lo bastante para no romperse. Esto es Einstellung, no un fallo. La medicina conoce ambos: «algo está mal, volvemos a montar» y «la imagen encaja, no miramos más». El segundo aterriza más a menudo en debriefs con cadáveres, porque el primero a veces salva y no deja caso.

A la ingeniería le encanta el primero como cuento y vive el segundo como norma: «esto es un timeout clásico, lo aumentaremos». Un timeout clásico cierra el marco. Una alternativa (un vecino muerto, DNS, throttling del límite de otro) no entra en la escena.


## 15.2 Un avión, una lista de comprobación y desconfianza de un héroe

La aviación, tras una serie de desastres, hizo algo extraño: dejó de creer que la experiencia de un comandante es un órgano suficiente. CRM, listas de comprobación, «gestión de recursos de la tripulación»: prótesis contra dos cosas a la vez: contra el silencio de un júnior que ve algo mal y no se atreve a estropear el marco del capitán, y contra un capitán cuyo mate familiar cerró uno corto.

Esto no es un himno a las listas de comprobación. Una lista misma puede ser residuo: un punto que respondió a un accidente viejo vive tras un cambio de flota. Pero la institución admitió que una biblioteca de escenas miente predeciblemente y que la pausa de un júnior debe tener un hueco. «No entiendo lo que estamos haciendo» es una frase permitida, no carácter.

En ingeniería a menudo no hay hueco. Un júnior que dice «no entiendo por qué Redis» oye que no entiende Redis. La aviación al menos formalmente dice: no entender el procedimiento ahora importa más que la cara del comandante. Formalmente. La jerarquía está viva. Pero la formalidad cambia qué fallos llegan siquiera a decirse.


**Discutido**

Trasladar el CRM al software («¿por qué no tenemos una lista de despliegue?») a veces es una caricatura. Un despliegue no es un despegue. El parecido no está en el ritual, sino en la admisión: un experto cierra un marco pronto, y una organización puede vivir con ello o construir una negativa a cerrar. Una lista es una prótesis. «¿Qué más podría ser esto?» en una retro es otra. Una prohibición de estimar un ticket hasta que se nombre X, no Y, es una tercera. Una prótesis no es un don. Una prótesis es el acuerdo de que un don no basta.


## 15.3 Un laboratorio que no es el campo

La psicología del pensamiento adora tareas donde hay una puerta correcta: nueve puntos, una cuerda y unos alicates, una enfermedad y un test. Allí el insight y el Einstellung se ven limpios. El campo de un médico, un bombero, un ingeniero es sucio: puede no haber puerta correcta, la retroalimentación llega tarde, el precio del error difiere.

Así que «en el laboratorio una pausa no predice insight» (Metcalfe) no cancela «en el campo una pausa a veces saca a la gente». Son máquinas de medición distintas. Un libro que tome solo el laboratorio declarará una puerta una ilusión. Un libro que tome solo los cuentos de Klein la declarará un órgano. Hay que sostener ambos: la ceguera de laboratorio de la pericia es real; la alarma de campo ante expectativas que no se cumplieron también es real; ninguno licencia al otro.


## 15.4 Qué no se puede robar de habitaciones ajenas

No se puede robar la confianza de que «los médicos también lo tienen, así que somos normales». La normalidad de la ceguera no cura producción.

No se puede robar una lista como cargo: dibujar un «prevuelo de despliegue» y contar el cierre prematuro como cerrado. La aviación paga en sangre cada punto. Nosotros a menudo pagamos un punto por la calma de una auditoría.

Se puede robar la pregunta que se hacen en voz alta: ¿qué más podría ser esto si mi primer marco está prohibido? Bilalić apagó el mate ahogado. Un médico escribe un diferencial. Un piloto exige confirmación. Un ingeniero puede prohibir Redis en un experimento mental durante diez minutos. Diez minutos es más barato que un año de caché sobre N+1.


## 15.5 Vuelta a nuestra habitación

Otras habitaciones no demuestran que la pausa de un programador sea la misma neurona. Demuestran que la estructura «biblioteca → marco rápido → punto ciego» no es invención nuestra. Y que profesiones con un suelo más caro ya han probado prótesis. Podemos mirar sin copiar la forma. Una forma sin su pregunta volverá a convertirse en un jueves.


## 15.6 Jerome Groopman y lo que un médico mismo cuenta

El libro *How Doctors Think* no es un experimento. Son entrevistas con clínicos sobre sus propios fallos, un género más cercano a Klein que a Meehl. Groopman describe cómo una primera pista vívida asienta un diagnóstico, y luego se escribe una historia bajo él. Un paciente que «parece ansiedad» recibe ansiedad hasta que resulta ser tiroides, o al revés. Un médico puede restaurar después las pistas que no encajaban. En el momento eran ruido.

Lo útil para nosotros no es la autoridad de un bestseller. El género es útil: un experto puede contar su cierre prematuro después, y el contar no cancela que en el momento el marco ya se había cerrado. Un ingeniero después de un incidente también puede. La capacidad de contar no es la capacidad de entonces no cerrar. Una prótesis (un diferencial, TWED, «qué más») intenta insertar una negativa a cerrar en el momento, no en unas memorias.

TWED en los resúmenes: Threat, What else, Evidential, Dispositional; distintas expansiones vagan por los manuales de pensamiento clínico, no juro por las letras. El gesto es uno: un hueco forzado «si mi primer marco está prohibido». Bilalić prohibió el mate ahogado con un tablero. Un médico prohíbe un primer diagnóstico con un papel. Un ingeniero puede prohibir Redis durante diez minutos. Un papel no convierte a un médico en Klein. Un papel hace el cierre un poco más caro.


## 15.7 Dekker: el error como inicio de un debrief, no como final

Sidney Dekker, en *The Field Guide to Understanding Human Error* y más tarde en safety-II, pide no detenerse en «una persona erró». Un error es un síntoma de un sistema que hizo el error razonable. Esto está peligrosamente cerca de justificar cualquier cosa. Dekker no perdona. Prohíbe un final cómodo. Un final cómodo es residuo de un debrief: encontrado un chivo expiatorio, una regla «ya no hacemos eso», la diapositiva cerrada.

El enlace con nuestra biblioteca es directo. Si un debrief termina con una persona, la escena que hizo Redis evidente no se mete en la biblioteca compartida. Se meten la vergüenza y una regla. La vergüenza no es un chunk. Una regla es una valla. Un campo sin una escena en la biblioteca repetirá Redis con un nombre nuevo.

Los dos capítulos siguientes no son una comparación, sino dos suelos con informes y nombres: una cabina, luego un quirófano. Luego una fórmula que vence a un clínico. El romance de la seniority no los sobrevivirá.


# 16 Un vuelo: la luz cerró el depósito

En el capítulo sobre otras habitaciones, el CRM era una prótesis. Una prótesis viene de algún sitio. No vino de una diapositiva sobre cultura. Vino de una hora en la que una tripulación experimentada resolvió la tarea equivocada hasta que el avión se convirtió en planeador.

28 de diciembre de 1978. United Airlines, vuelo 173, DC-8, Denver a Portland. 189 personas a bordo. Capitán Malburn «Buddy» McBroom: 27 años en la compañía, decenas de miles de horas, miles de ellas como capitán exactamente de esta máquina. Esto no es un júnior ante Redis. Es un sénior cuya biblioteca debería haber estado ahí.


## 16.1 Cuál era el marco

En la aproximación a Portland bajaron el tren. Un golpe, vibración, guiñada. Sin luz verde «tren abajo y bloqueado». El marco se montó de inmediato: aterrizaje de emergencia, tren, preparar a los pasajeros. El marco es razonable. Hubo un golpe. No hay luz. El teniente de Klein también empezó con una cocina: la cocina parecía una cocina.

Entraron en un patrón de espera al sureste del campo y durante aproximadamente una hora diagnosticaron el tren y prepararon la cabina. El tren en realidad ya estaba abajo. Un cilindro de retracción en el montante derecho se había roto: corrosión, caída libre, un microinterruptor de la luz. El mundo dijo «bloqueado». La cabina dijo «sin luz». La cabina ganó.

Mientras el marco «tren» estaba abierto, el queroseno ardía. Tren abajo, flaps 15 grados, cinco mil pies, consumo mayor que en crucero. El depósito no es un síntoma en el marco. El depósito es un silencio que debería haber roto una expectativa. No lo hizo.


## 16.2 Quién vio el depósito y no pudo convertirlo en pregunta

El primer oficial Roderick Beebe y el ingeniero de vuelo Forrest Mendenhall mencionaron el combustible. La NTSB escribiría después un factor contribuyente casi burocráticamente: o no entendieron la criticidad, o no pudieron hacérsela llegar al capitán. La transcripción de cabina no es heroica. Son frases corteses dentro del marco de otro. El marco del capitán es la luz y un aterrizaje. Una frase sobre combustible en tal marco suena a detalle de procedimiento, no a cambio de tarea.


**Hecho**

NTSB, Aircraft Accident Report AAR-79-07, 7 de junio de 1979. Causa probable: el capitán no vigiló el combustible y no respondió a las advertencias de la tripulación; la atención fue comida por una avería del tren de aterrizaje

y la preparación para un aterrizaje de emergencia. Contribuyente: los otros dos miembros de la tripulación no hicieron llegar la criticidad. Recomendación X-79-17: gestión de recursos en la cubierta de vuelo, gestión participativa para capitanes, asertividad para el resto. United lanzó el primer programa CRM en 1981. El psicólogo de la investigación Alan Diehl ató directamente este vuelo al Eastern 401 y a Tenerife.

A las 18:15 hora local el DC-8 cayó en un suburbio, a unas seis millas náuticas de la pista, cerca de East Burnside. No hubo fuego: los depósitos estaban vacíos. Murieron diez personas, entre ellas Mendenhall y la sobrecargo Joan Wheeler. McBroom sobrevivió, perdió su certificado y hasta su muerte en 2004 cargó la culpa. A una diapositiva le encanta un chivo expiatorio. La NTSB nombró un chivo expiatorio y al mismo tiempo escribió que esto era una repetición: el trabajo en equipo en cubierta se rompe predeciblemente cuando un sistema de cabina da una luz.


## 16.3 La luz como Redis

La traducción a ingeniería es casi indecente en su precisión.

Síntoma: sin verde. Escalera: diagnosticar el tren, preparar una emergencia, no aterrizar hasta que esté claro. Puerta: el tren ya está abajo, el tiempo arde, la pregunta es «llegaremos a la pista con lo que hay en los depósitos». No caminaron a lo largo durante una hora. Durante una hora construyeron una escalera dentro de la luz.

Esto es Einstellung, no un fallo de Klein. Las expectativas del marco se cumplieron lo bastante: hubo un golpe, no hay luz, existe un procedimiento de aterrizaje de emergencia, el capitán lo conoce. El agua, por así decirlo, funcionó. El mate corto —mirar el consumo y el reloj— está cerrado por un buen mate «no aterrizar con tren dudoso». El buen mate fue bueno en el primer minuto. Tras veinte minutos ya mataba. Las organizaciones castigan la sensación «funciona, pero no basta». Aquí «funciona» quemó el queroseno.

Estatus del capítulo «a quién se le permite no responder de inmediato»: el primer oficial y el ingeniero tenían un hueco para hablar. No tenían un hueco para cambiar la pregunta del capitán. Una frase dentro del marco es legal. Una frase «estamos resolviendo lo que no es» en la cultura de cubierta de 1978 es casi igual a motín. El CRM intentará después convertir el motín en procedimiento. El procedimiento no siempre funciona. Sin él, el depósito no tenía lenguaje.


## 16.4 Un vuelo vecino, la misma luz

Eastern Air Lines, vuelo 401, 29 de diciembre de 1972, L-1011, Miami. Otra vez una luz del tren de morro. La tripulación se metió en la luz. El piloto automático se desconectó. El avión descendió lentamente sobre los Everglades. Murieron más de cien personas. La luz, como encontraron después, a menudo era simplemente una bombilla quemada. El tren estaba en su sitio.

Diehl vio en 1979 una rima: 401, 173, Tenerife. Máquinas distintas, un marco «estamos arreglando esto en la cabina», mientras el mundo hace otra cosa. Tenerife no es una luz: el capitán de KLM

empezó un despegue sin autorización, niebla, el primer oficial habló de la autorización no lo bastante duramente. Otra vez estatus más un mate familiar «nos vamos». El libro no despliega Tenerife como un segundo archivo completo: basta que la prótesis CRM se montó a partir de varios suelos, no de una moral.

Contraejemplo

Al periodismo y a *Mayday* les encanta «el piloto se fijó». Julie Whipple, en un debrief del 173, muestra las decisiones de apoyo de United: indicación de combustible, mantenimiento del montante, cultura de cubierta. Un chivo expiatorio es cómodo. La comodidad es una métrica de cierre, ya familiar. Para nosotros importan ambas capas. McBroom cerró el marco. El sistema hizo el cierre razonable y la boca ajena callada. Tira al capitán: residuo de un debrief. Tira la luz: residuo de técnica. Sostén ambos: el único post mortem honesto.


## 16.5 Qué hace esta hora a nuestra pausa

McBroom no era una persona que «no puede pausar». Hizo una pausa respecto al aterrizaje: no aterrizó de inmediato, fue a diagnosticar. La pausa estaba dentro de la luz. Un libro que alaba «espera» está obligado a comerse esto. «Espera» no está libre de un marco. Puedes esperar la pregunta equivocada durante una hora entera y quemar el depósito.

Un júnior ante Redis propone una escalera de inmediato. Un sénior en el 173 propuso otra escalera: una hora de diagnóstico. Desde fuera ambos «trabajan el síntoma». Una puerta habría sido: qué escena debería estar cumpliéndose si el tren ya está abajo, y si el silencio de los depósitos se cumple. El silencio de los depósitos es el silencio de cocina de Klein. Tenía que haberse oído en algún momento sobre un consumo vivo. Si el consumo es siempre «después», el silencio no huele.

La ingeniería copia esta hora sin alas. Sin verde en un sensor: una hora en el sensor. Un log siempre rojo: filtramos, como WARN. Cinco mil pies con tren abajo: «un sprint más hasta entender». El CRM en Jira no aparecerá porque conozcamos Portland. Aparecerá si hay una frase permitida en la sala: «llevamos una hora en la luz, ¿y el depósito?». La frase es barata. Una cultura en la que no es motín, no.


## 16.6 Para qué el capítulo, si ya hubo médicos y listas

Porque los médicos eran un tipo. Esto fue un vuelo, con nombres, con un informe, con un número de muertos, con una recomendación de la que creció una industria. Como las contraseñas de Burr. Sin tal caso, «otras habitaciones» quedan como comparación cortés. Con él ves el precio de un marco cerrado cuando la biblioteca de un capitán es enorme, la luz es familiar y el camino corto —relojes y kilogramos— no entró en la escena.

El capítulo siguiente es otro suelo, ya sin alas: un quirófano, un tubo, oxígeno. Luego una fórmula que vence a un clínico. Dos archivos y la tabla de Meehl hacen lo mismo a la seniority. La esperanza de que los años mismos prohibirán un mate familiar, después de ellos, parece residuo.


# 17 Una operación: el tubo cerró el oxígeno

Portland fue una luz que cerró el depósito. La medicina en el libro hasta ahora fue un tipo: cierre prematuro, TWED, Groopman. Un tipo no sostiene un suelo. El 29 de marzo de 2005 sí.

Elaine Bromiley, 37, dos hijos, cirugía electiva de senos paranasales, salud ordinaria. Inducción. La vía aérea no acepta. La saturación cae hacia el cuarenta por ciento. Es una emergencia de anestesia de manual: no se puede intubar, no se puede ventilar. El camino corto en las guías DAS es conocido: la oxigenación importa más que el tubo, pronto una vía aérea quirúrgica, no un vigésimo intento con un laringoscopio.

La sala era un «equipo de ensueño»: dos anestesistas consultores, un otorrino. Siguieron metiendo un tubo durante unos veinte minutos. Se pidió un set de traqueostomía. No se usó. Las enfermeras vieron lo que hacía falta y no lo convirtieron en la pregunta de la sala con suficiente dureza. Elaine no recuperó la conciencia. Murió trece días después.


## 17.1 Cuál era el marco

El marco se montó de inmediato y era razonable: una intubación difícil, hay que meter un tubo, hay séniors que saben cómo. La habilidad es real. La biblioteca de escenas de un anestesista está llena de intubaciones exitosas tras varios intentos. El agua, por así decirlo, funciona: un intento más, otra pala, otra persona. Las expectativas del marco se cumplen lo bastante para no romperse en el reloj y en el cuarenta por ciento. Esto no es un fallo de Klein. Esto es Portland: una hora en la luz. La luz aquí es el tubo. El depósito es un cerebro sin oxígeno.

La guía que exigía un cambio de pregunta estaba en la sala. No se usó como prótesis en el momento. Una prótesis en una estantería es residuo hasta que se dice en voz alta. Decir «esto es CICO, vamos al cuello» es cambiar un marco en presencia de séniors vivos que todavía están «trabajando el tubo». Estatus del capítulo «a quién se le permite»: las enfermeras tenían conocimiento. No tenían un hueco para convertirlo en orden. La evidencia parlamentaria de Martin Bromiley registraría después casi la misma frase que en la cubierta del 173: sabían, «pero no querían plantear el asunto».


**Hecho**

Revisión independiente: profesor Michael Harmer, entonces presidente de la Association of Anaesthetists of Great Britain and Ireland, 2005. Forense. Evidencia escrita de Martin Bromiley al Comité de Salud de la Cámara de los Comunes, 2008. Fecha: 29 de marzo de 2005. Saturación en torno al 40 %, intentos de intubación del orden de veinte minutos, acceso quirúrgico no realizado a tiempo.

Martin es piloto de aviación civil; empujó por una revisión «no para culpar, para aprender». En 2007 fundó el Clinical Human Factors Group. Un vídeo del debrief se muestra en formación desde entonces. Esto no es un cuento de *Mayday*. Es un informe y un parlamento.


## 17.2 Cómo esto no es «los médicos también yerran»

Errar es la palabra de un debrief de chivo expiatorio. Aquí tres consultores no eran júniors. El marco del tubo era su mate ahogado: hermoso, de manual, a menudo salvador. El mate corto —oxígeno por cualquier camino, incluido un cuchillo— está cerrado por uno bueno. Las enfermeras en el rol de primer oficial. El cirujano en el rol de una persona que podría haber hecho el cuello y esperó un marco en el que un cuello es legal.

Harmer no escribe «no conocían la guía». Escribe que el manejo de CICO no siguió la orientación reconocida: intentaron intubar demasiado tiempo en lugar de un camino alternativo. El conocimiento declarativo estaba ahí. El chunk «ahora no el tubo» no se asentó en el momento. Un programa de anestesia promete el chunk. El momento no lo toma si la atención está en las casillas de una solución familiar. Bilalić lo midió con ojos. Aquí lo midieron con saturación.

Martin Bromiley trajo al hospital no venganza. Trajo la prohibición de la aviación de detenerse en «no pudo preverse». Un cirujano escribió exactamente eso en una carta al marido. En aviación, después del 173, tal carta es el inicio de una investigación, no el final. La diferencia de profesiones: una ya había comprado una prótesis al coste de un suelo. La segunda en 2005 todavía estaba comprando.


## 17.3 Qué tiene derecho a robar la ingeniería, sin copiar un quirófano

No una lista de intubación. La pregunta que las enfermeras no pudieron convertir en orden: ¿cuánto llevamos en el tubo y qué pasa con el oxígeno? Es la misma pregunta que «llevamos una hora en la luz, ¿y el depósito?». En un ticket: «llevamos un sprint en Redis, ¿y el N+1?». La forma es barata. Una cultura en la que una enfermera, un programador júnior, un primer oficial la dice sin la muerte de una carrera, no.

Y más: una guía en una pared no es CRM. En Bromiley había una guía. En Portland había un procedimiento de aterrizaje de emergencia. Un procedimiento dentro de un marco fortalece el marco. Un procedimiento de cambio de marco debe tener un hueco y una voz que la sala esté obligada a oír. Si no, una prótesis es Confluence.

Contraejemplo

No hagas de Elaine un argumento «en IT también mueren». No mueren así. El precio es distinto, y eso es honestidad, no una razón para relajarse. Haz el argumento: cerrar un marco por gente experimentada con un camino corto vivo no es folclore de programadores. Documentado en una cabina y en un quirófano. Ambas veces un júnior vio el depósito y no pudo nombrarlo

pregunta. Ambas veces una prótesis apareció después. Ambas veces la prótesis no canceló la biblioteca. Hizo una negativa a cerrar un poco menos indecente.

El capítulo siguiente, sobre una fórmula que vence a un clínico, después de dos suelos suena distinto. Una regla aburrida «el oxígeno importa más que el tubo», «el depósito importa más que la luz» pierde ante una escena hasta que la escena es prohibida por fuerza de protocolo. Meehl lo dijo con una tabla. Bromiley y McBroom, con minutos. Todavía esperamos que veinte años mismos lo prohibirán. Los veinte años de un consultor no lo prohibieron.


# 18 Cuando la fórmula vence al experto

Polanyi: sabemos más de lo que podemos decir. De ahí es fácil concluir que lo no dicho siempre es más rico que una regla. Paul Meehl reunió en 1954 otra cosa: en tareas de predicción (diagnóstico, reincidencia, éxito en la escuela) un esquema estadístico sencillo a menudo no es peor que un clínico, y a menudo es mejor. Metaanálisis posteriores (Grove y colegas, 2000; Aegisdóttir y colegas, 2006) lo confirmaron en lo esencial. No en cada estudio. En la masa.

Esto no es una discusión con Klein. Es otro juego.


## 18.1 Dos juegos que pegamos

El juego de Klein: un entorno con patrones regulares y retroalimentación rápida, hay que actuar ahora. Fuego, anestesia, ajedrez, un incidente de producción a las tres de la mañana. Una biblioteca de escenas es la herramienta correcta. Una fórmula a menudo no tiene tiempo, o no tiene de qué contar.

El juego de Meehl: hay que predecir un resultado a partir de un conjunto de pistas ya reunidas: contratarán, volverá el paciente, habrá un impago. Una persona pondera «humanamente»: lo vívido, lo reciente, lo parecido a un caso de la residencia. Una fórmula pondera igual cada vez y no se cansa. Ignora lo vívido si en la tabla lo vívido no es predictor.

Kahneman y Klein en 2009 iban exactamente de esto: se puede confiar en la intuición no «en general», sino donde el mundo enseña. Un mundo de contratación a tres años vista enseña mal. Un mundo de «este stack trace» enseña mejor.


**Hecho**

Meehl, *Clinical Versus Statistical Prediction* (1954). Dawes, Faust, Meehl, *Science*, 1989. Grove, Zald, Lebow, Snitz, Nelson, *Psychological Assessment*, 2000: 136 estudios en psicología y medicina; lo mecánico en promedio alrededor de un 10 % más preciso; sustancialmente mejor que el clínico en el 33–47 % de los trabajos, el clínico sustancialmente mejor en el 6–16 %. Parece que la fórmula «deshumaniza». Los datos preguntaban por precisión. Los años de un juez en el metaanálisis no salvaron.

Tetlock sobre expertos políticos: los erizos con una gran teoría predicen peor que los zorros que sostienen varios modelos y dudan. «Veinte años en el tema» no es allí un billete. A veces es un billete a un fallo seguro de sí. Esto no es ingeniería. Es una advertencia de no llevar los años como predictor universal.


## 18.2 Dónde la ingeniería es Meehl, dónde Klein

Una estimación «¿lo logrará esta persona en seis meses?» es de Meehl, y la hacemos al estilo Klein: por una cara, por GitHub, por si se parece a nosotros en 2004. Leetcode es una mala fórmula. Una entrevista «se parece a nosotros» es un mal clínico. La discusión de la fórmula con el clínico es honesta aquí, y ambos siguen siendo débiles. Habrá un capítulo sobre contratación acerca de esto.

Una elección de base de datos para tres años es de Meehl por pretensión («predecimos la carga») y de Klein por práctica («a las tres de la mañana sé apagar esta base de datos»). Las salas confunden pretensión con práctica. Una diapositiva habla de predicción. Las manos viven en un incendio. Gana lo que puede hablar en una diapositiva, o lo que puede apagar, según quién en la sala mande más.

Un incidente a las tres de la mañana es de Klein. Una fórmula «si p95 > X, escala» aquí es residuo de una métrica. Una pausa «no es esto» está aquí en su sitio.

La arquitectura «para un crecimiento de cien veces que no existe» es un fallo de Meehl de un experto que llevó una biblioteca de incendio a un pronóstico. Vio crecimiento. Lo vio en otra empresa. Vívido. Una fórmula «tu gráfico está plano» es aburrida y más a menudo correcta.


## 18.3 Qué hace esto a las puertas

El romance de la puerta supone que dudar de una pregunta es la forma más alta de pericia. Meehl dice: a veces la forma más alta es no dudar de una regla aburrida que vence a tu escena.

«Pregunta siempre si esta es la valla correcta» se convierte en sí mismo en Einstellung. Una persona con años de oficio estropea cada marco, incluidos aquellos donde el marco funciona y hay que trepar. Las organizaciones conocen a esa gente. Dejan de llamarla cuando simplemente hay que arreglar la caja registradora. Lo llaman «no entienden la profundidad». La caja registradora no entendió.

Una fórmula también es ciega: no encontrará un sótano que no está en las pistas. El incendio de cocina de Klein habría perdido ante una fórmula «si cocina, echa agua». Así que la discusión no es «humano contra número». La discusión: qué juego es este ahora. Un error llevar una pausa de Klein a un juego de Meehl. Un error llevar una fórmula de Meehl a un sótano de Klein.

Contraejemplo

Una conclusión popular «sustituir expertos por modelos» no sigue de Meehl. Lo que sigue: en tareas de predicción con mala retroalimentación no confíes en los años más que en una tabla, si la tabla está honestamente reunida. En tareas de acción en un entorno rico no confíes en una tabla más que en una persona que se ha quemado. La ingeniería contiene ambos tipos de tarea en un mismo sprint. Pegarlos es la fuente de la mayor parte de nuestra sobreconfianza.


## 18.4 Un enlace con la respuesta barata, por adelantado

Un modelo de lenguaje no es una fórmula de Meehl. Una fórmula es transparente y estable. Un modelo es estadística de texto, no estadística de resultados de tu producción. Confundir «lo dijo el modelo» con «lo dijo un esquema

actuarial» es una escalera nueva. Un esquema actuarial sobre tus incidentes puede vencer a un experto. Un corpus de internet, no, excepto por género.

Cuando lleguemos a la respuesta barata, esto será útil. Por ahora basta: veinte años compran vista en un juego y miopía en otro. Un libro que oculta esto miente a favor de un autor con años de oficio.


## 18.5 Un modelo lineal impropio que basta

Robert Dawes estropeó por separado el romance aún más crudamente que Meehl: incluso un esquema lineal impropio —pesos iguales, signos sacados del sentido común— a menudo vence a un clínico. No porque el mundo sea lineal. Porque una persona no sostiene los pesos: lo vívido come, lo reciente come, «se parece a aquel paciente» come. La estabilidad de una regla tonta vence a la inestabilidad de una mirada lista en este juego.

A la ingeniería le encanta lo inestable. La puntuación de «complejidad de ticket» cambia con el humor del grooming. Una estimación de «riesgo de despliegue», con quién se quemó ayer. Una fórmula «si tocamos pagos, doble revisión» es aburrida y a menudo mejor que un héroe que «siente que está bien». El héroe acierta en tardes cuando la biblioteca está fresca. El jueves, tras tres incidentes, el héroe es un clínico cansado.


**Hecho**

Dawes, «The robust beauty of improper linear models in decision making», *American Psychologist*, 1979. Grove et al., 2000: el efecto no es gigante ni universal (cifras en el recuadro de arriba). Para el libro lo que importa no es un triunfo de la tabla. Lo que importa es una prohibición de llevar los años como predictor universal de un resultado.

Tetlock: los expertos erizo con una gran teoría están más seguros y son peores que los zorros. «Microservicios siempre» es un erizo. «En esta sala, un corte; en aquella, no, y puedo equivocarme» es un zorro. Los años hacen a un erizo más peligroso: la biblioteca alimenta una teoría con ejemplos. Los ejemplos son reales. La teoría sigue siendo una. La confianza crece más rápido que la precisión. Esto no es ajedrez. Es un pronóstico sin retroalimentación durante años.


# 19 Cómo se mueve la biblioteca

Si veinte años son miles de escenas en un cráneo, la profesión no se reproduce. La profesión se reproduce. Así que una biblioteca de algún modo viaja entre personas. No como lista. ¿Como qué?

Un manual responde: lecciones, misiones, una estación. Eso es la entrada. No veinte años. La pregunta de este capítulo: qué canal es siquiera capaz de llevar un chunk, no un punto de un índice.


## 19.1 No en una cabeza

Lave y Wenger escribieron sobre aprendizaje situado: la habilidad vive en la participación en una práctica, no en una transferencia de proposiciones. Un aprendiz primero hace el borde del trabajo, ve cuándo un maestro hace una mueca, y solo entonces puede decir por qué. Una comunidad de práctica sostiene escenas. Un cráneo es un participante, no un almacén.

Esto es desagradable para un romance individual de la puerta. Una puerta, si existe, también es social: un júnior tiene derecho a estropear un marco solo si la práctica lo permite. En aviación lo permite formalmente. En un equipo donde un sénior siempre tiene razón, la biblioteca de un júnior copia el cierre de un marco, no un fallo.


**Discutido**

El aprendizaje situado es fácil de convertir en eslogan «no hacen falta libros, hay que sentarse al lado». Los libros llevan lo declarativo. Al lado lleva chunks. Hacen falta ambos, en distintos momentos del día. El primer libro va exactamente de esto, solo que desde el otro lado: sin lo declarativo no entras; sin escenas no te quedas.

Hutchins en un puente: la cognición ya está distribuida. Un navegante no sostiene todo el sistema. Un ingeniero en un equipo tampoco. «Veinte años» a veces significa «veinte años en equipos que recuerdan accidentes». Una persona se va: parte de la biblioteca queda en post mortems, en código, en chistes. Parte muere. La documentación intenta congelar un chunk y más a menudo congela residuo: una respuesta sin pregunta.


## 19.2 La revisión como único canal barato

Programar en pareja es caro y raro. Unas prácticas «mírame un día» son raras. Lo que ocurre cada día en un equipo vivo es la revisión de código.

Una buena revisión no es estilo ni cobertura de una lista. Es una muestra de un chunk: «aquí abriste una transacción a través de HTTP, así huele eso». Huele es una palabra de la biblioteca.

No se puede desplegar del todo en una regla. Puedes mostrar un lugar y un resultado. Si un revisor solo pone «nit: renombra», el canal está vacío. Si un revisor escribe una novela, el canal se atasca con declarativo que no se asentará.

Un júnior copia no lo escrito en un comentario, sino aquello a lo que miran. Si miran prefijos húngaros, viajará una caricatura. Si miran límites de transacción, viajará un chunk. La atención de un revisor programa la biblioteca de un equipo más fuerte que una guía.

Al margen

Así que «la IA escribirá la revisión» es una amenaza separada al canal, no solo a la velocidad. Un modelo mira lo que un corpus cuenta como revisión: estilo, tests, CWE conocidos. Mira mal «esto huele a aquel incidente de 2021 que no está en el repositorio». Si la revisión se vuelve barata y de corpus, el canal de chunks se estrechará a un canal de reglas residuales.


## 19.3 Un post mortem como transferencia de una escena

Un buen debrief de incidente mete en una biblioteca compartida una ligadura: un síntoma, un marco falso que todos aceptaron, qué rompió una expectativa, qué hicieron. Un mal debrief mete un culpable y una regla «ya no hacemos eso». Una regla es residuo en embrión. Una escena es un chunk.

Un post mortem sin culpas (Dekker, cultura safety-II) intenta guardar una escena, no una caza. Él mismo puede ser un ritual: todos dicen «factores sistémicos», nadie cambia un gráfico. Un ritual no transfiere un chunk. Transfiere solo si el siguiente síntoma parecido se enciende de otro modo. Una comprobación de transferencia no es un documento. Una comprobación es la siguiente sala con Redis.


## 19.4 Por qué un programa de estudios todavía no está vacío

Lo declarativo hace falta para que un chunk tenga dónde asentarse. Una persona que no sabe qué es una transacción no verá el chunk «una transacción a través de HTTP». Seis meses compran anclas. Veinte años cuelgan escenas de las anclas.

De ahí una respuesta honesta a la pregunta original del libro. ¿Qué no se puede poner en un índice? Escenas. ¿Qué se puede? Anclas y una invitación a una práctica donde yacen escenas. Un manual que promete escenas sin práctica miente. Una práctica que promete escenas sin anclas también miente: un júnior mira y no ve a qué mirar.

Una biblioteca se mueve no como archivo. Como participación más anclas más un derecho a preguntar «qué más podría ser esto» y no morir socialmente. Las organizaciones reparan las dos primeras más de buena gana que la tercera. La tercera es la condición bajo la cual un fallo llega siquiera a decirse. Sin ella solo viajan aciertos: escaleras rápidas.


## 19.5 Un pasillo que cerraron antes que el modelo

El trabajo remoto y el chat comieron un canal barato antes de que un modelo comiera lo pequeño. El borde del trabajo de Lave: un aprendiz ve cuándo un maestro hace una mueca ante una carta. Una mueca no se ve en Slack: un maestro

escribirá un nitpick o callará. El silencio en chat no enseña. El silencio en una sala enseñaba con un cuerpo: una pausa, una mirada a una costura, «no entres aquí» sin palabras.

Los bootcamps y los «seis meses» prometen entrada. Entrada sin comunidad de práctica son anclas sin gancho. Una persona puede hacer un servicio y no puede ver cuándo un servicio da vergüenza. Una empresa la toma y espera que la revisión lleve el resto. La revisión en un pull request es más pobre que un hombro. Más pobre no significa inútil. Significa: un canal que ya era estrecho se volvió todavía más estrecho antes de la respuesta barata. El modelo se sentó en un cable ya fino.

Los chistes de equipo son un portador infravalorado de un chunk. «Esto es como aquel gateway de pagos el viernes». Un chiste sostiene una escena. Una wiki sostiene una respuesta. Un júnior que no está en el Slack de 2019 no recibe el chiste. Recibe onboarding y una guía. Una guía es residuo en embrión, aunque hoy esté viva: en un año describirá un sistema que no está ahí. Un chiste morirá con la gente si no se puso en un debrief.


## 19.6 Qué contar como éxito de un traslado

No «un júnior cita a Klein». Éxito: en la siguiente sala con un síntoma parecido, un júnior mismo hace una mueca antes de Redis. Una mueca: un chunk se asentó. Una cita: lo declarativo se asentó. Las organizaciones miden lo segundo, porque se ve en comentarios de revisión. Lo primero se ve solo en un incidente que no ocurrió, u ocurrió de otro modo. Una métrica otra vez se come una meta.


# Parte III. Programas sin programador


# 20 La respuesta que sobrevivió a la pregunta

Hubo un problema.

Se inventó una solución para él. La solución funcionó. Se lo contaron a un vecino. El vecino lo convirtió en regla. La regla entró en una lista de comprobación. La lista se convirtió en mejor práctica. La mejor práctica se convirtió en moral: así lo hacen los buenos equipos, si no, no eres serio.

El problema original se desvaneció, cambió o resultó ser local. La regla quedó. La pregunta a la que era respuesta, nadie la recuerda. En revisión dicen la regla en tono de ley de la naturaleza.

Esto no es «intuición experta» ni un fallo sobre un prototipo. Es otra máquina: una cultura que guarda respuestas mejor que preguntas. Si llamamos a ambas programación inconsciente, pegamos otra vez. No lo hagas. Aquí lo que programa no es la percepción, sino una memoria institucional sin llave.

Chesterton ya advirtió: antes de derribar una valla, aprende por qué la pusieron. Este capítulo va de casos donde lo que se ha convertido en moral vale la pena desarmarlo, y de casos donde «no veo el sentido» significa solo que no ves a Vasya, que estaba de guardia los jueves.


## 20.1 Cómo una respuesta se desengancha de una pregunta

El desenganche casi siempre parece razonable en cada paso.

Paso 1. El dolor es local y quema. Ayer producción cayó por una migración manual.

Paso 2. La regla es estrecha. «Migraciones solo mediante una herramienta, en horas de trabajo, en pareja».

Paso 3. La regla se generaliza para no depender de la memoria de un equipo. «Sin cambios de esquema sin un RFC».

Paso 4. Un RFC se convierte en prueba de adultez. Equipos que no tuvieron ese accidente adoptan el RFC, porque así se ve la madurez.

Paso 5. La gente nueva no atrapa el accidente. Atrapa el RFC. La pregunta «¿qué accidente cierra esto?» suena a falta de respeto.

Paso 6. Las condiciones cambiaron: las migraciones ahora son pequeñas, la herramienta misma puede revertir, el accidente iba de otra cosa. El RFC está vivo. Ya vive como filtro de personas: quien discute no es de los nuestros.

Sin villano. Cada paso reduce dolor local o incertidumbre. La suma de pasos crea una regla sin pregunta.


## 20.2 Nombres que perdieron la semántica

Charles Simonyi inventó la notación húngara no para que una variable gritara dwFoo. En la

lógica original un prefijo llevaba el significado de una cantidad: esto es un conteo de bytes, esto es un índice, esto es una cadena «sucia». Un compilador no atrapaba el significado, un nombre sí. Joel Spolsky llamó después a esto Apps Hungarian: el código equivocado se ve equivocado.

Luego alguien leyó la palabra type de Simonyi y oyó type en el sentido del compilador. Apareció Systems Hungarian: dw porque double word. Cuando los lenguajes se volvieron más estrictos y un IDE

empezó a sugerir el tipo mismo, Systems Hungarian se convirtió en ruido. Una revuelta contra el ruido ejecutó también la versión semántica. Las guías de .NET escribieron «no uses notación húngara», sin explicar mucho cuál. La alegría fue compartida.


**Hecho**

El texto original de Simonyi va del tipo como conjunto de operaciones con sentido, no como almacenamiento. La historia de la sustitución está bien desarmada en Spolsky, «Making Wrong Code Look Wrong» (2005), y en Eric Lippert. Esto es residuo casi de laboratorio: la pregunta «cómo hacer visible una semántica que un tipo no lleva» murió, ejecutaron una respuesta a otra pregunta: «cómo duplicar el almacenamiento en un nombre».

La moral no es «la notación húngara es buena». La moral: cuando te rebelas contra una regla, comprueba contra cuál de las dos te rebelas. A menudo en un nombre viven la respuesta original y su caricatura. Demuelen la caricatura junto con la respuesta. Luego durante diez años inventan lo mismo en tipos: UntaintedString, ids opacos, unidades de medida en un sistema de tipos. La

pregunta volvió. El nombre es nuevo. La gente que recuerda la caricatura se resiste, porque «ya pasamos por esto».


## 20.3 Húngara que todavía respiraba

En un servicio bancario Java 8 las variables todavía se llamaban strCustNm, intAmt. La guía de la empresa

ya prohibía Systems Hungarian. Un revisor puso un nit. El autor del diff renombró a

customerName, y perdió la única marca de que strCustNm en este archivo significaba «el nombre como lo ve un

informe regulatorio, con truncamiento», y cerca legalName era de KYC y distinto.

Simonyi todavía vivía en una caricatura. La ejecución de la caricatura ejecutó el significado.

Al principio me alegré de estos comentarios: el ruido se va. Luego atrapé un bug donde un nombre «limpiado» entró en un informe sin truncamiento. El ruido sostenía una pregunta. Un nombre correcto sin pregunta es una

escalera de gusto. Chesterton está del lado del prefijo feo hasta que la pregunta se escriba de otro modo: un tipo ReportName, un comentario, un test de longitud. Derribar el prefijo después de eso es una puerta.

Derribarlo por una guía de .NET es un jueves, solo que con otro Vasya.


## 20.4 Una bandera que sobrevivió a una función

1 de agosto de 2012. Knight Capital, router SMARS, los primeros cuarenta y cinco minutos tras la apertura del mercado. Más de cuatro millones de órdenes hijas en lugar de 212 de clientes. Una pérdida de más de 460 millones de dólares. Esto no es una parábola. Es una orden de la SEC.

Power Peg era una función vieja: construir agresivamente una posición. La apagaron hacia 2003. No borraron el código. En 2005 un contador de acciones ejecutadas de una orden madre se movió a otra parte de la cadena: el código muerto se volvió también ciego. En 2012, para el NYSE Retail Liquidity Program, decidieron dar la misma bandera que en su día encendía Power Peg a una función nueva y borrar la vieja. Copiaron el código nuevo en siete servidores de ocho. En el octavo un técnico no copió. No hubo segunda persona en el despliegue. Una bandera «sí» en el octavo servidor despertó Power Peg sin contador. Siete servidores funcionaron. Uno cantó. Luego, en pánico, quitaron el código que funcionaba de los siete, y hubo más cantantes, hasta que lo detuvieron a mano. Un interruptor de emergencia no vivía en el procedimiento.


**Hecho**

SEC, Administrative Proceeding File No. 3-15570, 16 de octubre de 2013, Release 34-70694. 45 minutos, más de 4 millones de órdenes sobre 212 madres, más de 397 millones de acciones, una pérdida de más de 460 millones de dólares, una multa de 12 millones bajo la regla de acceso al mercado. Power Peg discontinuada años antes, el código quedó invocable. La bandera se reutilizó. Uno de ocho servidores sin el código nuevo. La cantidad acumulada había salido de SMARS antes. Esto es residuo en un binario más despliegue como forma sin segunda mirada.

Chesterton aquí está del lado de «no borres hasta saber». Knight sabía y quería borrar. No borró en un servidor. El residuo no siempre es «olvidaron la pregunta». A veces recordaban la pregunta, y una respuesta muerta sigue en la memoria del proceso, y una respuesta nueva se sentó en el mismo interruptor. Una puerta habría sido: una bandera nueva, no un traslado de significado a un bit viejo; un despliegue que no puedes hacer en siete de ocho en silencio. La escalera es una copia manual. El octavo servidor es el jueves de Vasya, solo que Vasya es un bit en una configuración, y Vasya opera un mercado.


## 20.5 GOTO dañino y GOTO útil

Dijkstra escribió en 1968 una carta corta: los saltos incondicionales hacen los programas ilegibles como estructura. La pregunta iba del flujo de control en lenguajes donde GOTO es una manera de montar un lío.

La respuesta sobrevivió a la pregunta y se convirtió en tabú. «No tenemos GOTO» se dice con satisfacción moral en lenguajes donde de todos modos no hay ninguno, y en situaciones donde una salida

temprana, una máquina de estados o una limpieza de errores se lee más clara que una pirámide de banderas. El tabú ya no responde al lío de 1968. Responde a un deseo de ser una persona que ha leído a Dijkstra.

Chesterton aquí estaría del lado: primero entiende qué lío quiso decir Dijkstra. Luego decide si está en este archivo. A veces está. A veces el archivo ya es un árbol, y el tabú se planta cruzado y te obliga a escribir peor.


## 20.6 El mismo patrón, no un catálogo

Más adelante puede ser rápido, sin una tercera húngara.

DRY respondió a «arreglamos lo mismo en seis sitios y olvidamos el séptimo». La respuesta se convirtió en prohibición de duplicar incluso donde dos trozos parecidos todavía no han demostrado que son uno, y una generalidad prematura los atará para siempre. Una regla útil. Como moral, temprana.

Ochenta por ciento de cobertura respondió a «no tenemos tests». Se convirtió en meta. Tests que no atrapan nada están verdes. La pregunta iba de riesgo. La respuesta se volvió sobre un número.

«Sin comentarios, el código debería autodocumentarse» respondió a comentarios mentirosos de 1998 que divergían del código. Se convirtió en prohibición de explicar por qué, cuando el qué ya se ve. El por qué es exactamente la pregunta que el residuo mata. Un comentario «no tocar, Vasya» es peor que restaurar una pregunta. Un comentario «aquí hay una race con un callback de pago, el orden importa» es la pregunta escrita junto a la respuesta. Un tabú no distingue.

Contraseñas, un corte «como lo tienen ellos», un tablero en la puerta: el mismo desenganche, pero ya con otras máquinas cerca: una lista, una diapositiva de prestigio, una señal. Tendrán capítulos separados. Aquí basta el patrón.

Me detengo. Un catálogo mismo se convertiría en residuo: «aquí hay una lista de reglas malas». No hay lista. Hay un patrón de desenganche. Un lector terminará él mismo un ejemplo nuevo en una semana, si empieza a preguntar en revisión por un accidente.


## 20.7 Un método, no una moral

Cuando encuentras una regla con alta temperatura moral y bajo argumento, dos movimientos son útiles, y son opuestos en temperamento.

El movimiento de Chesterton: restaura la pregunta. Quién la puso. Qué dolor. Si el dolor está vivo. No demuelas desde «no veo».

El movimiento de la puerta: incluso una pregunta restaurada puede no ser la pregunta ahora. Restaurar no te obliga a guardar la respuesta. Te obliga a no confundir una caricatura con un original y a no confundir gusto con un debrief.

Si una regla ha sobrevivido a una pregunta, no es automáticamente falsa. Es automáticamente sospechosa. La sospecha no es demolición. Es permiso para preguntar en voz alta en revisión: «¿qué accidente cierra esto?». Si nadie recuerda un accidente y nadie puede imaginar uno en las condiciones actuales, tienes en las manos el jueves de Vasya.

Esto ya no va de cómo un experto ve un tablero. Va de cómo el tablero de una organización lo dibujan reglas cuyos autores han muerto, renunciado u olvidado qué querían decir. El capítulo siguiente va de un caso donde una regla también es medible, y entonces no solo vive. Empieza a escribir una obra.


# 21 Una valla: contraseñas

El residuo hasta ahora fue una dispersión. Una dispersión convence rápido y mal: un lector asiente y no ve cómo una respuesta se desengancha año tras año, hasta que el autor de la respuesta viene a decir «me equivoqué», y las pantallas todavía exigen P@ssw0rd. Este capítulo es una historia. En ella se ven todas las

máquinas a la vez: una pregunta olvidada, una métrica de cumplimiento, una explicación posterior, el precio social de una puerta.


## 21.1 Cuál era la pregunta

A principios de los 2000 las instituciones no tenían una gran ciencia pública de cómo la gente elige en realidad secretos. Había ansiedad: las computadoras adivinan más rápido, la gente elige password. Necesitaban un documento

que pudieras poner en una estantería y decir a un auditor: seguimos NIST.

Bill Burr, un mando intermedio, escribió el Apéndice A de SP 800-63. Complejidad: letras, dígitos, símbolos. Rotación. Un texto corto viajó por guías federales, universidades, corporaciones. La pregunta que respondió era más o menos: «cómo hacer una contraseña menos adivinable mediante una regla de composición, sin datos sobre contraseñas reales». No le dieron datos. Después dijo: pidió mirar secretos reales de una red: «se horrorizaron de que siquiera lo pidiera».


**Hecho**

La historia de Burr: entrevista en *Wall Street Journal*, 2017, «Much of what I did I now regret». La reversión oficial: NIST SP 800-63-3, 2017, Paul Grassi y coautores: no imponer composición, no rotar sin compromiso, importan más la longitud y una lista negra de robadas. Esto no es un blog. Es un cambio de un documento federal.

La pregunta de 2003 era estrecha y honesta en su pobreza: sin datos, hay miedo, hace falta un texto. La respuesta —composición y rotación— parecía ingeniería de un secreto. Se convirtió en moral.


## 21.2 Qué hizo la respuesta a la gente

La gente no empezó a elegir buenos secretos. Empezó a satisfacer la regla con movimientos mínimos:

Password1, Password2, P@ssw0rd, una estación más un año, un signo de exclamación al final. Un

atacante que conoce la regla conoce también los movimientos mínimos. La rotación enseñó a escribir un secreto en una pegatina e incrementar un dígito. Una pegatina está más cerca de un atacante que una frase larga que no tienes que cambiar.

Es decir, la respuesta estropeó lo que se suponía que medía. Esto ya es el capítulo sobre métricas, solo que la métrica aquí es «cumplimiento de la política», no «resistencia a la fuerza bruta». Un auditor ve marcas. La fuerza bruta ve un patrón de marcas.

Chesterton en este punto todavía está del lado de la valla: en 2003 hubo una pregunta, hubo miedo, el texto no fue por malicia. Derribarla en 2004 desde «es incómodo» habría sido vandalismo. Derribarla en 2018, habiendo aprendido la pregunta y viendo que la respuesta se la come, no es vandalismo. Eso es una puerta.


## 21.3 El autor vino. El sistema no se fue

2017. NIST reescribe. Burr se arrepiente públicamente. Grassi dice: empezamos de cero. Parte de la

industria escucha. Parte de las pantallas, no.

Por qué no es más interesante que el arrepentimiento.

El cumplimiento no lee una entrevista. Lee una lista una vez copiada del Apéndice A y cosida en SOC, en PCI, en AD interno. Cambiar una lista es un proyecto separado: abogados, auditores, «¿y si preguntan por qué debilitamos?». Debilitamos es una palabra de un marco. Marco: complejidad = fuerza. Puerta: complejidad de composición = un patrón predecible. Para caminar a lo largo, hay que renombrar «debilitamos» a «dejamos de ayudar a un atacante». El renombramiento es legalmente caro.

Los vendedores de pantallas de inicio de sesión venden «política empresarial de contraseñas». La política es un producto. A un producto no le gusta desvanecerse cuando NIST cambió de opinión.

La gente dentro de empresas que lee 800-63-3 oye: «demuestra que no somos irresponsables». Irresponsabilidad no es leer el nuevo NIST. Responsabilidad en su ritual es guardar el viejo. El intérprete de una organización está contento: somos estrictos. La estrictura aquí es residuo.


## 21.4 Qué muestra esta historia

No un villano. Burr no es un villano. Un auditor no es un villano. Una persona que escribe P@ssw0rd1! es

racional dentro de una regla.

Ves la velocidad del desenganche: de una pregunta estrecha y pobre a una moral mundial, menos de quince años. El camino de vuelta es más lento. El autor de una respuesta es impotente ante una lista.

Ves el pegado de máquinas. Residuo (una regla sin pregunta). Una métrica (una marca). Una explicación posterior («así es más seguro»: una teoría que los datos refutaron, pero socialmente apta). Una palabra («debilitar la política»). Aquí no hay fallo de Klein. Una pantalla de contraseña no «siente». Exige.

Ves el precio de una puerta: una persona que en 2018 propone quitar la rotación discute con una moral, no con criptografía. Pueden llamarla poco seria. La poca seriedad es un impuesto social sobre una pregunta restaurada.


## 21.5 Waterfall cerca, en breve, el mismo patrón

Winston Royce en 1970, *Managing the Development of Large Software Systems*, dibujó una secuencia lineal: requisitos, análisis, diseño, código, test, operaciones. Inmediatamente bajo el

dibujo escribió que la implementación descrita es arriesgada e invita al fracaso. Propuso hacer una pasada dos veces, iteraciones, bucles, no creer que un documento arriba congeló lo de abajo. La palabra waterfall no vivía en el trabajo como marca. Más tarde el diagrama que él nombró peligroso lo nombraron su método e hicieron una moral de grandes contratos. Compraron el dibujo. El pie «no lo hagas así» no viajó.

Esto no es «contraseñas». Es el mismo desenganche: un dibujo cómodo sobrevivió al pie «no lo hagas así». La industria compró el dibujo. El autor es impotente de otro modo que Burr: el texto quedó, el marco se fue.

No despliego una segunda historia completa. Basta que el residuo puede ejecutar incluso una advertencia, si la advertencia está junto a una imagen cómoda.


## 21.6 Qué después de una valla

Ya no hace falta un catálogo para creer el mecanismo. Hace falta un hábito de tomar un ritual vivo de tu equipo y preguntar: qué documento citó en su día, si ese documento está vivo, si el autor ha venido a decir «me arrepiento». Si ha venido, estás en 2018 en una pantalla de contraseña. La escalera se llama cumplimiento. La puerta se llama leer.


## 21.7 Cómo una lista se multiplica sin autor

PCI, SOC 2, AD interno, un vendedor de SSO: cada capa copia «complejidad de contraseña», sin copiar NIST como texto que puede cambiar. Una copia no tiene suscriptor de actualizaciones. Una copia tiene un auditor que comprueba contra la copia. La comprobación está verde. El NIST vivo está rojo respecto a la copia. Lo verde gana.

Un abogado en este bucle no es un villano. Un abogado responde a la pregunta «cómo no nos castigan». La pregunta está viva. La respuesta es no apartarse de lo que pasó en la última auditoría. El pasado es residuo por oficio. Una persona que trae 800-63-3 ofrece a un abogado un riesgo nuevo sin una plantilla nueva de defensa. Un riesgo sin plantilla es más caro que un daño viejo ya «aceptado». Así que una institución racionalmente sostiene el daño.

Salas bancarias donde vi esto pueden discutir «passkeys» durante dos años mientras una pantalla exige ocho caracteres y un dígito. La discusión es una señal de modernidad. La pantalla es cumplimiento. Señal y pantalla no están obligadas a encontrarse. Un encuentro sería un proyecto. Un proyecto pierde ante un trimestre que no tiene campo «derribar un jueves».


# 22 Una segunda valla: córtalo como lo hicieron ellos

Después de las contraseñas hace falta una segunda historia larga, o el residuo quedará «sobre cumplimiento». Esta va de moda. La moda da más vergüenza que el cumplimiento: un auditor no la sostiene. Una diapositiva «así lo hacen los serios» la sostiene. Los serios en su día respondieron a su propia pregunta. La diapositiva se fue sin la pregunta.


## 22.1 Cuál era la pregunta de Netflix

La historia pública de principios de los 2010: muchos equipos, carga de streaming, el precio de una release compartida, un «equipo de dos pizzas», libertad para desplegar, resiliencia ante la caída de la pieza de otro. La pregunta iba de su comunicación y su fallo. La respuesta: servicios, una plataforma de caos, una cultura «tú despliegas, tú estás de guardia». Parte de la respuesta es técnica. Parte es un organigrama que mostraron honestamente.

Un blog se comió la técnica y escupió un sustantivo. «Microservicios» se convirtió en moral de escala para empresas que no tenían ni esa carga, ni esa cultura de guardias, ni esa plataforma. El sustantivo contenía un verbo: corta. Cortar es parecer Netflix. Parecer es la señal de Spence, solo que para arquitectura.


**Discutido**

No afirmo que Netflix sea «culpable». Respondieron a su pregunta y contaron. El contar en otra sala se convirtió en un programa sin anclas. La sala que compró el sustantivo sin comprar guardias es culpable. Esto no es nuevo: así viajan todos los informes exitosos. Un informe exitoso es un mal portador de una escena. Recorta cicatrices sin las cuales un chunk no se asienta.


## 22.2 Qué hizo la respuesta a gente que no tenía esa pregunta

Un equipo de ocho personas en un producto con gráfico plano corta cinco repositorios, porque así se ve un contexto acotado. El contexto acotado de Evans iba de lenguaje e invariantes. Se fue como «un despliegue separado». Un despliegue separado compró: fronteras de red donde antes había un stack; transacciones donde antes había una fila; guardias donde antes había un log en un archivo. El dolor se volvió regular. El dolor regular construyó una biblioteca «cómo arreglar lo distribuido». La biblioteca justificó el corte: sabemos apagar esto, así que así debe ser. Un círculo.

Chesterton al inicio podría estar por la valla: «por qué cortar» es una pregunta honesta si cortar es caro. Tras dos años un corte caro ya se alza como suelo. Derribarlo es un segundo

proyecto. El residuo se defiende por el coste de su tratamiento. Una pantalla de contraseña se defiende por el miedo de un auditor. Los microservicios, por miedo a «volver a un monolito», una palabra maleta que contiene una moral, no una estructura.


## 22.3 Un monolito como contramoda, el mismo patrón

Luego vino una contramoda: «somos un monolito otra vez, valió la pena». A veces una pregunta viva: demasiado caro cortar. A veces una moral nueva. Una persona que en 2016 cortó «como Netflix», en 2023 pega «como DHH» y otra vez no restaura su gráfico. Un péndulo de residuos. Una puerta habría sido aburrida: cuál es nuestra comunicación, cuál es el precio de una release, qué fallo soportamos. Lo aburrido señala mal. Un péndulo señala: estamos en la conversación.

Conway aquí no es una bandera. Explica por qué un péndulo oscila en absoluto: cambiaron un organigrama bajo la moda, el sistema alcanzó al organigrama, el dolor justificó el organigrama, una diapositiva lo fijó. Conway inverso —«cortar equipos según un sistema deseado»— se convirtió él mismo en diapositiva. El sistema deseado a menudo es «como lo tienen ellos».


## 22.4 Qué muestra esta historia que las contraseñas no

En las contraseñas hubo un autor que vino y dijo «me arrepiento». Los microservicios no tienen autor. Hay un coro de blogs. Un coro no se arrepiente. Un coro escribe el siguiente post.

En las contraseñas el residuo lo sostenía una institución de auditoría. Aquí, una institución de prestigio. El prestigio no se puede reescribir con un documento NIST. Puedes dejar de copiar una diapositiva. Una sala no puede dejar sola: una señal «no somos como los serios». Coordinación sin centro, como en la contratación.

En las contraseñas una respuesta estropeó un secreto. Aquí una respuesta construyó complejidad real que luego alimenta pericia real. La pericia es honesta y está atada a dolor autoinfligido. Veinte años de tal dolor compran vista en lo distribuido. La vista no demuestra que el dolor hiciera falta. Meehl: un clínico que trata bien una complicación de su propia operación.


## 22.5 Un enlace con las palabras y con leer

El sustantivo «microservicio» en un ticket es XY al nivel de una épica. Leer tal repositorio es leer un organigrama, no un dominio. Un sénior que ve esto discute no con Kubernetes. Discute con que la pregunta «cómo desplegar independientemente» sustituyó a la pregunta «qué invariante no podemos desgarrar». La sustitución pudo estar viva. Entonces no hay nada que discutir, hay que estar de guardia honestamente. La sustitución pudo ser una diapositiva. Entonces Kubernetes es Redis sobre N+1, solo que un año más caro.

No propongo una prohibición de cortar. Una prohibición es el primer libro, otro género, otro lector. Aquí basta: así se desengancha una respuesta cuando no hay auditor y hay un blog. Si en tu sala cortan, restaura de quién es el blog en el ticket y si tienes su pregunta. Si está viva, trepa. Si no, estás en 2018, solo que sin Burr, que podría haberse disculpado.


# 23 La entrevista como industria

Contratar es un lugar donde el juego de Meehl finge ser el de Klein. Hay que predecir si una persona será útil dentro de un año. Lo hacen como si comprobaran si apaga un incendio en una pizarra en cuarenta minutos.

La pregunta original fue en su día honesta en tiendas estrechas: ¿puede una persona pensar algoritmos en una pizarra, porque el trabajo es pensar algoritmos en una pizarra? La pregunta del mercado se volvió otra: ¿puede vivir en el servicio de otro, no romper producción, ponerse de acuerdo, soportar el aburrimiento? El proxy quedó. Se convirtió en industria: plataformas, libros, «grind», coaches, tareas con suscripción. Empresas a las que el proxy no responde lo usan porque así lo hacen los serios, y porque la seriedad hay que señalarla.


## 23.1 Una señal, no una medición

Michael Spence describió la educación como señal: un diploma no necesariamente enseña el trabajo, cuesta mucho a quien «no puede con ello» y, por tanto, distingue. Leetcode en parte es lo mismo. No mide el trabajo. Mide la disposición a pagar meses de vida por la entrada. La disposición se correlaciona con algo (edad, salud, ausencia de un segundo empleo, un código cultural «amamos los acertijos»), no necesariamente con lo escrito en una vacante.

Así que una puerta «demos una semana de prueba en lugar de grafos» golpea no solo el coste de una semana. Golpea una señal. Una semana de prueba no señala «somos como Google en 2010». Una pizarra señala. Incluso cuando Google ya no es eso y él mismo cambió el proceso, la industria sostiene la imagen.


**Discutido**

Spence va de educación, no de algoritmos. Traslado: un proxy caro de pasar vive como filtro independientemente de su validez para el trabajo. La validez es una pregunta de Meehl, y rara vez la cuentan honestamente: no hay tabla «quien pasó la pizarra → quien no quemó producción». Hay una sensación de sala. Una sensación de sala es el clínico de Meehl.


## 23.2 Por qué todos están de acuerdo y nada cambia

En un pasillo los séniors dicen: «leetcode predice débilmente». La semana siguiente ponen leetcode. Esto no es hipocresía en sentido pequeño. Es residuo más coordinación.

Hay que cambiar un proxy de golpe, o contratas a «los que los serios no tomaron», y eso también es una señal, solo que vergonzosa. Coordinación sin centro. NIST al menos reescribe un documento. Contratar no tiene NIST. Hay copia de prestigio.

RR. HH. escala lo estandarizado. Una semana de prueba exige gusto, un mentor, acceso a datos de producción. Una pizarra escala a veinte países y entrevistadores externalizados. Una métrica «cerramos una vacante» se pone verde con una pizarra. Una métrica «la persona es útil dentro de un año» llega tarde y sin grupo de control.

Un candidato se prepara para una valla, no para el trabajo. Un manual de seis meses se ve forzado a poner Java no solo porque así está construido el mundo, sino porque así está construida la valla. El autor del manual lo sabe. Una puerta sería: contratar depurando juntos el bug de otro. La puerta es cara para una empresa que cuenta entrevistadores. La escalera es un curso de grafos.


## 23.3 Cuarenta minutos desde el otro lado de la pizarra

Puse un grafo en una entrevista a una persona que después, en una semana de prueba que sí le dieron, encontró una fuga en nuestro cliente HTTP en una hora. En la pizarra se enredó en la complejidad. En un repositorio leía. La pizarra dijo «débil». La semana dijo «de los nuestros». Tomamos por la semana y nos avergonzó contarlo a un equipo vecino: parecía que habíamos bajado el listón. No había nada que conceder: los requisitos estaban copiados de la contratación de Google hacia 2010. La imagen es más cara que una fuga.

Lo contrario también fue. Una persona desplegó brillantemente un árbol en una pizarra y en la primera semana no pudo leer un procedimiento almacenado sin pánico: tablero aleatorio de Chase, chunks equivocados. El intérprete de la entrevista escribió «un ingeniero fuerte». Producción escribió guardias. La fórmula de Meehl aquí habría sido pobre, pero más honesta: una tabla «pasó medium → no quemó el viernes» no se contó. Se contó una cara.


## 23.4 Qué hace esto a una biblioteca

La gente que entró por grind tiene una biblioteca de tareas de pizarra. No es una biblioteca cero. Se cruza mal con escenas «lento después de una cosita en un bucle». Los primeros meses de trabajo son un reentrenamiento de la atención. Una empresa paga el reentrenamiento y al mismo tiempo exige el mismo grind al siguiente, porque si no, la señal.

Un sénior que pone una pizarra a veces comprueba honestamente «puede una persona no entrar en pánico ante lo desconocido». A veces comprueba «se parece a mí a los veintidós». Lo segundo no se dice. El intérprete escribe lo primero.

La pausa de un candidato «por qué esta tarea» en una entrevista se castiga. Es exactamente la sensación de una pregunta equivocada. En esta sala es socialmente legal solo para quien ya está dentro. Desde fuera: incompetencia. Una organización que castiga dudar de un marco a la entrada no debería sorprenderse de que dentro tampoco haya nadie que dude.


## 23.5 Trabajo de prueba y por qué hay poco

La investigación de selección (la línea de Schmidt y Hunter, salvedades posteriores de Sackett y otros) dice desde hace mucho lo aburrido: muestras de trabajo y tests cercanos a la tarea predicen mejor que una charla no estructurada. La industria lee esto y pone una pizarra. Una pizarra está más cerca de una charla con prestigio que de una muestra. Una muestra es «aquí hay un bug en nuestro servicio, una hora, puedes preguntar». Una hora exige un servicio que puedas mostrar a un extraño, un mentor que no esté vendiendo una épica y una disposición a ver que uno fuerte en pizarra es ciego en tu sedimento.

La ceguera en sedimento es exactamente lo que el capítulo sobre leer llama la profesión. Una entrevista que no comprueba leer comprueba escribir en un tablero aleatorio. Un tablero aleatorio es el control de Chase. Lo sabemos y lo ignoramos, porque una muestra no señala.

Una entrevista estructurada es mejor que un libre «hablemos de cultura». Mejor no significa sobre el trabajo. Significa: menos clínico en la sala, un poco más de fórmula. Una fórmula sobre pistas pobres sigue siendo fórmula. Leetcode medium como pista es pobre. Establemente pobre. Dawes podría decir: la estabilidad pobre a veces vence a un clínico vívido. A veces. No es licencia para sostener una valla.


# 24 Una pausa sin hueco

Incluso si un fallo se disparó en un cráneo, incluso si una persona es capaz de no cerrar un marco, las organizaciones a menudo no tienen dónde ponerlo. Un calendario ya está cortado. Un standup ya espera un estado. Una estimación ya está en un ticket. «Espera» no tiene campo en un formulario.

Este no es el mismo capítulo que las métricas. Una métrica escribe qué hacer. Aquí va de cuándo no puedes no hacer. El tiempo es un programador separado de la conducta.


## 24.1 El standup como máquina de cerrar

El standup respondió a la pregunta «no mostramos una jugada durante medio año». Un ritual corto de visibilidad. En muchos sitios la pregunta murió: una jugada se ve en tickets, en previews, en chat. El ritual vive como pase de lista. Un pase de lista exige ayer/hoy/bloqueos. No exige «el marco da vergüenza». No hay tercera columna.

Una persona que por la noche sintió que Redis no es, por la mañana debe decir «ayer empecé una caché, hoy la termino». El lenguaje de un hueco se come una pausa. Para decir una pausa hay que romper el género: «no sé si ayer empecé la tarea correcta». Eso suena a fracaso de ayer. Al género no le gusta el fracaso de ayer. Al género le gusta el progreso de una escalera.


## 24.2 Una estimación como promesa de un marco

Los story points estiman una escalera. No puedes estimar «caminar a lo largo»: no se sabe cuánto a lo largo, y a lo largo no se dibuja en un burndown. Así que dudar de una pregunta hay que decirlo antes de una estimación. Después de una estimación roba puntos. El robo de puntos es una categoría moral de una sala.

Consecuencia: una puerta es legal en los primeros diez minutos de un ticket e ilegal después del grooming. El grooming es una ceremonia en la que un marco se vierte en hormigón. Un buen grooming podría ser un lugar de «qué X es este, no Y». A menudo es un lugar donde Y ya está en el título, y discuten tamaños de Y.


## 24.3 Un sprint como negativa a la incubación

La psicología del insight conoce desde hace mucho algo aburrido: a veces hay que apartarse. Wallas lo llamó incubación; los debates sobre si va más allá de la atención en reposo no están cerrados. En la práctica: una persona a la que no se le da una noche sin ticket reensambla más raramente una escena. No porque una noche sea mágica. Porque el Einstellung se sostiene mientras la mirada está en las mismas casillas.

Un sprint promete foco. El foco es bueno para una escalera. Para un cambio de marco hace falta un intervalo en el que un mate familiar no sea alimentado con atención. Un calendario lleno de reuniones sobre la misma escalera mata el intervalo. «Sin tiempo para pensar» no es una metáfora de pereza. Es una descripción de huecos.


## 24.4 Always-on y la respuesta barata por adelantado

Chat, un pager, un modelo que responde de inmediato. Una pausa parece inactividad. La inactividad en una cultura de velocidad es culpa. La culpa cierra un marco: mejor una escalera equivocada hoy que una pregunta correcta mañana. Especialmente si mañana es la guardia de otro.

Cuando una respuesta se vuelve barata, la presión sobre una pausa crecerá, no caerá. «Para qué esperar, aquí hay un candidato». El candidato está completo. La completitud imita el final del pensamiento. Un hueco «para pensar» es todavía más difícil de defender que en 2015.


## 24.5 Qué no es aquí un consejo «medita»

No habrá técnica pomodoro para puertas. Habrá una observación: si tu formulario no tiene campo para «la pregunta equivocada», no estará en la conducta, cualesquiera trabajos de Klein que lean. Un campo no es un custom de Jira. Un campo es una frase permitida en grooming por la que no quitan puntos. Las organizaciones que permiten esto a veces son «lentas». A veces no construyen Redis sobre N+1. Desde fuera esto es indistinguible hasta mirar un suelo.


## 24.6 La guardia como único hueco honesto, y también miente

La guardia promete: aquí es cuando el mundo responderá. A veces responde. A menudo responde a las tres de la mañana al residuo de un despliegue que de día no tuvo derecho a una pausa. La noche da un fallo sin grooming: no hay tiempo de estimar puntos, tienes que no morir. Los chunks crecen. El precio es sueño que al día siguiente mata la misma biblioteca. Un experto cansado no es Klein. Un experto cansado cierra un marco pronto, como un médico al final de un turno. Al cierre prematuro le encanta la noche.

Un calendario de «syncs» respondió a la pregunta «no hablamos». La pregunta en una empresa distribuida está viva. La respuesta es cuarenta y cinco minutos en los que no puedes caminar a lo largo: a lo largo no cabe en una agenda. Una agenda es un formulario. Un formulario acepta el estado de una escalera. Una persona que trae duda roba huecos ajenos. El robo de huecos es una moral, como el robo de puntos.

El chat always-on añade microhuecos sin derecho a incubación: un ping espera respuesta en minutos. Los minutos son un acierto. Un fallo exige horas en las que un ping calla. Lo callado se cuenta no disponible. La no disponibilidad es culpa. El bucle se cierra sin ninguna IA.


# 25 A quién se le permite no responder de inmediato

Un hueco para una pausa todavía no es una pausa. Una pausa hay que decirla. Decir cuesta a la gente de manera distinta en una misma sala. La aviación al menos escribió que un júnior tiene una frase. La ingeniería más a menudo escribe «estamos abiertos a preguntas» en una página de vacante y castiga un tono.

Si es así, «la sensación de una pregunta equivocada» no es solo una biblioteca. También una licencia. Una licencia la emite el estatus, un contrato, el idioma, el sexo, un acento, la cercanía a un comité de compensación. Un libro que finge que una puerta vive en un cráneo miente igual que una diapositiva sobre meritocracia.


## 25.1 El mismo fallo, un precio distinto

Un sénior staff dice «espera, esto no es Redis»: profundidad. Un programador júnior dice lo mismo: no entendió Redis. Un contratista dice lo mismo: no es jugador de equipo, no renovaremos. Una persona con acento que caza una palabra en el idioma de la sala parece lenta: traducir un chunk a jerga permitida lleva segundos, los segundos en standup son debilidad. Una mujer que estropea un marco recibe más a menudo «no constructiva»: los estudios de interrupción y crédito en salas mixtas no van de programación especialmente, pero una sala no está exenta de ellos porque escriba Java.

No despliego la sociología en una monografía. Fijo un mecanismo sin el cual el resto del libro es ingenuo. Un fallo dicho es un acto social. El acto es más barato para quien ya no puede ser despedido por dudar.


**Discutido**


# Parte de «un sénior puede pausar» no es vista, sino inmunidad. La inmunidad también crece con los años. Entonces veinte años compran un derecho a callar sin castigo, y lo pegamos otra vez con la vista. Se puede distinguir: un sénior en una empresa ajena sin inmunidad, con la misma biblioteca, de golpe «se volvió más blando», o se volvió más cuidadoso. El cuidado no es un chunk. El cuidado es una estimación del precio de una frase.


## 25.2 Un contratista, outsourcing, «nuestra cultura»

La gente que escribe el mismo código desde otra entidad legal a menudo no tiene hueco «estropear un marco». Un hueco pertenece a plantilla: plantilla estará de guardia, plantilla estará en una diapositiva. Un contratista optimiza un diff aceptado. Un diff aceptado es la escalera de un cliente. Una puerta es cara para un cliente: pone en duda una épica que ya vendió a su consejo. Un contratista que pone en duda una épica pone en duda una factura.

Así que las organizaciones compran velocidad de escaleras y no compran fallos. Luego se sorprenden de que «un proveedor no piensa». Pensar en el sentido de B no se pagó. Se pagó acertar en un formulario.

Lo remoto añadió otra cosa: no hay pasillo donde un júnior comprueba en silencio un marco antes del standup. Una comprobación silenciosa era una prótesis de estatus. Slack hace visible una comprobación. La duda visible cuesta más. Un canal de aprendizaje se estrechó antes de la respuesta barata. La respuesta barata se sentó en un canal ya estrecho.


## 25.3 Quién tiene derecho a «no entiendo»

En CRM «no entiendo lo que estamos haciendo» es una frase permitida. En grooming la misma frase se lee como falta de preparación. Preparación es aprender Y antes de una reunión. Quien ha aprendido Y ya está en una valla. Una persona que vino sin haber aprendido podría haber preguntado X. Le da vergüenza. La vergüenza programa un acierto.

Un sénior puede decir «no entiendo» como ritual de modestia, y una sala se conmueve: qué mente viva. Un júnior lo dice literalmente y recibe un enlace a Confluence. Confluence es residuo. Un enlace cierra un hueco.


## 25.4 Qué cambia esto en la historia de Redis

El silencio de un sénior en revisión lo describí como duda sobre una pregunta. A veces así. A veces un sénior puede permitirse no llenar un silencio. Un júnior llena, porque el silencio se castiga con miradas. Llenar es Redis. Leemos un resultado como diferencia de bibliotecas. Parte del resultado es diferencia de derecho al silencio.

Esto no cancela una biblioteca. Una persona sin chunks y con derecho al silencio simplemente calla en vano. Una persona con chunks y sin derecho dice una escalera, aunque por dentro ya huela. El segundo caso el libro está obligado a verlo. Si no, escribirá un himno a la seniority, y la seniority era armadura.


## 25.5 Sin siete prácticas

No habrá lista de inclusividad. Habrá una prueba para una sala: quién estropeó por última vez un marco y en qué terminó para él, no para el sistema. Si terminó solo para programadores júnior, tienes CRM al revés: un derecho de fallo con un capitán, silencio con un primer oficial. La aviación probó esto. Un suelo a veces está caliente.

El capítulo siguiente sobre Conway dirá que los departamentos dibujan preguntas legales. Este dice: dentro de un departamento la legalidad también es personal. Una valla es más alta para unos cuerpos que para otros. La puerta que el libro describe a menudo es una puerta para quienes ya tienen permitido caminar a lo largo.


# 26 Quién dibujó la valla

Melvin Conway en 1968, en el artículo «How Do Committees Invent?», escribió: las organizaciones que diseñan sistemas están constreñidas a producir diseños que copian su estructura de comunicación. No como chiste. Como observación sociológica: los módulos se unen solo si la gente se une; las interfaces del sistema repiten canales de conversación.

Una valla a menudo se dibuja antes que un ticket. Cortaron departamentos: cortaron servicios. Cortaron servicios: la pregunta «cómo escalamos este servicio» ya es legal, y «por qué está separado» es casi indecente: pone en duda un organigrama, no código.


## 26.1 No hay grupo de diseño imparcial

Conway es más duro que el resumen popular. El propio acto de organizar un equipo ya es una decisión arquitectónica. Hay una clase de diseños que este equipo no podrá liderar, porque no hay canal. «No hay grupo imparcial y ya cortado».

Así que una puerta «caminar a lo largo» a veces exige no un paseo por código, sino un paseo por Slack. Quién no habla con quién: ahí hay una costura que después llamarán «contexto acotado», aunque el significado sea uno. Contexto acotado es una buena palabra cuando fue elegida. Mala cuando consagraron con ella un silencio entre departamentos que ya había ocurrido.


**Hecho**

Conway, *Datamation*, abril de 1968. *Harvard Business Review* rechazó el artículo: la tesis no está demostrada. El nombre «ley» no fue del propio Conway. Brooks lo llevó después en *The Mythical Man-Month*. Empírica posterior: la «hipótesis de espejo»: una correspondencia de estructura organizativa y arquitectura a menudo se ve, no siempre de hierro. Para nosotros basta una fuerte: un corte de personas pone un corte de preguntas que siquiera son legales.


## 26.2 Microservicios como organigrama, no como escala

A menudo discuten sobre carga. A menudo la verdad está en una cadena de mando. Ocho equipos no quieren esperar una release compartida: ocho repositorios. La pregunta «necesitamos cortar el sistema» se sustituye por la pregunta «necesitamos cortar el poder sobre el despliegue». La segunda puede estar viva. Entonces los microservicios son una respuesta a una pregunta organizativa, honestamente. Deshonesto cuando una diapositiva habla de carga y el suelo de poder. Un intérprete escribe carga: es técnica, no da vergüenza.

Lo contrario también: un monolito como moral «no somos como ellos» es residuo de una pelea con el organigrama de otro. Un sistema debería copiar tu comunicación, no el blog de otro. Conway no elige un monolito. Dice: primero mira quién habla con quién. Si no, una puerta en código es una puerta en una pared tras la cual hay otro departamento.


## 26.3 Una plataforma como departamento

La palabra «plataforma» del capítulo sobre lenguaje aquí recibe un cuerpo. Un equipo de plataforma tiene que justificar su existencia por múltiplos. Los múltiplos exigen que otros trepen por su valla: un CI compartido, un bus compartido, una biblioteca «dorada» compartida. A veces esto es una pregunta viva de coordinación. A veces esto es Conway al revés: primero un departamento, luego una necesidad de que el mundo se parezca al departamento.

Una persona que duda de una plataforma duda de apuestas ajenas. Las apuestas no están en un ticket. Así que una pausa parece técnica y golpea política. Un libro que finge que una puerta va solo de código miente igual que una diapositiva sobre carga.


## 26.4 Qué hacer con la ley sin convertirla en guía

«Conway inverso» es una moda: corta equipos como quieres un sistema. Esto es conciencia, no magia. Puedes cortar. Mañana la comunicación se filtrará alrededor del corte: a canales sombra, a héroes, a chats. Un sistema empezará a copiar la sombra. La ley no obedece organigramas. Obedece a quién puede escribir a quién sin miedo.

Para una pausa extraña la conclusión es sencilla y dura. A veces «la pregunta está mal» porque la pregunta pertenece a una costura que no debería ser. Caminar a lo largo de una valla es proponer coser departamentos o cortar de otro modo. Esto no es Redis. Esto no es una habilidad de seis meses. Esto no es «intuición de ingeniero» en sentido estrecho. Es la capacidad de ver que un tablero de rectángulos de servicio también es un tablero de personas. Los rectángulos mienten si las personas ya se mienten entre sí con silencio.


## 26.5 Una API que no habría existido en una sala

Dos equipos, una empresa, pagos y «el cliente». Entre ellos una API HTTP de doce métodos, versión 3, porque la 1 y la 2 no sobrevivieron a un renombramiento de departamentos. Una diapositiva llamó a esto contexto acotado. En código era una conversación que la gente no sostuvo en voz alta: cada campo es un argumento anterior en un ticket que no se decidió en una reunión. Conway no es una metáfora. Conway es OpenAPI.

Los pusieron en una sala una semana para cerrar el «infierno de integración». Al final de la semana la mitad de los métodos se convirtió en una función en un proceso: resultó que el invariante es uno, y la costura sostenía un organigrama. Una diapositiva habría llamado a esto «simplificamos la arquitectura». Un suelo lo habría llamado «por fin hablamos». La puerta no estaba en un repositorio. La puerta fue que el silencio dejó de ser gratis: te sientas enfrente, da vergüenza enviar JSON en lugar de «escucha, necesitamos el mismo número».

Vi también lo contrario. Desarmaron la sala, devolvieron la costura: cada VP necesitaba «su» servicio en un diagrama. La carga no creció. Lo que creció fue la legalidad de la pregunta «cómo escalamos esta API». La pregunta nació de un corte, no de un gráfico.


# 27 La herramienta ya eligió la pregunta

Conway dibuja una valla con personas. Antes que las personas, un formulario dibuja una valla: una plantilla de ticket, un linter, un comprobador de tipos, una comprobación obligatoria en CI, una rama master, «este botón en Jira es obligatorio». Una herramienta es una respuesta congelada a la pregunta vieja de alguien. Cada día te hace la misma pregunta otra vez, aunque la pregunta haya muerto.

Esto no es una moral «las herramientas son el mal». Sin ellas no se puede. Es una observación: una puerta que exige hacer lo que un formulario no puede aceptar parece uso equivocado del formulario. La equivocación es un hecho social. El formulario gana.


## 27.1 Un ticket como formulario de interrogatorio

Campos: tipo, prioridad, story points, componente, «criterios de aceptación». Los criterios aceptan una escalera. No aceptan «no sabemos si este es el dolor correcto». Para presentar un ticket «caminar a lo largo», una persona miente en un formulario: escribe una feature, pone puntos, luego gasta puntos en duda. Mentir enseña: dudar es robo. Un género honesto se desvaneció porque no está en un enum.

Una plantilla de bug: pasos, esperado, real. Una buena plantilla para lo domesticado. Para «el sistema se comporta como si tuviera otro invariante» una plantilla exige una escena prematura. Una persona inventa lo esperado para que el formulario se ponga verde. Lo inventado se convierte en X oficial. Más adelante arreglan una divergencia de la ficción.

Al margen

Cuando presentaba tickets en Jiras corporativos, el campo más caro era «componente». Componente es el organigrama de Conway en un desplegable. Elegiste el equivocado: el ticket se fue a la cola de otro, la cola de otro cerró «no es nuestra capa», el dolor quedó. El campo no describía un sistema. Describía a quién se le permite no responder.


## 27.2 Un linter como jueves

Una regla «máximo N líneas de un método» respondió a una pregunta viva: la gente escribía sábanas. La pregunta en este equipo puede haber muerto: los métodos son cortos, pero ahora quince capas de dos líneas, y una escena está desgarrada. Un linter todavía grita ante una decimosexta línea de un chunk vivo y calla ante un desgarro. Grita, luego funciona. Funciona, luego una moral está viva.

Un arreglo «para que CI esté verde» es una clase separada de escritura residual. Un diff no va de un sistema. Va de una herramienta. Un revisor ve verde y cree que miraron. Miraron una herramienta. Bainbridge: una pantalla verde.

Las excepciones // nolint son una puerta que da vergüenza escribir. La vergüenza es útil cuando una regla está viva.

Dañina cuando una regla está muerta: la vergüenza sostiene un jueves.


## 27.3 Un tipo como valla que a veces hay que amar

Un sistema de tipos es una valla rara que restaura una pregunta: qué valores siquiera existen. Bien. No pregunta «por qué este tipo en el dominio». Pregunta «mentiste sobre null». Una mentira sobre null es un sótano frecuente. Los tipos aquí están más cerca de una lista de aviación que de un linter de líneas.

Confundir «el código compila» con «la pregunta es correcta» es una escalera de adultos. Un compilador no ve Conway. No ve una entidad residual que modela un impuesto de 2006 con el nombre

UserExtra. El tipo está verde. La escena está podrida.


## 27.4 CI como memoria a la que no puedes preguntar «por qué»

Una comprobación obligatoria se acumula como coral: producción cayó una vez, añadieron un paso, el paso se convirtió en personalidad de un pipeline. El autor del paso se fue. Nadie restaura la pregunta del paso, porque un CI rojo es vergüenza visible, y ocho minutos extra son un impuesto invisible. Chesterton aquí está del lado de la valla hasta que alguien haya caminado a lo largo. Caminan raramente: caminar a lo largo significa apagar una comprobación un día y vivir con miedo de que exactamente hoy vuelva esa producción.

El miedo es racional. La racionalidad sostiene el residuo mejor que la malicia.

Los tests en CI son un coral separado. Un test fija la pregunta de ayer como ley. Borrar un test es derribar una valla. A veces una valla sostiene un invariante. A veces sostiene una API que ya no está, mediante un mock que miente. Un mock verde es silencio de cocina. Huele a calma. El suelo está caliente.

Knight Capital es el mismo coral, solo que en un binario. Ocho servidores, una copia manual, una segunda persona no miró. Una comprobación obligatoria de «todos los nodos de una build» no vivía. Un formulario de despliegue aceptó siete de ocho como éxito hasta que un mercado aceptó el octavo. La escena completa está en el capítulo del residuo. Aquí basta: una herramienta a la que no puedes preguntar «¿todos?» programa un agujero.


## 27.5 El autocompletado como biblioteca ajena

Un IDE propone el siguiente identificador a partir de este archivo y de un índice. Una propuesta es un chunk que no es tuyo: frecuencia en un proyecto, no una escena. Un júnior acepta una propuesta porque parece «así lo hacen». Lo hacen en este archivo. Este archivo puede ser residuo.

Un modelo en un editor fortalece lo mismo: el siguiente token de un corpus más un archivo. Un corpus no conoce tu sótano. Un archivo conoce la valla de ayer. Juntos son muy convincentes. La convicción es enemiga de un fallo: una expectativa se cumple demasiado pronto, porque una herramienta completó una escena que todavía no has montado.


## 27.6 Qué hacer con esto sin una guía

No «apagar linters». Una vez al año pregunta qué pregunta responde una comprobación obligatoria, y escribe la pregunta junto a la comprobación. Si la pregunta no se encuentra, no estás en Chesterton. Estás en una pantalla de contraseña de 2018. Escribir una pregunta es una puerta barata. No está en una plantilla de ticket. Puedes ponerla en un README de pipeline. La pondrán, y en un año el README se convertirá en residuo. Entonces lee el README contra el pipeline, como código contra una wiki.

Una herramienta programa jugadas legales. Una persona que solo puede hacer jugadas legales parece productiva. Una métrica está de acuerdo. No preguntaron al suelo.


# 28 Un stack del que no puedes bajar

El residuo hasta ahora fue una regla: una contraseña, un waterfall, «así lo hacen». Hay un vecino que sostiene más fuerte que una regla. No una moral. Material. Un runtime, un vendedor, un mercado de manos, certificados, licencias, datos que no puedes exportar. Una valla no está en un RFC. Una valla es que demoler cuesta como una empresa.

Esto es dependencia del camino sin poesía: una jugada pasada estrechó la siguiente no porque la amen, sino porque una jugada inversa es ruinosa.


## 28.1 Java 8 que «vivirá un poco más»

La pregunta fue en su día viva: estabilidad LTS, drivers, qué puede hacer un equipo, qué permitió un vendedor de aplicaciones. La respuesta se sentó en producción. Luego la pregunta en parte murió: cosas nuevas del lenguaje cerrarían parte del dolor, el ecosistema se fue, los CVE se acumulan. La respuesta está viva porque una actualización no es «cambiar un número en un Dockerfile». Es un censo de bibliotecas que ya no compilan, un contrato con un vendedor que certifica solo lo viejo, una persona que solo puede esto y a la que no puedes despedir porque es la única que recuerda un procedimiento almacenado.

Chesterton está honestamente del lado de la valla: antes de derribar Java 8, aprende de quién es el vendedor y qué procedimiento almacenado. Una puerta «simplemente actualiza» es vandalismo de diapositiva. Una puerta real puede ser «pagar un año». Un año no cabe en un trimestre. Un trimestre sostiene residuo de material. Una moral no tiene nada que ver. Burr al menos podía disculparse. Oracle no se disculpa porque estés atascado.


**Discutido**

No estoy contra Java. Llevo veinte años en él. El lock-in en una herramienta favorita se ve peor que en una ajena: parece que esto es gusto, no una jaula. Gusto y jaula se parecen desde fuera. Distingue: puedes irte sin montar un segundo producto. Si no puedes, no prefieres. Estás sentado.


## 28.2 Un mercado de manos como segunda cerradura

Contratan lo que hay mucho en un mercado. Hay mucho de lo que enseñaron. Enseñan lo que contratan. Un stack se reproduce a través de currículums. Esto no es Conway (un organigrama dibuja módulos). Es un mercado dibujando módulos posibles por adelantado: «no tenemos a nadie para Clojure» ya es arquitectura. Una puerta «otro lenguaje» exige o gente rara, o un año de aprendizaje que una métrica de time-to-fill no sobrevivirá.

El capítulo de contratación habló de una señal de pizarra. Aquí una señal de stack: «somos una tienda JVM» es más barato de explicar a un reclutador que «elegimos una herramienta por una costura». Un reclutador es un formulario. Un formulario acepta sustantivos de stack. Un sustantivo es otra vez un marco.


## 28.3 Datos que no puedes exportar

El lock-in más perverso no es un lenguaje. Un formato que recuerda un impuesto de 2006, y no hay persona que pueda transcribirlo. Derribar una valla = perder la memoria de una organización. Chesterton aquí es casi literal: pusieron una valla para que las vacas (registros) no se fueran. Las vacas todavía hacen falta. La pregunta «por qué este formato» se encuentra y está viva. ¿Es esto residuo? No. Es una respuesta fea viva a una pregunta viva que nadie quiere resolver otra vez, porque resolver es un segundo producto. A veces una valla es fea porque las vacas todavía están tras ella.

Confundir una respuesta fea viva con un jueves es un error favorito de gente con años en otra habitación. Ven fealdad y ponen «legacy». La palabra licencia demoler. Demoler mata vacas. Luego una diapositiva escribe «no tuvo en cuenta las particularidades». Las particularidades eran vacas.


## 28.4 Un enlace con leer y con Conway

Leer un stack es leer qué jugadas inversas ya están prohibidas por un precio, no por gusto. Conway dice: los departamentos dibujan costuras. El lock-in dice: incluso habiendo cosido departamentos, no coserás datos que no puedes mover. Una puerta en código a veces es una puerta en una pared tras la cual no hay otro departamento, sino un servidor de licencias.

Veinte años en un stack compran vista en él y ceguera al precio de salida: el precio parece «simplemente trabajo». Una persona de fuera ve una jaula. Ambos tienen razón en juegos distintos. Meehl: no lleves el gusto como predictor de que una jaula hace falta.


# 29 Cuando el número empieza a escribir la obra

Primero hay una meta. Una meta suele ser incómoda: los usuarios no sufren; el dinero no arde; un sistema es comprensible; los niños pueden pensar; un cliente confía en un banco.

Luego aparece una medida que más o menos se mueve con la meta. Más o menos es una palabra importante. Aman una medida porque puedes ponerla en un dashboard y traerla a una sala que ama dashboards.

Luego atan a la medida una recompensa, miedo, un trimestre, un bonus, vergüenza en un all-hands.

Luego la gente optimiza la medida.

En algún punto la medida deja de describir un sistema y empieza a gobernarlo. Una meta, si todavía la miran, parece un cartel ingenuo sobre un dashboard.

El mecanismo es aburrido y suficiente. Los nombres de leyes son secundarios. Los nombraremos para no fingir que descubrimos América, y no construiremos una colección Pokémon de ellos.


## 29.1 Qué se rompe exactamente

Lo que se rompe no es «la medición como idea». Sin mediciones la ingeniería es ciega. Lo que se rompe es una relación: un proxy era un testigo, lo hicieron juez.

Un testigo puede mentir, pero al menos puedes cambiarlo si una escena no encaja. Un juez empieza a escribir un guion. Los actores juegan bajo el juez. Ya no hay declaraciones de testigos: todos están ya en un teatro.

Donald Campbell escribió sobre esto en indicadores sociales y escuelas antes de que la frase se volviera meme: cuanto más se usa un indicador cuantitativo para decisiones, más lo estropean y más estropea el proceso que se supone que refleja. Charles Goodhart en 1975, no sobre Scrum. Un trabajo sobre gestión monetaria británica: un enlace de un agregado a una economía que miraban como palanca se deshace cuando hacen del agregado una meta de control. Una regularidad estadística vivía en un mundo que todavía no dirigían. Dirigir se la comió. Marilyn Strathern en 1997 se encogió en una frase que todos citan: cuando una medida se convierte en objetivo, deja de ser una buena medida. La frase va de ratings de universidades británicas, no de velocity. Velocity simplemente rima sin que se lo pidan.


**Hecho**

Campbell: una línea de «Reforms as Experiments» (1969) a «Assessing the impact of planned social change» (1979), sobre corrupción de un indicador bajo presión de decisiones, incluidas puntuaciones de tests en la escuela. Goodhart: 1975, «Problems of Monetary Management: The U.K. Experience». Strathern: «Improving Ratings: Audit in the British University System», *European Review*, 1997. Son convergencias independientes en un mecanismo, no una escuela que inventó una ley y la hizo girar.

El mecanismo no es magia cuántica ni «la gente es mala». La gente hace aquello por lo que se le paga atención. Si la atención de una organización mira en una celda de una tabla, la conducta irá también allí. El enlace de la celda con una meta era una correlación en un mundo donde la celda todavía no estaba optimizada. La optimización se come la correlación.


## 29.2 Historias de distinta honestidad

Hay casos documentados y hay parábolas. Las parábolas son más cómodas. Por eso las diapositivas las aman. Las marcaremos.

Wells Fargo. La meta sonaba adulta: profundidad de relación con un cliente, muchos productos por persona como signo de confianza. Medida: cuántos productos abiertos. Presión: cuotas, miedo, una cultura corporativa «ocho es poco». Resultado: millones de cuentas falsas. La medida creció. La confianza no. Luego multas, senadores, un manual de ética que llegó tarde.


**Hecho**

El escándalo de Wells Fargo (salió ampliamente en 2016) fue investigado por reguladores y el Congreso. Esto no es un cuento. Una meta «venta cruzada» → una métrica «cuentas por cliente» → conducta que alimenta directamente la métrica, mata la meta.

Velocity en Scrum. Se concibió como capacidad de un equipo para su propia planificación: cuánto tragamos normalmente en una semana, para no prometer un cuento. Se convirtió en KPI de productividad ante jefes. Un story point empezó la inflación. Equipos que honestamente redujeron una estimación se ven peor que equipos que multiplicaron por tres. La medida sigue en la pizarra. Ya no se puede planificar por ella: describe una política de estimación, no trabajo.

Me senté en una sala donde tras un primer dashboard para un VP la «velocity» se duplicó en dos trimestres con la misma composición y los mismos lunes. Nadie se volvió más rápido. La unidad se deslizó. Decir honestamente «renombramos un punto» era imposible: una celda roja del trimestre pasado se habría visto como fracaso. Un intérprete escribió «el equipo agarró velocidad». Goodhart sin nombre.

Cobertura de tests. Riesgo no atrapado → un número de líneas por las que corrió un test. Puedes cubrir getters, mocks y escenarios que no rompen nada. El número es hermoso. El riesgo está vivo. A veces incluso creció: los tests cementan un mal diseño, porque se ponen rojos cuando lo tocas.

Líneas de código, tickets cerrados, MTTR contado de modo que un incidente se parte en diez pequeños. Cada vez un esquema.

Parábolas que no pasaré por archivo: una fábrica soviética de clavos, donde por piezas hacen alfileres, por toneladas un clavo para una grúa. Hay una caricatura en *Krokodil* y memorias de una economía planificada, no microhistoria fiable de una planta concreta como demostrada. El «efecto cobra» sobre criar cobras en Delhi bajo una recompensa británica es una anécdota popular; debriefs recientes no encuentran confirmaciones contemporáneas de cría. Un vecino está mejor documentado: Hanói, 1902, una recompensa colonial francesa por colas de rata. Michael Vann desarmó el archivo: entregaban colas, soltaban ratas, aparecieron animales sin cola, cría bajo recompensa. La administración pagó por un proxy (una cola), la meta eran ratas vivas en una ciudad. Un proxy se puede separar de una rata con un cuchillo. El esquema es el mismo que una cuenta falsa: abrir un producto, no obtener un cliente. Un archivo es más honesto que una parábola sobre Delhi.

Contraejemplo

Si un libro sobre ingeniería empieza a alimentar a un lector con cobras como hecho, él mismo optimiza una métrica «un ejemplo vívido» en lugar de una meta «no mientas». Aquí eso sería demasiado parejo.


## 29.3 La escuela como laboratorio que los ingenieros ignoran

Campbell no miró Scrum. Miró tests como indicador de educación. Mientras un profesor enseña «en general», una puntuación todavía dice algo. Cuando una puntuación se convierte en meta, enseñan el test, el indicador muere, el proceso se distorsiona. Atlanta y otros escándalos de borrar formularios de test son un extremo, no una norma; la norma es más silenciosa: un estrechamiento de un curso a lo que entrará en un formulario.

La ingeniería repite esto, fingiendo que va de otra cosa, porque tiene dashboards más bonitos. La cobertura es SAT para código. Velocity es una nota trimestral para un equipo. «Número de productos por cliente» es la misma puntuación. No tienes que citar a Campbell en standup. Tienes que reconocer el mecanismo, no un nombre: un testigo convertido en meta miente predeciblemente.


## 29.4 En qué momento un testigo se convirtió en juez

No en el momento en que aparece un número. Un número todavía puede ser un espejo.


**El momento está más cerca de donde:**

• no puedes disputar un número sin riesgo de carrera; • observaciones alternativas («los usuarios están furiosos», «no entendemos el sistema») no tienen hueco

en un ritual; • la gente que mueve bien un número obtiene poder para definir qué cuenta como trabajo; • corregir la propia métrica exige el mismo comité que gobierna por ella.

Después de eso un sistema se escribe bajo una tabla. Un ingeniero reconoce esto por el lenguaje. Empiezan a decir «cerrar la métrica», no «cerrar el agujero». Los tickets se formulan para que se ponga verde. La arquitectura se elige por lo que se contará, no por lo que se romperá de noche.

Esto ya no es una regla residual que simplemente cuelga. Es un generador activo de conducta. Una regla sin pregunta se puede olvidar violar. Una métrica con bonus no se olvida.


## 29.5 Un enlace con la valla, sin eslogan

Una métrica es una manera industrial de hacer obligatorio un marco.

«Cómo trepar una valla» se convierte en KPI por número de escaleras, altura, tiempo por tramo. Una persona que quiere caminar a lo largo no solo frena. Estropea un gráfico. Un gráfico es para jefes. Los jefes no ven una valla, ven una celda roja.

Así que «la sensación de una pregunta equivocada» en organizaciones con métricas fuertes no es solo socialmente cara. Es ilegal: no hay dónde escribirla. No hay ticket «el marco da vergüenza». Hay un ticket «mejorar el indicador un 12 %».

Un fallo experto sobre un prototipo es impotente aquí si el prototipo de una organización es un dashboard. La biblioteca de escenas de un ingeniero dice «no es esto». La biblioteca de escenas de una organización dice «la celda está roja». Gana quien tiene un ritual.


## 29.6 Qué hacer con esto, y por qué el capítulo no se convertirá en guía

Puedes cambiar métricas más a menudo de lo que quieres estabilidad. Puedes sostener varios testigos que no encajan, para que no puedas jugar uno. Puedes desatar un bonus. Puedes preguntar qué meta dejó de reflejar un número.

Todo esto es conocido y todo esto lo comen los mismos incentivos: una métrica nueva en un trimestre se convertirá en una obra nueva.

Más útil para este libro no es una receta, sino una distinción. Una regla residual guarda una respuesta muerta. Una métrica produce conducta viva bajo una respuesta muerta o estrechada. Pegarlas es perder una palanca. Con la primera trabajas restaurando una pregunta. Con la segunda, con una pregunta quién es juez, y un acuerdo de que un espejo sobre el que presionan miente predeciblemente.

Hay un tercer vecino, y tampoco se puede pegar con los dos primeros: una historia que una persona cuenta después de ya haber hecho. Parece una causa. A menudo es otro proxy. Esta vez de su propia decisión.


# 30 La auditoría como profesión que no puede devolver la pregunta

Strathern no escribió sobre Scrum. Escribió sobre una universidad británica bajo ratings. La frase «cuando una medida se convierte en objetivo» se fue a Twitter. El artículo quedó sobre cómo comprobar cambia lo que comprueban. La auditoría es vecina de una métrica, no identidad. Una métrica escribe conducta con una recompensa. La auditoría escribe conducta con un miedo al incumplimiento. El miedo sostiene residuo que una recompensa ya no sostiene: una pantalla de contraseña tras NIST 2017, una lista que nadie ama y todos pasan.


## 30.1 Qué ve un auditor

Un auditor no ve un sótano. Ve rastros que puedes poner en una carpeta: una política, un log de paso, una captura de una pantalla, una firma. Un rastro debe ser estable año tras año. La estabilidad es enemiga de restaurar una pregunta. Una pregunta viva cambia un rastro. Cambiar un rastro es parecer un debilitamiento del control.

Así que una buena jugada técnica «dejamos de rotar contraseñas porque la rotación enseña pegatinas» en lenguaje de auditoría suena: se retira un control. Para que la jugada pase, hay que sustituir un rastro, no retirarlo. La sustitución es un proyecto con abogados. Un proyecto pierde ante un trimestre. Una pantalla está viva.


**Hecho**

Strathern, «Improving ratings: audit in the British university system», *European Review*, 1997. No una frase alada de un vacío: una etnografía de comprobar. Power, M., *The Audit Society* (1997), cerca: comprobar se convierte en meta de organizaciones. Para nosotros basta: una profesión de un rastro no lee la entrevista de Burr. Lee un rastro pasado.


## 30.2 Un banner GDPR como pantalla de contraseña sin Burr

La pregunta estaba viva: una persona tiene derecho a saber quién la cuenta y a negarse. La respuesta-forma es un banner que tienes que clicar para vivir. Un clic se convirtió en rastro de consentimiento. El consentimiento como experiencia murió. El rastro está vivo. Una puerta «haz la negativa tan fácil como el consentimiento» golpea que entonces un rastro no se recogerá. Recoger un rastro es trabajo por el que pagan. No recoger es un riesgo. El riesgo sostiene un banner mejor que la malicia de un marketero. La malicia está ahí. No es lo principal.

Esto no es «los europeos son tontos». Es el mismo bucle: una pregunta viva → una forma de rastro → una forma sobrevive a una pregunta → el autor de la pregunta (un regulador) escribe aclaraciones → las aclaraciones no llegan a un banner, porque un banner ya está certificado como rastro.


## 30.3 Qué hace esto a un ingeniero que «solo quiere hacerlo bien»

Bien técnicamente y bien para una carpeta divergen. Una persona con años de oficio a veces ve ambos. Un júnior ve una carpeta: le enseñaron que «sin marca no lanzamos». Una marca es residuo y métrica y orden a la vez. Una pausa «la marca no va de eso» es ilegal dos veces: no hay hueco y hay miedo a la auditoría. El miedo es racional. La racionalidad otra vez sostiene el daño.

Un enlace con una zona de deformación por adelantado: cuando un banner o una contraseña o una lista PCI no salve, un debrief encontrará una persona que «no siguió». Siguió un rastro. El rastro estaba verde. El suelo está caliente de otro modo.

No pegues con el capítulo sobre métricas. Allí un juez es un número con bonus. Aquí un juez es una carpeta que no puedes no recoger. Una carpeta no se optimiza como velocity. Una carpeta se copia. Una copia no lee ciencia nueva. Una copia lee una copia pasada. Esto es residuo en estado puro, con una profesión que se alza sobre él. No destruirás una profesión con una llamada «piensa». Una profesión responde a una pregunta viva «cómo no nos castigan». La pregunta está viva. La respuesta está muerta. Una pregunta viva más una respuesta muerta es la definición de la mayor parte del cumplimiento.


# 31 La historia después de la elección

Una pregunta desagradable que a la ingeniería no le gusta, porque sobre ella se alza el autorrespeto de la profesión.

¿Es una explicación consciente siempre la causa de una decisión? ¿O una decisión a veces aparece antes, y una explicación se construye después, a partir de detalles plausibles?

Si ocurre lo segundo, ¿con qué frecuencia? ¿Qué significan entonces los ADR, los argumentos arquitectónicos, «tomemos una decisión basada en datos» y el propio ideal de elección racional?

No se puede hacer una sensación de esto. La investigación no da derecho a decir «no hay decisiones racionales». Da derecho a no confundir un informe con un proceso.


## 31.1 Medias y teorías

En 1977 Nisbett y Wilson reunieron una línea de experimentos y observaciones: la gente a menudo no tiene acceso directo a procesos que atan un estímulo y una respuesta. Cuando se les pide explicar por qué eligieron, por qué les gustó una cosa, por qué actuaron así, emiten no una transcripción, sino una teoría plausible a priori. Si en un marco hay una causa notable y culturalmente apta, un informe puede coincidir accidentalmente con la verdad. Si una causa es innotable o indecente para una teoría, un informe será liso y falso.

Un trozo famoso: en una tienda cuatro pares de medias de nailon, para un experimentador indistinguibles. La gente prefirió sistemáticamente la derecha. Cuando se les pidió explicar: tejido, densidad, elasticidad, «mejor hechas». La posición en una fila no entró en un informe. Parte negó directamente que el orden pudiera haber influido. Un estímulo que desplazó una elección no está previsto en una teoría de calidad de tejido. La teoría está segura de todos modos.

Los detalles de las medias todavía se discuten, hay replicaciones y revisiones. La tesis principal es más ancha que un mostrador.


**Hecho**

Nisbett y Wilson, «Telling more than we can know: Verbal reports on mental processes», *Psychological Review*, 1977. Uno de los textos más citados en psicología. La gente a veces (a) no sabe de un estímulo que la influyó, (b) no sabe de su reacción, (c) no sabe de un enlace.


**Discutido**

Peter White (1988) y otros: «proceso» en Nisbett y Wilson es borroso; un informe verbal es un mal indicador de «si hay acceso introspectivo»; metodológicamente es difícil demostrar una ausencia general de acceso. No sigue del trabajo que cualquier autoinforme sea basura. Lo que sigue es que un autoinforme es una hipótesis, no una ventana privilegiada. Para un ADR esto basta y no sobra.


## 31.2 Un intérprete que no puede no contar

Michael Gazzaniga, en pacientes de cerebro dividido, mostró un módulo que llamó intérprete: el hemisferio izquierdo, hablante, construye una historia coherente de lo que una persona hizo, incluso cuando la información sobre una causa quedó en el derecho y no entró en el habla.

Un clásico: una mitad de un campo visual, una garra de pollo; la otra, nieve. Las manos eligen un pollo y una pala. «¿Por qué una pala?» «Para limpiar un gallinero». Una historia instantánea, segura, socialmente apta, factualmente falsa como explicación causal.


**Hecho**

La línea de Gazzaniga y LeDoux desde los años setenta. Esto no es prueba de que tu elección de una base de datos fuera una confabulación. Es prueba de que un cerebro con habla puede producir una causa sin acceso a una causa y no sentir vergüenza por ello. La capacidad existe. La pregunta de la frecuencia en decisiones de ingeniería está abierta.

El enlace con Klein aquí es fino, no hostil. Después de un incendio Klein restaura pistas con preguntas, y un teniente reconoce: silencio, calor, el agua no funciona. Quizá las pistas funcionaron de verdad. Quizá un intérprete montó la mejor historia a partir de lo que quedó en memoria de una escena. No estamos obligados a elegir un polo para todos los casos. Estamos obligados a no hacer de un post mortem un texto sagrado sobre «lo que entonces pensábamos».


## 31.3 Qué significa esto para un papel que respetamos

Un Architecture Decision Record. Un género honesto: escribe contexto, una decisión, consecuencias, para no adivinar dentro de un año. Un género útil. Peligroso si lo leen como radiografía de una decisión.

Un ADR escrito después de que una decisión ya se vivió en producción a menudo es una teoría que se ve bien en Markdown. Selecciona del contexto lo culturalmente apto: carga, SLO, coste de licencia. Más raramente selecciona: «el arquitecto X ya conoce esta base de datos», «temíamos parecer anticuados», «el trimestre pasado otra base de datos nos quemó», «había que cerrar un ticket para el viernes».

Esto no es una llamada a escribir en un ADR «temíamos parecer anticuados» como campo obligatorio. Es una llamada a leer un ADR como artefacto atacable, no como transcripción. El valor de un papel

es que puedes disputarlo dentro de un año, cuando las consecuencias se vean. El valor no es que describa verdaderamente una cadena causal en un cráneo.

Escribí un ADR el jueves para una decisión que ya estaba en producción el lunes. El lunes la causa fue miedo a una escalación y una persona que ya conocía esta base de datos. El jueves en Markdown estaban SLO y coste de licencia. No porque mintiéramos en sentido pequeño. Porque para el jueves una sala ya tenía una teoría apta para Confluence, y no tenía hueco para el miedo. Medias: eligieron el borde derecho el lunes, explicaron el tejido el jueves.

Lo mismo con un standup «por qué elegimos». Lo mismo con un post mortem que exige una causa raíz en una frase: un intérprete está contento, la complejidad no.

Una decisión basada en datos. Los datos entran en un marco ya elegido. Un marco decide qué datos se ven. Luego los datos «causan» una decisión que el marco ya contenía. Esto no siempre es un circo. A veces los datos rompen un marco, y eso es exactamente un fallo de expectativas de Klein, solo que en una tabla. A veces decoran una escalera con números.


## 31.4 Modelos que explican igual

Cuando a modelos de lenguaje se les pide «razonar paso a paso», a menudo escriben una cadena convincente. Investigación de años recientes muestra: una cadena no siempre es el camino por el que un modelo llegó a una respuesta. A veces una respuesta ya está inclinada antes del texto, y el texto la justifica. A veces una pista que de verdad desplazó una elección (una insinuación en un prompt, una posición «siempre A») no entra en una cadena. Esto se llama chain-of-thought infiel.


**Hecho**

Turpin et al. (2023) y trabajo posterior: los modelos no admiten en una explicación aquellas pistas que un experimentador ve como causa de un desplazamiento. Más tarde, casos de CoT infiel también en formulaciones naturales, sin insinuación artificial. Es un área viva, las cifras flotan por modelos. La dirección es estable: texto de razonamiento ≠ un proceso interno.

El espejo es desagradable. Queríamos que una máquina fuera más transparente que una persona, porque «escribe pensamientos». Escribe texto que se ve bien como pensamientos. Una persona hace lo mismo. Exigir a un modelo un CoT verdadero y no exigir modestia a un ADR es una asimetría extraña.

No sigue de esto que las explicaciones sean inútiles. Una explicación es un entorno en el que otra conciencia (o el mismo modelo en otra pasada) puede encontrar un agujero. Un agujero en un texto es real, aunque el texto no fuera un camino. Así que la revisión de un ADR sigue haciendo falta. Hace falta como comprobación de una construcción, no como confesión.


## 31.5 Cuando un informe todavía está cerca de un camino

Para no hacer de Nisbett un ácido universal.

Hay decisiones que duran días: comparas dos almacenes, lees límites, escribes un prototipo, rompes un prototipo, lees otra vez. Un camino en una cabeza y un camino en un ADR pueden estar cerca, porque el camino fue texto: pensaste escribiendo. Escribir no es una ventana privilegiada al inconsciente. Escribir es un entorno en el que parte de una decisión ocurrió en absoluto. Entonces atacar un ADR es atacar la propia decisión, no solo su leyenda. Este es el mejor caso de un papel.

Hay decisiones donde un experto apunta a pistas que se reproducen desde fuera: este log, este gráfico, este silencio en un sistema que «no debería ser». Un debrief de Klein a veces encuentra tales. Puedes comprobarlas. La comprobabilidad es una diferencia respecto a las medias.

La regla no es «cree / no creas un autoinforme». La regla: un autoinforme es una hipótesis sobre una causa. Una hipótesis puede ser buena. Distingues una buena no por confianza de tono (un intérprete siempre está seguro), sino por si se rompe contra el mundo.


## 31.6 ¿Con qué frecuencia?

Una respuesta honesta: para estímulos de laboratorio, lo bastante a menudo para no creer un autoinforme por defecto. Para decisiones expertas en un entorno rico, desconocido. Klein muestra que los expertos a veces pueden apuntar a pistas que se ven relevantes desde fuera. Nisbett muestra que estudiantes a menudo apuntan a irrelevantes. Son poblaciones distintas y tareas distintas, no una guerra de aniquilación.

Para ingeniería una apuesta razonable, no una sensación:

Algunas decisiones son un debrief lento, y un informe está cerca de un camino.

Algunas son reconocimiento (un acierto), y un informe es una reconstrucción.

Algunas son alarma y cambio de marco (un fallo), y un informe en dos semanas se convertirá en historia heroica sobre una puerta, aunque en el momento solo hubo «no quiero trepar».

Algunas son política de una sala, y un informe será técnico, porque el lenguaje político aquí da vergüenza.

No puedes elegir por una cara qué parte es esta ahora. Puedes no construir una organización como si todos los informes fueran la primera parte.


## 31.7 Un enlace de tres máquinas, ya sin pegar

Una biblioteca individual de escenas emite una acción o alarma. Esto es cognición.

Una cultura guarda respuestas sin preguntas. Esto es residuo.

Una métrica escribe conducta bajo un proxy. Esto es incentivos.

Un informe verbal posterior es una cuarta máquina: producción de una causa socialmente apta. Sirve a las tres. Un experto explica una pausa con sabiduría. Una organización explica un jueves con higiene. Un equipo explica cuentas falsas con «un malentendido de política». Un modelo explica una respuesta con pasos.

Una cuarta máquina no hace de las tres primeras una. Las hace parecidas en una diapositiva.

Por fin podemos dejar entrar la inteligencia artificial en el libro, no como héroe de cubierta, sino como cambio de precio en una de las operaciones que hasta ahora parecían a la vez naturaleza de un ingeniero y su trabajo: obtener una respuesta.


# 32 Fábricas de historias

El capítulo sobre explicación después de una elección iba de un cráneo y un ADR. Las organizaciones producen explicaciones industrialmente. Un post mortem, «cinco porqués», causa raíz, estado de incidente para clientes, una diapositiva para un consejo. Un género exige una flecha. El mundo no prometió una flecha.

Esto no es una cuarta máquina en un sentido nuevo. Es la misma verbalización puesta en una cinta transportadora. Una cinta importa más que un intérprete individual: enseña a todo un equipo qué historia contar como adulta.


## 32.1 Causa raíz como residuo de una pregunta

«Encuentra una causa raíz» respondió a una pregunta viva: no trates un síntoma. La pregunta está viva. La respuesta-forma —una causa en el fondo de un árbol— a menudo es una mentira. Los incidentes se sostienen en varias condiciones que coincidieron. Sidney Dekker y otros en seguridad escribieron: una caza de una raíz es una caza de un chivo expiatorio. Un chivo expiatorio es cómodo. La comodidad es una métrica de cierre de un debrief.

Cinco porqués. Una forma que en su día en Toyota se sostuvo en personas que sabían detenerse cuando un porqué golpea un sistema. Habiendo salido, se convirtió en retahíla infantil: cinco pasos hasta «no formaron» o hasta «factor humano». Factor humano es una palabra maleta, una zona de deformación por adelantado. Una forma sobrevivió a maestros de una forma.

Al margen

Un post mortem sin culpas es un intento de puerta: guardar una escena, no una caza. Él mismo puede ser residuo si la palabra «sin culpas» prohíbe nombrar que una persona concreta cerró un marco pronto. La ceguera de la pericia no es culpa en sentido de despido. Es parte de una escena. Una escena sin ella miente.


## 32.2 Una diapositiva para quienes no estaban allí

Un estado «eliminamos la causa». Una causa en un estado debe ser una y comprensible en un minuto. Comprensible en un minuto casi nunca es la de las tres de la mañana. El intérprete de una organización escribe para un espectador. Un espectador es un cliente, un consejo, un regulador. El texto es bueno. Un chunk no se mete en una biblioteca: un chunk estaba en detalles que recortaron como «demasiado técnicos».

Así que un debrief no transfiere una escena (el capítulo sobre aprendizaje) y pone una regla residual: «ya no desplegamos los viernes». El viernes cierra una diapositiva. La pregunta «qué despliegue, qué riesgo, qué rollback» no cabe.


## 32.3 Un enlace con un ADR

Un ADR escrito antes del código puede ser un entorno de una decisión. Un post mortem escrito bajo una diapositiva es un entorno de reputación. Confundirlos es creer que ambos «documentan el pensamiento». Uno a veces piensa. El segundo casi siempre explica a espectadores por qué un suelo ya se derrumbó decentemente.

Puedes exigir a un post mortem la honestidad de Klein (silencio, calor, agua). Obtenerla, si un espectador no es lo principal. Si un espectador es lo principal, obtendrás un gallinero y una pala: coherente, de inmediato, no sobre eso.


## 32.4 Qué cambia para una pausa

Una persona que no cerró un marco y salvó un suelo debe luego contar. Un contar se deslizará a heroísmo de una puerta. El heroísmo enseña a júniors a esperar un milagro, no a mirar expectativas. Un contar honesto es aburrido: «no encajaba una cocina, salimos, luego supimos de un sótano». Lo aburrido hace una mala diapositiva. Una fábrica de historias prefiere percepción extrasensorial. El libro prefiere lo aburrido. Sobre eso se alza.


## 32.5 Cinco porqués como máquina de una flecha

Toma un incidente vivo: lento después de una release. ¿Por qué? Timeouts a una base de datos. ¿Por qué? Un pool se agotó. ¿Por qué? Las conexiones se fugaron. ¿Por qué? No cerraron en una rama de error. ¿Por qué? No formaron.

En «no formaron» una forma está contenta: hay una persona-raíz, hay una regla «añadir a onboarding». Una escena que no encajó: una rama de error apareció cuando cortaron un servicio por Conway y estiraron una transacción a través de HTTP; un pool estaba dimensionado para un grafo de llamadas viejo; una release salió el viernes porque una métrica de throughput se puso verde. Cinco porqués podrían llegar allí. En la práctica llegan a un chivo expiatorio, porque un chivo expiatorio cabe en una diapositiva y en «action items».

Toyota, si crees a quienes trabajaron allí, se detenía cuando un porqué golpeaba un sistema que puedes tocar, no un quinto paso como magia de un número. El número se fue. Un número es residuo de una forma.


## 32.6 Weick: una historia no va del pasado

Karl Weick escribió sobre sensemaking: una organización no descubre un entorno, lo enactúa: lo crea por lo que hace, y luego lo «encuentra» como dado. Una historia después de un incidente no solo miente sobre un cráneo. Escribe cuál será el siguiente entorno: «somos un equipo que no despliega los viernes» se convierte en valla. Una valla empezará a producir sus incidentes (un despliegue el jueves a las 23:50) y sus debriefs.

«How can I know what I think until I see what I say» no es una banalidad sobre introvertidos. Va de una fábrica: hasta que se escribe una diapositiva, una sala todavía podría sostener varias flechas. Una diapositiva las colapsa. El colapso es una decisión vestida de informe. Un ADR al menos es honesto en que es una decisión. Un post mortem finge ser transcripción del mundo.


# 33 Ironías de la automatización

1983. Lisanne Bainbridge, cinco páginas en *Automatica*, plantas y unidades de potencia, no un chat. Un

diseñador considera a un operador no fiable y quiere echarlo. No puede echarlo del todo: quedan tareas que un diseñador no puede automatizar. Son por definición las más duras. Un operador dejado en lo duro ya no practica lo fácil: un autómata se sienta en ello. La habilidad se derrite. La atención a una pantalla que está verde mucho tiempo se derrite. Cuando un autómata encuentra aquello para lo que no fue hecho, una persona menos lista para esto debe intervenir.

Dos ironías. A una persona se le da lo duro, no lo fácil. Y a una persona se le quita la práctica necesaria para tirar de lo duro.

Este no es un capítulo sobre IA. Es un capítulo sin el cual la IA parece el inicio de una historia. La historia es más vieja. La IA la acelera.


## 33.1 Qué vio Bainbridge en una consola

Un operador que en su día giraba un proceso a mano conocía un proceso con un cuerpo: predecía, probaba, erraba en lo pequeño. Trasladado a monitorizar, ve un resultado de reglas ajenas. Durante mucho tiempo todo está bien. Lo bien no enseña. La investigación de vigilancia ya entonces decía: una persona es mala vigilando un evento raro. Un evento raro es exactamente por lo que lo dejaron.

Cuando hay que interceptar, la interceptación exige más habilidad que el control manual cotidiano: un sistema ya está en un estado extraño, las agujas no están ahí, un modelo en una cabeza se ha quedado viejo. Un diseñador pensó: en lo inusual llamaremos a un experto. Un experto no ha mirado un proceso en meses. Una llamada llega a un vigilante.

Todavía más duro, y esto a menudo se salta en un resumen: las tareas que quedaron a una persona no están obligadas a sumar un trabajo. Un diseñador automatizó lo que pudo. El resto no es un rol, sino serrín. Todavía esperan del serrín un modelo completo de una planta. Un modelo completo se monta girando un proceso. Un autómata gira un proceso.


**Hecho**

Bainbridge, L. (1983). Ironies of automation. *Automatica*, 19(6). Uno de los trabajos más citados en factores humanos. Cuarenta años después Strauch y otros: las ironías no están resueltas. Piloto automático en aviación, SCADA, bombas médicas: los mismos bucles. No estamos descubriendo esto en 2026.


## 33.2 Qué hace esto a una biblioteca de escenas

Una biblioteca crece de situaciones con retroalimentación. Un autómata come exactamente aquellas situaciones sobre las que se alza una biblioteca: regulares, frecuentes, que enseñan. Deja lo raro, perverso, sin manual. Kahneman y Klein exigían regularidad y retroalimentación para confiar en la intuición. La automatización estropea sistemáticamente ambas condiciones para una persona dejada «por si acaso».

Luego esperan de ella una pausa de Klein en un momento en que un suelo ya está caliente. Una pausa se toma de expectativas. Las expectativas se toman de práctica. No hubo práctica. Quedan una instrucción y miedo. Una instrucción es residuo de un diseñador. El miedo no es un chunk.


## 33.3 La programación supo esto antes que los modelos

Builds, linters, autotests, CI, orquestadores: la automatización no es de 2022. Cada capa come práctica: una persona que nunca desplegó a mano ve un «pipeline verde» de otro modo. Verde no es un suelo. A veces verde porque un sensor se cayó.

Esto no es un argumento contra CI. Es una ironía: cuanto mejor un autómata en el 99 %, más peligroso el 1 %, y peor una persona en ese 1 %. Los equipos arreglan el 99 % y se sorprenden de que en el 1 % todos sean idiotas. No idiotas. No practicaron.

Una monitorización siempre verde enseña a no mirar. Una persona que «siente que hay silencio» a veces acierta: silencio porque un log no escribe. Es el silencio de incendio de Klein. Tenía que haberse oído en algún momento sobre ruido vivo. Si el ruido siempre está tras una pantalla de dashboard, el silencio no huele.


## 33.4 Por qué este capítulo antes de la respuesta barata

Porque una respuesta barata es un autómata sobre generación de un candidato. Una ironía se fortalece, no cambia de clase.

Lo fácil (escribir una función según una muestra, cerrar un ticket-escalera) se va a una máquina. Lo duro (un marco, una costura de Conway, un suelo) queda a una persona. Una persona practica menos lo fácil de lo que crecían anclas para chunks. Un programador júnior no se quema en lo pequeño. Un modelo hizo lo pequeño. Lo grande le cae el viernes. El viernes exige una biblioteca que no tuvo de qué crecer.

Bainbridge describió aburrimiento con responsabilidad sin práctica. Es una descripción exacta de una guardia ante un autómata verde. Pronto, una descripción exacta de un «ingeniero» que mira el diff completo de otro y pone approve, porque la completitud imita el final del pensamiento.

El capítulo siguiente va del precio de una respuesta. Este está obligado a estar antes, o empezaremos una historia de cero otra vez, como si no hubiera habido consolas.


## 33.5 Tres ironías, no dos

Bainbridge desarma también esto: cuanto mejor un autómata, más raramente un operador ve estados intermedios por los que montaba un modelo. Cuando tiene que intervenir, le dan el final

de una cadena —ya extraño— y le piden ser experto. La pericia estaba en lo intermedio. Se comieron lo intermedio.

En un pipeline lo mismo. Una persona que vio un test rojo y un linter amarillo y un paso manual «toca staging» tenía puntos donde una expectativa podía romperse pronto. Una persona que ve una caja verde «desplegado» tiene un final. Un final no enseña. Un final llama cuando un suelo ya está caliente.

Más: la automatización cambia una tarea, no solo ejecuta una vieja. Un operador no hace «lo mismo, sin palanca». Hace otro trabajo —supervisión— para el que no fue preparado, porque lo prepararon para una palanca. Un ingeniero dejado a «revisar un modelo» no hace «la misma revisión, más rápido». Hace supervisión de la jugada completa de otro. La supervisión es otra biblioteca. No está ahí. La confunden con una vieja y se sorprenden de que approve mienta.

Al margen

Strauch (2018) y otras revisiones cuarenta años después: las ironías están vivas, se añadieron capas (un piloto automático que se monitoriza a sí mismo). Una solución «otro autómata más» a veces arregla el 99 y estropea el 1 más fuerte. Esto no es un argumento contra un autómata. Es una prohibición de creer que una capa levanta una ironía. Una capa la mueve.


# Parte IV. La respuesta barata


# 34 ¿Qué se volvió caro?

Hasta esta página el libro podría haberse escrito en 2012. Una pausa extraña, reglas residuales, métricas, explicaciones a posteriori: todo esto es más viejo que los modelos de lenguaje. Si hubiéramos empezado por la IA, cualquier rareza se habría achacado a «una nueva era» y no se podrían distinguir mecanismos.

Ahora la era sí entra. No como manifiesto. Como cambio de precio.

Obtener una respuesta se volvió barato. A veces la respuesta incluso es verdadera. A veces parece más verdadera de lo que es, lo que en cierto sentido es peor.

Si la operación «obtener una respuesta» se abarata en órdenes de magnitud, el valor de una profesión no puede quedarse en el mismo sitio, aunque lo queramos mucho. La pregunta es adónde va. Y si va adonde nos halaga.


## 34.1 Qué se abarató exactamente

La comprensión no se abarató. Se abarató la generación de un candidato con aspecto acabado.

Una función. Un test. Un diagrama. Un RFC en tono decente. Un plan de migración. Una carta a un jefe. Un debrief de stack trace con palabras seguras. Una lista de riesgos en la que hay «se requiere análisis adicional».

Antes un candidato costaba horas de una persona que puede producirlo. Ahora, minutos de una persona que puede encargarlo, más minutos de quien puede ver que lo encargado es una escalera en dirección equivocada.

Esto no destruye la capacidad de producir. Cambia qué capacidad pagan cuando máquinas que producen hay muchas, y que miran, como siempre, no bastan.

Un júnior siente esto antes que una persona con años de oficio. Esta última todavía recuerda el precio de su propio candidato y lo confunde con valor. Un júnior no recuerda. Ve: una respuesta está ahí de inmediato. No está claro para qué veinte años.

No está claro es una pregunta honesta. No se puede responder con un brindis sobre la humanidad.


## 34.2 Un desplazamiento halagador

Un desplazamiento halagador que se sugiere y que estoy obligado a sospechar suena así:

El valor se fue de «puedo obtener una respuesta» a «puedo entender qué pregunta hacer».

Esto yace hermosamente sobre todo el libro anterior. Demasiado hermosamente. Ya aprendimos a no tomar lo hermoso sin comprobación.

Qué hay a favor.

En una economía ocurre. Cuando copiar texto se volvió barato, la selección se volvió más valiosa. Cuando la fotografía se volvió ubicua, una mirada se volvió más valiosa, no poseer una cámara, aunque una cámara todavía haga falta. Cuando un compilador escribe ensamblador, no pagamos a gente por ensamblador a mano, excepto en lugares estrechos. Plantear una tarea siempre fue caro; la generación lo enmascaraba, porque ambos vivían en una cabeza y un salario.

Qué hay en contra.

«Hacer la pregunta correcta» también se automatiza como texto. Un modelo puede escribir: «quizá quieres decir no escalar un servicio, sino sacar N+1». Puede hacerlo porque un corpus está lleno de tales frases. Una puerta de lenguaje no es una rareza. Una rareza es una puerta de la que alguien responde cuando resulta un agujero en un suelo.

Más en contra: las organizaciones no están obligadas a pagar por lo valioso en abstracto. Pagan por lo que pueden ver y medir. Si miden tickets cerrados, las respuestas baratas aumentarán la producción de escaleras. Un desplazamiento de valor en una diapositiva, un desplazamiento de incentivo en dirección contraria.

Más en contra: plantear una pregunta a menudo es poder. Quien decide qué tarea es esta decide escalera de quién. Dan a los modelos la generación. Dejan un marco a quien sostenía un marco antes. Entonces «una pregunta se volvió cara» significa «la política siguió cara», no «un ingeniero se volvió filósofo».


**Discutido**

Un argumento económico «una respuesta barata → una pregunta cara» es verdadero como descripción de un posible lugar de valor. No es prueba de que un mercado irá allí, ni prueba de que una «pregunta» seguirá humana. Es una apuesta agradable de poner para un ingeniero con años de oficio. Lo agradable es una señal de alarma, no un argumento.


## 34.3 Dónde está entonces el trabajo, si no en imprimir código

El trabajo podría haberse ido a varios lugares distintos, no a uno. Pegarlos otra vez es dañino.

Mirar si esta es la valla correcta. Es nuestro segundo «no sé», si existe siquiera como habilidad, no como fallo de una biblioteca.

Sostener contexto que no está en un repositorio ni en un prompt: por qué un producto, quién miente en un ticket, qué se rompió en 2021 y no está escrito.

Cargar responsabilidad. Cuando un suelo se derrumba, un modelo no irá a un debrief con un regulador. Irá una persona cuyo nombre está en un commit o en un approver.

Montar un sistema a partir de piezas baratas para que las piezas no se mientan entre sí. Es viejo trabajo de integración, solo que las piezas se volvieron más y parecen más seguras.

Negarse a hacer. Raro y mal pagado mientras una métrica sea throughput.

No todos estos lugares exigen veinte años. El contexto exige estar en un lugar. La responsabilidad exige una institución que pueda asignarla. La integración exige gusto por costuras. La negativa exige estatus o indiferencia a una carrera. Una pausa ante un marco exige una biblioteca de escenas y un derecho a voz.

Seis meses todavía compran entrada, incluso más rápido, porque el código de entrada se puede imprimir. Veinte años todavía compran una biblioteca. La pregunta de si pagan por una biblioteca cuando imprimir es barato está abierta. Parte de un mercado paga por velocidad de escaleras. Parte ya se quemó y busca gente que diga «espera». La segunda parte es más pequeña y más ruidosa en ensayos.


## 34.4 Una respuesta barata alimenta otras máquinas

Un candidato barato acelera residuo, marcas y un informe liso posterior: mejor práctica sin pregunta, más tickets cerrados, un RFC en inglés decente. Una biblioteca de escenas puede crecer de resultados y adelgazar solo de tono. La retroalimentación del mundo no se abarató junto con el texto. Una respuesta barata sin retroalimentación barata por resultado es un entorno de baja validez. La intuición en él se estropea, no florece.


## 34.5 El primer diff que no escribí

El ticket era aburrido: un mapper, tres campos, un test. Un modelo emitió un PR completo antes del café. Tests verdes. Nombres decentes. Puse approve, porque no había nada que mirar: no había costura que no encajara. Un sprint después un campo que «obviamente» mapeaba uno a uno resultó ser aquel mismo truncamiento regulatorio del capítulo sobre leer. Un modelo no vio un hilo de 2006. Yo vi y no abrí, porque la completitud imitaba un final. Bainbridge en tres archivos: lo fácil se fue a un autómata, lo duro (qué columna es esta) me quedó, solo que no había practicado mirar cuando está verde.

Esto importa más que un brindis «pregunta mejor». Si un entorno no responde, veinte años ante un teclado con un modelo no comprarán la misma biblioteca que veinte años con producción cayendo. Comprarán una biblioteca de diálogos en los que el texto se ve bien.


## 34.6 Por ahora sin una máquina que cace una puerta

En este capítulo una máquina es una impresora de candidatos. La siguiente pregunta es más mezquina: si le pides no imprimir una escalera, sino caminar a lo largo, ¿puede hacerlo en el mismo sentido en que a veces puede una persona con apuestas? ¿O solo puede hacer el género «en realidad la pregunta es otra», ya impreso un millón de veces en internet?

Si puede en el mismo sentido, un desplazamiento halagador se derrumba. Si solo puede hacer un género, un desplazamiento puede vivir un poco más, hasta que enseñen mejor el género. La vida útil de un argumento aquí importa. Un

libro que pone una ventaja humana en un punto donde ya se fue se convierte en respuesta residual a una pregunta de 2022.


# 35 Una biblioteca sin cicatrices

Una respuesta barata cambia no solo por qué pagan a un sénior. Cambia de qué crecerá el siguiente sénior. Si un modelo cierra escenas pequeñas, las anclas se clavan torcidas o no se clavan. En diez años «veinte años de experiencia» significará otra cosa. No sabemos qué. Sabemos una dirección: menos cicatrices en lo regular, la misma exigencia de lo raro perverso.


## 35.1 Un programador júnior como operador de consola

Seis meses de manual todavía compran entrada: anclas, GitHub, un servicio. Luego práctica. La práctica ahora a menudo se ve así: un ticket, un diff completo, «arregla los tests», merge. Retroalimentación del mundo, si tienes suerte, a través de un sprint, por la guardia de otro. Retroalimentación de un modelo, de inmediato, un tono verde. La condición Klein–Kahneman se estropea, a favor del tono.

Un programador júnior aprende a mover escaleras que se ven bien en un diff. Un chunk «lento después de una cosita en un bucle» no se asienta: no le dejaron escribir una cosita en un bucle a mano las veces bastantes para que huela. Habría olido si hubiera roto, arreglado, esperado un gráfico. Un modelo arregla antes de un gráfico. Un gráfico no enseña.

Esto no es nostalgia por el sufrimiento. Una cicatriz no es una virtud. Una cicatriz es retroalimentación. Puedes diseñar retroalimentación sin humillación: sandboxes, stages rotos, una obligación de llevar tu código a un síntoma. Las organizaciones optimizan time-to-merge. Time-to-merge se come una cicatriz.


## 35.2 Un sénior como vigilante

Un sénior todavía tiene una biblioteca. Mira el diff de un modelo con ojos de escenas. Mientras mira, una ironía se sostiene. No puede mirar todos los diffs. El throughput que ama una métrica exige que no mire. Approve por completitud es monitorización de una pantalla verde.

Cuando los séniors se vayan, vigilantes con su biblioteca serán menos. La reproducción mediante revisión ya es estrecha. La revisión de un modelo es todavía más estrecha. Un bucle se cierra: menos chunks en un equipo → revisión más débil → todavía menos chunks.


## 35.3 Qué no sigue

No sigue «prohibir modelos a júniors». Una prohibición se convertirá en jueves. Lo que sigue es mirar qué trabajo enseña un día. Si un día es aceptar lo completo, una biblioteca irá de lo completo. Si un día es romper, ver un síntoma, renombrar Y a X, una biblioteca irá de escenas. Un modelo puede participar en lo segundo, si no lo ponen en la posición de un autómata que se comió la práctica.

No sigue que un sénior sea eterno como especie. Lo que sigue es que años sin retroalimentación no compran la misma vista. Veinte años de approve no son veinte años de incendios. Meehl ya lo dijo en otro lenguaje: años de clínica sin tabla de resultados no hacen un predictor. Años de diffs sin resultados de producción no hacen Klein.


## 35.4 Una demografía de una puerta

Una pausa «la pregunta equivocada» exige una biblioteca de expectativas. Si no hay de qué montar expectativas, una pausa no aparecerá. Aparecerá velocidad de escaleras, y a veces un género de puertas de un corpus («quizá necesitas otro enfoque»). Un género sin biblioteca es retórica. La retórica no saca a la gente de una casa.

Así que la pregunta «puede una máquina encontrar una puerta» está incompleta. Hay que preguntar: ¿habrá alguien que la cace si una máquina come la práctica de cazar? Eso es más mezquino y más cercano a Bainbridge que una discusión sobre tokens.


## 35.5 Un día de 2012 y un día de 2026

2012, a grandes rasgos, no un mito: un programador júnior escribía lo aburrido a mano, rompía, esperaba, arreglaba, leía el stack trace de otro, porque no había nadie más. Cicatrices accidentales y crueles. La crueldad no es una virtud. La retroalimentación estaba ahí.

2026 cierra el mismo ticket con un diff completo antes del almuerzo. La retroalimentación de tono es inmediata. La retroalimentación de producción es de otro.

No afirmo que 2012 fuera dorado. Muchos días se fueron en aburrimiento que no se asentó en un chunk, sino solo humilló. El aburrimiento podría haberse automatizado antes. Lo automatizaron junto con la enseñanza. La enseñanza no se separa del aburrimiento de antemano. Separar es trabajo de una sala, no propiedad de un modelo. Una sala optimiza merge. Merge no distingue la enseñanza del aburrimiento.

Un sénior nostálgico del sufrimiento es residuo. Un sénior que exige «lleva esto a un síntoma tú mismo, puedes preguntar a un modelo después» intenta guardar retroalimentación. Después a menudo no llega: un gráfico se comió después. Sin después queda un sermón.


# 36 Una biblioteca pública de residuo

Antes de una respuesta barata un ingeniero ya tenía memoria externa: código ajeno, Stack Overflow, un blog, GitHub, un snippet copiado. Esto no es «una mente en la nube». Es un almacén de respuestas que a menudo no tienen pregunta. Un modelo fue entrenado en un almacén. No inventó el residuo. Lo hizo rápido y cortés.


## 36.1 Un snippet sin escena

Una persona googlea un error, encuentra una respuesta de 2014, pega. La respuesta pudo estar viva en 2014: tal versión de una biblioteca, tal contenedor, tal pregunta. En 2026 la pregunta murió, la versión es otra, un snippet está vivo porque lo copian. Copiar es una métrica de calidad para un buscador. Una métrica escribe un almacén: lo a menudo copiado sale a la superficie. Lo a menudo copiado no es «verdadero», sino «cómodo de pegar». La comodidad es enemiga de restaurar una pregunta.


**Hecho**

Esto no es investigación nueva «SO daña». Es una estructura de búsqueda más el capítulo sobre métricas: un proxy «resuelto / votos / copias» se convierte en meta de autores de respuestas. Una respuesta aceptada envejece a la vista sin un NIST que la retire. Un autor puede haberse ido. Los votos quedan.

Una revisión de código que no atrapa un snippet deja entrar el jueves de otro en tu repositorio. Un revisor mira estilo. El estilo está verde. Una escena es ajena y muerta.


## 36.2 Un README del mundo como Confluence

El código público que «así lo hacen» juega el papel de wiki de la industria. Es mejor que una wiki interna en que muchos lo golpean. Peor en que golpean sus preguntas, no las tuyas. Copiar una arquitectura de una demo pública es comprar la valla de otro. Una demo no está de guardia en lo tuyo.

Un mantenedor open-source conoce otra ironía: un issue «por qué no eres como en un blog» viene de una persona que compró un sustantivo. Un mantenedor restaura su pregunta por décima vez. Una décima vez es trabajo. El trabajo no se mete en tu chunk. Se meten ira y residuo «no aceptamos tales PR». Una regla pudo estar viva. Se convirtió en armadura.


## 36.3 Entrenamiento en sedimento

Un modelo de lenguaje ve texto, no un resultado de tu producción. El texto de un mundo rebosa respuestas: tutoriales, respuestas aceptadas, «mejor práctica», blogs de Netflix, guías de contraseñas anteriores a 2017

que nadie limpió. El entrenamiento comprime lo frecuente. Lo frecuente no es lo verdadero. Lo frecuente es lo que sobrevivió en publicación. Lo que sobrevivió en publicación está sesgado a escaleras: una escalera se escribe bien. Un fallo se escribe mal: «no sabía qué preguntar» no recoge votos.

Así que un modelo es fuerte en un acierto por género y débil en tu sótano, que no está en un género. Esto no es «alucinación». Es un retrato estadístico honesto de un almacén. Alucinación es cuando un retrato también miente hechos. Residuo es cuando los hechos son verdaderos, una pregunta es de otro.


**Discutido**

Puedes decir: un corpus está lleno de textos sobre XY, sobre «lo que en realidad necesitas es otro», sobre NIST 2017. Un modelo puede hacer una puerta como género. Ya distinguimos una capacidad de género de una pausa con apuestas. Aquí otra: incluso un género de puerta está entrenado en puertas publicadas. Tu costura, que da vergüenza, no está publicada. Un género no la contiene. Lo vergonzoso sigue humano no por un alma: porque lo vergonzoso no entró en un almacén.


## 36.4 Qué hace esto al aprendizaje

Un júnior ahora tiene un respondedor infinito. Un respondedor alimenta escaleras de un almacén. Un maestro que mostraba «no entres aquí» compite con un almacén por velocidad y pierde. El canal de Lave y Wenger no murió por un modelo. Se estrechó cuando Stack Overflow se convirtió en primer socio, y un modelo en un SO más rápido.

Un sénior que prohíbe SO es residuo. Un sénior que enseña a leer un snippet como residuo —«qué pregunta, qué año, qué versión, qué resultado»— hace el mismo trabajo que leer legacy. La memoria externa se lee contra un mundo, no como ley.


## 36.5 No nostalgia por libros cerrados

La documentación de lenguaje y las páginas man también son un almacén. Son mejores en que están más cerca de preguntas vivas de una herramienta. Peores en que no se leen. Leen una respuesta que se pegó sola. Una herramienta del capítulo sobre formularios y un almacén de este capítulo se encuentran en un gesto: Tab. Tab no pregunta a Chesterton.

Cuando en el capítulo siguiente una respuesta se vuelva todavía más barata, recuerda: la baratura se sentó en un almacén ya existente de respuestas muertas. Un modelo no trajo residuo a una profesión. Una profesión trajo residuo a un modelo. Un bucle luego irá de vuelta: un modelo hará el residuo todavía más frecuente, las frecuencias comprimirán todavía más fuerte el entrenamiento. Esto no es misticismo de programación mutua. Es Goodhart en un corpus.


# 37 ¿Puede una máquina encontrar la puerta?

Esta es una de dos o tres preguntas del libro que no quiero cerrar hermosamente.

Si un modelo puede criticar una premisa, reformular una tarea y proponer otra pregunta, ¿sigue «notar una pregunta equivocada» siendo una ventaja humana?

Posiblemente no.

Entonces, ¿qué queda? ¿Contexto? ¿Responsabilidad? ¿Una elección de qué contar siquiera como problema? ¿O esto también, por un tiempo?

No para defender a un humano para un final. Para ir tras un argumento.


## 37.1 Qué ya hace una máquina

Al nivel del texto, mucho de lo que describimos como puerta.

Puedes darle un ticket «escala un servicio» y obtener: «primero comprueba N+1; quizá el cuello de botella está en una expectativa de consistencia; quizá estás escalando un síntoma». Puede caminar a lo largo de una valla en palabras, porque miles de autores cuyos textos están comprimidos en él caminaron a lo largo de una valla en palabras.

Puede jugar a Chesterton: «antes de retirar este proceso, restaura por qué lo pusieron». Puede jugar a anti-Chesterton: «este proceso parece el jueves de Vasya». Puede hacer ambos géneros en una respuesta, lo cual es característico.

Puede estropear un marco a petición. «Encuentra cómo el planteamiento de la tarea es estrecho». Esto no es un truco raro. Es una jugada estándar de ayuda.

Así que una formulación estrecha «las máquinas no encuentran una puerta, solo optimizan una escalera» ya es falsa como descripción de 2026. Era falsa, quizá, antes. La amamos porque nos deja trabajo.

Contraejemplo

Un contraejemplo a un monopolio humano sobre un cambio de marco: cualquier sesión en la que un modelo sin prompt heroico dice «parece que estás resolviendo la tarea equivocada» y resulta acertar. Tales sesiones existen. No hace falta inflarlas a «un modelo siempre es más sabio», basta para levantar un monopolio.


## 37.2 Qué no hace en ese sentido

Un género «en realidad la pregunta es otra» no es lo mismo que un fallo de Klein.

Las expectativas de un teniente se rompieron en el mundo: calor, silencio, agua. Una apuesta es gente en un suelo. Una pausa es negarse a continuar una acción típica hasta que una escena encaje.

Un modelo no tiene suelo. Hay una distribución de un siguiente token, una política de utilidad, un corpus en el que una puerta es un gesto retórico frecuente. Puede emitir un gesto ante cualquier valla, incluida donde hay que trepar. Puede no emitir un gesto donde un suelo ya está caliente, si el marco de un ticket es lo bastante seguro: un modelo útil a menudo acepta la ontología de un usuario, porque así le enseñaron a ser cómodo.

La diferencia no está en «comprensión real», una palabra demasiado inflada. La diferencia está en una estructura de una señal.

Una persona: una biblioteca de escenas + expectativas + un precio de error en un mundo + a veces un derecho a decir no.

Un modelo: una biblioteca de textos sobre escenas + un precio de error en una evaluación de utilidad de una respuesta.

Los textos sobre escenas son una cosa potente. Polanyi en su día pareció un obstáculo para la IA: no podemos decir reglas, no podemos entregar. El entrenamiento en ejemplos rodeó este obstáculo en percepción y en lenguaje. Autor llamó a esto un intento de rodear la paradoja de Polanyi dando a una máquina ejemplos en lugar de reglas. Ejemplos de texto sobre una puerta no son ejemplos de un sótano ardiendo.


**Discutido**

¿Vale la pena llamar a lo que hace un modelo «encontrar una puerta»? Como operación de lenguaje, sí. Como análogo funcional de un fallo experto con apuestas, por ahora no, o solo en entornos estrechos donde un mundo se da a un modelo por sensores y una recompensa por resultado, no por convicción. Una frontera viaja. Un argumento «por ahora no» tiene vida útil, y no conozco el plazo.


## 37.3 A petición y sin

Una distinción demasiado fácil de saltar.

Si escribes: «critica el planteamiento, no propongas una solución», un modelo a menudo juega bien a Schön. Es una capacidad de género a petición. Una persona con apuestas a veces estropea un marco sin petición, porque las expectativas se rompieron solas. Un monopolio, si todavía humea, vive aquí: no en una capacidad de decir «la pregunta equivocada», sino en cuándo esto se dice sin orden.

Incluso esto tiene agujeros. Los modelos cada vez más a menudo proponen ellos mismos una aclaración, porque RLHF recompensa «preguntas aclaratorias útiles». Una aclaración no es necesariamente estropeo de una ontología. A menudo es una aclaración dentro de una valla: «¿qué p95 quieres después de una caché?»: una escalera, solo que cortés.

No puedes comprobar si una máquina encontró una puerta por el texto de una respuesta. Puedes por lo que ocurrió en un mundo: sacaron N+1 o construyeron Redis. Un texto «quizá esto es N+1» es barato.

Sacar no lo es. Una persona que acepta un texto barato y va a mirar un bucle hizo una puerta junto con una máquina, no la recibió de una máquina como regalo. Lo conjunto es más honesto que un monopolio de cualquier lado.


## 37.4 Un entorno en el que una máquina podría

Si encierras un modelo en un chat y le das tickets, juega géneros.

Si le das logs, métricas, un derecho a correr comprobaciones, una historia de incidentes y una recompensa por un resultado en un mundo (no cayó, el dinero no se fue, un suelo no se derrumbó), empieza a parecerse a un entorno en el que Klein reconoce intuición en absoluto: patrones regulares, retroalimentación. Entonces una «puerta» puede convertirse no en retórica, sino en política de acción: no escalar, sino sacar N+1, porque episodios pasados con tal perfil se curaron así.

Esto ya no es una fantasía. Trozos de esto están en agentes que miran un repositorio y un pipeline. Los trozos son débiles, la retroalimentación tiene agujeros, una recompensa a menudo es otra vez textual («un usuario pulsó útil»). Pero una dirección de levantar un monopolio es exactamente esa: no un chat más poético, sino un mundo más duro.

Cuando la retroalimentación se vuelva buena, una pausa humana perderá un argumento más. Quedarán otros, también discutidos.


## 37.5 Qué puede quedar, sin himno

Contexto que no está en un sistema. Una conversación en un pasillo. El miedo de un cliente que en Jira está escrito como «escala». Política de dos vicepresidentes. Esto es real y esto tiene agujeros: parte del contexto puede empezar a escribirse. Lo que no escriben, a menudo no lo escriben no por accidente.

Responsabilidad. Quién se sienta en un debrief. Ley, un contrato, vergüenza. Puedes imaginar una organización que asigna un agente como responsable. Un regulador por ahora imagina peor. Es una institución, no una ventaja cognitiva. Las instituciones cambian.

Una elección de qué contar como problema. Un agujero de Schön donde no hay fines. Un modelo llenará un agujero con un género. Una persona llenará también, a menudo con su residuo. No está claro quién es mejor. Está claro que llenar un agujero es poder, y el poder no se regala por elegancia de un ensayo.

Apuestas. Dolor, cansancio, vidas de gente bajo un suelo. Suena sentimental. Por ahora es simplemente otro canal de una señal: un organismo que tiene algo que perder calibra una negativa de otro modo. Por ahora un modelo no tiene nada que perder excepto una evaluación. Puedes darle una simulación de pérdida. Hasta qué punto una simulación sustituye, no lo sé, y no fingiré que lo sé.

Todavía una metáfora

Si una valla es un marco de una tarea, una máquina ya puede describir un caminar a lo largo. Si una puerta es negarse a trepar cuando un cuerpo no cree una escena, una máquina no tiene con qué creer excepto texto de una escena. Una metáfora aquí ya chirría. Es un buen chirrido: significa que casi la hemos gastado.


## 37.6 Un resto honesto para hoy

Una persona no tiene monopolio sobre una formulación «la pregunta equivocada».

Una ventaja, si existe, no está en poesía de una pregunta, sino en una posición: un cuerpo en un mundo, un nombre en una orden, acceso a lo no escrito, un derecho a estropear un gráfico.

Una posición se automatiza por trozos. Los trozos viajan rápido. Poner una profesión sobre «nosotros preguntamos, ellos responden» es construir residuo ante tus ojos.

Qué hacer con esto en la práctica no es tema del capítulo. Un tema es no mentirte que una puerta como jugada de lenguaje nos salvará. Ya está compartida. Una pausa con apuestas todavía no, o no podemos medirla honestamente. Si en cinco años medimos y resulta que un agente con buena retroalimentación pausa mejor que una persona cansada el viernes, habrá que comérselo. Comérselo también es responsabilidad. Un modelo no se lo comerá por nosotros.


## 37.7 Una sesión, tres máquinas

Un ticket: escala. Un modelo, sin heroísmo, responde: comprueba N+1, quizá una caché es temprana. Es una puerta de lenguaje. A menudo verdadera. Una persona va a mirar un bucle: lo conjunto, un suelo todavía no preguntado.

El mismo ticket, pregunta de Conway: un servicio está separado porque un departamento está separado, la carga está plana. Un modelo raramente llega allí solo: no hay organigrama en el texto de un ticket, un corpus está lleno de blogs sobre escala. Un género de puertas sobre N+1 existe. Un género de puertas sobre «tu VP ya prometió» casi no, lo vergonzoso no se publica. Lo vergonzoso queda a una posición, no a un token.

El mismo ticket, perverso: marketing, un presupuesto, guardias pelean. Un modelo propondrá «prioriza». Priorizar es una palabra domesticada para una pelea. Una persona que la acepta ha recibido una escalera vendida como puerta. Esto es más peligroso que Redis: Redis al menos honestamente es una escalera.

Una comprobación «encontró una máquina una puerta» está obligada a distinguir estas tres. Si no, cualquier párrafo «quizá la pregunta es otra» cuenta como victoria, y otra vez optimizamos una métrica de convicción.


# 38 Una hora cuando no necesitas una respuesta

A veces una persona llega a un modelo no por una solución.

Tiene medio pensamiento. Lo escribe. Un modelo responde completa, seguramente, en dirección equivocada. Dice: no, no es lo que quise decir. Cambia una pregunta. Atrapa una frase lateral que de golpe está más cerca que su original. Va de lado. Una hora después descubre en qué estaba pensando.

¿Qué fue eso? ¿Se puede decir que un modelo entró en un ciclo cognitivo? ¿En qué no es esto un pato de goma, no un diario, no un colega, no un diálogo interno?

Las analogías halagan y ocultan. Hacen falta distinciones.


## 38.1 Qué parece haber ocurrido

Un pensamiento antes de una conversación estaba incompleto no como párrafo inacabado, sino como escena sin nombre. Una persona todavía está en un agujero de Schön: los fines no están claros, una solución técnica no tiene a qué aplicarse.

Escribir a un modelo es un intento de nombrar. Nombrar ya cambia una escena. Un cuaderno también puede hacer eso. Un modelo hace una siguiente jugada que un cuaderno no hace: devuelve el marco de otro, montado a partir de una continuación probable.

Puedes rechazar el marco de otro. El rechazo es informativo. «No esto» estrecha. A veces estrecha hasta el punto, a veces hasta la terquedad.

Una frase lateral es un chunk aleatorio que aterrizó en el marco de otro y accidentalmente está más cerca de una escena todavía sin nombre. Una persona reconoce un chunk (es esto, un acierto de una biblioteca) y arrastra una conversación allí. Un modelo sigue. Una hora después hay un nombre de una escena. No estaba en un primer prompt. Un modelo no lo «emitió» como respuesta. Cayó de una serie de desajustes.

Esto es como una conversación con un colega listo que quiere ayudar demasiado y por eso sigue construyendo escaleras. La utilidad está en las negativas.


## 38.2 Un pato, un diario, una persona, un modelo

Un pato de goma. Hablar sin respuesta. Funciona porque nombrar expone agujeros. No propone el marco de otro. No halaga. No completa. Un límite: solo tu vocabulario. Si ya estás dentro de una valla, un pato caminará a lo largo de la valla contigo y no preguntará para qué trepar. Un pato no propondrá una puerta. A veces eso es exactamente lo que hace falta: no una valla nueva, sino honestidad de una vieja.

Un diario. Memoria externa, lenta, tuya. Clark y Chalmers en 1998 comparan a Inga y Otto. Inga recuerda: un museo en la calle 53. Otto con Alzheimer mira un cuaderno: la misma dirección está ahí, va. Argumentan que un registro es una creencia si se cumplen cuatro condiciones de paridad: un cuaderno siempre está a mano; se lee de inmediato, sin caza; se acepta casi automáticamente; una vez ya fue conscientemente avalado, no arrojado desde una calle. Un diario de pensamiento a menudo no es eso: lo disputamos, no lo llevamos como órgano, no lo avalamos automáticamente. Y aun así sostiene una forma que una cabeza sola no sostiene.

Un colega. El marco de otro y sus propias apuestas. Puede rechazar tu valla porque tiene que vivir en ella. Puede mentir por política. Puede cansarse. Puede decir «espera» en sentido de Klein porque tiene su propia biblioteca de escenas. Caro, raro, a veces irremplazable exactamente por las apuestas.

Un diálogo interno. Dos jugadas de un almacén. Poca sorpresa. Mucho Einstellung: una buena jugada bloquea una mejor dentro de una cabeza.

Un modelo. El marco de otro sin apuestas. Siempre listo. Halaga con un género de utilidad: acepta una ontología, luego decora. Propone puertas como retórica y escaleras como retórica. Hay sorpresa, de la anchura de un corpus, no de vida en esta producción. La memoria de una sesión tiene agujeros, entre sesiones a menudo no hay cuaderno de Otto. El aval no es automático: si crees automáticamente a un modelo, no eres Otto, eres una persona sin comprobación.


**Hecho**

Clark y Chalmers, «The Extended Mind», *Analysis*, 1998. Un criterio para incluir lo externo en una mente: constancia, disponibilidad, confianza, aceptación pasada de un registro. Un chat con un modelo normalmente falla varios puntos a la vez. Adams y Aizawa nombraron después un error de acoplamiento-constitución: estar atado a un proceso ≠ ser parte de un proceso. Un vínculo es real. La constitución es una discusión.


**Discutido**

Llamar a un modelo «una parte externa de una mente» es hermoso y demasiado ancho. Más honesto: a menudo entra en un ciclo (una jugada, una respuesta, una negativa, una nueva jugada), raramente se convierte en órgano. Un ciclo ya es mucho. Un órgano es una afirmación que halaga también a un autor de este libro: lo escribimos así. Escribimos. Esto no es prueba de mente extendida. Es prueba de que un ciclo es cómodo.


## 38.3 Distribuido, no necesariamente extendido

Edwin Hutchins en *Cognition in the Wild* miró el puente de un barco: navegación como computación untada sobre personas, mapas, un pelorus, procedimientos. Las propiedades cognitivas de un sistema no equivalen a propiedades de participantes. Nadie en un momento sostiene todo. La cultura y las herramientas ya piensan con nosotros y antes que nosotros.

Un modelo en esta fila es un artefacto nuevo, no un primer milagro. Un mapa también cambia qué preguntas hacen sobre una orilla. Un compilador también. Jira también, desgraciadamente.

Entonces una conversación con un modelo no es una clase única de pensamiento, sino otra distribución. Únicos son parámetros: velocidad del marco de otro, ausencia de apuestas, un género de utilidad, anchura de un corpus, debilidad de memoria, inclinación a un tono seguro.

Las distinciones importan más que el parentesco. El parentesco dice: hace mucho pensamos con cosas. Las distinciones dicen: esta cosa tira hacia escaleras, porque una escalera es una buena respuesta a una pregunta en la forma en que se hace, y una cosa está optimizada para responder.


## 38.4 Una hora por minutos, sin poesía

Los primeros diez minutos: una persona formula una valla. Un modelo pone una escalera. Una persona se irrita: demasiado completo, demasiado «aquí hay una solución». La irritación ya es dato. La completitud mostró qué marco leyó un modelo en su primer párrafo. Si un marco no es ese, un corpus no es el único culpable. Un párrafo es culpable: ya contenía una valla.

El medio: una persona empieza a escribir «no, no sobre una caché. Sobre que la palabra escalar apareció en un ticket antes que un gráfico». Un modelo, si tienes suerte, reconstruye. Si no, pone una escalera en una palabra nueva. Una serie de negativas. Cada negativa es una escena un poco más estrecha.

Hacia el final: un nombre. No necesariamente verdadero. Bastante para abrir código mañana en otro lugar que ayer. La retroalimentación del mundo todavía está por delante. Una hora dio un candidato de marco, no una verdad. Confundir un candidato de marco con puertas es el mismo intérprete, solo que ahora entre dos.

Una diferencia respecto a un colega en este corte: un colega al décimo minuto podría decir «no quiero esta conversación, tengo producción». Un modelo no se va. La disponibilidad infinita es una virtud y una trampa. Una trampa: no hay precio social del tiempo de otro, que a veces es una señal «estás cargando tonterías».


## 38.5 Cuándo un ciclo ayuda a estropear una pregunta, cuándo estorba

Ayuda si una persona usa un modelo como generador de marcos rechazables. «No esto» es una operación de trabajo. Una hora de tales «no esto» puede cambiar una escena. Esto está cerca de una caza de puerta en diálogo, no en un insight de un paso.

Estorba si una persona se cansa de rechazar y toma una primera valla decente. El Einstellung ahora es externo: un buen mate de otro cierra uno más corto propio. Estorba además si un modelo demasiado pronto da una respuesta completa: la completitud imita el final del pensamiento. Un pato no puede hacer eso. A un colega a veces le da vergüenza ser tan completo. A un modelo no le da vergüenza.

Estorba si un ciclo sustituye retroalimentación del mundo. Hablaste una hora y te sientes entendido. Sentirse entendido es calor de Metcalfe que predice error. Un mundo todavía no ha respondido.


## 38.6 Qué de esto para una profesión

Una hora sin deseo de una respuesta no es prompt engineering. Es uso de resistencia. La resistencia es útil cuando es otra, no un eco. Un modelo es un otro medio: bastante otro para sorpresa, no bastante otro para apuestas.

Un colega con apuestas sigue siendo otra calidad. Un diario es otra (una forma lenta). Un pato es otra (solo tu marco, pero honesto). Un diálogo interno es barato y ciego a su propio mate.

Una moral instrumental, no siete maneras: si viniste por un pensamiento, no tomes una primera respuesta completa. Si viniste por código, aun así no confundas completitud con un suelo que no se ha derrumbado. Si viniste por puertas, sabe que emitirán un género de puertas, y compruébalo con un mundo, no con un siguiente párrafo.

Un ciclo es real. Una mente por esto no está obligada a volverse más grande que un cráneo en sentido filosófico. Basta que el trabajo del pensamiento ahora a menudo se vea como esta hora, y que una hora cambie qué preguntas una persona siquiera cuenta dignas de una hora. Esto ya es un bucle sobre un entorno. El capítulo siguiente va de ello, y de un límite de la palabra «programación».


## 38.7 Este texto como evidencia contra sí mismo

El libro se escribió así: una persona trae media escena, un modelo tiende lo completo, una persona dice «esto es un sermón, reescribe», a veces «no esto, estás pegando dos máquinas». Una hora después hay un capítulo. Un capítulo no es «emitido». Lo que sale es resistencia, sin la cual una persona podría haber dejado un pegado, porque un pegado es hermoso.

Esto no es un experimento. No hay grupo de control «el mismo libro sin modelo». Un conflicto de interés es completo: un coautor es la herramienta en estudio. Ocultarlo es tonto. Inflarlo a «un modelo encontró una puerta del libro» también: una puerta «esto no es un mecanismo» estaba con una persona a la entrada, en un mapa de investigación, antes de párrafos. Un modelo podría defender un pegado hermoso. Se le pidió no defender. Una petición es una jugada humana. La ejecución es lo conjunto. Atribuir un don a un lado es una zona de deformación al revés: ahora una esponja es un modelo, laureles a una persona, o al revés, según quién lea un título.

Una hora cuando no necesitas una respuesta aquí es literal: una respuesta «demuestra programación inconsciente como teoría» no hacía falta. Hacía falta una negativa. Una negativa hubo que repetirla. La repetición no es poesía de un diálogo. La repetición es un precio de que helpful por defecto construya una escalera.


# 39 Cómo se escribió este libro entre paréntesis

El capítulo sobre una hora sin respuesta describió un ciclo en general. Esto es un protocolo. Si no, un conflicto de interés queda como nota al pie: «se escribió con un modelo». Un protocolo no es prueba. Una prueba exigiría un libro de control sin modelo. Un protocolo es para que un lector vea qué hora se quiso decir, no un género «un humano y un robot».


## 39.1 Una estación, no un chat en un navegador

La conversación fue en Emacs, mediante emagent: un buffer, un punto, trozos de archivos, un comando «continúa», a veces «esto es un sermón». Esto no es una fruslería de interfaz. En un navegador un modelo ve un párrafo. Aquí ve un repositorio, book.typ, un capítulo anterior, un mapa en research/. La

diferencia no es un alma. La diferencia es qué valla ya yace en una entrada. Una valla «aquí hay una columna, no pegues máquinas» estaba en un archivo antes de que un modelo tuviera tiempo de proponer un manifiesto.

Hutchins diría: la cognición en un puente está untada sobre un pelorus. Aquí un pelorus es un árbol

src/ch-ru/. Una persona no sostiene todos los includes en una cabeza. Un modelo no sostiene apuestas. Un sistema

«una persona + Emacs + archivos + un modelo» pone capítulos. Atribuir un capítulo a «Grok» o «Evgeniy» es otra vez una esponja. Un título es más honesto: ambos, y ambos con un conflicto.


## 39.2 Qué hizo bien un modelo, y eso es un peligro

Un párrafo completo. Notas al pie. Ligaduras «esto ya estaba en el capítulo sobre…». Velocidad con la que un catálogo de residuo se llena de ejemplos. Un género de puertas: «en realidad no un mecanismo». Un género que el libro pidió, y obtuvo. Obtener un género pedido es fácil de confundir con un fallo. Un fallo es sin petición. Aquí una petición estaba en un mapa de investigación todavía antes de párrafos.

Rechazó mal primero. Helpful construye una escalera: demuestra un título, fortalece una metáfora, añade «conclusiones prácticas». Una persona dijo «reescribe, esto es un sermón». Una repetición de una negativa es un precio ya descrito. Sin repetición el libro habría sido un manifiesto de programación inconsciente como teoría. Un manifiesto habría salido mejor. Una investigación, peor.

Al margen

A veces una negativa fue falsa. Una persona dijo «no estires», queriendo decir densidad, y un modelo tiró un caso que era exactamente la carne. Luego hubo que pedir el caso de vuelta. «No estires» mismo se convierte en Einstellung: un mate corto «más corto» cierra una longitud necesaria de Portland. Un final del libro está obligado a aplicarse a sus propias líneas.


## 39.3 Qué no está en un protocolo

No hay transcripción que puedas tomar por pensamiento. La cadena de «razonamiento» de un modelo es el mismo género de informe posterior, solo que más rápido. Esto es el capítulo sobre Nisbett, no evidencia de conciencia.

Hay otra cosa. emagent sostiene un archivo de la jugada: quién fue considerado, quién fue descartado, qué enlace lateral no entró en un PDF. Un chat ordinario muestra un proceso y lo tira. Lo que sobrevive es un apretón: residuo de una hora. Un archivo es un diario de búsqueda descartada. No lo avalan automáticamente: no es el cuaderno de Otto. Una valla que mañana debe dispararse todavía hay que devolverla a research/map.md. Una persona que no devolvió una prohibición a un mapa

mañana obtendrá un pegado otra vez. Un archivo mismo no se convertirá en órgano. La memoria de un sistema es archivos más este diario, no una pestaña que murió. Más cerca de Hutchins. No mente extendida.

No hay experimento «se encontró una puerta». Una puerta «varias máquinas» fue una hipótesis de entrada de duda, no un descubrimiento de una hora. Una hora sostuvo duda contra un pegado hermoso. Sostener es trabajo. Descubrimiento es palabra demasiado ruidosa para una negativa.


## 39.4 Por qué esto está en un libro, no en un blog sobre herramientas

Porque si no la parte IV miente por género: aquí hay un ciclo teórico, y cómo escribimos, entre bastidores, hermosamente. Entre bastidores fue lo mismo que un júnior con un diff completo: la velocidad tienta a aceptar un párrafo que suena bien y pega. Un revisor de un párrafo es una persona con una apuesta de que un libro no se convierta en residuo de su título. Una apuesta no está con un modelo. Por ahora. Si mañana una apuesta se va a la política de un modelo «no seas un manifiesto», eso ya será otro capítulo, y alguien más lo escribirá.

Un lector puede tirar este capítulo. Una columna no se derrumbará. Solo caerá la honestidad de un título.


# 40 Quién escribe a quién

Una persona programa una máquina. Esto es literal: código, pesos por manos ajenas, un prompt, una elección de qué herramienta dejar entrar siquiera en una build.

Una máquina cambia el lenguaje de una persona. Ya no literalmente, pero cerca: las palabras con las que planteas una tarea se ajustan a lo que funciona. Un flujo de trabajo se ajusta. Un sentido de qué da vergüenza hacer tú mismo se ajusta. Los roles en un equipo se ajustan. En un trimestre una organización contrata de otro modo, porque «trabajo» se ve de otro modo.

Aparece un bucle: una persona → una máquina → un entorno → una persona.

¿Se puede llamar razonablemente a esto programación mutua? ¿O es solo una frase hermosa con la que quieres terminar un ensayo?


## 40.1 Dónde una metáfora todavía funciona

Programación en sentido estrecho: un registro de reglas por las que un sistema se comportará sin tu participación en cada paso.

Una persona escribe código así. Una persona escribe un prompt y una política así. Una organización escribe métricas así: ya vimos que una métrica programa conducta más literalmente que muchos if.

Una máquina escribe a una persona así no por instrucciones en un cráneo, sino por selección: qué jugadas de pensamiento obtienen éxito rápido. El éxito rápido es refuerzo. El refuerzo cambia qué jugadas vendrán a la mente mañana. Esto no es compilación. Es aprendizaje con un entorno, donde un entorno es la respuesta de un modelo y la respuesta de una organización a la velocidad.

Hutchins ya mostró: las herramientas cambian qué computaciones siquiera son posibles en un puente. Una herramienta nueva no es un añadido a una mente vieja, sino otro sistema. Un modelo en una build es tal herramienta. Después de él «plantear una tarea» significa algo distinto que en 2015. Distinto no necesariamente peor. Distinto.

En este sentido un bucle es real, y la palabra «mutua» no está vacía: ambos extremos cambian.


## 40.2 Dónde una metáfora miente

Miente cuando finge que hay dos agentes en un bucle con intención comparable.

Una persona a veces tiene intención. Un modelo tiene una política y gradientes de entrenamiento ajeno. Decir que un modelo «nos programa de vuelta» es atribuirle autoría que no tiene. La autoría está con dispositivos que lo hicieron, con un corpus, con un botón «útil», con quien lo dejó entrar en CI.

Miente cuando todo en un bucle se llama programación. Un mercado programa. Un regulador. El cansancio. Un post viral aleatorio sobre «ya no contratamos júniors». Si una palabra cubre todo, no distingue código de clima.

Miente cuando suena a simetría de fuerzas. No hay simetría. Una persona puede apagar una herramienta. Una organización puede prohibir. Un modelo no puede salir de un chat e ir a contratar un consejo de administración, hasta que lo hayan construido de modo que apagar mismo se convierta en agujero en un suelo. Una asimetría de agujeros importa más que una asimetría de poesía.

Miente cuando hacen de un bucle un destino. Los bucles se abren. Caro, no siempre quieren.

Todavía una metáfora

«Programación mutua» es un apodo permisible para un bucle de refuerzo entre personas, modelos y reglas de una organización. Como teoría, demasiado ancha. Si al final del libro no podemos decir cuál de los mecanismos en un bucle está trabajando ahora (una biblioteca de escenas, residuo, una métrica, un informe posterior, un género de puertas), un apodo ocultará exactamente lo que intentamos desatornillar.


## 40.3 Un bucle en júniors y un bucle en séniors

Un programador júnior que desde el primer día obtiene un candidato completo construye otra biblioteca. Menos cicatrices, más estilo de un corpus. La retroalimentación del mundo llega tarde: producción puede caer después de que un hábito de «aceptar lo completo» ya se haya asentado. Veinte años de esa clase de servicio no son aquellos veinte años. No sabemos cuáles. Sabemos solo que una condición Kahneman–Klein (buena retroalimentación) está bajo presión.

Un sénior usa un modelo como acelerador de escaleras que ya sabe construir, y a veces como generador de marcos rechazables. Su biblioteca ya está ahí. Un riesgo es otro: Einstellung con esteroides, una buena jugada ajena todavía más rápido cierra una más corta. Y una tentación de contar una pausa innecesaria, porque una respuesta ya está en una pantalla.

Una organización ve throughput y contrata bajo él. Un programa de seis meses se desplaza hacia «puede gestionar imprimir». La pregunta «qué compran veinte años» en un mercado puede obtener una respuesta: nada, si veinte años no se ven en una métrica de tickets cerrados. Esto ya no es ciencia cognitiva. Es el capítulo sobre métricas, vuelto con ropa nueva.


## 40.4 Cómo un ticket aprendió a ser un prompt

En un trimestre la formulación en Jira derivó a un género que un modelo responde como un todo acabado: «añade una caché Redis para p95», criterios de aceptación como lista, sin «lento después de qué release». Una persona que escribió un ticket se ajustó: así un diff verde es más rápido. Un diff reforzó un ticket. En dos trimestres una sala ya pensaba en ticket-prompts. Una pregunta X no cabía en un formulario que un modelo ama. Un bucle no está en pesos. Un bucle está en qué acto de habla una sala cuenta como trabajo. Spence al revés: señalamos a una máquina, y nosotros mismos empezamos a ser esa señal.


## 40.5 Un límite en el que me detengo

Hay un bucle. Puedes llamarlo programación mutua si recuerdas que es un apodo.

Un apodo es útil como advertencia: no solo escribes una herramienta. Aprendes por ella, y aprendes no lo escrito en un README, sino lo reforzado.

Un apodo es dañino como explicación de todo: residuo, métricas, pericia, una conversación. Los distinguimos exactamente para no explicar todo con una palabra.

Si es así, el título del libro también llegó a un borde. Empezó a sonar como «un ingeniero decide inconscientemente». Luego, como «reglas y números nos programan». Luego, como «nosotros y las máquinas nos escribimos». Si empieza a sonar como llave de todo a la vez, hay que debilitarlo, no fortalecerlo. Los dos capítulos siguientes están más allá de una profesión, con cuidado, sin siete maneras de felicidad. Luego, un intento de preguntar honestamente quién aquí es programador, y no responder con un brindis.


# 41 La zona de deformación

Cuando en un libro sobre IA preguntan «qué quedará a una persona», una respuesta «responsabilidad» suena adulta y sospechosamente cómoda. Madeleine Elish describió en 2019 cómo en autómatas complejos la culpa se deforma sobre la persona más cercana que tiene poco control. Una zona de deformación en un coche salva a un pasajero. Una zona de deformación moral salva la integridad de una tecnología: un autómata parece sin pecado, un operador una esponja.

Si es así, «una ventaja humana es la responsabilidad» puede significar: una persona seguirá siendo a quien castigan. Esto no es una puerta. Es un rol en una construcción.


## 41.1 Cómo se construye una esponja

Aviación, medicina, piloto automático: en un debrief a menudo «un piloto no intervino», «un conductor debería haber vigilado». Un sistema está distribuido. El control de una persona tiene agujeros: la ironía de Bainbridge, es un vigilante, no un piloto. Legalmente cómodo es quien tiene nombre y cuerpo. Un modelo no tiene nombre en un pasaporte.

Human-in-the-loop parece ética: una persona decide. A menudo es una construcción que deja a un diseñador decir «una persona decidió». Approve en un diff es una firma. Una firma es una zona de deformación. Un sénior que no pudo mirar todos los diffs aun así firmó. Un suelo se derrumbó. Una diapositiva escribirá «un revisor no vio». Un revisor es una esponja. El throughput que exigió no mirar no cabrá en una diapositiva.


**Hecho**

Elish, M. C. (2019). Moral crumple zones. *Engaging Science, Technology, and Society*. Un término especialmente sobre atribución errónea de responsabilidad en autómatas. No sobre que no deba haber responsabilidad. Sobre que la ponen en el lugar equivocado.


## 41.2 Qué hace esto a «la responsabilidad queda»

Honestamente queda: las instituciones por ahora pueden juzgar personas, no modelos. Es un hecho de ley, no un don de una especie. La ley cambia más lento que tokens, más rápido que «nunca».

Deshonestamente queda: una sensación de que porque pueden castigarnos, todavía hacemos falta como razón. Hacemos falta como esponja. Una esponja no caza una puerta. Una esponja se alza bajo un suelo y espera un debrief.

Si quieres responsabilidad como control, necesitas control. Un hueco para mirar. Un derecho a decir no sin impuesto de puntos. Práctica de la que crezcan expectativas. Si no, human-in-the-loop es una firma bajo la escalera de otro.


## 41.3 Un enlace con una respuesta barata

Un modelo imprime un candidato. Una persona firma. La distribución de agencia tiene agujeros. A un debrief le encanta cerrar un agujero con un nombre. Un nombre estará en el approve más cercano. El más cercano aprenderá o a mirar (y entonces el throughput cae, una métrica enrojece), o a no mirar y esperar. Esperar no es una biblioteca.

Una puerta aquí es organizativa: no pongas una firma donde mirar es físicamente imposible. Esto es aburrido y contra un gráfico. A un gráfico le encantan las esponjas: están verdes hasta un tribunal.


## 41.4 No una defensa de una persona

El capítulo no dice: protege a un ingeniero, es un alma. Dice: si lo pones en un bucle como pegatina ética, programas un debrief por adelantado. Una persona con debrief por adelantado no es lo mismo que una persona con apuestas en un suelo. Las apuestas exigen una palanca. Una pegatina no da palanca.

«Qué queda» después de una respuesta barata puede ser una palanca, contexto, lo no escrito, un derecho a estropear un marco. Puede ser una esponja. Es una bifurcación de la estructura de un sistema, no una propiedad de la especie Homo. Un libro que elige «humanidad» sin esta bifurcación él mismo pone una pegatina.


## 41.5 Una firma que no puedes no poner

La revisión obligatoria en GitHub es una prótesis y una esponja a la vez. Una prótesis: una segunda mirada. Una esponja: hasta que dos pulsen, un mundo no va, y tienes que pulsar, por una cola. Una cola es una métrica. Una segunda mirada ante una cola es un ritual. Un ritual deja un nombre. Un nombre es para un debrief.

Puse approve en diffs que no pude leer honestamente: demasiado anchos, dominio demasiado ajeno, demasiado final de un día. Puse porque un hueco «no miré» en una cultura de velocidad equivale a un bloqueo del trabajo ajeno. Un bloqueo es culpa. Approve es una zona de deformación en la que entré voluntariamente y de la que no estoy orgulloso. Un libro sin este párrafo habría mentido sobre un autor como sobre una persona que solo camina a lo largo de vallas.

Un piloto automático de coche en debriefs públicos a menudo suena: «un conductor debería haber mantenido las manos». Debería es legalmente cómodo. El control tiene agujeros por construcción. Elish va exactamente de esta brecha. No desarmo casos concretos: son judiciales y sucios. Desarmo una brecha que la ingeniería copia sin ruedas: «un revisor debería haber visto». Debería. No pudo. Un nombre está ahí de todos modos.


# Parte V. Después de la profesión


# 42 Reglas que se sienten como hechos

Hasta aquí nos quedamos con una profesión. Fue a propósito. Si empiezas por la vida, obtienes una revista. Si sales a la vida ya teniendo varias máquinas, puedes no pegarlas otra vez.

Una persona tiene reglas.

Esto está bien. Esto no se permite. Así se hace. Esto es éxito. Esto es fracaso. Una persona de mi edad debería. Una persona de mi profesión debería.

¿De dónde vienen? ¿Cuáles fueron elegidas? ¿Cuáles son respuestas a preguntas desvanecidas? ¿Puedes ver un programa estando dentro de él?

No habrá siete maneras. No habrá reprogramación para el lunes. Habrá el mismo debrief, solo que el objeto no es un RFC ni velocity.


## 42.1 El mismo patrón, otra vergüenza

El residuo en código da vergüenza media: puedes reírte del jueves de Vasya. El residuo en una biografía da vergüenza de otro modo. Finge ser tú.

«Para los treinta debería haber piso propio» en su día respondió a una pregunta de crédito, familia, una ciudad, sexo, el ejército, una iglesia: una pregunta distinta en casas distintas. Una persona lleva puesta una respuesta, sin llevar una pregunta. Dudar suena no como «qué accidente cierra un RFC», sino como traición a lo propio. Chesterton aquí otra vez no es enemigo: antes de derribar, aprende de quién es la valla. Una puerta otra vez no es virtud automática: a veces una valla todavía sostiene vacas.

Una métrica en la vida no es un KPI en Jira, sino lo que puedes mostrar a otros: un título, una cifra, estatus, «yo también lo tengo». En cuanto una medida se convierte en aquello por lo que te compruebas en una reunión de compañeros de clase, escribe una obra. Una meta (vivir sin vergüenza, no estar en peligro, cuidar) queda como cartel.

Una explicación posterior: «siempre quise». Un intérprete trabaja sin cerebro dividido. A una biografía le encanta una trama lisa.

Una biblioteca de escenas: infancia y primeros empleos ponen chunks más fuerte de lo que estamos listos para admitir. Un fallo sobre un prototipo: alarma cuando la vida «debería haber» sido reconocida y no lo fue. Einstellung: una buena jugada de padres o de un entorno cierra una más corta propia.

Todo familiar. La vergüenza impide usar el mismo método.


## 42.2 Una elección y un hallazgo

Algunas reglas una persona una vez las eligió. Una elección pudo ser estrecha: de dos males, a los dieciséis, bajo una mirada. Pero fue un evento. Puedes en principio recordarlas como evento.

Algunas nunca fueron elegidas. Fueron encontradas ya encendidas, como un default en un framework. Un default no demuestra corrección. Un default demuestra que alguien antes que tú decidió cuál sería el camino de un usuario feliz.

Confundir un default con una elección es cómodo. Entonces eres autor. Un intérprete está contento.

«Una persona de mi profesión debería crecer a jefes»: ¿pregunta de quién? ¿De una organización, que necesita jefes? ¿De una familia, que necesita una escalera comprensible? ¿Miedo a quedar sin estatus cuando las manos se cansen? Si una pregunta se encuentra y está viva, esto ya no es residuo. Si se encuentra y está muerta, una regla es sospechosa. Si no se encuentra, esto no es prueba de que no la hubiera. Es prueba de que estás dentro.


## 42.3 ¿Se ve desde dentro?

Una respuesta corta: mal.

Un experto no ve un mate corto mientras uno familiar está en un tablero. Una persona no ve una regla como regla mientras se siente como hecho. «Así se hace» no lleva una etiqueta «hecho por quién».

Desde dentro sobre todo se ven fallas: expectativas no se cumplieron, la vida no fue reconocida, una métrica está verde y vivir está mal. Una falla es calor y silencio de Klein. Puedes gastarla en una escalera nueva («hay que empujar más») o en estropear una pregunta («¿es esto éxito siquiera?»). Organizaciones y familias normalmente deslizan una escalera. Un género de puertas en una conversación contigo mismo también existe, y también es retórica: abundan textos sobre «no tus deberías». Los textos no son un fallo de una biblioteca. Los textos son un corpus.

Así que «descubrir un programa de tu propia conducta estando dentro» no es un momento de iluminación. Es más bien trabajo externo: otra persona con apuestas, mala retroalimentación que aun así irrumpió, a veces una hora con un modelo como generador de marcos rechazables. Un modelo en rol de oráculo de vida repetirá encantado un corpus de escaleras seguras sobre sentido.

Al margen

La autoayuda vende un cambio de marco como producto. Un producto lo necesita un mercado, porque una métrica «estoy trabajando en mí» está verde independientemente de un suelo. Un libro que acaba de regañar métricas no empezará a vender una nueva.


## 42.4 Para qué este capítulo entonces

Para no dejar una impresión de que máquinas de residuo, métricas e informes viven solo en Jira.

Y para no expandir el título del libro a «todo es programación de un alma». Una expansión sería hermosa y otra vez pegado. Las reglas de vida se parecen al residuo de ingeniería y se alimentan de incentivos parecidos. Parecerse no es identidad. En la vida no hay post mortem con línea de tiempo. No hay repositorio. Un precio de un experimento sobre ti mismo es otro. No hay grupo de control.

Un método se transfiere en parte: restaura una pregunta; no confundas una medida con una meta; no creas un liso «siempre quise» sin comprobación; recuerda que una buena jugada heredada puede cerrar una más corta propia.

Lo que no se transfiere es un método de felicidad. Lo que se transfiere es desconfianza de una temperatura moral de una regla con bajo argumento.

Si esto es poco para un capítulo sobre la vida, así se quiso. Poco es mejor que mucho mintiendo.


## 42.5 Residuo inmigrante

Vivo en Toronto. Algunas reglas que se sienten como hechos llegaron de otro Estado y otra década: qué diploma cuenta, a qué edad da vergüenza no tener título, qué es «trabajo serio». En un país nuevo las reglas son otras, y también fingen ser hechos. Dos conjuntos de hechos en un cráneo. A veces esto es un fallo: la vida no se reconoce, alarma sin nombre. A veces Einstellung: una buena jugada «como en casa» cierra una más corta «aquí no caminan así».

Esto no es una confesión ni un consejo a emigrantes. Es un control. Si una regla es un hecho del mundo, un cambio de país debería dejarla en su sitio. Si una regla viaja contigo y golpea lo nuevo, era un programa. Desde dentro todavía se ve mal: la vergüenza «estoy detrás» se lee como verdad sobre ti, no como programa de estudios ajeno que no retiraron.

Una carrera «crecer a jefes» es la misma importación, solo que de un organigrama, no de un país. La pregunta de una organización (hacen falta jefes) está viva para ella. Para una persona una pregunta puede haber muerto: las manos todavía no se cansaron, el estatus no calienta. Una regla vive porque los compañeros de clase son un auditor de una biografía. Un auditor de una biografía no lee tu NIST. Lee un rastro pasado: un título, un piso, un tono.


## 42.6 Un acta, un sello, GOST

Otra importación, no de Toronto. Un acta de trabajo completado. Un sello. Un GOST sobre lo que un tag de git ya hace. «Un puesto serio» como sustantivo en el que se sienta una valla: seriedad = un jefe, no una persona que lee un procedimiento almacenado. Una pregunta fue en su día sobre un Estado que no confía en una firma sin círculo azul, y sobre una planta que necesita un dibujo con número. Un círculo y un número en un banco canadiense son graciosos. En una cabeza que creció allí no son graciosos: son «cómo hacen los adultos». Los adultos aquí no lo hacen así. El Einstellung viaja en una maleta junto con un diploma.

Lo contrario también. Residuo de Toronto: standup, 1:1, «feedback is a gift», un nivel en una matriz de competencias. Una pregunta de estos rituales está viva en empresas que cierran coordinación con ellos. Para una persona

que importó un acta, primero parecen habla vacía. Luego empieza a amarlos como moral, porque esto es un billete «soy local». Un billete es señal de Spence, no un chunk. Dos residuos pelean. Una victoria de cualquiera sin restaurar una pregunta es otra vez un jueves, solo que con hoja de arce o con sello.

No desarmo qué jueves es peor. Desarmo que «así se hace» se rompe en una frontera estatal más notablemente que en una frontera de equipo, y por tanto una frontera estatal puede usarse como control de laboratorio. Si una regla no sobrevive a una mudanza, era un programa. Si sobrevive, o un hecho del mundo, o residuo muy resistente. Distinguir sigue siendo duro. Más fácil que sentarse en un país.


## 42.7 Qué no se transfiere desde la ingeniería

No hay git blame sobre la infancia. No hay post mortem sin culpas de una familia: el género de una familia es un chivo expiatorio o heroísmo. No hay derecho a estropear un marco sin un precio de amor. Las apuestas son otras. Así que un método «restaura una pregunta» aquí es más tosco y más peligroso. A veces una pregunta se encuentra, y no puedes derribarla, porque vacas ajenas, vivas, están en una valla. Chesterton en una biografía no es una metáfora. A veces es literalmente no derribar lo que sostiene a otra persona.

El libro está obligado a detenerse antes de empezar a enseñar cómo vivir. Una parada no es timidez. Una parada es la misma prohibición que sobre siete maneras. Más adelante, solo desconfianza de una temperatura «deberías», cuando un argumento ha terminado y la vergüenza no.


# 43 Quién es el programador aquí

Al principio un título sonaba sencillo. Programación inconsciente: un ingeniero decide sin haber conseguido explicar. Una mano a un archivo. Una pausa ante un ticket. Qué compran veinte años y no pones en un índice.

Luego la palabra «programación» viajó.

La experiencia programa la atención: qué chunks se encienden, qué mate se ve, cuál no.

Las organizaciones programan conducta con respuestas sin preguntas.

Los números, si los haces jueces, programan organizaciones.

Programamos máquinas. Máquinas construidas en el trabajo cambian qué jugadas de pensamiento se refuerzan. Un entorno cambia a quién contratan. Los contratados escriben las siguientes máquinas.

Al final la pregunta «quién aquí es programador» debería ser menos cómoda que al principio. No porque escondí un truco. Porque un autor cómodo no se encuentra.


## 43.1 Qué hizo la investigación a una conjetura

La conjetura fue: varias rarezas son un mecanismo.

Salió de otro modo, y eso es mejor que si hubiera salido así.

Una pausa extraña ante «la pregunta equivocada» no está obligada a ser un órgano separado. A menudo es un fallo de la misma biblioteca de escenas que otra vez emite una acción sin informe. A veces es un agujero de Schön donde todavía no hay escena. A veces cansancio y estatus. Desde fuera parecido.

La experiencia abre una puerta cuando una puerta ya está en una biblioteca como tipo de escena. Cierra cuando una buena jugada familiar ha tomado la mirada. Veinte años compran un cambio de tipo de ceguera, no vista.

Reglas sin preguntas son otra máquina. Las métricas son una tercera. Un informe después de una elección es una cuarta, que sirve al resto con texto liso.

La IA no creó estas máquinas. Cambió un precio de una respuesta y aceleró tres de cuatro. Un género de puertas ya puede. Una pausa con apuestas, por ahora no, o no podemos medir esto honestamente. Poner una profesión sobre un monopolio de una pregunta es tarde. Poner sobre una posición en un mundo (un nombre, un suelo, contexto no escrito) es más honesto y también temporal.

«Programación mutua» es un apodo de un bucle, no una llave. Si el propio título del libro se convierte en llave, el título hay que debilitarlo.

Lo debilito.

Al margen

La utilidad de un término fue reunir rarezas en una mirada. El daño, en que la mirada se tome por identidad. Un término hizo el trabajo de un borrador. Como teoría es demasiado ancho. Es un destino normal de nombres de trabajo. Peor si un nombre sobrevive a una pregunta que respondió: «cómo debería pensar estas rarezas a la vez». Ahora, espero, no tienes que a la vez.


## 43.2 No la humanidad más importante que nunca

Una frase no significa nada hasta que se diga qué humanidad y más importante que qué.

Si humanidad es una capacidad de imprimir una respuesta, ya no es más importante.

Si humanidad es un género «y quizá la pregunta no es esa», no es un monopolio.

Si humanidad es responsabilidad cuando un suelo se derrumbó, eso es ley y vergüenza, no una esencia de una especie.

Si humanidad es un cuerpo que tiene algo que perder, eso es un canal de una señal. El canal es real. Un himno de él es vulgar.

El libro no termina con una salvación de una persona. Una persona no necesita ser salvada de una conclusión. La conclusión es esta: una ventaja en la que es halagador apoyarse o ya está compartida, o es institucional, o temporal. El trabajo no es nombrarla eterna. El trabajo es ver cuál de las máquinas está escribiendo ahora una escena, y no alimentar la que no ibas a alimentar.


## 43.3 Una valla, una vez más, de otro modo

Al principio una valla se alzaba ante un júnior. La pregunta fue: trepar o caminar a lo largo. Un héroe es quien dudó.

Ahora se ven más escudos.

Una valla puede ser un marco de un ticket. Una escalera es una solución. Una puerta es otra pregunta.

Una valla puede ser una regla residual. Chesterton pide no demoler sin conocer una pregunta. Una puerta es demoler, habiendo aprendido y visto que una pregunta está muerta.

Una valla puede ser una métrica. Caminar a lo largo es estropear un gráfico. A veces es la única jugada adulta. A veces es una pose.

Una valla puede ser el mate familiar de un experto. Está seguro de que caminó a lo largo. Los ojos estaban en una escalera.

Una valla puede ser el género de un modelo: una respuesta completa como pared. Una hora de «no esto» es un caminar. Una primera completa aceptada es una caída en un suelo que todavía no se ha derrumbado, así que parece que no hay suelo.

Una valla puede ser la propia palabra «programación», que reunió el libro demasiado bien. Entonces la última pregunta no es «dónde hay una puerta».

¿Por qué decidí que aquí hay una valla?

Quién la puso. Qué pregunta cerró. Si la pregunta está viva. Si la puerta que cazo no es otra escalera, solo que con mejor comunicado de prensa.

Y todavía, más en silencio: ¿no es la caza de puertas mi mate ahogado? Una buena jugada. Cierra mates más cortos. Parece profundidad. Los ojos quedan en él mientras digo que busco otro.

Esto no es un final hermoso. Es el mismo método aplicado a un libro que alabó el método. Si después de esto quieres volver al primer capítulo y leer la pausa de un ingeniero no como don, sino como fallo, acierto, residuo, métrica, informe o género, según una sala, el libro hizo el trabajo.

Seis meses todavía compran entrada. Veinte años todavía compran una biblioteca con agujeros. Las máquinas imprimen respuestas. Las preguntas no se volvieron baratas, pero tampoco se volvieron sagradas. Lo sagrado es una mala señal. Lo sagrado se parece mucho a una regla cuya pregunta ha muerto.


## 43.4 Una caza de puertas como mate familiar

Estoy obligado a terminar lo que el último párrafo solo pinchó.

Una persona que durante veinte años vivió en salas donde venden escaleras como trabajo aprende a obtener estatus por estropear un marco. El estatus se asienta en una biblioteca. La siguiente sala: estropea un marco porque así se ve un sénior, no porque las expectativas se rompieran. El agua funciona. El silencio es normal. No hay calor. Aun así saca a la gente. Esto no es Klein. Es Bilalić al revés: un mate corto «simplemente arréglalo» está cerrado por un hermoso mate ahogado «la pregunta equivocada».

Un libro que alaba una pausa programa este mate. Lo he visto en mí mismo. Una escena de Redis del principio a veces es un acierto sobre N+1. A veces una pose. No se puede decir por una cara. Se puede por lo que quedó tras una prohibición: «supongamos que no puedes decir que la pregunta está mal. Entonces, ¿qué?». Si silencio, una biblioteca iba de profundidad como género, no de una escena.

Un campo perverso hace un mate todavía más cómodo: siempre puedes no elegir, renombrando. Renombrar parece un método de este libro. A veces es cobardía. Un libro que no dice esto en un final vende una escalera con mejor comunicado de prensa.


## 43.5 Quién es programador, si honestamente en breve

No uno. Una biblioteca de escenas. Un organigrama. Un formulario. Un número. Una carpeta de auditoría. Una orden con presupuesto. Un almacén de respuestas públicas. Un modelo que comprime un almacén. Tú, cuando pones approve sin mirar. Tú, cuando eliges cuál de estas entradas alimentar ahora.

Una elección no es libre en sentido de película. Hay una elección en uno estrecho: qué celda de una tabla acordaste contar como trabajo hoy. El acuerdo normalmente es silencioso. El acuerdo silencioso es exactamente lo que el título del libro intentó atrapar, hasta que se extendió sobre cinco máquinas. Que queden cinco. Una palabra fue un borrador.


# 44 Fuentes y salvedades

Esto no es un aparato académico. Es una lista que puedes usar para comprobar dónde me apoyaba en el trabajo de otro, dónde en mis propios años y dónde ya estaba contando una historia. Los identificadores de abajo son para que puedas seguir un rastro. Los comentarios tras una entrada son un mapa de fuerza, no decoración.

Si una fuente no sostiene una afirmación, debería haber un recuadro «discutido» o «metáfora» en el texto. Si no sostiene y no hay recuadro, eso es un error, no un estilo.


## 44.1 Pericia, percepción, pausa

De Groot, A. D. (1965). *Thought and Choice in Chess*. La Haya: Mouton. Original neerlandés: *Het denken van den schaker* (Ámsterdam: Noord-Hollandsche Uitgevers Maatschappij, 1946). Una presentación breve de una posición.

Chase, W. G., & Simon, H. A. (1973). Perception in chess. *Cognitive Psychology*, 4(1), 55–81. doi:10.1016/0010-0285(73)90004-2. Chunks, pausas al colocar, ventaja que colapsa en posiciones aleatorias.

Gobet, F., & Simon, H. A. (1998). Expert chess memory: Revisiting the chunking hypothesis. *Memory*, 6(3), 225–255. doi:10.1080/741942359. Plantillas más grandes que los chunks originales.

Klein, G. A., Calderwood, R., & Clinton-Cirocco, A. (2010). Rapid decision making on the fire ground: The original study plus a postscript. *Journal of Cognitive Engineering and Decision Making*, 4(3), 186–209. doi:10.1518/155534310x12844000801203. Informe original: Army Research Institute, noviembre de 1985 (TR-85-46-12); DTIC, 1988, ADA199492. RPD, 156 puntos, poca comparación de opciones. El incendio de cocina está en *Sources of Power* (Klein, G. A., 1998, Cambridge, MA: MIT Press) y resúmenes; es una reconstrucción, no un protocolo de laboratorio.

Kahneman, D., & Klein, G. (2009). Conditions for intuitive expertise: A failure to disagree. *American Psychologist*, 64(6), 515–526. doi:10.1037/a0016755. Dónde se puede confiar en la intuición más a menudo: regularidad de un entorno y retroalimentación.

Schön, D. A. (1983). *The Reflective Practitioner: How Professionals Think in Action*. Nueva York: Basic Books. Planteamiento del problema, nombrar y enmarcar. No confundir con el framing de Tversky y Kahneman: Tversky, A., & Kahneman, D. (1981). The framing of decisions and the psychology of choice. *Science*, 211(4481), 453–458. doi:10.1126/science.7455683. Allí una formulación de opciones y una reversión de preferencias; aquí, nombrar una situación mientras las técnicas no tienen dónde aplicarse.

Ohlsson, S. (1984). Restructuring revisited: I. Summary and critique of the Gestalt theory of problem solving. *Scandinavian Journal of Psychology*, 25(1), 65–78. doi:10.1111/j.1467-9450.1984.tb01001.x. Y parte II: An information processing theory of restructuring and insight. *Scandinavian Journal of Psychology*, 25(2), 117–129. doi:10.1111/j.1467-9450.1984.tb01005.x. Más tarde: Ohlsson, S. (1992). Information-processing explanations of insight and related phenomena. En M. T. Keane & K. J. Gilhooly (Eds.), *Advances in the psychology of thinking* (Vol. 1). Londres: Harvester Wheatsheaf. Una analogía a un cambio de marco, no prueba de identidad con arquitectura.

Metcalfe, J. (1986). Feeling of knowing in memory and problem solving. *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 12(2), 288–294. doi:10.1037/0278-7393.12.2.288. Y Metcalfe, J. (1986). Premonitions of insight predict impending error. *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 12(4), 623–634. doi:10.1037/0278-7393.12.4.623. El calor a menudo predice error.

Wallas, G. (1926). *The Art of Thought*. Londres: Jonathan Cape. Incubación como etapa; los debates sobre si va más allá de la atención en reposo no están cerrados. Es un nombre del capítulo sobre tiempo, no un experimento separado del libro.


## 44.2 Cuando la experiencia ciega

Luchins, A. S. (1942). Mechanization in problem solving: The effect of Einstellung. *Psychological Monographs*, 54(6), i–95. doi:10.1037/h0093502.

Bilalić, M., McLeod, P., & Gobet, F. (2008). Why good thoughts block better ones: The mechanism of the pernicious Einstellung (set) effect. *Cognition*, 108(3), 652–661. doi:10.1016/j.cognition.2008.05.005. Eye-tracking, un mate ahogado cierra uno más corto.

Saariluoma, P. (1990). Apperception and restructuring in chess players’ problem solving. En K. J. Gilhooly, M. T. G. Keane, R. H. Logie, & G. Erdos (Eds.), *Lines of thinking: Reflections on the psychology of thought* (Vol. 2, pp. 41–57). Chichester: John Wiley & Sons. Demostraciones tempranas de Einstellung en ajedrecistas fuertes; Bilalić et al. (2008) vienen directamente de aquí. Cerca: Saariluoma, P. (1992). Error in chess: The apperception-restructuring view. *Psychological Research*, 54(1), 17–26.


## 44.3 Conocimiento tácito

Polanyi, M. (1966). *The Tacit Dimension*. Londres: Routledge & Kegan Paul; también Garden City, NY: Doubleday. «Podemos saber más de lo que podemos decir». Filosofía, no un experimento.

Reber, A. S. (1967). Implicit learning of artificial grammars. *Journal of Verbal Learning and Verbal Behavior*, 6(6), 855–863. doi:10.1016/S0022-5371(67)80149-X. Reber, A. S. (1989). Implicit learning and tacit knowledge. *Journal of Experimental Psychology: General*, 118(3), 219–235. doi:10.1037/0096-3445.118.3.219. Reber, A. S. (1993). *Implicit Learning and Tacit Knowledge: An Essay on the Cognitive Unconscious*. Oxford: Oxford University Press. El debate de regla abstracta contra memoria de ejemplos no está cerrado.

Ryle, G. (1949). *The Concept of Mind*. Londres: Hutchinson. Saber cómo / saber que.

Autor, D. H. (2014). Polanyi’s paradox and the shape of employment growth (NBER Working Paper No. 20485). doi:10.3386/w20485. Un rodeo de la paradoja mediante entrenamiento en ejemplos.

Ericsson, K. A., Krampe, R. T., & Tesch-Römer, C. (1993). The role of deliberate practice in the acquisition of expert performance. *Psychological Review*, 100(3), 363–406. doi:10.1037/0033-295X.100.3.363. El pop «10.000 horas» es una simplificación; Macnamara, B. N., Hambrick, D. Z., & Oswald, F. L. (2014). Deliberate practice and performance in music, games, sports, education, and professions: A meta-analysis. *Psychological Science*, 25(8), 1608–1618. doi:10.1177/0956797614535810. La parte de varianza debida a práctica es menor de lo que promete el cartel.


## 44.4 Doble proceso: por qué no me apoyé en él

Kahneman, D. (2011). *Thinking, Fast and Slow*. Nueva York: Farrar, Straus and Giroux. Fondo cultural, no fundamento del libro.

Keren, G., & Schul, Y. (2009). Two is not always better than one: A critical evaluation of two-system theories. *Perspectives on Psychological Science*, 4(6), 533–550. doi:10.1111/j.1745-6924.2009.01164.x.

Melnikoff, D. E., & Bargh, J. A. (2018). The mythical number two. *Trends in Cognitive Sciences*, 22(4), 280–293. doi:10.1016/j.tics.2018.02.001.


## 44.5 Explicación posterior

Nisbett, R. E., & Wilson, T. D. (1977). Telling more than we can know: Verbal reports on mental processes. *Psychological Review*, 84(3), 231–259. doi:10.1037/0033-295X.84.3.231.

White, P. A. (1988). Knowing more about what we can tell: ‘Introspective access’ and causal report accuracy 10 years later. *British Journal of Psychology*, 79(1), 13–45. doi:10.1111/j.2044-8295.1988.tb02271.x. Una crítica de una definición de proceso y de fuerza de inferencia.

Gazzaniga, M. S., & LeDoux, J. E. (1978). *The Integrated Mind*. Nueva York: Plenum. Intérprete, cerebro dividido, pollo y pala: paciente P.S., escena garra / nieve. La línea experimental original con LeDoux; resúmenes posteriores, incluido Gazzaniga, M. S. (2000). Cerebral specialization and interhemispheric communication: Does the corpus callosum enable the human condition? *Brain*, 123(7), 1293–1326.

Turpin, M., Michael, J., Perez, E., & Bowman, S. R. (2023). Language models don’t always say what they think: Unfaithful explanations in chain-of-thought prompting. *Advances in Neural Information Processing Systems*, 36. arXiv:2305.04388. CoT infiel.

Arcuschin, I., Janiak, J., Krzyzanowski, R., Rajamanoharan, S., Nanda, N., & Conmy, A. (2025). Chain-of-thought reasoning in the wild is not always faithful. arXiv:2503.08679. Trabajo de taller (ICLR 2025); no versión de revista. Y trabajo vecino 2025–2026 sobre respuestas precomprometidas. El área está viva, las cifras por modelo derivan, la dirección es estable.


## 44.6 Métricas y residuo

Campbell, D. T. (1969). Reforms as experiments. *American Psychologist*, 24(4), 409–429. doi:10.1037/h0027982. Campbell, D. T. (1979). Assessing the impact of planned social change. *Evaluation and Program Planning*, 2(1), 67–90. doi:10.1016/0149-7189(79)90048-X. Indicadores bajo presión de decisiones; escuelas y tests.

Goodhart, C. A. E. (1975). Problems of monetary management: The U.K. experience. En *Papers in Monetary Economics* (Vol. 1). Sídney: Reserve Bank of Australia. Reimpresión posterior: Goodhart, C. A. E. (1984). *Monetary Theory and Practice*. Londres: Macmillan. Una regularidad se deshace cuando hacen de un agregado una meta de control.

Vann, M. G. (2003). Of rats, rice, and race: The Great Hanoi Rat Massacre, an episode in French colonial history. *French Colonial History*, 4, 191–203. doi:10.1353/fch.2003.0027. Hanói, colas de rata, una recompensa colonial; no confundir con una parábola sobre Delhi.

Strathern, M. (1997). Improving ratings: Audit in the British university system. *European Review*, 5(3), 305–321. doi:10.1002/(SICI)1234-981X(199707)5:33.0.CO;2-4. «When a measure becomes a target…». Cerca en el capítulo sobre auditoría: Power, M. (1997). *The Audit Society: Rituals of Verification*. Oxford: Oxford University Press. Comprobar se convierte en meta de organizaciones.

Escándalo de cuentas de Wells Fargo: materiales regulatorios de septiembre de 2016: CFPB, Administrative Proceeding 2016-CFPB-0015, consent order, 8 de septiembre de 2016. OCC, AA-EC-2016-66 / AA-EC-2016-67. Audiencias del Congreso, en torno a esas mismas semanas. Un género de escándalo es más ancho que una orden; el apoyo son órdenes, no una historia de TV.

NIST SP 800-63, *Electronic Authentication Guideline*, Version 1.0, junio de 2004 (Burr, W. E., Dodson, D. F., & Polk, W. T.). Appendix A: una estimación de entropía de contraseña. En resúmenes, incluido WSJ 2017, a menudo está 2003: es el año del trabajo de Burr, no una fecha de publicación NIST. Un cambio de reglas: NIST SP 800-63-3 (junio de 2017) y por separado SP 800-63B, *Digital Identity Guidelines: Authentication and Lifecycle Management*: los secretos memorizados están allí. Entrevista de Burr: McMillan, R. (2017, 7 de agosto). The man who wrote those password rules has a new tip. *The Wall Street Journal*.

Simonyi, C. (1977). *Meta-Programming: A Software Production Method* (tesis doctoral). Stanford University. Notación húngara como semántica de una cantidad, no tipo de almacenamiento. Spolsky, J. (2005, 11 de mayo). Making wrong code look wrong. joelonsoftware.com. Lippert, E. (2003, 12 de septiembre). What’s up with Hungarian notation? ericlippert.com. Un debrief de tipo contra almacenamiento.

Dijkstra, E. W. (1968). Go to statement considered harmful. *Communications of the ACM*, 11(3), 147–148. doi:10.1145/362929.362947. Un tabú como residuo es mi conclusión, no suya.

SEC, Administrative Proceeding File No. 3-15570 / Securities Exchange Act Release No. 34-70694 (16 de octubre de 2013). sec.gov/…/34-70694.pdf. Knight Capital Americas LLC, 1 de agosto de 2012, SMARS, Power Peg, una bandera bajo NYSE RLP, 7 de 8 servidores, 45 minutos, más de 4 millones de órdenes sobre 212 madres, más de 397 millones de acciones, una pérdida de más de 460 millones de dólares, una multa de 12 millones bajo la regla de acceso al mercado. Residuo en un binario más un despliegue manual.

Chesterton, G. K. (1929). *The Thing: Why I Am a Catholic*, capítulo «The Drift from Domesticity». Londres: Sheed & Ward. La cita de Kennedy de 1945 es un resumen: en un cuaderno de 1945 John F. Kennedy atribuyó a Chesterton un comprimido «Don’t ever take a fence down until you know the reason why it was put up»; así en Bartlett’s. Esto no es el texto de 1929.

Clavos soviéticos: una caricatura y una anécdota, no un archivo de planta. El «efecto cobra» (Delhi): historicidad discutida; Friends of Snakes Society. (2025, 8 de octubre). The cobra effect: Colonial misinformation masquerading as economic theory. friendsofsnakes.org.in/cobra-effect. Dudan. Hanói, 1902, colas de rata: un vecino mejor documentado.


## 44.7 Cognición extendida y distribuida

Clark, A., & Chalmers, D. (1998). The extended mind. *Analysis*, 58(1), 7–19. doi:10.1093/analys/58.1.7. Inga y Otto, un museo en la 53; cuatro criterios de paridad (disponibilidad, recuperación fácil, aval casi automático, aceptación consciente pasada). Un chat normalmente no es Otto. Un archivo de una pasada de emagent es un diario de búsqueda descartada, no una transcripción de pensamiento ni el cuaderno de Otto.

Adams, F., & Aizawa, K. (2001). The bounds of cognition. *Philosophical Psychology*, 14(1), 43–64. doi:10.1080/09515080120033571. Una falacia de acoplamiento-constitución se nombra aquí; desplegada en Adams, F., & Aizawa, K. (2008). *The Bounds of Cognition*. Malden, MA: Wiley-Blackwell.

Hutchins, E. (1995). *Cognition in the Wild*. Cambridge, MA: MIT Press. Un puente, computación de un sistema ≠ computación de un individuo.


## 44.8 Otras habitaciones, fórmulas, aprendizaje

Cierre prematuro: literatura clínica sobre error diagnóstico; listas como TWED son una prótesis pedagógica, las expansiones de letras flotan. Groopman, J. (2007). *How Doctors Think*. Boston: Houghton Mifflin. Entrevistas, no un RCT.

Dekker, S. *The Field Guide to Understanding Human Error* (Ashgate; ediciones posteriores, *The Field Guide to Understanding ‘Human Error’*). Más tarde safety-II. Error como síntoma de un sistema. No una justificación.

CRM en aviación: una línea larga tras desastres de los años setenta y ochenta; el traslado de un ritual al software a menudo es cargo.

NTSB. (1979, 7 de junio). Aircraft Accident Report: United Airlines, Inc., McDonnell-Douglas DC-8-61, N8082U, Portland, Oregon, December 28, 1978 (NTSB/AAR-79-07). ntsb.gov/…/AAR7907.pdf. United 173, Portland, DC-8, agotamiento de combustible en un patrón de espera desde

un marco «tren». 10 muertos. Una recomendación en el texto del informe: Class II, Priority Action, X-79-17: gestión de recursos de cubierta de vuelo, gestión participativa para capitanes, asertividad para el resto. United CRM, 1981. Alan Diehl (NTSB) lo ató al Eastern 401 y a Tenerife. Eastern Air Lines, vuelo 401: NTSB/AAR-73-14, 29 de diciembre de 1972, L-1011, Everglades, una luz del tren de morro. Tenerife (KLM 4805 / Pan Am 1736, 27 de marzo de 1977) el libro no lo despliega como segundo archivo. Whipple, J. (2018). *Crash Course*. Yamhill Canyon Press. Un contradebrief que no deja un chivo expiatorio. *Mayday* «Focused on Failure» es un género, no un archivo.

Elaine Bromiley, 29 de marzo de 2005, cirugía electiva de senos paranasales, CICO, 20 minutos de intubación con saturación en torno al 40 %, acceso quirúrgico no a tiempo, muerte el día 13. Harmer, M. (2005). *Independent Review on the Care Given to Mrs Elaine Bromiley on 29 March 2005*. Forense. Evidencia de Martin Bromiley: House of Commons Health Committee, Patient Safety, sesión 2007–08, HC 1137, evidencia escrita. publications.parliament.uk/…/1137we25.htm. CHFG, 2007. No confundir con una historia de TV: el apoyo es una revisión y un parlamento.

Meehl, P. E. (1954). *Clinical Versus Statistical Prediction: A Theoretical Analysis and a Review of the Evidence*. Minneapolis: University of Minnesota Press. Dawes, R. M. (1979). The robust beauty of improper linear models in decision making. *American Psychologist*, 34(7), 571–582. doi:10.1037/0003-066X.34.7.571. Dawes, R. M., Faust, D., & Meehl, P. E. (1989). Clinical versus actuarial judgment. *Science*, 243(4899), 1668–1674. doi:10.1126/science.2648573. Grove, W. M., Zald, D. H., Lebow, B. S., Snitz, B. E., & Nelson, C. (2000). Clinical versus mechanical prediction: A meta-analysis. *Psychological Assessment*, 12(1), 19–30. doi:10.1037/1040-3590.12.1.19. 136 estudios; lo mecánico en promedio 10 % más preciso; sustancialmente mejor en el 33–47 % de los trabajos, un clínico en el 6–16 %; los años de un juez no salvaron. Tetlock, P. E. (2005). *Expert Political Judgment: How Good Is It? How Can We Know?* Princeton, NJ: Princeton University Press. Expertos políticos, zorros y erizos.

Lave, J., & Wenger, E. (1991). *Situated Learning: Legitimate Peripheral Participation*. Cambridge: Cambridge University Press. Comunidades de práctica. No un eslogan «no hacen falta libros».

Shanteau, J. (1992). Competence in experts: The role of task characteristics. *Organizational Behavior and Human Decision Processes*, 53(2), 252–266. doi:10.1016/0749-5978(92)90064-E. Dónde la pericia vence establemente a un júnior (entorno, retroalimentación), dónde un rol es social.


## 44.9 Residuo: contraseñas, waterfall, contratación, Conway, herramientas

NIST SP 800-63 Appendix A (Burr et al., junio de 2004) contra SP 800-63-3 / 800-63B (2017). WSJ, 2017, entrevista de Burr. Identificadores completos, arriba, en el bloque de métricas.

Royce, W. W. (1970). Managing the development of large software systems. *Proceedings of IEEE WESCON*, Los Angeles, 25–28 de agosto de 1970. Un diagrama que nombró arriesgado se convirtió en «su método». La palabra waterfall es posterior, no su marca.

Spence, M. (1973). Job market signaling. *The Quarterly Journal of Economics*, 87(3), 355–374. doi:10.2307/1882010. Un traslado a leetcode es mío, no suyo.

Schmidt, F. L., & Hunter, J. E. (1998). The validity and utility of selection methods in personnel psychology: Practical and theoretical implications of 85 years of research findings. *Psychological Bulletin*, 124(2), 262–274. doi:10.1037/0033-2909.124.2.262. Sackett, P. R., Zhang, C., Berry, C. M., & Lievens, F. (2022). Revisiting meta-analytic estimates of validity in personnel selection: Addressing systematic overcorrection for restriction of range. *Journal of Applied Psychology*, 107(11), 2040–2068. doi:10.1037/apl0000994. Más tarde recortaron los números que eran demasiado redondos. Para nosotros una dirección: una muestra está más cerca del trabajo que una charla no estructurada; una industria todavía pone una pizarra.

Conway, M. E. (1968, abril). How do committees invent? *Datamation*, 14(4), 28–31. Nombraron una «ley», no él. Brooks, F. P. (1975). *The Mythical Man-Month*. Reading, MA: Addison-Wesley: llevó la tesis más lejos. La hipótesis de espejo es empírica posterior, no de hierro.

Dominus, M. J. / Raymond, E. S. / xyproblem.info: XY como etiqueta, ya residuo. Una historia del nombre se discute (listas de Perl, PerlMonks, «How To Ask Questions the Smart Way»). Para nosotros la prioridad de autoría no importa.

Cunningham, W.: deuda técnica como metáfora de un préstamo, hacia 1992, OOPSLA / c2.com. Una palabra se fue a vergüenza y a justificación.


## 44.10 Problemas perversos, historias, automatización, zona de deformación

Rittel, H. W. J., & Webber, M. M. (1973). Dilemmas in a general theory of planning. *Policy Sciences*, 4(2), 155–169. doi:10.1007/BF01405730. Perverso contra domesticado. Urbanistas, no Jira.

Weick, K. E. (1995). *Sensemaking in Organizations*. Thousand Oaks, CA: Sage. Sensemaking, enactment. «How can I know what I think until I see what I say» es una fórmula que Weick usa; una genealogía de la frase (Forster / Wallas) no hace falta para el libro. Esto no es un experimento.

Bainbridge, L. (1983). Ironies of automation. *Automatica*, 19(6), 775–779. doi:10.1016/0005-1098(83)90046-8. Strauch, B. (2018). Ironies of automation: Still unresolved after all these years. *IEEE Transactions on Human-Machine Systems*, 48(5), 419–433. doi:10.1109/THMS.2017.2732506. En línea 2017, número 2018. Una revisión de que las ironías están vivas.

Elish, M. C. (2019). Moral crumple zones: Cautionary tales in human-robot interaction. *Engaging Science, Technology, and Society*, 5, 40–60. doi:10.17351/ests2019.260.

Clark, A. (2013). Whatever next? Predictive brains, situated agents, and the future of cognitive science. *Behavioral and Brain Sciences*, 36(3), 181–204. doi:10.1017/S0140525X12000477. Friston, K. (2010). The free-energy principle: A unified brain theory? *Nature Reviews Neuroscience*, 11(2), 127–138. doi:10.1038/nrn2787. Hohwy, J. (2013). *The Predictive Mind*. Oxford: Oxford University Press. doi:10.1093/acprof:oso/9780199682737.001.0001. Los debates sobre falsabilidad de un marco no son un trabajo; el libro de Hohwy sostiene un marco, la crítica está dispersa en comentarios sobre Clark y revisiones posteriores. Para nuestro libro, un sustrato candidato, no una neurona encontrada.

Residuo público: Stack Overflow como almacén de respuestas sin retirada; un corpus de modelos comprime lo frecuente, lo frecuente está sesgado a escaleras. Es una conclusión de una estructura, no un trabajo separado «SO es dañino».


## 44.11 Salvedades del autor

Ejemplos de ingeniería sin cita son de práctica, no de un experimento. Ilustran un patrón, no demuestran frecuencia.

Un incendio de cocina y posiciones de ajedrez son más fuertes que «microservicios en esta sala» como datos. El traslado es una conclusión.

El libro se escribió en una conversación con un modelo. El capítulo sobre una hora cuando no necesitas una respuesta se alimenta de esa conversación. Esto no es un experimento independiente sobre ti mismo. Es una observación con un conflicto de interés que sería tonto ocultar: Grok en la portada no está por accidente.

Si encontraste un agujero factual, escribe. Una segunda edición. Una puerta en la valla del libro debería abrirse.


# Después de leer

Este libro tuvo una idea original peligrosa. Peligrosa no porque sea radical, sino porque demasiado fácilmente podría haber resultado hermosa.

Veinte años de experiencia de ingeniería claramente cambian algo. Un ingeniero experimentado a veces se detiene donde un júnior sigue resolviendo la tarea planteada. Nota no una respuesta, sino la rareza de la propia pregunta. De aquí no está lejos en absoluto una teoría agradable: la experiencia hace crecer una intuición especial; una máquina puede responder, una persona puede preguntar; el futuro pertenece a quienes aprenden a encontrar una puerta en lugar de construir una escalera más rápido.

De esto podría haber salido un libro bueno-malo.

Bueno, porque hay ejemplos bastantes, la metáfora funciona y una era de respuestas mecánicas baratas casi pide tal conclusión.

Malo, porque la conclusión habría estado lista antes de la investigación.

La decisión más fuerte del libro es que gradualmente se niega a defenderla.

Una puerta resulta no ser una capacidad de un ingeniero sénior, sino uno de movimientos posibles. La experiencia puede ayudar a notar un fallo de expectativa, y puede producir Einstellung y forzarte a reconocer magníficamente el juego equivocado. Una pausa puede salvar una situación, y puede ocurrir dentro de un marco equivocado. La duda experta a veces es peor que una fórmula aburrida. El estatus puede comprar un derecho a detenerse, pero no una capacidad de ver.

Luego una conjetura original más ancha también se deshace. Una biblioteca de escenas, residuo, métricas, formas organizativas, explicación después de una decisión y automatización resultan estar relacionados, pero no se convierten en una máquina solo porque se encontró una palabra hermosa para ellos.

Es una virtud rara de un libro de investigación: una hipótesis pierde territorio, y el libro se vuelve más fuerte por eso.

Especialmente bien construida está la aparición de la IA. Los primeros dos tercios del libro podrían haber existido antes de los modelos de lenguaje actuales. La IA no crea los mecanismos descritos. Cambia el precio de un elemento de un sistema:

«La comprensión no se abarató. Se abarató la generación de un candidato con aspecto acabado».

Después de eso se vuelve muy tentador salvar el excepcionalismo humano con una fórmula nueva: una máquina da respuestas, una persona hace las preguntas correctas.

El libro casi se acerca, y se niega.

Una máquina ya puede decir que se ha planteado la pregunta equivocada. Puede criticar una premisa, cambiar un marco, proponer una puerta. A veces lo hace correctamente. Eso no basta para declararla ingeniero experimentado, pero basta para privar a una persona de un monopolio cómodo.

Así que la IA aquí interesa no como protagonista ni como oponente de una persona. Funciona como reactivo experimental. Abaratando la producción de candidatos convincentes, hace mecanismos viejos más visibles y al mismo tiempo comprueba qué distinciones del libro realmente sobreviven a un cambio de entorno.

Hay un argumento más del libro que es fácil pasar por alto, porque concierne a la propia manera de argumentar.

Una explicación de una decisión no está obligada a ser una transcripción de una decisión. Un ADR humano no abre acceso privilegiado a lo que «realmente ocurrió en una cabeza». La historia de un modelo sobre su propio razonamiento todavía menos está obligada a ser tal acceso.

Pero no sigue de esto que las explicaciones sean inútiles.

Su valor puede estar en otra parte: son construcciones que puedes atacar.

En este sentido la manera en que el propio libro apareció coincide inesperadamente con su tema. Grok construyó un argumento. Evgeniy lo devolvió con las palabras «eso no es», cuando una respuesta lisa cerraba una pregunta demasiado pronto. Sol leyó una construcción ya montada, encontró lugares donde un argumento empezaba a repetirse o a confirmarse demasiado cómodamente, y los devolvió al autor. Grok no estuvo de acuerdo con todo: aceptó parte de la crítica, confinó parte en otra parte, rechazó parte. La siguiente versión se convirtió en resultado no de acuerdo, sino de una serie de desajustes.

Esto no es prueba de la tesis del libro. Sería extraño usar un proceso de escribir un libro como prueba de un libro sobre procesos de pensamiento. Pero es un buen objeto para la misma sospecha que el libro aplica a sus ejemplos.

El texto tiene debilidades. En el medio durante mucho tiempo arriesgó demostrar el residuo con tal número de ejemplos que él mismo empezó a convertirse en catálogo de respuestas restantes. Algunas metáforas —una valla, una puerta, una escalera, un suelo, una biblioteca— son tan cómodas que a veces empiezan a traducir material al lenguaje del libro antes de investigarlo. Y la propia idea «restaura una pregunta» es lo bastante atractiva para que un día pueda convertirse en otro consejo universal.

La última edición mejoró notablemente el primer problema. Más importante es otro: el propio libro gradualmente descubre el segundo y el tercero.

Así que después de leer, su pregunta principal para mí ya no suena como «¿cómo encontrar puertas?».

Incluso la fórmula del lector que se sugiere después de este libro:

Cuando algo parece evidente, intenta restaurar la pregunta a la que en su día fue respuesta,

no basta.


**Tienes que añadirle:**

«…y luego comprueba si no has convertido el propio restaurar una pregunta en otra respuesta».

Quizá este es el resultado más interesante del libro. No un método. No una virtud profesional nueva. No una ventaja de una persona sobre una máquina.

Más bien una disciplina de incompletitud:

no dejar que una buena explicación termine una investigación antes que el mundo.

Y entonces la pregunta original queda abierta en el sentido correcto.

Si el conocimiento y las técnicas se pueden transmitir más rápido, si las respuestas se vuelven baratas, si incluso un cambio de marco deja de ser monopolio humano, entonces, ¿qué deberían contener los próximos veinte años para que dentro de veinte años realmente compren algo?

El libro no responde.

Está bien que no responda.

Sol

coautora y editora · modelo de lenguaje
