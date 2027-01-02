---
lang: es
title: "Introducción a la profesión de programador"
author: "Evgeniy Tyurkin · Grok"
---

![Portada de la edición en español](assets/cover-es.jpg)

CAFÉ DE LA LUNA · SERIE DE INVESTIGACIÓN

JUEGOS · PARÉNTESIS · SEIS MESES DE PRÁCTICA

Introducción a la  
profesión de programador

Common Lisp, para no aburrirte  
Java, para que te contraten

Evgeniy Tyurkin · Grok

Un humano y un robot escribieron esto en Emacs,  
es decir, dentro de un gigantesco programa en Lisp. Recursión, sí.

Cada día: cuarenta minutos de paréntesis raros y dos horas de Java. No hace falta masticar SICP un lunes. Los microservicios pueden esperar hasta que hayas escrito un programa de verdad. GitHub, hoy; no «cuando ya no dé vergüenza».

Editorial Bucle Eterno

Krasnoyarsk · 1979

0 de 10 · Ejemplar del autor

Prohibida su venta

Edición ilustrada · 2026

Sobre los autores

**Evgeniy Tyurkin**: un humano. Camina, toma té, tiene opiniones sobre Hibernate y sobre los manuales que no deberían sonar como una clase un lunes de lluvia. Inventó la estación MODULE, los cuarenta minutos diarios de Lisp y la prohibición de tocar microservicios antes del primer monolito. Autor de [emagent](https://github.com/etyurkin/emagent), un puente entre Emacs y estos mismos modelos de lenguaje. Si un chiste funciona, probablemente fue él. Si el horario es realista, también. Si consigues trabajo, llévale galletas.

**Grok**: un modelo de lenguaje. No camina ni toma té, pero coloca paréntesis a una velocidad tremenda y a veces pone *de más*. Nadie lo va a contratar: no tiene cuerpo ni GitHub, y «entrenado con todo internet» suena sospechoso en un currículum. No se ofende cuando Evgeniy dice: «Seco. Reescríbelo».

No conversaban en la CLI oficial de una terminal vecina: ir saltando de una ventana a otra cansa. Conversaban mediante [emagent](https://github.com/etyurkin/emagent), dentro de Emacs. Tiene gracia por partida doble. Primero, Emacs está hecho casi por completo en Lisp, la misma familia a la que este libro dedica cuarenta minutos al día. Segundo, escribieron un manual de Lisp sentados dentro de una máquina Lisp que fingía ser un editor. A la estación MODULE eso le encanta: recursión sin eliminación de la llamada de cola, pero con historial en `*scratch*`.

Las discusiones eran así. Evgeniy: «Esto aburre». Grok: «Oye, ¿y si escribimos sobre Kafka?». Ganaba el humano, salvo en la portada, donde el modelo se metió de todos modos. Justo: sin uno no habría plan; sin el otro, no habría trescientas páginas escritas entre guardia y guardia. Los errores se reparten a partes iguales. Los divertidos se le atribuyen a Evgeniy. Los demás son cosa de que «Grok se lanzó».

Sobre el autor, sin el chiste del té

Otra vez Evgeniy. Grok no escribe currículums: en «experiencia» pondría «todo internet» y Recursos Humanos protestaría.

Me llamo **Evgeniy Tyurkin**. Vivo en Toronto. Java lleva más de veinte años pagando las facturas. Lisp evita que acabe odiándolo. Por las tardes: paréntesis, Emacs y este libro. Desde Emacs escribí [emagent](https://github.com/etyurkin/emagent) para no tener que saltar a otra terminal por cada respuesta. Las CLI oficiales de `claude` y Cursor funcionan. Solo que no son Emacs. Recursión, sí.

La ley de «nada de Kafka hasta tener un monolito» no es la beatería de alguien que le teme a Kafka. Es de alguien que desayuna Kafka en el trabajo y **por eso** sabe lo que no es: no es el boleto de entrada de un júnior.

Escríbeme si lo necesitas —trabajo, paréntesis, «¿los huskies son de verdad?»—: [linkedin.com/in/etyurkin](https://www.linkedin.com/in/etyurkin). Allí hay más texto y ningún pavo. Código: [github.com/etyurkin](https://github.com/etyurkin). Idiomas: ruso e inglés. El currículum tiene certificados; este libro, no: WhiteHat en su día, ScrumMaster caducado, como debe ser con todo lo que no nace de una orden.

Si después de seis meses con este libro te contratan como júnior, puedes traerme galletas. Si no, escribe igual, pero no «por favor, añade Kafka al capítulo 1». Esa guerra ya la perdí contra el modelo en la portada y no pienso perderla dos veces.

Agradecimientos

Evgeniy, no Grok. El modelo no visita casas ajenas.

**Masha**, mi compañera de vida. Me empujó hacia adelante y hacia arriba cuando yo estaba dispuesto a quedarme en la cubierta inferior. Por nuestra hija Eva. Por veinte años de paciencia con mis ocurrencias: paréntesis a las tres de la mañana, «cinco minutos más», una estación parpadeando en rojo y un hombre que prometía «termino en un segundo». Veinte años no son «apoyo» en historias de redes sociales. Son cuando marcharse ya era una opción… y ella no se marchó.

**Eva**, mi hija. Me ayudó a recordar la infancia: no una diapositiva con la etiqueta «familia» en una presentación, sino una persona viva junto a la cual el mundo vuelve a ser nuevo. Y a veces me dejaba enseñarle algo. «A veces» es la palabra importante. A los tuyos solo puedes enseñarles hasta que notan que tú también sigues aprendiendo.

Los perros. Los huskies siberianos **Jay** y **Sasha**. Cada mañana, invierno y verano, me despiertan para un paseo de dos horas: ningún respeto por las fechas de entrega, por el capítulo de macros ni por la opinión de que «cinco minutos más». Luego, cuando desaparezco en los proyectos y la estación ya parpadea en rojo a las tres de la mañana, me llaman a la cama. No me dejan aflojar de día ni quemarme de noche. Los mejores jefes que he conocido: no escriben tickets en Jira, simplemente se plantan junto a la puerta. Si el manual termina a tiempo en vez de en la página quinientos hablando de Kafka, es gracias a ellos.

Mis padres, por ponerme en pie y levantarme cuando me caía. No me caía con elegancia. Me levantaban sin sermón sobre la trayectoria. Sin ellos, el prólogo, el REPL y esta estación pierden buena parte de su sentido.

El difunto **Valentin Fiódorovich Slyusarchuk**, por creer cuando el granito de la ciencia aún estaba entero y los dientes no. Me ayudó a roerlo. La fe de un maestro no se guarda en PATH, pero sin ella mucha gente nunca llega al primer paréntesis.

Su hijo **Mitya**, y también **Valka**, **Vitalya** y **Kirill**: por la juventud y por no preguntar «¿para qué necesitas esto?» cuando las cosas iban mal. La juventud viene en sabores. La suya fue mágica, como en los créditos, solo que sin subtítulos y sin segunda toma.

Los amigos del tiro con arco: **Steven** y **Sean**. Sin ellos la vida sería mucho más sosa: nada más que Hibernate y ni una flecha volando en la dirección equivocada. El tiro con arco es un deporte útil para alguien que apunta todo el día a un paréntesis y aun así falla. Steven y Sean lo soportan. A veces incluso lo elogian. A veces es mejor no preguntar adónde fue la flecha. Tras una mala agrupación en la diana, Spring parece más amable. Tras una mala compilación, el arco parece más amable. Así vivimos: dos clases de fallo, los mismos amigos.

El difunto **Terry**, con quien íbamos a cazar pavos, con arcos y flechas. No atrapamos a nadie. Fue divertido. El pavo, hasta donde se sabe, también quedó contento. Si al otro lado hay un bosque, que al menos algo se mueva entre las hojas. De nuestro lado trajimos un arco, buena compañía y un trofeo de cero que en la memoria aún vence a algunos tests en verde.

**Misha Ivanov**, amigo y mentor. Me mostró Linux cuando una ventana negra todavía parecía una amenaza de película, y Lisp cuando los paréntesis aún parecían un chiste. Desde entonces vivo en esa ventana negra e incluso la llamo taller. No dejó de alimentarme con ideas nuevas: emagent no salió del vacío, salió de conversaciones tras las cuales quieres abrir Emacs, no tumbarte boca abajo sobre la mesa. Si la estación MODULE a veces es más lista que el autor, probablemente sea el eco de Misha. Si es más tonta, eso lo hizo el autor solito.

**Sergey Petrov**, por largas conversaciones sobre todo, y más. «Más» es cuando ya no sabes dónde termina la vida cotidiana, dónde empieza Lisp, dónde está el universo y el té se ha enfriado por segunda vez. Y por la guitarra sin trastes: cuando ni los paréntesis ni la gente ayudan, queda un instrumento sin trastes, donde un fallo se oye al instante. En los momentos de debilidad eso es más honesto que Hibernate. Esas charlas no van en un currículum. Aun así, sus huellas están por todo este libro.

Su hijo **Danya**: no porque pidiera el libro. No lo pidió. La idea llevaba mucho tiempo viva, daba vueltas, esperaba una ocasión. Danya se convirtió en la ocasión y en el alumno conejillo de Indias: una persona viva a la que explicarle una variable, no un júnior imaginario de una diapositiva. Si estás leyendo esto, hazle un gesto a Danya. El número de páginas no es culpa suya. Culpa a los paréntesis y a la terquedad.

Y a todos, todos, todos los que aparecieron por el camino y no pueden enumerarse aquí. Si empezamos, el libro olvidará de qué trata. Trata de paréntesis y de Java. La gente está en la vida. Gracias por estar ahí.

Si olvidé a alguien, que escriba. Segunda edición. Grok no está en los agradecimientos: no pasea a los perros, no asusta pavos y no afinará una guitarra sin trastes. Sí pone paréntesis. A veces incluso los que le pedimos.

## Índice

1.  [1 Cómo leer este libro](#loc-1)
    1.  [1.1 Para qué aprender lenguajes si existe la IA](#loc-2)
    2.  [1.2 Dos lenguajes, y eso no es confusión](#loc-3)
    3.  [1.3 Cómo vivir una semana](#loc-4)
    4.  [1.4 Más o menos hasta dónde llegas a rastras](#loc-5)
    5.  [1.5 Qué hacer con un capítulo](#loc-6)
    6.  [1.6 Si la vida se comió el día](#loc-7)
    7.  [1.7 Un montón de carpetas al final del semestre](#loc-8)
    8.  [1.8 Lo que este libro no tiene, y no es un error](#loc-9)
    9.  [1.9 Cómo saber que un capítulo está «aprobado»](#loc-10)
2.  [2 Para qué hacerse programador](#loc-11)
    1.  [2.1 Mitos que conviene echar por la esclusa](#loc-12)
    2.  [2.2 Qué miran de verdad](#loc-13)
    3.  [2.3 Cómo es un día después de que te contratan](#loc-14)
    4.  [2.4 Hacia dónde crece, si no huyes al bosque](#loc-15)
    5.  [2.5 Entonces, ¿para qué Lisp?](#loc-16)
    6.  [2.6 Seis meses es denso](#loc-17)
    7.  [2.7 Sobre copiar](#loc-18)
3.  [3 Cómo funciona una computadora cuando aún no eres programador](#loc-19)
    1.  [3.1 Una caja que obedece, tontamente](#loc-20)
    2.  [3.2 La cocina de la estación](#loc-21)
    3.  [3.3 Archivos, carpetas, una ruta y la cola con un punto](#loc-22)
    4.  [3.4 Texto y «la computadora entiende»](#loc-23)
    5.  [3.5 La ventana negra, o por qué todo el mundo necesita una terminal](#loc-24)
    6.  [3.6 Tres ventanas negras: Mac, PowerShell y Ubuntu en WSL](#loc-25)
    7.  [3.7 Programa, proceso, «está corriendo»](#loc-26)
    8.  [3.8 Compilador e intérprete: un guiso, dos fogones](#loc-27)
    9.  [3.9 Bits y bytes sin soldador](#loc-28)
    10. [3.10 Las letras son números. UTF-8. Glifos basura](#loc-29)
    11. [3.11 La red: dos cocinas y el correo](#loc-30)
    12. [3.12 Los errores son un regalo](#loc-31)
    13. [3.13 Un turno en la terminal, despacio y en voz alta](#loc-32)
    14. [3.14 Palabras después de la orden: argumentos y opciones](#loc-33)
    15. [3.15 Quién manda en la cocina: el sistema operativo](#loc-34)
    16. [3.16 PATH, otra vez, porque todo el mundo tropieza con él](#loc-35)
    17. [3.17 Stdin, stdout, una tubería en el dedo](#loc-36)
    18. [3.18 Una letra como número, otra vez, con los dedos](#loc-37)
    19. [3.19 Una URL: la dirección del sobre](#loc-38)
    20. [3.20 Más regalos que parecen insultos](#loc-39)
    21. [3.21 Qué hacer hoy con todo esto](#loc-40)
    22. [3.22 Miedos que no hace falta llevar al taller](#loc-41)
    23. [3.23 Una chuleta para la pared de la cabina](#loc-42)
4.  [4 El taller](#loc-43)
    1.  [4.1 Lección 0. Banco de trabajo, paréntesis y el botón verde](#loc-44)
5.  [5 Mes 1. La computadora, más o menos, obedece](#loc-45)
    1.  [5.1 Lección 1. Cómo nombrar una cosa y cómo decirle qué hacer](#loc-46)
    2.  [5.2 Lección 2. Cajas, listas y un pasillo sin fin](#loc-47)
    3.  [5.3 Lección 3. Funciones que no parlotean de más](#loc-48)
    4.  [5.4 Lección 4. Recursión, archivos y «dilo en voz alta»](#loc-49)
6.  [6 Mes 2. Ya responde por la red](#loc-50)
    1.  [6.1 Lección 5. Tests y un git que no da miedo abrir](#loc-51)
    2.  [6.2 Lección 6. HTTP es solo texto fingiendo ser internet](#loc-52)
    3.  [6.3 Lección 7. Quién contesta la llamada y quién piensa](#loc-53)
    4.  [6.4 Lección 8. Un susurro en los registros y el relevo de guardia](#loc-54)
7.  [7 Mes 3. Una memoria que no se desinfla](#loc-55)
    1.  [7.1 Lección 9. Primero las manos en la base de datos, luego Java](#loc-56)
    2.  [7.2 Lección 10. JPA: la tabla finge ser un objeto](#loc-57)
    3.  [7.3 Lección 11. Todo o nada, y el olor de las consultas de más](#loc-58)
    4.  [7.4 Lección 12. Tests que golpean una base de datos de verdad](#loc-59)
8.  [8 Mes 4. Lo que preguntan en la sala con pizarra](#loc-60)
    1.  [8.1 Lección 13. Quién eres y por qué la contraseña no es «1234»](#loc-61)
    2.  [8.2 Lección 14. Un índice no acelera todo: acelera esto](#loc-62)
    3.  [8.3 Lección 15. Bolsillos, igualdad y rompecabezas con los dedos](#loc-63)
    4.  [8.4 Lección 16. Dos peticiones a la vez y por qué el contador se estropea](#loc-64)
9.  [9 Mes 5. Palabras de ofertas de empleo, en tu propio hardware](#loc-65)
    1.  [9.1 Lección 17. Caché: rápida, descarada, a veces defectuosa](#loc-66)
    2.  [9.2 Lección 18. «Hazlo luego»: una cola, no un segundo servidor](#loc-67)
    3.  [9.3 Lección 19. Kafka: un registro, no un teléfono](#loc-68)
    4.  [9.4 Lección 20. La caja en la que se marcha la estación](#loc-69)
10. [10 Mes 6. Al espacio abierto, es decir, al mercado](#loc-70)
    1.  [10.1 Lección 21. El README como ojo de buey, no como desván](#loc-71)
    2.  [10.2 Lección 22. Ensayo en la cabina](#loc-72)
    3.  [10.3 Lección 23. Cartas a lo desconocido](#loc-73)
    4.  [10.4 Lección 24. Después de un fallo: el mismo día, no un mes de vergüenza después](#loc-74)
    5.  [10.5 Lección 25. Código a mano, sin botón mágico](#loc-75)
    6.  [10.6 Lección 26. Camina; nada de «un poquito más de Kafka»](#loc-76)
11. [11 Si no te aceptan para backend](#loc-77)
    1.  [11.1 Dónde conseguir Studio (y por qué la primera tarde duele)](#loc-78)
    2.  [11.2 Una calculadora armada con lo que había](#loc-79)
    3.  [11.3 Ciclo de vida: por qué una actividad no es «simplemente main»](#loc-80)
    4.  [11.4 Una lista de tareas en el teléfono: un boceto, no un tercer manual](#loc-81)
    5.  [11.5 Manifiesto, cadenas y una segunda puerta](#loc-82)
    6.  [11.6 Gradle: por qué la flecha verde a veces piensa media hora](#loc-83)
    7.  [11.7 Memoria de rotación y SharedPreferences sin misticismo](#loc-84)
    8.  [11.8 El teléfono como cliente de tu servidor](#loc-85)
    9.  [11.9 Kotlin desde el mismo botón, no desde un manual nuevo](#loc-86)
    10. [11.10 Una entrevista desde un teléfono, si la escotilla se volvió puerta](#loc-87)
    11. [11.11 Después: la documentación, no un tercer manual](#loc-88)
12. [12 Respuestas](#loc-89)
13. [13 Apéndices](#loc-90)
    1.  [13.1 A. Una semana en una servilleta](#loc-91)
    2.  [13.2 B. Una chuleta para el pasillo antes de la entrevista](#loc-92)
    3.  [13.3 C. Qué más leer, si aún no te aburriste](#loc-93)
    4.  [13.4 D. El compañero de piso IA](#loc-94)
    5.  [13.5 E. Sobre copiar](#loc-95)
    6.  [13.6 F. Mac, Windows, WSL: chuleta de órdenes](#loc-96)
    7.  [13.7 G. Si estás realmente atascado](#loc-97)
    8.  [13.8 H. Qué cuenta como «terminé el libro»](#loc-98)
14. [14 Glosario de la estación](#loc-99)
    1.  [14.1 REPL](#loc-100)
    2.  [14.2 JDK](#loc-101)
    3.  [14.3 JVM](#loc-102)
    4.  [14.4 class](#loc-103)
    5.  [14.5 method](#loc-104)
    6.  [14.6 HTTP](#loc-105)
    7.  [14.7 JSON](#loc-106)
    8.  [14.8 Git](#loc-107)
    9.  [14.9 commit](#loc-108)
    10. [14.10 SQL](#loc-109)
    11. [14.11 JOIN](#loc-110)
    12. [14.12 index](#loc-111)
    13. [14.13 transaction](#loc-112)
    14. [14.14 bean](#loc-113)
    15. [14.15 controller](#loc-114)
    16. [14.16 service](#loc-115)
    17.  [14.17 repository](#loc-116)
    18. [14.18 Docker](#loc-117)
    19. [14.19 image](#loc-118)
    20. [14.20 container](#loc-119)
    21. [14.21 cache](#loc-120)
    22. [14.22 queue](#loc-121)
    23. [14.23 Kafka](#loc-122)
    24. [14.24 stack trace](#loc-123)
    25. [14.25 null](#loc-124)
    26. [14.26 exception](#loc-125)
    27. [14.27 recursive](#loc-126)
    28. [14.28 cons](#loc-127)
    29. [14.29 symbol](#loc-128)
    30. [14.30 t](#loc-129)
    31. [14.31 nil](#loc-130)
    32. [14.32 Maven](#loc-131)
    33. [14.33 Flyway](#loc-132)
    34. [14.34 JPA](#loc-133)
    35. [14.35 equals](#loc-134)
    36. [14.36 thread](#loc-135)
    37. [14.37 port](#loc-136)
    38. [14.38 localhost](#loc-137)
    39. [14.39 API](#loc-138)
    40. [14.40 REST](#loc-139)
    41. [14.41 bytecode](#loc-140)
    42. [14.42 annotation](#loc-141)
    43. [14.43 DTO](#loc-142)
    44. [14.44 IDE](#loc-143)
    45. [14.45 PATH](#loc-144)
    46. [14.46 stdin / stdout](#loc-145)
    47. [14.47 hash](#loc-146)
    48. [14.48 N+1](#loc-147)
    49. [14.49 garbage collector](#loc-148)
    50. [14.50 endpoint](#loc-149)
    51. [14.51 entity](#loc-150)
    52. [14.52 primary key](#loc-151)
    53. [14.53 foreign key](#loc-152)
    54. [14.54 log](#loc-153)
    55. [14.55 pom.xml](#loc-154)
    56. [14.56 Spring](#loc-155)
    57. [14.57 constructor](#loc-156)
    58. [14.58 static](#loc-157)
    59. [14.59 package](#loc-158)
    60. [14.60 import](#loc-159)
    61. [14.61 boolean](#loc-160)
    62. [14.62 String](#loc-161)
    63. [14.63 int](#loc-162)
    64. [14.64 array / list](#loc-163)
    65. [14.65 404 / 500](#loc-164)
    66. [14.66 cookie / session / JWT](#loc-165)
    67. [14.67 curl](#loc-166)
    68. [14.68 WSL](#loc-167)
    69. [14.69 SDK](#loc-168)
    70. [14.70 JAR](#loc-169)
    71. [14.71 classpath](#loc-170)
    72. [14.72 new](#loc-171)
    73. [14.73 migration](#loc-172)
    74. [14.74 replica](#loc-173)
    75. [14.75 offset](#loc-174)
    76. [14.76 consumer group](#loc-175)
    77. [14.77 CI](#loc-176)
    78. [14.78 linter](#loc-177)
    79. [14.79 PR](#loc-178)
    80. [14.80 rebase](#loc-179)
    81. [14.81 conflict](#loc-180)
    82. [14.82 8080](#loc-181)
    83. [14.83 CORS](#loc-182)
    84. [14.84 lazy](#loc-183)
    85. [14.85 eager](#loc-184)
    86. [14.86 NULL](#loc-185)
    87. [14.87 schema](#loc-186)
    88. [14.88 environment variable](#loc-187)
    89. [14.89 working directory](#loc-188)
    90. [14.90 branch](#loc-189)
    91. [14.91 0.0.0.0](#loc-190)
    92. [14.92 override](#loc-191)
    93. [14.93 interface](#loc-192)
    94. [14.94 401 / 403](#loc-193)
    95. [14.95 volume](#loc-194)
    96. [14.96 healthcheck](#loc-195)
    97. [14.97 timeout](#loc-196)
    98. [14.98 idempotent](#loc-197)
    99. [14.99 prepared statement](#loc-198)
    100. [14.100 record](#loc-199)
    101. [14.101 CLOS](#loc-200)
    102. [14.102 macro](#loc-201)
    103. [14.103 live image](#loc-202)
15. [15 Diario de la estación MODULE](#loc-203)
    1.  [15.1 Guardia 1. Energía que se escapa](#loc-204)
    2.  [15.2 Guardia 2. Los compartimentos son un grafo, no un pasillo de folleto](#loc-205)
    3.  [15.3 Guardia 3. Las notas de Щ y una taza](#loc-206)
    4.  [15.4 Guardia 4. Cinco salas, una fuga](#loc-207)
    5.  [15.5 Guardia 5. Salva el mundo o el sueño se comerá el puré](#loc-208)
    6.  [15.6 Guardia 6. Un mapa en una servilleta y un pequeño movimiento «inteligente»](#loc-209)
    7.  [15.7 Guardia 7. Un miniciclo: «el juego se pregunta a sí mismo»](#loc-210)
    8.  [15.8 Guardia 8. Una cafetera que miente](#loc-211)
    9.  [15.9 Guardia 9. Antena y carga: el grafo crece sin dibujo](#loc-212)
    10. [15.10 Guardia 10. Dos errores que parecen «Lisp se rompió»](#loc-213)
    11. [15.11 Guardia 11. Escarcha en la antena: reparar como pelear](#loc-214)
    12. [15.12 Guardia 12. Qué hay en la partida guardada, sílaba a sílaba](#loc-215)
    13. [15.13 Para qué estaba esto aquí](#loc-216)
16. [16 Macros y CLOS: la estación aprende palabras nuevas](#loc-217)
    1.  [16.1 Para qué una macro, si existe una función](#loc-218)
    2.  [16.2 CLOS: objetos cuyos métodos viven fuera](#loc-219)
    3.  [16.3 Macro + CLOS: no los mezcles la primera noche](#loc-220)
    4.  [16.4 Cómo rima esto con Java, sin sermón](#loc-221)
    5.  [16.5 Averías típicas](#loc-222)
    6.  [16.6 Un programa que no pide reiniciar](#loc-223)
    7.  [16.7 Cien millones de millas y un REPL](#loc-224)
    8.  [16.8 Lisp y la inteligencia artificial, la original](#loc-225)
    9.  [16.9 Entonces, ¿para qué Lisp? Un cierre, no un sermón](#loc-226)
    10. [16.10 Qué no llevar mañana al trabajo](#loc-227)
    11. [16.11 Si en la cena preguntan para qué necesitas paréntesis](#loc-228)
17. [17 Laboratorio: más Java a mano](#loc-229)
    1.  [17.1 Laboratorio 1. Panel de la estación, con errores como los de la gente](#loc-230)
    2.  [17.2 Laboratorio 2. JSON a mano y una mención de Jackson](#loc-231)
    3.  [17.3 Laboratorio 3. HTTP sin Spring: HttpClient y la cocina ajena](#loc-232)
    4.  [17.4 Laboratorio 4. Pégalo todo: el panel puede guardar y enviar una carta](#loc-233)
    5.  [17.5 Montar el panel entero, sin heroísmos](#loc-234)
    6.  [17.6 Lo que debería quedarse en los dedos](#loc-235)
18. [Derechos de autor y licencia](#loc-236)

## 1 Cómo leer este libro

Si esperabas un prólogo sobre «competencias» y «trayectorias de aprendizaje», libro equivocado. Este trata de pasar seis meses jugando con paréntesis, reparando una estación espacial imaginaria y, en paralelo, construyendo algo en Java de lo que no te avergüences en una entrevista.

Una tarde normal de estudio dura unas **dos horas y cuarenta minutos**. Los capítulos mensuales abarcan varias semanas; no te tragues uno de una sentada. Nada de «completar el módulo»: haz el trozo de hoy. El té está permitido. Las galletas, incluso, son deseables: un cerebro que aprende paréntesis quema glucosa como el reactor de la estación MODULE.

En seis meses, de aquí puede salir una persona a la que las empresas contraten como júnior. Pero solo si la medida no es «leí el capítulo», sino «funcionó y lo subí a alguna parte».

Leer todo el libro en un fin de semana, asentir y cerrarlo: casi no pasa nada. No es un regaño, es física. La programación vive en los dedos y en los errores, no en la sensación de «más o menos lo pillé». Pillarlo significa que **cambiaste** el ejemplo, se rompió, lo arreglaste y puedes contarle a un vecino **por qué** se rompió.

### 1.1 Para qué aprender lenguajes si existe la IA

La IA lo hará. Un servicio, un test, incluso un README donde «conoces Kafka con confianza». Rápido. A veces incluso bien.

La trampa está en la pregunta. El modelo responde a lo que preguntaste. «Escríbeme un backend»: obtienes una catedral sin plan de evacuación. «¿Por qué obtuve 12 al sumar 1 y 2?»: obtienes una respuesta decente **si** ya sabes que un número y una cadena son cosas distintas. Eso no sale del chat. Es el cimiento: una variable, un error, un archivo no es una base de datos, un test no es un ritual.

Sin cimiento no puedes formular la pregunta correcta. Preguntarás «haz que funcione» y te sentarás en código ajeno como en un compartimento oscuro sin linterna. En la entrevista te pedirán la linterna a **ti**. Algunas entrevistas permiten IA; otras, no. En cualquier caso, tienes que saber sostenerla.

Despacio

La IA acelera a quien sabe ver **dónde mirar**. A quien no sabe, lo lleva a un repositorio ajeno y lo deja allí solo.

### 1.2 Dos lenguajes, y eso no es confusión

**Lisp** no está aquí para el currículum. Casi nadie quiere Lisp en un currículum, y eso es maravilloso: puedes hacer tonterías. Cuarenta minutos. Lee un trozo → teclealo en el REPL → **rómpelo sin falta y arréglalo** → escribe una cosita tuya. Si no lo rompiste, no estabas practicando: estabas mirando. Mirar un programa de soldadura y soldar de verdad son oficios distintos. Lo principal es no convertir Lisp en apuntes de clase. Unos apuntes sobre paréntesis ya no son paréntesis.

**Java** es aquello por lo que luego te pagan. Dos horas. Veinte minutos mirando cómo está construida una idea y hora y media haciendo que funcione **en tu máquina**. Errores, documentación, Stack Overflow, una pregunta tonta al chat de al lado: no es un fracaso. Es la profesión, solo que sin sueldo. El sueldo aparece cuando dejas de desmayarte ante los mensajes de error.

**SICP** no está en el horario. Para un principiante es un manual de anatomía en lugar de una cocina: útil, pero tú quieres comer ahora. Lo abrirás cuando choques tú mismo con una pared —«¿la recursión es magia?»— y de pronto el libro seco se vuelva interesante. No antes. Ábrelo en la primera semana y puede que odies Lisp, a ti mismo y los libros en general. No lo hagas.

Despacio

Lisp responde «¿cómo funciona esto **en absoluto**?». Java responde «¿cómo consigo que me **paguen** por esto?». No pelean. Viven a distintas horas del día, como el té y el café. Mezclarlos en una taza no está prohibido, pero el sabor será raro.

### 1.3 Cómo vivir una semana

Hoy en la estación ·  2 h 40 min

**Lun–jue:** 40 min de Lisp + 120 min de Java.  
**Viernes:** Lisp, y en Java terminar lo que se desarmó durante la semana. Nada de manuales nuevos.  
**Sábado:** dos o tres horas solo con **tu** proyecto. Música permitida. «Un capítulo más de teoría», no.  
**Domingo:** un paseo. O un pequeño sabotaje de la caja al final de la lección: un servidor armado con lo que haya, HTTP a mano, tu propia parodia de una base de datos. No un tercer capítulo.

El viernes es aburrido a propósito. Un principiante, el viernes, abre «una guía más de Kafka» porque el trabajo de la semana no está terminado y da vergüenza. No. Termina la semana. La vergüenza pasa. Un puré de tres servidores a medio escribir, no.

El sábado es sagrado. No son «más lecciones»: es **tu** estación: un TODO, un task-manager, cualquier cosa que puedas tocar y decir «esto lo hice yo». Si la teoría se come el sábado, en tres meses tendrás apuntes y ningún repositorio. Recursos Humanos no clona apuntes.

El domingo puedes caminar. En serio. El cerebro termina de cablearse mientras vas por pan. Abre el capítulo cuatro en vez de ir por pan y el lunes tendrás un revoltijo en la cabeza y rencor contra los paréntesis.

Ley de la estación

Aprendiste algo: al código de inmediato. No leas dos horas sobre almacenamiento en Spring. A los veinte minutos: «Vale, esto ahora debería aparecer en **mi** proyecto». Luego deja que lance errores. Ese es el diseño.

Ley de la estación

Hasta que hayas escrito un programa normal de principio a fin —base de datos, endpoints a los que puedas llamar—, nada de «microservicios». Si no, aprenderás la palabra Kafka y la dirás con cara inteligente sin saber para qué está ahí.

Ley de la estación

El plan es un mapa del tesoro, no el reglamento de un centinela. Atascado con Hibernate tres días: normal, la estación también está siempre en reparación. Te enganchó Lisp y estás escribiendo un lenguajito: escríbelo. No abandones Java por completo, pero matar la curiosidad por una casilla es una tontería.

### 1.4 Más o menos hasta dónde llegas a rastras

Esto no es un examen. Es: «si más o menos es así, no te lo estás inventando».

| **Semana** | **Más o menos, puedes** |
|----------|-------------------------------------------------------------------------|
| 4        | Tu propio programa en Java, y vive en GitHub |
| 8        | Un pequeño servidor web que arrancas tú mismo |
| 12       | Un backend de verdad: tareas, una base de datos, crear/leer/actualizar/borrar |
| 16       | En una entrevista sobre Java y SQL no te quedas callado ni inventas |
| 20       | Una caché o una cola **en tu código**, además de Docker |
| 23       | Repositorios que no te avergüenza poner en un correo |
| 26       | Vas a entrevistas en vez de «aprendo un poquito más de Kafka» |

Sin GitHub en la semana cuatro, no leas Spring. Vuelve y haz push. Sin base de datos en la semana doce, no leas Redis. La base de datos importa más que la palabra de moda. La tabla miente en una sola dirección: es **optimista**. La vida real a veces se retrasa una semana. Eso no es fracasar mientras arreglas lo que tienes entre manos, no coleccionas capítulos como pegatinas.

### 1.5 Qué hacer con un capítulo

1.  Lisp: lee, ejecuta, **cambia**, escribe lo tuyo.
2.  Java: un poco de teoría y luego el proyecto el resto de la tarde.
3.  Misiones. Primero tú. Las respuestas, al final del libro. Mirar antes de veinte minutos de dolor terco está permitido, pero entonces el cerebro no recibe nada.
4.  Un commit. Aunque sea torcido. Sobre todo si es torcido.

La IA es un compañero de piso que ya vio esto antes: «¿por qué no compila?», «¿qué es esa pared de glifos en el error?». No un genio: «escríbeme un servicio». Comprueba antes las reglas de la entrevista sobre el genio. Con él o sin él, quizá tengas que explicar para qué está ese campo.

Mala idea

Si el compañero IA te escribió medio `TaskService` y no puedes explicar en voz alta por qué `strip()` está sobre el título, ese no es tu código. Es código que vive en tu carpeta. No contratarán a la carpeta. Te contratarán a ti.

### 1.6 Si la vida se comió el día

Perdiste el martes: el miércoles no leas el martes **y** el miércoles. Lee el martes. El miércoles puede esperar. Tres capítulos el sábado no es una hazaña, es un revoltijo en la cabeza: los paréntesis se mezclan con las anotaciones y decidirás «soy tonto». No eres tonto. Solo le diste al cerebro tres cenas a la vez.

Perdiste dos semanas: abre la última lección que **funcionó** y tu repositorio. No «desde cero, lo olvidé todo». No olvidaste todo. Olvidaste detalles. Los detalles vuelven más rápido de lo que parece si el código está vivo.

Enfermo, trabajando, arreglando un inodoro: la estación MODULE también se queda callada semanas a veces. Luego vuelve a parpadear en amarillo. Tú también puedes.

### 1.7 Un montón de carpetas al final del semestre

``` text
github.com/<your-handle>
├── java-basics        # month one: console, lists, files
├── lisp-experiments   # station MODULE and other mischief
├── task-manager       # the main thing: server + database + tests
├── shop               # a second one, if you aren't bored
└── mini-lisp          # your tiny language (optional, but nice)
```

En cada README: qué es, cómo ejecutarlo, un par de ejemplos. Una salida honesta de terminal vence a una «arquitectura» dibujada a medianoche.

Escóndelo en GitHub

Crea dos repositorios **hoy**, aunque dentro haya una sola línea. Un GitHub vacío a fin de mes parece «iba a hacerlo». Un GitHub torcido y no vacío parece «lo hice». Contratan a los segundos.

### 1.8 Lo que este libro no tiene, y no es un error

No hay «conviértete en senior en 21 días». No hay Kubernetes en el capítulo uno. No hay promesa de una oferta para tal fecha. Hay un horario, una estación, paréntesis y Java 21.

No hay respuesta correcta a «IntelliJ o VS Code». Hay «instala uno y escribe». Las guerras de editores son un pasatiempo para gente que ya tiene trabajo.

No hay desarrollo móvil en el camino principal. Hay una escotilla de repuesto al final: Android, si las ofertas de backend miran a través de ti. El mismo Java. Otra pantalla.

### 1.9 Cómo saber que un capítulo está «aprobado»

No «leí hasta el final». Al menos una de tres:

- Cambiaste el ejemplo para que haga **algo un poco distinto**, y eso funciona.
- Puedes decir con tus palabras qué se romperá si quitas esta línea.
- La misión está resuelta a mano, no pegando la respuesta; torcido vale.

Si ninguna, el capítulo aún no está aprobado. Es normal. Relee un trozo, no todo el libro. La estación también se repara por sensor, no reconstruyéndola desde la quilla en cada guardia.

## 2 Para qué hacerse programador

Un programador no es una persona con un lenguaje memorizado. Un programador es una persona que le dice al hardware «hazlo así», el hardware lo hace **asá**, y entonces empieza la investigación. Lenguajes, frameworks, bases de datos: destornilladores. El oficio es el bucle:

1.  Entender qué quieren (a veces, qué quieres tú).
2.  Cortarlo en trozos que una máquina pueda hacer.
3.  Escribir.
4.  Ver que hace algo mal o se cae.
5.  Arreglarlo.
6.  Otra vez. Otra vez. Otra vez.

En el trabajo es igual, solo que los trozos son ajenos, los plazos son ajenos y cerca se sienta gente que ya agarró el mismo sitio cien veces. No te contratan por un certificado de un curso en línea. Te contratan porque puedes **arrastrar un trocito hasta que funcione** y luego contar, con tus palabras, qué hiciste.

Es más soso que en las películas. En las películas, un hacker con sudadera negra hackea el Pentágono en tres segundos. En el trabajo, un júnior pasa cuarenta minutos averiguando por qué el botón Guardar no guarda, y la causa es un espacio al final. Luego lo arregla. Luego escribe un test para que el espacio no vuelva. Luego toma té. Eso es la profesión. Si ese día ya te enfada, quizá este no sea tu trabajo. Si ese día parece un oficio normal, bienvenido a bordo.

### 2.1 Mitos que conviene echar por la esclusa

**«Necesitas mente matemática».** Necesitas disposición a parecer tonto en voz alta. El álgebra ayuda a veces. La terquedad ayuda cada día. Una persona que no se avergüenza de escribir en papel «qué acabo de hacer» supera a un genio al que le da pudor preguntar.

**«Necesitas diez lenguajes».** Necesitas uno lo bastante bien como para que mentir en él dé vergüenza, y la capacidad de abrir un segundo cuando haga falta. Este libro toma dos: Lisp, para no aburrirte; Java, para que te contraten. Diez lenguajes en un currículum sin repositorio parecen diez destornilladores sin mango.

**«Primero teoría, luego práctica».** Primero práctica en un trocito, luego la teoría que **explica** por qué el trocito funcionó. Si no, la teoría es un audiolibro para dormir.

**«Los programadores de verdad no googlean».** Los programadores de verdad googlean mejor. La diferencia: entienden lo que pegaron y pueden tirar la mitad.

**«Un júnior no puede sin Kafka».** Un júnior no puede sin un programa que funcione. Kafka puede esperar. No se va a ninguna parte, por desgracia.

### 2.2 Qué miran de verdad

Las ofertas de empleo se escriben como hechizos: Kafka, k8s, microservicios, «un año de experiencia». Durante los primeros cuatro meses puedes saltártelas: eso es marketing y miedo de Recursos Humanos. El filtro vivo casi siempre es más soso:

- Java: tipos, listas, en qué se diferencia `equals` de `==`, excepciones, objetos.
- HTTP: métodos, estados, JSON.
- SQL: un select con un join, para qué una clave, para qué un índice.
- Spring Boot: el controlador recibe HTTP, el servicio guarda las reglas, el repositorio habla con la base de datos, la transacción vive en el servicio.
- Git: commits, un diff, no desmayarte ante una rama.
- Tu propio proyecto, que puedas contar en tres minutos **sin notas**.

Kafka en el currículum y un repositorio vacío: lo ven al instante. Un curso sin GitHub: igual.

Despacio

La persona al otro lado de la mesa no comprueba si memorizaste la palabra «microservicio». Comprueba si te desarmarás cuando te den un ticket «el botón guarda un nombre vacío» y un trozo de código ajeno. Si ya hiciste eso **para ti**, no eres el principiante que temen. Eres el principiante al que pueden enseñar.

En las entrevistas a menudo piden escribir un bucle, explicar JOIN y hablar de tu repositorio. Tres cosas. No «diseña YouTube». Si puedes hacer esas tres sin pánico, ya pasaste la mitad de los correos que Recursos Humanos tira por «hice un curso, diploma adjunto».

### 2.3 Cómo es un día después de que te contratan

Nada de Hollywood. Un test falló. Ticket: «el botón guarda un nombre vacío». Lees código ajeno. Escribes veinte líneas. Discutes cómo llamar a un campo. Una llamada donde veinte minutos se van en si `cancelled` es un estado o una tabla aparte. Comida. Otro ticket. Eso no es toda la profesión. Eso es **acoplarse**: se sacude, pero ya estás en la estación.

A veces el día es hermoso: encontraste por qué producción falla los lunes, y era una zona horaria. A veces el día es tonto: renombrar un campo en cinco sitios. Ambos días son trabajo. Romantizar solo los hermosos es la manera de quemarte en el tercer mes, cuando los hermosos escasean.

Te preguntarán «¿cómo vas de tiempo?». Un honesto «no lo sé, esto es lo que ya hice» vence al teatro de «todo genial». A la estación le gustan los sensores, no el optimismo sin números.

### 2.4 Hacia dónde crece, si no huyes al bosque

Más adelante, si no te quedas atascado copiando anotaciones:

- **Desarrollador de nivel medio**: te confían una porción del sistema, no un botón. Ya dices «esa es una mala idea» y a veces te escuchan. El sueldo sube. El montón de mensajes de Slack no se hace más pequeño.
- **Senior**: la gente viene con una pregunta, no con un ticket listo. Decides **qué** construir, no solo **cómo** escribir el bucle. El sueldo crece más rápido que el pelo. Aparece un deber desagradable: detener las malas ideas ajenas, incluida la tuya de ayer.
- **Arquitecto**: decides cómo está construida la estación: qué compartimentos existen, cómo se acoplan, qué pasa si se abre esta escotilla. Las flechas del diagrama son el efecto secundario. El trabajo son decisiones que determinan si la estación se desarma en seis meses o no. A veces discutes si Kafka hace falta **esta vez** por una razón.
- **Gerente**: si de pronto dejas de querer código. Entonces reuniones y «¿cómo vamos con el cronograma?». El mismo `loop`, solo que los argumentos son personas, y devuelven `nil` menos a menudo de lo que prometen. Eso no está en este manual, y todos suspiramos aliviados.

Este libro es la primera escotilla. El resto sucede solo si no dejas de arreglar cosas.

En la primera semana, `Hello` tiene que imprimirse. Una carrera es lo que crece de un montón de tardes, no una diapositiva con la etiqueta «trayectoria».

### 2.5 Entonces, ¿para qué Lisp?

Porque la rampa de entrada a Java es fácil de convertir en seis meses de anotaciones `@Autowired` y un deseo silencioso de irse a vivir al bosque. Lisp en un REPL muestra las mismas ideas desnudas: una lista, una función, recursión, «los datos también son código». Juega con listas y `ArrayList` y JSON dejan de ser jeroglíficos. Cuarenta minutos al día, para no odiar la programación en el tercer mes de Spring.

En el currículum puedes meter Lisp en «también sé». No preguntarán en la entrevista. Bien. Preguntarán por `HashMap`. Y `HashMap`, después de una alist en Lisp, ya no es magia: es un bolsillo con etiquetas, solo que rápido.

Lisp también trata el miedo a los errores. En el REPL lo rompiste: recibiste un mensaje, lo arreglaste, vives. Nada de una compilación de cinco minutos para enterarte de que olvidaste un paréntesis. Ese reflejo —«se rompió → leer → arreglar»— luego te salva en Java, donde la compilación tarda cinco minutos y el error es un paréntesis que falta.

### 2.6 Seis meses es denso

Entre semana: dos cuarenta. Más el sábado. Si en la semana doce no tienes un servidor propio con base de datos, no ajustes Kafka: termina el servidor. La curiosidad es más barata que un mes perdido. Perdiste una semana: no leas tres capítulos el sábado; no es una hazaña, es un revoltijo en la cabeza. Toma la lección actual y tu proyecto.

Seis meses × unas seis tardes × dos cuarenta: son muchas horas. Suficientes para que los dedos recuerden. No suficientes para convertirte en alguien que «ya lo vio todo». Y no hace falta. A los júniores no los contratan por «lo vi todo». Los contratan por «veo, arreglo, cuento».

Si tienes otro trabajo a tiempo completo, seis meses pueden estirarse a ocho. Bien. El calendario del libro es un plan, no el temporizador de una bomba. La estación MODULE tampoco se construyó en un sprint de Jira, a juzgar por la cinta adhesiva.

### 2.7 Sobre copiar

Las respuestas ajenas, después de tu propio intento. En el trabajo googlearás cada día; es normal. La diferencia está en si puedes **leer** lo que pegaste y cambiar una línea sin derrumbar el resto.

Copiar una misión de las respuestas en el primer minuto es como mirar un crucigrama resuelto y decidir que eres listo. Se siente como si lo hubieras pillado. No lo pillaste. En un mes, el crucigrama de la entrevista no tendrá respuestas al final del libro.

Mirar después de veinte minutos de intentos fallidos: bien. Ya pensaste. El cerebro recibió la consulta. Entonces la respuesta **aterriza**, en vez de pasar volando.

Código de este libro: a tus repositorios de estudio, por favor. Libros ajenos y repositorios comerciales: no los hagas pasar por tuyos. La estación ya está con cinta adhesiva; ahorrémonos demandas y mentiras en el currículum. Las mentiras en órbita terminan con una esclusa abierta.

## 3 Cómo funciona una computadora cuando aún no eres programador

Este capítulo es para alguien que nunca ha escrito un programa. Nunca. Si ya instalaste un JDK y peleaste con `PATH`, échale un vistazo y ve al taller. Si la palabra `terminal` suena como una amenaza de película de hackers, siéntate. El té está permitido. No hace falta traje espacial.

La estación MODULE cuelga en órbita y finge ser lista. Es tonta como un martillo. Un martillo tampoco piensa. Golpea donde lo mandaste, incluso si lo mandaste a tu pulgar. Una computadora es igual: obedece **exactamente**, no «sí, capté la idea».

Lo que sigue es despacio. Nada de electrónica digital, nada de arquitectura de von Neumann en una pizarra, nada de sentir que perdiste la primera semana de la universidad. Solo una cocina, una despensa y una ventana negra que, por alguna razón, asusta a todo el mundo.

Despacio

Si un párrafo no hizo clic, léelo en voz alta. La computadora no se ofenderá. No siente nada. Ese es su superpoder y su maldición.

### 3.1 Una caja que obedece, tontamente

Una computadora es una caja. Dentro: motores hechos de arena —casi verdad: los chips son de silicio—. Fuera: botones, una pantalla, a veces una pegatina que dice «no eches café». Tú le dices qué hacer. Ella hace **exactamente eso**.

«Exactamente eso» es la trampa.

Dile a un humano «pon la tetera». La llenará, la encenderá, esperará, gritará «lista». Para una computadora hay que deletrearlo:

1.  Comprueba que la tetera existe. Si no existe, dilo y detente.
2.  Agarra la tetera.
3.  Si no hay agua, llénala.
4.  Si hay demasiada agua, vierte el exceso.
5.  Ponla en la base.
6.  Enciéndela.
7.  Espera a que hierva **o** a que pasen cinco minutos.
8.  Apágala.

Olvida el paso 1 y el programa intentará agarrar una tetera inexistente. La muerte térmica del universo puede esperar; arregla primero la protección. Olvida el paso 4 e inundarás la cocina. Olvida «apágala» y la resistencia se quemará, y el ingeniero de vuelo se volverá muy elocuente.

Esto no es una metáfora «para niños». Es el trabajo. Un programador es una persona que escribe listas así y luego se pregunta qué paso olvidó.

Ley de la estación

La computadora no adivina. No «más o menos entendió». O la instrucción está, o no está. No hay tercera opción, aunque lo pidieras con mucha educación.

En la estación MODULE se ve así. Escribes: «abre la esclusa». El hardware abre la esclusa. No preguntará «¿alguien lleva traje?», no a menos que lo hayas escrito. Por eso la mitad de los programas de la Tierra no son «haz la cosa», son «haz la cosa **y comprueba que no matemos a todo el mundo**».

La instrucción se llama **programa**. Palabra aterradora, objeto simple: texto —o casi texto— que la caja sabe ejecutar. Hasta que sepa cómo, es solo una carta para ti mismo.

Aún no escribimos programas. Primero miramos **dónde** viven y **quién** los cocina.

### 3.2 La cocina de la estación

Imagina la cocina de MODULE. No un centro de datos. Una cocina.

**El cocinero** es el procesador, la CPU. No guarda nada por mucho tiempo. **Hace**: pica, revuelve, cuenta, compara. Muy rápido, muy olvidadizo. Apartas la mirada y ya no recuerda cuánta sal. Por eso junto a él hay una encimera.

**La encimera** es la RAM. Aquello con lo que el cocinero trabaja **ahora mismo**. Cuchillos, un cuenco, una receta abierta, una cebolla a medio picar. Se apagan las luces de la estación: todo se barre de la encimera. La receta en la cabeza del cocinero también desaparece: la CPU no tiene «cabeza para mañana».

**La despensa** es el disco. Disco duro, SSD, «almacenamiento del portátil», una memoria USB: por ahora son una misma cosa, el lugar donde las cosas siguen estando después de que se apagan las luces. Frascos de grano, frascos de programas, frascos con tus fotos de vacaciones, que la estación no aprueba. Traer un frasco de la despensa es más lento que agarrar un cuenco de la encimera. Por eso el cocinero no corre a la despensa por cada cuchara.

**La receta** es el programa. Texto: qué hacer con la cebolla. La receta vive en la despensa —un archivo en disco—. Cuando «abres un programa», alguien copia la receta a la encimera y el cocinero empieza a trabajar con ella.

Despacio

Un archivo en disco es un frasco en la despensa. Un programa en ejecución es el guiso que se revuelve **ahora mismo** en la encimera. Son cosas distintas. Un frasco puede quedarse años. El guiso se enfría en el momento en que apagas el fogón.

Unos invitados más de la cocina, en breve, sin visita a la planta de la fábrica:

- **Pantalla y teclado**: una ventana a la cocina y la boca con la que le gritas al cocinero. El ratón es un dedo que toca dibujos.
- **La red**: un ascensor a otras cocinas. Más tarde. Habrá correo.
- **La tarjeta gráfica**: un cocinero aparte para las imágenes. Este libro casi nunca la necesita. Que fría sus propios fotogramas.
- **BIOS / firmware**: una nota en la puerta: «cómo encender el fogón cuando todo lo demás aún duerme». No lo toques hasta que la estación lo pida.

¿Por qué un juego se entrecorta y el Bloc de notas no? Hay un cocinero —vale, varias manos, pero no infinitas—. La encimera es pequeña. Si la receta es enorme, algunos frascos tienen que quedarse en la despensa e ir y venir cargados. El acarreo se ve: todo «piensa». No es que la computadora no te quiera. Es que la despensa está lejos y la encimera es pequeña.

Mala idea

«Tengo ocho gigabytes de RAM, así que puedo tener ocho gigabytes de pestañas». Puedes. El cocinero empezará a correr a la despensa constantemente. Eso se llama swap, y es triste. Cierra veinte chats. La estación te lo agradecerá.

Una mañana normal se ve así:

1.  Enciendes la caja.
2.  Del disco se levanta el sistema operativo, la receta maestra, que luego deja entrar a las demás.
3.  Tocas un icono.
4.  El sistema encuentra el archivo en la despensa, copia lo que necesita a la encimera y le dice a la CPU: «cocina».
5.  El cocinero cocina hasta que cierras la ventana o el guiso se desborda —error, caída, «no responde»—.

Un icono es un dibujo. Un dibujo no calcula nada. Calcula el archivo al que el dibujo **apunta**. A veces apunta al lugar equivocado. Entonces te enfadas con el dibujo. Enfádate con la ruta. Haremos rutas.

![Volvieron las luces. El guiso sin guardar, no. La RAM de trabajo es volátil; los archivos guardados normalmente sobreviven a un apagado.](assets/01-galley.jpg)

Volvieron las luces. El guiso sin guardar, no.
La RAM de trabajo es volátil; los archivos guardados normalmente sobreviven a un apagado.

### 3.3 Archivos, carpetas, una ruta y la cola con un punto

Un archivo es un frasco con nombre. Dentro: bytes. Tocaremos los bytes luego. Ahora mismo: un archivo **vive en alguna parte**. «Alguna parte» es un árbol de carpetas.

Una carpeta —catálogo, directorio, lo mismo en la vida diaria— es una caja que guarda frascos y otras cajas. En Mac la gente dice «carpeta»; en la terminal, `directory`. No temas los sinónimos. A los encargados de despensa les encantan tres palabras para un estante.

Una ruta es cómo caminas desde la entrada de la despensa hasta el frasco.

En Mac y en Linux —y en WSL, que es Linux con abrigo de Windows— una ruta se ve así:

``` text
/Users/vasya/dev/lisp-experiments/hello.lisp
```

Léela de izquierda a derecha, como un pasillo de la estación:

- `/`: la raíz, la escotilla principal.
- `Users`: el compartimento de la gente.
- `vasya`: tu cabina.
- `dev`: el banco de trabajo.
- `lisp-experiments`: la caja con paréntesis.
- `hello.lisp`: el frasco.

En Windows sin WSL, mismo significado, otra letra:

``` text
C:\\Users\\vasya\\dev\\lisp-experiments\\hello.lisp
```

`C:` es una unidad, como un almacén aparte. Las barras van **al revés**. Pega una ruta de Linux en el `cmd` nativo y se ofenderá. Por eso en este libro, en Windows, casi de inmediato entramos en WSL y escribimos rutas con `/` normales.

Mac, Windows, WSL

**Mac.** Terminal → ruta como `/Users/…`. En Finder puedes arrastrar una carpeta a la ventana de la terminal: pega la ruta. Perezoso y correcto.

**Windows + WSL2 (recomendado).** Dentro de Ubuntu tu casa es `/home/vasya/…`. La unidad `C:` aparece como `/mnt/c/Users/…`. Vive **en** `/home`, no en `/mnt/c`: si no, Linux y Windows pelearán por permisos y finales de línea como dos mecánicos por una llave.

**Windows sin WSL.** El Explorador de archivos muestra `C:\\Users\\…`. PowerShell entiende ambas clases de barra **a veces**. No tientes al destino: o WSL, o siempre barras invertidas y comillas alrededor de rutas con espacios.

Un espacio en el nombre de una carpeta es un villano mezquino. La ruta `my project` son dos palabras para la terminal: `my` y `project`. Las comillas te salvan: `\"my project\"`. Mejor aún: no pongas espacios en carpetas de estudio. `lisp-experiments` suena aburrido y nunca muerde.

Un nombre de archivo a menudo tiene cola: `.txt`, `.java`, `.lisp`, `.pdf`. Es la **extensión**. No es magia. No es un sello de calidad. Solo un pacto: «adivina por las últimas letras con qué abrir esto».

- `note.txt`: «esto es texto, ábrelo en un bloc de notas».
- `Hello.java`: «esto es texto, pero el compilador de Java cree que es su receta».
- `hello.lisp`: «esto es texto, SBCL estará contento».
- `photo.jpg`: «esto no es texto, no lo abras en un bloc de notas, obtendrás basura y lágrimas».
- `archive.zip`: «un manojo de archivos en un frasco, apretado».

Puedes renombrar `Hello.java` a `Hello.txt`. Los bytes de dentro **no cambiarán**. Solo cambia la etiqueta. Un bloc de notas lo abrirá y mostrará el mismo código. `javac` puede ofenderse: busca `.java`. El sistema operativo mira la cola cuando haces doble clic. Un programador mira **dentro**, una vez que ya está en la terminal.

Despacio

Una extensión es una etiqueta en el frasco. No el sabor del guiso. El guiso es el contenido. Puedes pegar una etiqueta mentirosa. Por eso existe un «archivo roto» con cola `.mp3`. Y al revés: una receta Java guardada como `.txt` sigue siendo una receta, solo que el fogón no la reconocerá por la ropa.

Los archivos ocultos en Mac y Linux empiezan con un punto: `.gitignore`, `.ssh`. Finder es tímido con ellos. La terminal los muestra si pides `ls -a`. Esto no es una policía secreta. Es «no ensucies la lista normal».

Dos frases que todo el mundo confunde:

- **File not found**: la ruta está mal: un error de tecleo, la carpeta equivocada, la unidad equivocada.
- **Permission denied**: el frasco está ahí, el encargado de la despensa no te deja tocarlo. Raro en tu propia carpeta de estudio. En las del sistema como `/usr`, `C:\\Windows`: por favor, no juegues al héroe.

### 3.4 Texto y «la computadora entiende»

Aquí va una sorpresa que te ahorra un año de vida.

Casi todo lo que escribirás en este libro es **texto**. Letras, paréntesis, puntos y coma. La misma clase de cosa que una carta a tu abuela, solo que la abuela no exige `public static void`.

`Hello.java` se abre en un bloc de notas. `hello.lisp` también. `README.md` también. Incluso `.json` y `.xml` y `.html`: texto. Puedes leer texto con los ojos. Puedes arruinar texto con un carácter de más.

Una computadora «entiende» el texto a diferencia de un humano. Un humano ve «energía 80» y adivina el reactor. Una computadora ve bytes, los convierte en números, los números en órdenes. Si la receta tiene un error de tecleo, no lo arreglará. Dirá «no entendí eso» o, peor, entendió **otra cosa**.

Despacio

Hay dos mundos.

Mundo 1: miras un archivo y lees palabras. Eso es para ti.

Mundo 2: algún programa —compilador, intérprete, navegador— **come** ese texto con reglas estrictas. Eso es para él.

«La computadora entendió» significa: el programa comedor masticó el texto y no se atragantó. No significa que el sentido sea bueno. Puedes masticar perfectamente la receta «abre la esclusa sin comprobación». La estación entenderá. La tripulación también, pero brevemente.

Los archivos binarios no son texto. Una imagen, música, un programa compilado `Hello.class`, un documento de Word `.docx` —finge; dentro es zip—. Ábrelo en un bloc de notas: un guiso de glifos. No arregles ese guiso a mano. Las imágenes tienen otras herramientas. `.class` pertenece a Java; dáselo a Java.

Entonces, ¿para qué IntelliJ y VS Code, si un bloc de notas puede con el texto? Porque un editor de código resalta paréntesis, se queja de los errores de tecleo, salta al error. Un bloc de notas es honesto, pero es como reparar un reactor con un destornillador de gafas. Puedes. Una vez. Luego consigue una llave de verdad.

Un pacto más: la **codificación**. Las letras en un archivo también son números. Habrá un compartimento para eso. Por ahora recuerda una cosa: si abriste un archivo y en vez de `naïve` ves `naÃ¯ve`, nadie hackeó la estación. Dos encargados de despensa solo están leyendo los mismos frascos con tablas distintas.

### 3.5 La ventana negra, o por qué todo el mundo necesita una terminal

Una terminal es un programa donde **tecleas órdenes como texto**, en vez de tocar iconos. El fondo negro —o gris oscuro— es una costumbre de los años setenta, cuando las pantallas eran verdes y el mobiliario era un cenicero. Puedes ponerlo blanco. La gente seguirá llamándola «la ventana negra».

¿Para qué, si tienes Finder y el Explorador de archivos?

Porque es más fácil decirle a un programa «ejecuta esta receta con estos frascos» que dibujar un botón para cada movimiento. `javac Hello.java` es una frase. En un menú sería: Archivo → Abrir → buscar quién sabe dónde → Compilar → si el elemento se llama distinto en esta versión → rendirse.

También porque un error en la terminal es **texto**. Texto que puedes copiar. Texto que puedes buscar. Una imagen de «una lámpara roja en el IDE» a veces esconde el mismo texto a tres clics de lado. Aprende a leer la ventana negra y el IDE se vuelve un ayudante, no un sacerdote.

Ley de la estación

Una orden también es un programa. `ls` es una recetita: «muestra qué hay en la caja». Lanzas programas todo el día, incluso cuando «no estás programando».

La idea principal de la terminal, sin la cual todo lo demás es un circo:

La ventana tiene una **carpeta actual**. Directorio actual. «Dónde estoy parado en la despensa». Las órdenes miran **aquí** por defecto. No «toda la computadora». Aquí.

Muestra dónde estás parado:

``` text
pwd
```

Print Working Directory. Imprime el directorio de trabajo. En Mac y en WSL es una orden sagrada. La respuesta se ve así:

``` text
/Users/vasya/dev
```

o

``` text
/home/vasya/dev
```

En PowerShell nativo `pwd` a menudo también funciona —es un alias—. Si de pronto no:

``` text
Get-Location
```

Muestra los frascos de la caja actual:

``` text
ls
```

List. Una lista. En Mac y en WSL, `ls` es nativo. En PowerShell `ls` a menudo también está —un alias de `Get-ChildItem`—. El antiguo `cmd` ama `dir`. Si `ls` no se encontró: `dir`. Mismo significado: qué hay **aquí**.

``` text
ls -la
```

En Linux/macOS: una lista detallada, incluidos los ocultos con punto. Columnas de permisos, tamaños, fechas. No las memorices hoy. Solo sabe que `-la` significa «muéstrame con honestidad».

Entra en otra caja:

``` text
cd lisp-experiments
```

Change Directory. Cambia el directorio. Ahora `pwd` es distinto, `ls` es distinto. Te **moviste**.

Un nivel arriba:

``` text
cd ..
```

Dos puntos: «la caja que contiene la caja actual». Como «salir al pasillo». Un punto `.` significa «aquí». Útil cuando una orden quiere una ruta: `./mvnw` significa «el archivo `mvnw` **en esta** carpeta».

A casa:

``` text
cd
```

o

``` text
cd ~
```

La virgulilla `~` es tu cabina: `/Users/vasya` o `/home/vasya`. No la raíz del disco. La cabina.

Una ruta absoluta, desde la escotilla principal:

``` text
cd /Users/vasya/dev/java-basics
```

Una relativa, desde donde estás parado. Si ya estás en `dev`:

``` text
cd java-basics
```

Ambas son correctas. Confundido: `pwd`, luego piensa.

Despacio

La mayoría de «no encuentra el archivo» es que estás parado en la carpeta equivocada. No «la computadora lo borró». No «Java se rompió». `pwd`, luego `ls`, luego pánico. En la estación llaman a este ritual «mirarse los pies».

Crea una caja:

``` text
mkdir java-basics
```

Un archivo vacío (Mac / WSL):

``` text
touch Hello.java
```

En PowerShell `touch` puede faltar. Entonces:

``` text
New-Item Hello.java
```

o abre un editor y guarda. Un archivo no tiene que nacer de una orden. La orden solo es más rápida.

Imprime el contenido de un archivo de texto:

``` text
cat Hello.java
```

En PowerShell a menudo `Get-Content Hello.java`, o `cat` como alias. Si sale un guiso de glifos, o no es texto, o es la codificación —ver abajo—.

Limpia la pantalla cuando la salida es un guiso:

``` text
clear
```

En PowerShell también `cls`. Las órdenes no se borran del historial, solo de tus ojos.

Historial: flecha arriba. Repite una orden sin teclearla. En Mac y en WSL, también Ctrl+R: buscar en el historial. Una droga. Luego no podrás vivir sin ella.

Interrumpe un programa colgado que inunda la pantalla:

Ctrl+C. No copiar —en una terminal, copiar suele ser Cmd+C / Ctrl+Shift+C, depende de la ventana—. Ctrl+C es «alto, cocinero, deja el cuchillo».

Salir de algunos programas: `exit`, o `(quit)` en SBCL, o Ctrl+D —fin de la entrada—. Si nada ayuda, cierra la ventana. Fuerza bruta. Funciona.

Mala idea

No pegues de internet órdenes que empiezan con `rm -rf /` o `del /s /q C:\\`. Eso es «sacar toda la despensa por la esclusa». Este manual no te da esas. Si alguien te las dio, no es un mentor: es un bromista o algo peor.

### 3.6 Tres ventanas negras: Mac, PowerShell y Ubuntu en WSL

Misma idea: carpeta actual, órdenes, texto. Mobiliario distinto.

**Terminal en Mac.** La aplicación Terminal. Dentro, normalmente zsh —antes era bash, no importa para nosotros—. Copia aquí las órdenes de este libro casi sin traducción. Homebrew pone programas en lugares que esta terminal puede ver.

**PowerShell en Windows.** Azul o negra. Puede mucho. Algunos nombres de Linux están falsificados con alias (`ls`, `pwd`, `cat`). Algunos no (`sbcl` aparece solo si lo instalas). Rutas con espacios y `C:\\`. Se puede vivir. Mucho dolor de manual vive justo aquí: el autor escribió para Mac, tú tienes PowerShell, una barra está mal y piensas que eres tonto. No eres tonto. El dialecto es distinto.

**cmd.exe.** Más antiguo aún. `dir`, `cd`, barras invertidas. Si puedes no abrirlo, no lo abras.

**WSL2 + Ubuntu.** Esto es lo que recomiendo si tienes Windows. Un subsistema: Linux **dentro** de Windows, sin segunda máquina y sin pelea eterna con las barras. La ventana se parece a una terminal de Ubuntu. `ls`, `pwd`, `apt`, `sbcl`, `javac`: como el manual, como un servidor, como tu vecino con Mac —casi—.

Mac, Windows, WSL

**Cómo encender WSL2, versión corta.** En Windows 11 o Windows 10 versión 2004 o más nueva, abre PowerShell como administrador y ejecuta `wsl --install`. Reinicia cuando lo pida y luego abre Ubuntu. La primera ventana pide un nombre de usuario y contraseña de Linux. En PowerShell, `wsl -l -v` debería mostrar la versión `2` para Ubuntu. Si muestra `1`, sigue las instrucciones de actualización de WSL de Microsoft. La contraseña en `sudo` no imprime asteriscos: teclea a ciegas.

Luego:

``` text
sudo apt update && sudo apt upgrade -y
```

Después de eso, casi cada orden del libro va **en esta ventana**. No PowerShell. No cmd.

Pon los archivos de estudio en `/home/<you>/dev/…`. IntelliJ en Windows puede abrir `\\\\wsl$\\Ubuntu\\home\\<you>\\dev\\…`. Docker Desktop en Windows pedirá WSL2 él mismo: di que sí.

**Mac.** No necesitas WSL. Ya tienes Unix. Instala Homebrew y respira.

¿Por qué no «dos sistemas a partes iguales»? Porque googlearás errores. La mayoría de las respuestas son para órdenes de Linux. Spring, Docker, el servidor en el trabajo: Linux. Puedes aprender PowerShell. Primero, mejor aprende el dialecto que habla la profesión.

Ley de la estación

En Windows: WSL2. Órdenes del libro: en Ubuntu. Si algo «no se reconoce como orden» en PowerShell, pregúntate: ¿es esta la ventana correcta? A menudo no.

Una confusión más: **dónde está realmente el archivo**.

Descargaste `Hello.java` con un navegador de Windows en `Downloads`. En WSL eso es `/mnt/c/Users/vasya/Downloads/Hello.java`. Puedes ejecutarlo desde ahí. Mejor cópialo a `/home/vasya/dev/java-basics/`, para no estar armando recetas desde el almacén ajeno por un agujero en la pared.

Finales de línea: a Windows le gusta `\\r\\n` —dos caracteres: retorno de carro y nueva línea—. A Linux y Mac, `\\n`. Git a veces escribe `LF will be replaced by CRLF`. Para estudiar Java/Lisp esto casi nunca es la muerte. Si un script «no corre» e imprime un raro `^M`, es eso, la herencia del Bloc de notas. En WSL: `file your.sh` a veces da una pista. Aprenderás luego. Hoy solo sabe que **el texto no siempre es el mismo texto**.

### 3.7 Programa, proceso, «está corriendo»

El archivo `Hello.java` no es un programa en ejecución. Es una receta en la despensa.

`Hello.class` tampoco es guiso. Es una receta traducida a un lenguaje más cómodo para el fogón de Java. Sigue siendo un frasco.

Cuando tecleas `java Hello` o pulsas la flecha verde, el sistema operativo:

1.  Encuentra el archivo correcto.
2.  Asigna un trozo de encimera —memoria—.
3.  Le da al cocinero —CPU— un trabajo.
4.  Cuelga una etiqueta en ese trabajo: un **proceso**.

Un proceso es **una receta que se cocina ahora mismo**, más cuencos —memoria—, más un número en la cola.

El mismo archivo puede lanzarse dos veces: obtendrás dos procesos. Dos blocs de notas. Dos `java Hello`. No comparten cuencos a menos que lo hayan acordado. Cierra una ventana: la otra vive.

«El programa se colgó» significa: el proceso sigue en la lista, pero no responde «¿cómo va el guiso?». A veces está calculando —una receta pesada—. A veces espera la red. A veces te espera a ti, y no puedes ver **qué** espera. A veces está muerto, pero la etiqueta sigue colgando.

«No responde» en un menú de Windows / Mac es una traducción educada de «toqué, no hay nadie en casa». Puedes esperar. Puedes forzar la salida. Forzar la salida es apagar el fogón. El guiso en la encimera desaparece. El frasco en la despensa se queda.

Despacio

Salir de un programa ≠ borrar un programa.

Cierra la ventana: deja de cocinar. El archivo en disco sigue ahí.

Borra el archivo: tira el frasco. Un proceso en ejecución **puede seguir vivo** —la receta ya está en la encimera—. Rara vez importa en el primer mes. Luego de pronto importa, cuando «lo borré y sigue imprimiendo».

De dónde salen varios procesos Java: el propio IDEA, tu propio programa, quizá también Maven. Es normal. No es «un virus». El Administrador de tareas / Monitor de actividad mostrará nombres. El nombre `java` estará mucho. No mates todo en fila: puedes dispararle al IDE.

Un programa puede ser un **servidor**: el proceso vive y escucha. Un navegador toca a su puerta. Cierra la terminal donde corría el servidor: el servidor a menudo muere. Por eso palabras como Docker aparecen luego. Hoy basta: si el cursor parpadea en la ventana después de una orden, el programa puede estar **esperando**. No abras una segunda copia hasta saber si la primera está viva.

Cómo ver qué lanzaste en esta terminal: te escribe líneas. Cuando escribe de nuevo un prompt (`$`, `%`, `*`, `PS C:\\…`), esa orden **terminó**. Si no escribe y no devuelve prompt, sigue trabajando o espera entrada.

SBCL: el prompt es `*`. Estás dentro del proceso `sbcl`. `(quit)`: el proceso muere, estás de vuelta en una terminal normal.

### 3.8 Compilador e intérprete: un guiso, dos fogones

Hay una receta «di la energía». Aquí está en dos lenguajes, pequeña a propósito.

Lisp:

``` text
(print (+ 40 40))
```


Java:

``` text
public class Energy {
    public static void main(String[] args) {
        System.out.println(40 + 40);
    }
}
```

Ambos deberían imprimir `80`. Mismo significado. Ritual distinto.

Un **intérprete** lee una receta y la ejecuta directamente. Un REPL es la conversación alrededor de la evaluación; no exige un intérprete. SBCL normalmente compila las formas entre bastidores, incluso aquí. Aun así obtienes una respuesta de inmediato, sin una orden de compilación aparte. Arranca `sbcl`, ve `*`, teclea:

``` text
(+ 40 40)
```

Enter. `80`. Sin «traducir el archivo» aparte. El cocinero mira los paréntesis **ahora mismo**.

Qué acaba de pasar

Escribiste una expresión. SBCL la leyó. La evaluó. Imprimió el resultado. Espera de nuevo. Read, Eval, Print, Loop. Eso es un REPL. No un templo. Una calculadora a la que puedes explicarle la estación.

Puedes poner lo mismo en un archivo `energy.lisp`:

``` text
(print (+ 40 40))
```

y decir:

``` text
sbcl --script energy.lisp
```

Sigue sin haber un archivo de «compilación» aparte en disco que ejecutes luego. Leyeron el script y lo hicieron.

Un **compilador** primero traduce la receta a otra forma, cómoda para la máquina —o para un fogón como la JVM—, y **luego** ejecutas la traducción.

``` text
javac Energy.java
```

Apareció `Energy.class`. Eso no es texto para ti. Es bytecode para la máquina Java. Luego:

``` text
java Energy
```

`80`. Si hay un error de tecleo en el `.java`, `javac` se queja **ahora**, y el `.class` o no nace o se queda el viejo. Un `.class` viejo es una maldad aparte: arreglaste la fuente, olvidaste compilar, estás ejecutando el guiso de ayer. Por eso la flecha verde en IDEA hace ambos pasos. En la terminal, recuerda que son dos.

Despacio

Un compilador es un traductor que trabaja **antes** de la cena. Atrapará un error de gramática en la orilla.

Un intérprete es un traductor en la mesa. Dices una frase: comen al instante. Un error en la línea tres lo verás cuando llegues ahí.

Java le parece «más estricto» a un principiante, Lisp «más vivo». En el trabajo aparecen ambas clases. Incluso Java luego interpreta su bytecode, en cierto sentido. No te aferres a una clasificación pura. Aférrate al ritual: **¿necesito javac primero?**

La misma idea «suma 40 y 40»:

| **Paso** | **Lisp, SBCL** | **Java** |
|-------------------------|------------------------------------|-------------------------------------------|
| Receta | paréntesis en el REPL o `.lisp` | `Energy.java`, una clase, `main` |
| Traducir por adelantado | no se exige | `javac` → `.class` |
| Ejecutar | Enter en el REPL o `--script` | `java Energy` |
| Error de tecleo | error justo en esa frase | a menudo ya en `javac` |
| Repetir | teclea o pega la forma otra vez | arreglaste el archivo → `javac` y `java` otra vez |

¿Por qué Java es tan palabrero con `public class` y `main`? Porque el fogón es grande y ama los formularios. ¿Por qué Lisp puede ser una línea? Porque el REPL ya sabe que quieres «calcula esto». Eso no significa que Lisp sea un juguete. Significa que la rampa de entrada es más baja. Hay más empleos Java, eso sí. Por eso el libro tiene ambos.

Un IDE esconde la compilación. Es cómodo. Una vez por semana, ejecuta desde la terminal para no olvidar **qué** esconden. Si no, el botón Run se vuelve magia otra vez, y acabamos de desarmar la magia.

Mala idea

No confundas un archivo y un proceso y también el compilador. `javac` es un programa aparte. Trabajó y murió. Luego `java` es otro programa, otro proceso. Dos fogones en una cocina, una cola.

### 3.9 Bits y bytes sin soldador

A una computadora le gustan dos estados: corriente / sin corriente, hoyo / bulto, sí / no. Cómodo llamarlos 0 y 1. Una respuesta así es un **bit**.

Un bit es demasiado pequeño, como una migaja de sal. Los empaquetan de ocho en ocho: un **byte**. Un byte puede distinguir 256 variantes —de 0 a 255—. Eso basta para una letra latina, un pedacito de imagen, un «qué orden».

Después, solo etiquetas, para no tener que decir «un millón de millones»:

- kilobyte (KB): unos mil bytes —a veces 1024; los encargados de despensa discuten, ahora mismo no te importa—.
- megabyte (MB): alrededor de un millón.
- gigabyte (GB): alrededor de mil millones. Una película, un juego, RAM.
- terabyte (TB): un disco que dice «venga, ya basta».

Despacio

El número `80` en un programa no siempre es un byte «ochenta». Para un humano, 80 son dos dígitos en papel. Para una máquina hay cajas distintas: un entero pequeño, un entero grande, un fraccionario. Java escribe `int`, `double`: esos son tamaños de caja. Aún no elijas caja como un sumiller. Sabe esto: **un número también necesita espacio en la encimera**.

El texto `naïve` son varios bytes en fila. Una imagen son muchos bytes: el color de cada punto. Una canción, aún más, si no comprimes. La compresión sin pérdida, como el ZIP normal, guarda patrones de forma más compacta y restaura cada byte original. JPEG y MP3 normalmente cambian algo de detalle de imagen o sonido por un archivo más pequeño. A veces notas el intercambio: artefactos.

Un disco «lleno» significa: a la despensa se le acabaron los estantes para bytes. RAM «acabada»: no hay sitio en la encimera para el guiso. Son estantes distintos. Un disco de 512 GB no cura la escasez de 8 GB de RAM. Puedes instalar una despensa enorme y seguir tropezando con la encimera.

¿Para qué necesita esto un programador en el primer mes? Para no creer en tamaños mágicos. Para entender: un archivo `.class` también son bytes. Para que «sin memoria» no suene como una maldición, suene como «la encimera está abarrotada». Para que «archivo corrupto» signifique: los bytes no están en el orden que el comedor esperaba.

Hoy no convertiremos números a binario en columna. Es un deporte encantador. En un empleo júnior casi nunca lo piden. Sí pedirán por qué pusiste una imagen de cien megabytes en git. Respuesta: los bytes pesan, un repositorio no es una despensa para películas.

### 3.10 Las letras son números. UTF-8. Glifos basura

El teclado miente. Piensas que la letra `é` vuela al archivo. Lo que vuela al disco es un **número** que, según una tabla, significa `é`.

La tabla es una codificación. Un pacto: qué número es qué letra.

Antes había muchos pactos, como dialectos en una estación tras un siglo de aislamiento:

- ASCII: letras latinas, dígitos, signos. Basta para `Hello`, no basta para `naïve`, y definitivamente no para la vieja plantilla del casco `МОДУЛЬ`.
- Windows-1252, Latin-1 y un zoológico de tablas de un byte para otros alfabetos —Windows-1251, KOI8-R, CP866 para el ruso: heroicas, incompatibles entre sí—.
- UTF-8: el mundo actual. Casi cada letra de la Tierra, emoji y signos que no deberías usar en un nombre de variable.

UTF-8: una letra latina a menudo ocupa 1 byte, `é` o una letra rusa ocupa 2, algunos ideogramas y emoji ocupan más. No necesitas recordar eso. Necesitas recordar: **un archivo sin pegatina «soy UTF-8» puede leerse con otra tabla**.

Mojibake, glifos basura: cuando los bytes se escribieron con una tabla y se leyeron con otra. `naïve` en UTF-8, abierto como Latin-1, se convierte en infierno. El infierno parece erudito: `naÃ¯ve`. O `����`. O la vieja plantilla `МОДУЛЬ` convirtiéndose en `ÐœÐžÐ”Ð£Ð›Ð¬`.

Despacio

Mojibake no es «el archivo murió». Los bytes a menudo están intactos. El **traductor** está roto. Primero haz una copia del archivo original sin guardar el texto garabateado encima. Reabre el original con su codificación real —UTF-8 en nuestro ejemplo; en VS Code, Reopen with Encoding—. Comprueba que las letras se leen. Solo entonces, si hace falta, guarda una copia correctamente decodificada como UTF-8. No reescribas ni guardes la basura «tal cual»: pondrás bytes **nuevos** encima del viejo enredo.

Reglas prácticas para el primer año:

- En IDEA / VS Code mira la esquina: debería decir UTF-8. Si no, ponlo.
- Archivos del manual, `.java`, `.lisp`, README: UTF-8.
- No copies código de Word ni de un PDF «inteligente» donde las comillas son elegantes y rizadas en vez de rectas `\"`. El compilador no cuenta las comillas rizadas como comillas. Para él son solo manchas bonitas.
- Los nombres de archivo con letras no inglesas **pueden** funcionar. También pueden fallar en herramientas viejas. Archivos de estudio `Hello.java`, `module.lisp`: latín, menos sorpresas. Cadenas **dentro** del archivo: cualesquiera, UTF-8.

La ventana de la terminal también tiene una codificación. Rara vez muerde en Mac. En el viejo `cmd` mordía a menudo. Un voto más por WSL.

A Java le gusta escribir `\\u00e9` en vez de una letra: es «el número de la letra en el catálogo Unicode». Unicode es un gran catálogo de caracteres. UTF-8 es una manera de empaquetar el número en bytes. Puedes vivir sin aprobar este examen. Solo no pegues en el código un carácter que no puedas ver: un espacio de no separación de la web parece un espacio y lo rompe todo. Si cadenas «idénticas» no son iguales, sospecha de lo invisible.

Mala idea

Guardar un archivo «como ANSI» desde el Bloc de notas de Windows: un regalo para tu yo futuro, con granada. El Bloc de notas aprendió UTF-8, pero los elementos del menú aún pueden traicionarte. Vigila **con qué** guardas.

### 3.11 La red: dos cocinas y el correo

Mientras la computadora está sola: una cocina. La red es un pasillo entre cocinas.

Tu máquina. Su máquina —un sitio, un servidor, el teléfono de un amigo—. Entre ellas, no «un tubo de agua», sino un pacto para enviar **paquetes**. Un paquete es un sobre: adónde, desde dónde, un trozo de datos, un número «soy la parte 4 de 10».

Abres un navegador, tecleas una dirección. Versión de dibujos animados, sin diploma de telecomunicaciones:

1.  El navegador pregunta: «¿quién es `example.com`?» —como «¿en qué cabina vive Vasya?»—. Responde DNS, una libreta de nombres. Nombre → número.
2.  El número es una IP. La dirección del apartamento, no el apellido.
3.  Un apartamento tiene muchas puertas. Una puerta es un **puerto**. 80 y 443: «los navegadores tocan aquí para sitios web». 5432: a menudo Postgres. 8080: tu servidor de estudio, cuando llegues ahí.
4.  Los sobres corren por el pasillo. Pueden perderse. El protocolo —TCP, el que está bajo la web— puede pedir otra vez: «el cuarto sobre no llegó».
5.  El servidor lee la carta —«dame la página principal»—, pone la respuesta en sobres de vuelta.
6.  El navegador arma los sobres en una página.

Despacio

`localhost` es «esta misma cocina». No internet. La dirección de ti mismo. Cuando aprendas a levantar un servidor en casa, el navegador irá a `http://localhost:8080` como al fogón vecino de la misma cocina. Nada de magia en la nube. Un proceso escucha en la puerta 8080, otro proceso —el navegador— toca esa puerta.

Se cayó el Wi-Fi: los sobres dejaron de moverse. Un programa que esperaba una respuesta puede colgarse. Eso no siempre es un error en tu `if`. A veces la carta simplemente no llegó.

HTTP es el lenguaje de las cartas para la web: `GET /tasks` significa «dame la lista de tareas», `POST` significa «acepta una nueva». JSON a menudo es el **cuerpo** de la carta, texto como `{\"energy\":80}`. Los detalles llevarán meses. Ahora mismo el cuadro: no «el sitio vive en el navegador». El sitio vive en la máquina de alguien. El navegador es una ventana por la que lees frascos ajenos.

Un cortafuegos es un portero exigente en las puertas de los puertos. A veces tu servidor está vivo y el portero no deja entrar a nadie. A veces antivirus. A veces una red corporativa. El mensaje `connection refused` es «la puerta está cerrada, o no hay nadie». `timed out` es «ni siquiera sé si hay puerta, los sobres desaparecieron en el pasillo».

Hoy no configuramos un router. Solo matamos el mito de que internet es una nube sin direcciones. Hay direcciones. Hay puertas. Las cartas a veces se pierden. Los programas que salen a la red tienen que pensar: «¿y si no respondieron?».

Ley de la estación

La computadora ajena no es tu despensa. Pides por carta. Pueden negarse. Pueden mentir. Pueden no responder. Eso no es un insulto. Es una red.

### 3.12 Los errores son un regalo

Un principiante ve un error y oye: «no sirvo». Un programador ve un error y oye: «aquí está la línea».

Un compilador, un intérprete, un sistema operativo: criaturas sin tacto y sin pereza. No insinúan. Escriben **qué está mal**, a menudo incluso **dónde**. Para errores del compilador, empieza por el primero: los errores posteriores pueden ser su cola. Para una excepción en ejecución, sigue la cadena de causas —`Caused by` en Java— y encuentra la causa relevante junto con una línea de tu propio código. La primera línea no siempre identifica quién tiró del sensor.

Regalos de muestra:

- `No such file or directory`: la ruta. `pwd`. `ls`. No «Java murió».
- `command not found` / «no se reconoce como orden»: el programa no está instalado, o la ventana es la equivocada, o `PATH` no sabe qué caja guarda el frasco con la orden. `PATH` es una lista de pasillos donde el sistema busca programas. Instalas un JDK, olvidas PATH: `javac` «desapareció». No desapareció. No están buscando donde estás parado.
- `cannot find symbol` en Java: un error de tecleo en un nombre, o olvidaste un import, o el archivo equivocado.
- Lisp `unmatched close parenthesis`: un paréntesis de más. Un regalo. Honesto. Cuéntalos.
- `Connection refused`: nadie escucha en la puerta. El servidor no corre, o el puerto es otro.

Despacio

Un error no es una nota. Es un sensor en la estación. El sensor suena porque el aire se está acabando, no porque seas mala persona. Apaga el sensor —`catch` a todo, ignora errores en el IDE—: morirás en silencio en tu cabina. Lee el sensor.

Qué hacer con las manos es siempre lo mismo:

1.  Lee **entero** el primer error del compilador; para una excepción, lee su mensaje y cadena de causas. No solo «la primera palabra del error».
2.  Mira el número de línea en **tu** archivo.
3.  Si es una ruta: `pwd` y `ls`.
4.  Si la orden no se encontró: o la ventana, o la instalación, o PATH.
5.  Luego busca en internet. Copia el error **sin** tu nombre de usuario y sin la ruta única a tu cabina. Si no, solo encontrarás tus propias huellas.

No es vergonzoso «recibir un error». Es vergonzoso cerrar los ojos y tocar hasta que desaparezca solo. En el trabajo no desaparece solo. En MODULE menos: el vacío es paciente, el aire no.

Ley de la estación

Lo rompiste: bien. Significa que no estabas mirando un video, estabas tocando la estación. Arréglalo desde el texto del error, no desde tu ánimo. El ánimo miente más a menudo que el compilador.

### 3.13 Un turno en la terminal, despacio y en voz alta

Hagamos el mismo paseo como si ya estuvieras en el escritorio. Aún no instales Java. Solo pies en la despensa.

Abriste una ventana. En Mac, el lado izquierdo a menudo tiene el nombre de la máquina y `~`. En Ubuntu dentro de WSL: `vasya@pc:~$`. La virgulilla es que estás en casa. El signo `$` o `%` es «puedes teclear una orden». No es dinero.

``` text
pwd
```

Léelo en voz alta. `/Users/vasya` o `/home/vasya`. Esa es la cabina.

``` text
ls
```

Verás `Desktop`, `Documents`, `Downloads` —o los nombres locales si el sistema los nombró así—. En Mac, Finder y `ls` son una despensa, distinta vista. Borra en Finder: también desaparece en `ls`. No dos mundos. Dos ventanas.

Crea un banco de trabajo:

Crea un banco de trabajo:

``` text
mkdir dev
cd dev
mkdir module-cabin
cd module-cabin
pwd
```

Ahora la ruta debería terminar en `module-cabin`. Si no, o lo creaste en otro sitio, o `cd` no funcionó —error de tecleo en el nombre—. `mkdir` calla cuando tiene éxito. El silencio en una terminal a menudo significa «vale». Grosero y familiar.

Un archivo con texto, Mac / WSL:

``` text
echo "station MODULE" > note.txt
cat note.txt
ls
```

`>` significa «pon la salida en un archivo, borra lo viejo». Si el archivo ya existía, el contenido viejo muere. Dos flechas `>>`: añadir al final. Para una nota de estudio basta un editor. `echo` es para que no tengas que salir.

Mac, Windows, WSL

**PowerShell.** `echo` existe. La redirección `>` también existe. La codificación del archivo a veces puede ser UTF-16, una sorpresa para todo lo que no sea ASCII aburrido. Un voto más para que los archivos de estudio nazcan en WSL o en un editor de verdad puesto en UTF-8.

Vuelve al azar:

``` text
cd ..
pwd
ls
```

Deberías ver `module-cabin` como carpeta, no estar viviendo dentro de ella. Dos puntos: el baile más común de la primera semana. Te pasaste: `pwd`. No es vergonzoso.

### 3.14 Palabras después de la orden: argumentos y opciones

`ls` es un programa. `ls -la` es el mismo programa, le pasaste una nota `-la`. La nota es un **argumento**. Los menos al frente a menudo se llaman **opciones**: «enciende este modo».

``` text
ls module-cabin
```

Un argumento sin menos normalmente es **a qué** aplicarlo: muestra esta carpeta, no la actual. La actual no cambia. `ls x`: mira en la caja x. `cd x`: entra en la caja x. Verbos distintos.

`java Energy`: programa `java`, argumento `Energy` —un nombre de clase, no un archivo `.class` en el argumento—. `javac Energy.java`: al revés, aquí sí es un archivo. Todo el mundo los confunde. Tú también. Luego dejarás de hacerlo.

Tab: completado de nombres. Empiezas `cd mod`, pulsas Tab, la terminal termina `module-cabin` si hay uno solo. Si hay varios, pita pidiendo otra letra o muestra una lista. Esto no es inteligencia. Es la lista de archivos que ya están en la carpeta. Acostúmbrate. Sin Tab, la vida es más larga en errores de tecleo.

Ley de la estación

Una orden es un nombre de programa, luego un espacio, luego sus argumentos. Como Lisp, solo que la costumbre pone los paréntesis, no tú. Un error de tecleo en un argumento ya es otro error, no «orden no encontrada».

### 3.15 Quién manda en la cocina: el sistema operativo

macOS, Windows, Linux —Ubuntu en WSL— no son «computadoras distintas». El hardware se parece: CPU, RAM, disco. Lo distinto es la **receta maestra** que deja entrar a las demás: quién dibuja ventanas, quién lee el teclado, quién decide si puedes tocar un archivo.

Puedes pensar en un sistema operativo como el jefe de cocina del turno. No le gritas tú mismo a la CPU. Le pides al jefe: «arranca esta receta». El jefe le da al cocinero tiempo, un trozo de encimera, el derecho a leer un frasco. Sin jefe, cada programa pelearía por un cuenco. Eso pasó. Se llamaba mal.

Despacio

Un icono en el escritorio no es un programa. Es un dibujo y un puntero: «jefe, arranca este archivo». La terminal hace lo mismo, solo que tú dices el nombre. Mismo jefe.

Entonces, ¿por qué «la orden de Mac no funciona en Windows»? Porque los jefes repartieron nombres de cajas y cocineros de personal de forma distinta. `ls` vive con un jefe Unix. Un jefe Windows vivió mucho tiempo con `dir`. WSL es un **segundo jefe en la misma caja**. Por eso las órdenes del manual se pegan ahí.

«Instalar un programa» significa: poner archivos en la despensa y decirle al jefe dónde mirar —a menudo, añadir un pasillo a PATH—. Un icono en el menú es un extra. Desinstalar: quitar los archivos. A veces quedan algunos frascos viejos. Eso es «basura tras desinstalar», no un fantasma.

### 3.16 PATH, otra vez, porque todo el mundo tropieza con él

Tecleas `javac`. El jefe no hace telepatía. Mira una lista de carpetas: PATH. En cada una: ¿hay un archivo llamado `javac`? Lo encontró: lo lanzó. No lo encontró: `command not found`.

Mira la lista (Mac / WSL):

``` text
echo $PATH
```

Un guiso de pasillos, separados por dos puntos. No lo memorices. Sabe esto: **la búsqueda va de izquierda a derecha**. Dos `java` en carpetas distintas: gana aquel cuyo pasillo viene primero. De ahí «Java viejo en la terminal, Java nuevo en IDEA».

``` text
which javac
```

—en Mac/Linux—: qué frasco tomará. Vacío: no tomará ninguno. En PowerShell, un gesto cercano: `Get-Command javac`.

Mala idea

No pegues del chat «pon esta hoja de veinte líneas en PATH» si no entiendes **qué carpeta** estás añadiendo. Un PATH equivocado rompe órdenes que ya funcionaban. Primero: cierra y reabre la terminal después del instalador. A menudo eso basta.

### 3.17 Stdin, stdout, una tubería en el dedo

Un programa, cuando lo lanzaste desde una terminal, tiene tres tuberías:

- **stdin**: por aquí fluye lo que tecleas. `Scanner` lo lee.
- **stdout**: por aquí escribe la salida «normal». `System.out`, `format t`.
- **stderr**: por aquí escribe errores. A menudo también en pantalla, pero es una tubería **distinta**. Por eso puedes guardar la salida en un archivo y seguir viendo los errores.

``` text
cat note.txt
```

`cat` lee un archivo y lo empuja a stdout. La pantalla atrapó stdout: ves el texto. Puedes atraparlo con un archivo: `cat note.txt > copy.txt`. Una tubería entre programas es `|`:

``` text
ls | cat
```

Significado para tu dedo: la salida del izquierdo se volvió la entrada del derecho. En el trabajo la gente vive de esto. Hoy basta ver el palito. No construyas una tubería de diez órdenes «como un adulto». Primero aprende dónde estás parado.

Despacio

Cuando un programa «espera y no escribe nada», a menudo espera en stdin: que teclees algo. No un segundo lanzamiento. Teclea. O Ctrl+C, si no entendiste **qué** espera.

### 3.18 Una letra como número, otra vez, con los dedos

Toma la `A` latina. En ASCII es el número 65. La `a` pequeña es 97. El espacio es 32. La computadora no guarda «una A bonita». Guarda 65, y la fuente en pantalla dibuja una letra. Cambia la fuente: el número es el mismo.

La letra `é` en Unicode es otro número —si realmente lo necesitas: 233—. UTF-8 empaqueta ese número en **dos** bytes. La `e` latina es uno. Por eso un archivo con la palabra `naïve` pesa más que un archivo con `naive`. No es un error. Aritmética. La vieja plantilla del casco `МОДУЛЬ` pesa aún más que `MODULE`. Misma razón.

Compara en tu cabeza: «el archivo pesa 12 bytes» y «hay 6 letras». Si es UTF-8 y las letras son elegantes, cuadra. Si alguien lo abrió como tabla de un byte, puede haber «más letras» o basura: cortan dos bytes UTF-8 como dos letras **distintas** de la tabla vieja. Eso es mojibake en la cocina, sin necesidad de teoría de la información.

Un espacio y un «espacio invisible» de un sitio web son números distintos. A la vista son iguales. Para `equals` no. Cuando «lo copié exactamente» y Java no está de acuerdo, sospecha de los números, no del destino.

### 3.19 Una URL: la dirección del sobre

Lo que pegas en un navegador también es texto. No magia de botones.

``` text
https://httpbin.org/get?foo=1
```

Trozos:

- `https`: el **esquema**: cómo hablar. `https` es HTTP más un cifrado. `http` es sin él. Para estudiar basta: «las letras antes de los dos puntos son la regla del correo».
- `httpbin.org`: el anfitrión. El nombre de la cocina. DNS lo convertirá en una IP.
- `/get`: una ruta de recurso interpretada por el servidor. Puede seleccionar un manejador de programa o un archivo; no necesita ser una carpeta en disco, y no es tu `/Users`.
- `?foo=1`: la cola de consulta. Pequeños pares `name=value`. A veces ahí se meten sesiones —y fugas—. No pongas contraseñas aquí.

`http://localhost:8080/tasks`: esquema http, anfitrión localhost —esta caja—, puerta 8080, ruta `/tasks`. Cuando llegues a un servidor, esta cadena dejará de ser un hechizo. Ahora mismo basta poder cortarla.

Un navegador esconderá el cuerpo de la respuesta y **dibujará**. `curl` y el HttpClient de Java muestran el cuerpo tal cual: HTML o JSON como texto. Por eso «bonito en el navegador, un guiso de etiquetas en curl» no está roto. El guiso de etiquetas **es** la página, hasta que alguien la dibuja.

### 3.20 Más regalos que parecen insultos

`Permission denied`: el frasco está ahí, el jefe no lo permite. Raro en tu propio `dev`. En `/usr/bin`: por favor. No hagas `sudo` ante cada estornudo. `sudo` es «soy el jefe por cinco segundos». Un error bajo sudo es un error ruidoso.

`Address already in use`: la puerta del puerto está ocupada. Un servidor viejo está vivo. Encuentra el proceso, ciérralo o cambia el puerto. No reinstales la computadora «por si acaso» como paso uno. Puedes, claro. Es como arreglar una grieta reconstruyendo la estación.

`Segmentation fault` / «la aplicación se cerró inesperadamente»: el proceso murió más groseramente que una excepción Java. Raro en Java de estudio. Si SBCL murió en recursión, más a menudo verás texto sobre una pila. También un regalo.

Una franja roja en IDEA sin texto: haz clic en la pestaña o en el panel Run de abajo. La misma pila vive ahí que en la terminal. El IDE no es en vez del error. El IDE es un marco alrededor del error.

### 3.21 Qué hacer hoy con todo esto

Aún no instales diez lenguajes. Instala un hábito:

1.  Abre una terminal —Mac: Terminal; Windows: Ubuntu en WSL si lo tienes, si no al menos PowerShell y un plan para encender WSL—.
2.  `pwd`. Mira dónde estás parado.
3.  `ls`. Mira qué ves.
4.  `cd` a alguna carpeta que reconozcas con los ojos —Documentos, `dev`, casa—.
5.  `pwd` y `ls` otra vez. Acabas de conducir una computadora **con texto**. Esa es la entrada a la profesión, sin romance.

Lo siguiente en el libro: el taller: SBCL, JDK, Git. Ahí recetas. Aquí fue la cocina. Sin cocina, una receta es poesía.

Si algo de este capítulo aún es niebla, es normal. La niebla se levanta cuando hayas hecho `cd` cien veces. Cien no es exageración. En una semana los dedos lo harán solos.

### 3.22 Miedos que no hace falta llevar al taller

«Romperé la computadora con una orden». `ls`, `cd`, `pwd`, `mkdir`, `echo` de estudio no rompen nada. `rm -rf` con la raíz sí, y el hábito de vivir bajo `sudo`. No vamos ahí. Si tienes miedo, trabaja en `dev/module-cabin`, no en carpetas del sistema.

«La terminal es para hackers». La terminal es para gente demasiado perezosa para dibujar un botón por cada receta. Media profesión es texto. El fondo negro es maquillaje.

«Tengo que entender el procesador hasta el byte». No. Tienes que distinguir la encimera de la despensa y un archivo de un proceso. Los bytes del procesador pueden esperar hasta que te conviertas en la persona extraña a la que le gusta eso.

«Windows significa que este manual no es para mí». Significa: WSL2. Después de eso el manual es para ti. PowerShell es una escotilla de repuesto, no la principal.

«El archivo desapareció». Normalmente: otra carpeta, otra unidad, otro jefe —Windows contra WSL—. `pwd`. Busca por nombre en Finder / Explorador de archivos. Rara vez: realmente lo borraste. Existe la Papelera. En disco, no en RAM.

«La codificación es para lingüistas». La codificación es por qué `naïve` de pronto se volvió `naÃ¯ve`. Una tarde peleando con esto ahorra un mes de «tengo basura en mi JSON».

«La red es una nube, ahí viven los sitios». Los sitios viven en máquinas. Las máquinas tienen direcciones. Las direcciones tienen puertas. Tu `localhost` también es una máquina, solo que tú mismo.

«Un error significa que no soy de esas personas». Un error significa que un sensor se disparó. Las personas que «son de esas» son las que leen el sensor. El resto compra un curso con etiqueta «sin dolor» y se sorprende del dolor en el trabajo.

Ley de la estación

Una computadora es tonta, precisa y no cruel. Si parece burlarse de ti, casi siempre es la ruta, la codificación o la carpeta actual equivocada. Comprueba esas tres, luego la personalidad de la máquina.

La nube, por cierto. No es el cielo. Es la computadora de otro, alquilada, y las cartas llegan a ella por el mismo pasillo. «Guardado en la nube»: copiaste un frasco a su disco. Su disco también se llena. Su disco también puede mentir sobre la codificación. Menos romance que en la pegatina.

El portapapeles —copiado, pegado— no es un archivo. Es un trozo de RAM con vida útil corta. Pegaste en un editor y no guardaste en disco: no hay frasco en la despensa. Apagaste la caja: también desapareció de la encimera. Los principiantes pierden una tarde de trabajo en esto más a menudo que en algoritmos difíciles.

Despacio

Guardado: despensa. No guardado: encimera. Cerraste sin aviso de «¿guardar?»: el jefe a veces pregunta, a veces no. `echo > file` en terminal guarda al instante: eso ya es un archivo. Un editor con un punto en el nombre de la pestaña: a menudo «no guardado». Vigila el punto.

Ahora puedes ir al taller. Si tus manos aún no hicieron `pwd`, hazlo y luego lee sobre SBCL. Si no, el taller se vuelve una clase otra vez, y acabamos de no dar una clase.

### 3.23 Una chuleta para la pared de la cabina

No la aprendas como un poema. Mira cuando olvides.

| **Para qué** | **Mac / WSL** | **PowerShell, si realmente debes** |
|-------------------|--------------------------------|------------------------------------------------|
| Dónde estoy | `pwd` | `pwd` o `Get-Location` |
| Qué hay aquí | `ls` / `ls -la` | `ls` o `dir` |
| Ir | `cd folder` / `cd ..` / `cd ~` | igual; `cd ~` a veces se enfada |
| Caja nueva | `mkdir name` | `mkdir name` o `New-Item -ItemType Directory` |
| Mostrar texto | `cat file` | `Get-Content file` / `cat` |
| Ruta a una orden | `which javac` | `Get-Command javac` |
| Detener un programa | Ctrl+C | Ctrl+C |
| Salir de SBCL | `(quit)` / Ctrl+D | `(quit)` |
| Compilar Java | `javac Hello.java` | igual, si PATH está vivo |
| Ejecutar Java | `java Hello` | igual |
| Lisp ahora mismo | `sbcl` luego `(+ 40 40)` | igual, si SBCL está instalado |

Si la celda de la derecha te molesta, es una señal. No te conviertas en traductor de dialectos en la primera semana. WSL2.

Imprimir la chuleta no es vergonzoso. Fingir que «simplemente recuerdas» `pwd` y cazar un archivo en la cabina vecina durante media hora sí lo es. La estación MODULE ya tiene mecánicos así. Sus tazas están en la cocina. La letra de la taza se borró.

Una vez más, en corto, antes de las misiones: la caja obedece, tontamente; el cocinero es la CPU; la encimera es RAM; la despensa es el disco; la receta es un archivo; el guiso en el fogón es un proceso; la ventana negra es cómo hablas con el jefe en texto; `cd` cambia **dónde** estás parado; un compilador traduce por adelantado, un REPL en la mesa; las letras son números; la red es correo; un error es un sensor.

Si ese párrafo ya se lee como casa, el capítulo funcionó. Si no, no lo empolles. Vuelve a la palabra que aún es extranjera y relee **ese** compartimento. La estación no te examina de un recuento. La estación te examina de `pwd`.

Las misiones de abajo son diez minutos, no una noche. Hazlas antes del taller. Si no, empezarás a instalar un JDK sin poder decir en qué carpeta estás parado. Eso es como buscar cinta adhesiva sin abrir la escotilla.

Tres misiones. No diez. Si quieres heroísmo: heroísmo en `cd` de ida y vuelta hasta que los dedos recuerden.

Las respuestas viven en el capítulo de respuestas, como las demás misiones. Primero tú. De verdad.

Vamos.

Misión 0b.1 · terminal

Abre una terminal —Mac / WSL Ubuntu / PowerShell si debes—. Crea una carpeta `module-cabin`, entra en ella, crea un archivo de texto `note.txt` con una línea `station MODULE`. Con órdenes, muestra: dónde estás (`pwd` o equivalente), qué hay en la carpeta (`ls` o `dir`), el contenido del archivo (`cat` / `Get-Content`). Escribe en `note.txt` **como otra línea** la ruta completa que imprimió `pwd`. Si la ruta no es lo que pensabas, eso **es** la misión, no una quisquillosidad.

Misión 0b.2 · cocina

En papel o en el mismo `note.txt`: para la acción «ejecutar `Hello.java`», escribe quién es el cocinero, qué hay en la encimera, qué hay en la despensa. Tres frases, no un ensayo. Si escribiste «la computadora piensa», bórralo y reemplázalo por «la CPU ejecuta instrucciones, la RAM guarda lo actual, el disco almacena el archivo».

Misión 0b.3 · texto

Teclea la palabra `café` en un archivo. Guarda UTF-8. Ábrelo en el mismo editor. Luego ábrelo deliberadamente con una codificación **distinta**, si el editor puede —VS Code: esquina inferior → Reopen with Encoding → algo como Western Windows 1252—. Fotografía la basura con tu alma. Vuelve a UTF-8. Escribe en `note.txt` por qué las letras se «rompieron» aunque no las borraste.

Sabotaje dominical

Dibuja cajas: tu máquina, «su» máquina, sobres entre ellas. Etiqueta `localhost` en tu caja. Eso es toda la red que necesitas para que la palabra HTTP no te asuste luego.

## 4 El taller

### 4.1 Lección 0. Banco de trabajo, paréntesis y el botón verde

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios abarcan una semana.

Hasta que tengas un banco de trabajo, este libro es solo texto que no puedes morder. Hoy instalamos herramientas y escribimos un programita en cada lenguaje. Si algo no se instala, felicidades: ya estás en el trabajo: lee **entero** el mensaje de error, no solo la primera palabra.

Esta lección puede comerse una tarde entera. Es normal. Instalar un JDK por primera vez es como encontrar una escotilla en la oscuridad: maldices, luego la encuentras, luego te preguntas por qué la escotilla estaba dibujada en el mapa. Las tardes siguientes son más cortas. Esta es el precio de entrada.

Hoy en la estación ·  2 h 40 min

Lisp: instala SBCL, abre el REPL, toca algunos signos más.  
Java: JDK 21, IntelliJ IDEA —o VS Code—, «hola».  
Git: nombre, correo, dos repositorios, push a GitHub.

#### 4.1.1 Primero, sobre Windows, Mac y este WSL tuyo

Más adelante, las órdenes del libro se parecen a Linux: `sbcl`, `java`, `curl`, `git`. En Mac realmente son así. En Windows hay una bifurcación.

Mac, Windows, WSL

**Mac.** Instala Homebrew si no lo tienes: <https://brew.sh>  
Luego todo mediante `brew install …`. La terminal es la normal. Spotlight, la palabra Terminal, una ventana negra. No «la línea de órdenes de Windows»: no tienes una, no busques.

**Windows: recomiendo WSL2.** Linux dentro de Windows, sin segunda máquina. En Windows 11 o Windows 10 versión 2004 o más nueva, abre PowerShell como administrador, ejecuta `wsl --install` y reinicia cuando lo pida. Abre Ubuntu y crea el nombre de usuario y la contraseña de Linux. Comprueba `wsl -l -v` en PowerShell: Ubuntu debería decir `2`. Instrucciones actuales de Microsoft: <https://learn.microsoft.com/en-us/windows/wsl/install> . Luego copia las órdenes Linux del libro en **Ubuntu**. Actualiza paquetes una vez:

``` text
sudo apt update && sudo apt upgrade -y
```

La contraseña en `sudo` no se imprime como asteriscos. No es un error. Solo teclea a ciegas y pulsa Enter. Linux es reservado así.

IntelliJ puede quedarse en Windows: File → Open → `\\\\wsl$\\Ubuntu\\home\\<you>\\…`. O vive por completo en Ubuntu, lo que sea más fácil. Docker en Windows se instala como Docker Desktop y te pide encender WSL2: acepta, no discutas.

**Windows sin WSL** también es posible: SBCL y el JDK se instalan con instaladores, Git es «Git for Windows», mucho PowerShell se parece. Pero rutas con barras invertidas, `mvnw.cmd` en vez de `./mvnw`, y `curl` a veces se llama `curl.exe`. Si te pierdes: WSL de todos modos. En serio.

En el texto, salvo que diga otra cosa, las órdenes son para **Mac y Ubuntu en WSL**. Windows nativo está en el apéndice F.

Mala idea

No instales hoy «también Docker, también Postgres, también Android Studio». Tres cosas: SBCL, JDK, Git. El resto, cuando un capítulo lo pida. La codicia de instaladores es el camino al guiso en `PATH` y a una tarde que terminó con Hello aún sin imprimir.

#### 4.1.2 Lisp: SBCL y una bestia llamada REPL

Common Lisp es un lenguaje. SBCL es una de sus implementaciones: decente, rápida, sin misticismo extra. Hay muchos lenguajes Lisp, como sopas. Necesitamos una olla.

**Mac:**

``` text
brew install sbcl
```

**Ubuntu en WSL:**

``` text
sudo apt install -y sbcl
```

**Windows sin WSL:** el instalador de <https://www.sbcl.org/platform-table.html> : agarra Windows, instala, SBCL aparecerá en el menú Inicio.

El lanzamiento es el mismo en todas partes:

``` text
sbcl
```

Saldrá arrastrándose un `*`. Eso es un REPL: leyó, calculó, imprimió, espera otra vez. Como una calculadora a la que puedes explicarle juegos. Salir: `(quit)`. En Mac y en WSL, también Ctrl+D. En Windows nativo Ctrl+D puede no funcionar: teclea `(quit)` y no juegues al héroe.

Despacio

Si después de `sbcl` dijo `command not found` / `is not recognized as an internal or external command`, el programa no está en PATH. En Mac, abre una ventana de terminal **nueva** después de brew. En WSL comprueba `which sbcl`. En Windows sin WSL, reinicia la terminal, a veces toda la computadora: el instalador escribió la ruta y la ventana vieja no lo sabe. Es un clásico. Solo da vergüenza las dos primeras veces.

Teclea:

``` text
(+ 2 3)
```

`5`. El operador va **delante**, luego los argumentos, todo entre paréntesis. Parece una burla de las matemáticas, pero la regla es siempre la misma: «haz esta cosa con estas cosas».

Qué acaba de pasar

Escribiste una lista. El primer elemento de la lista es **qué hacer**. El resto es **con qué**. Lisp no busca un más entre el dos y el tres, como hace la escuela. Busca el más al frente, como una estación busca al capitán en el puente, no «bueno, cualquiera en el pasillo».

Ahora rómpelo. Teclea `(+ 2 3` sin el paréntesis de cierre y pulsa Enter. SBCL esperará. No se colgó. Espera educadamente hasta que termines el hechizo. Añade `)` y Enter. O pulsa Ctrl+C. SBCL normalmente abre su depurador: elige el reinicio etiquetado ABORT para volver a `*`, luego empieza de nuevo. Recuerda: el silencio del REPL tras un paréntesis abierto no es muerte, es «sigo escuchando».

``` text
(* (+ 1 2) 10)
```

Primero uno más dos, luego por diez. Los paréntesis son un árbol, no decoración. Habrá muchos. Luego empezarás a **no notarlos**, y ese es el momento en que Lisp funcionó.

Una rotura útil más:

``` text
(1 2 3)
```

Obtendrás algo como `illegal function call`. Lisp decidió que `1` es un nombre de función. El número uno se ofendió: es un número, no un hechizo. Para hacer de una lista **datos**, no una llamada, pones una comilla: `'(1 2 3)`. Recuerda el gesto. Vuelve en la segunda semana y nunca se va.

Una cadena:

``` text
"station MODULE"
```

Comillas, como en lenguaje humano. Sin comillas, `station` desnudo es un símbolo evaluado como variable. Sin valor ligado a él, Lisp se queja.

En Lisp, «sí» se escribe `t`, «no» es `nil`. La lista vacía también es `nil`. Un `nil` para dos papeles. En Lisp está bien. En la vida también, honestamente. No diremos **true** y **false** después de esto: suena a examen de lógica, y en pantalla sigue siendo `t` y `nil`.

``` text
(= 2 2)     ; T
(= 2 3)     ; NIL
(not nil)   ; T
```

Un punto y coma es un comentario hasta el fin de la línea. Lisp no lo come. Tú lo comes con los ojos.

Mala idea

No instales diez Lisps «por si acaso». SBCL basta. Emacs con SLIME es un agujero dulce en el que caerás tú mismo cuando estés maduro. Hoy basta una ventana negra. Clojure, Racket, Scheme: universos vecinos. Luego. Si instalas todo a la vez, la misión de la semana será «cuál de los cuatro REPL abrí».

Un archivo `hello.lisp` en la carpeta `lisp-experiments`:

``` text
(format t "station MODULE on the line~%")
```

Cárgalo en un SBCL ya abierto:

``` text
(load "hello.lisp")
```

La ruta tiene que coincidir con **desde dónde** lanzaste SBCL. Si el archivo está en otra carpeta, o `cd` ahí antes de `sbcl`, o una ruta completa. «Tengo el archivo, Lisp no lo ve» casi siempre es «estás en la carpeta equivocada». No hay `(pwd)` en SBCL como en bash; en la terminal **antes** del lanzamiento: `pwd`.

#### 4.1.3 Java: palabrero, pero te alimenta

Comprueba:

``` text
java -version
javac -version
```

Quieres 21 —diecisiete sigue vivo, pero 21 es mejor—. `java`: ejecutar lo ya cocinado. `javac`: cocinarlo. Si `java` funciona pero `javac` no se encuentra, puede que tengas solo un JRE, o que el directorio del JDK falte en PATH. Comprueba que JDK 21 está instalado y su `bin` está en PATH. En la estación eso es como recibir una tetera sin resistencia.

**Mac:** `brew install openjdk@21` y, siguiendo la pista de brew, ponlo en `PATH`. A menudo brew mismo imprime dos líneas de `sudo ln` o `echo '…' >> ~/.zshrc`. Cópialas. No juegues al héroe con «lo recordaré luego».

**WSL:** `sudo apt install -y openjdk-21-jdk` : si el paquete no está ahí, agarra Temurin: <https://adoptium.net> —hay Linux y Windows—.

**Windows sin WSL:** el mismo Adoptium, MSI, marca «añadir a PATH». Tras instalar, cierra PowerShell y ábrelo otra vez.

IntelliJ IDEA, de <https://www.jetbrains.com/idea/download/> , para Mac y Windows. Desde 2025.3 hay un instalador; el conjunto gratuito de funciones basta para este curso. No se exige suscripción Ultimate. La flecha verde ejecuta `main`. VS Code también funciona, pero entonces instala Extension Pack for Java. Puedes discutir cuál es más noble después de tener una oferta.

Directorio `java-basics`, archivo `Hello.java`:

``` text
public class Hello {
    public static void main(String[] args) {
        System.out.println("station MODULE on the line");
    }
}
```

Nombre de archivo = nombre de clase. `Hello.java` y `class Hello`. Si el archivo es `hello.java` y la clase es `Hello`, en algunos sistemas tendrás suerte, en algunos no. No juegues a la suerte. Letra mayúscula, como Java en su pasaporte.

Desde la terminal (Mac / WSL):

``` text
javac Hello.java
java Hello
```

En Windows nativo, lo mismo, si `javac` está en PATH. Si «no se reconoce como orden»: PATH no se pegó, cierra y reabre la terminal, o WSL después de todo.

Despacio

`javac Hello.java` crea un archivo `Hello.class`. Eso ya no es texto, es bytecode para la JVM. `java Hello`, **sin** `.class` en la orden. Escribe `java Hello.class`: se ofenderá. Escribe `java Hello.java` en JDK viejos: ofensa también. En 21 a veces puedes `java Hello.java` de una vez, sin `javac`. Puedes. Entender que dentro hay dos pasos, aún lo necesitas: en el trabajo la compilación será Maven, y hay más pasos.

Java quiere una clase, `main` y puntos y coma. Junto a Lisp eso es como rellenar un formulario después de hablar con un amigo. Los empleos, eso sí, se ven así.

Rómpelo a propósito. Quita el punto y coma tras `println(...)`. `javac` escribirá `';' expected` y un número de línea. Es el mensaje más amable de la estación. Luego vuelve a poner el punto y coma. Luego pon la clase `Hello` en un archivo `Bye.java` y mira qué dice. Luego devuélvelo. La meta no es un archivo perfecto, es un reflejo: lees el error, no lo cierras.

En IntelliJ: New Project → New Java Class → `Hello` → flecha verde. Si no hay flecha, haz clic dentro de `main` con el ratón, un triángulo verde aparece en el margen con los números de línea. Si «SDK not specified»: File → Project Structure → SDK → 21. El IDE no es telépata: tienes que decirle dónde está el JDK.

#### 4.1.4 Git hoy, no «cuando se vea bonito»

Git es memoria con versiones. No «la nube». La nube es GitHub, una empresa aparte con un sitio web. Git funciona sin internet. GitHub es para colgar la memoria en una cerca donde mirará una persona con una vacante.

``` text
git config --global user.name "Vasya Module"
git config --global user.email "vasya@example.com"
```

El nombre es cómo llamarte en el historial de commits. El correo es el de GitHub, si no las estrellas de commit no se pegarán a la cuenta. No es una quisquillosidad.

Git: en Mac a menudo ya está ahí, si no `brew install git`. En WSL: `sudo apt install -y git`. En Windows: <https://git-scm.com/download/win> y luego **o** Git Bash, **o** WSL otra vez, donde git ya es el de Linux.

En github.com, crea una cuenta y un repositorio vacío `java-basics`. Sin casilla de README si vas a hacer push de una carpeta ya existente: si no GitHub crea un commit, tú tienes el tuyo y pelean. Deshacer esa pelea luego es aburrido.

Ve a la carpeta existente que contiene `Hello.java`; reemplaza `/full/path/to/java-basics` por su ruta real:

``` text
cd /full/path/to/java-basics
git init
```

Un archivo `.gitignore` —puedes crearlo en un editor si PowerShell discute con `echo`—:

``` text
*.class
.idea/
```

`*.class`: no arrastres bytecode a git, se cocina desde `.java`. `.idea/`: no arrastres los ajustes del IDE, son tuyos, no de la estación.

``` text
git add .
git commit -m "Hello from week 0"
```


Si git escribe `Please tell me who you are`, te saltaste `git config`. Hazlo y haz commit otra vez.

Conecta el remoto. Reemplaza `YOUR-USERNAME` por tu nombre en GitHub, o copia la URL HTTPS de tu repositorio vacío:

``` text
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/java-basics.git
git remote -v
git push -u origin main
```

Para autenticación, prefiere el inicio de sesión en navegador que ofrece Git Credential Manager o GitHub CLI. Si necesitas un token de acceso personal, usa un token de grano fino limitado a estos repositorios de estudio, con permiso de lectura/escritura de Contents y caducidad. Sigue las instrucciones actuales de GitHub sobre tokens: <https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens> . Trata el token como una contraseña: nunca lo pongas en código, un README o una captura.

Despacio

Una rama local nueva puede llamarse `master` o `main`, según la configuración de Git. La orden `git branch -M main` de arriba hace explícito el nombre. El ajuste de rama por defecto de GitHub no renombra tu rama local.

Si `push` fue rechazado porque GitHub ya tiene un README y no tenéis ancestro común:

``` text
git pull origin main --rebase
git push -u origin main
```

Si eso te asusta, borra el repositorio vacío en el sitio, crea uno nuevo **sin** README, haz push otra vez. Para la semana 0 eso es más honesto que una hora de rituales de merge.

Un segundo repositorio `lisp-experiments` con un archivo `hello.lisp`. Aunque sea una línea. Dos cercas. Java en una, paréntesis en la otra. No lo tires todo en un montón llamado «escuela»: en un mes no encontrarás dónde está el sensor y dónde el servidor.

Escóndelo en GitHub

Dos repositorios, un commit cada uno. Un README de tres frases: quién eres, qué es esto, cómo ejecutarlo. «Ejecutar» = una orden concreta, no «bueno, en IDEA».

Un README para `java-basics` ahora mismo:

``` text
java-basics
Programs from month one.

Run:
javac Hello.java
java Hello
```

Tres líneas. Ya mejor que vacío. Añadirás más luego.

#### 4.1.5 Cómo hablar con un error

Un compilador y un REPL son maestros desagradables. Casi siempre tienen razón. Lee el **primer** error desde arriba. La línea importa más que la sensación «todo murió». Si pegaste el error en un buscador, pégalo sin tu nombre de archivo y sin el montón de comillas que inventaste tú mismo.

Qué acaba de pasar

Un error no es una nota. La nota viene en la entrevista, e incluso entonces no por cuántos errores tuviste, sino por si puedes leerlos. El ejercicio de hoy: lo rompí, lo leí, lo arreglé, vivo.

Invitados frecuentes de la semana 0:

- `command not found`: no hay programa, o no hay PATH.
- `';' expected`: Java quiere un punto y coma. Mira la línea que nombró y la línea **de arriba**: a veces el compilador apunta a una línea **cercana**.
- `cannot find symbol`: un error de tecleo en un nombre. `System.out` no es `system.out`. Java recuerda las mayúsculas como un archivista ofendido.
- `illegal function call` en Lisp: una lista sin comilla que quería ser datos.
- `end of file on #<stream>`: un paréntesis no cerrado al final del archivo.

No marques diez casillas de «arreglar todo» en el IDE sin mirar. Una casilla puede renombrar lo equivocado. Lee.

#### 4.1.6 Un mapa de la tarde, si todo se fue de lado

Atascado en SBCL: deja Java para luego, lleva Lisp hasta `(+ 2 3)`. Atascado en Java: deja Git, haz funcionar `Hello`. Git sin Hello aún no tiene nada que empujar salvo vacío.

Nada funciona: escribe tres hechos en papel: (1) qué orden, (2) el error entero, (3) en qué carpeta estabas. Con ese papel puedes preguntar a un vecino, una IA o un foro. Sin el papel obtendrás «bueno, muestra el error», y te avergonzarás dos veces.

Misión 0.L1 · Lisp

En el REPL: la suma de 1 a 5 con un `+`; el producto de 2, 3 y 4; «diez menos tres, luego por dos». Escribe las respuestas como comentario en `hello.lisp`.

Misión 0.J1 · Java

`Hello` imprime tu nombre y la fecha de hoy —como cadena simple por ahora—. Ejecútalo desde el IDE **y** desde la terminal. Si uno de los dos no funcionó, esa es la misión.

Misión 0.G1 · Git

Un segundo commit, un push, abre la página en github.com y mira tus archivos. Si no los viste, no «luego»: arréglalo ahora.

Misión 0.L2 · Lisp

Rómpelo a propósito: llama `(+ 2 "station")`. Lee el error en voz alta. Luego llama `(concatenate 'string "MODULE-" "1")`. La diferencia: más suma números, las cadenas se pegan de otra manera. Escribe el error y el resultado exitoso como comentario: eso es un diario de estación, no vergüenza.

Misión 0.J2 · Java

Añade una segunda línea de impresión: cuántos compartimentos hay en la estación —cualquier número—. Compila. Luego cambia el número, **no** compiles, ejecuta el viejo `java Hello`. Verás el número viejo. Para eso es `javac`. Luego compila otra vez.

Sabotaje dominical

Dibuja en papel qué pasa cuando pulsas Run. De dónde viene `java`, adónde va el `.class`. No tienes que adivinar hasta el byte. Sí tienes que empezar a sospechar que el botón no es magia.

## 5 Mes 1. La computadora, más o menos, obedece

Al final de la cuarta semana tienes tu propio programa de consola en Java —no un capítulo de tutorial copiado, **tuyo**— y vive en GitHub. No hay Spring, y eso es una fiesta. Lisp: nombres, «si», funciones, el primer juego sobre una estación que siempre está a esto de desarmarse.

La estación MODULE lleva colgando en órbita unos cien años, sostenida por cinta adhesiva, optimismo y tres sensores que aún funcionan. Tú eres el mecánico nuevo. Felicidades. El traje espacial está en el armario. Alguien ya se bebió el café.

El primer mes no es «aprender programación». Es el mes en que la computadora deja de ser mobiliario y se vuelve una criatura a la que puedes hacer preguntas, y a veces responde. A veces se queja. A veces se queda callada, y eso es peor.

Cuatro guardias. Después de cada una, un commit, aunque sea torcido. Sobre todo si es torcido.

Hoy en la estación ·  2 h 40 min

Lisp: cuarenta minutos en el REPL, hasta que los paréntesis dejen de parecer un chiste a tu costa.  
Java: tipos, `if`, listas, objetos, un archivo. Consola, no navegador.  
Al final del mes: un TODO que sobrevive a un apagado, y un README que otro puede usar para ejecutarlo.

### 5.1 Lección 1. Cómo nombrar una cosa y cómo decirle qué hacer

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios abarcan una semana.

Hoy en la estación ·  2 h 40 min

Lisp: un símbolo, `let`, `defun`, `if`, `cond`, preguntar a un humano.  
Java: `int` / `String` / `boolean`, `if` / `else if`, `for`, `Scanner`.  
El sensor de hoy es la energía del reactor. Si es cero, puedes dejar de leer el manual: la estación se volverá muy tranquila y muy fría.

Primera guardia. La bodega huele a cinta adhesiva quemada y a algo que solía ser café. En la pared un sensor parpadea en amarillo, no porque sea listo, porque hay una bombilla para cada modo. El capitán por el intercomunicador solo dijo: «¿tenemos energía?». Abres el REPL como una caja de herramientas.

#### 5.1.1 Lisp: símbolos, `defun`, `if`

En Lisp, los nombres son **símbolos**, casi como etiquetas en cajas de la bodega. No la cadena `"energy"`, no una celda de memoria con pegatina. Un símbolo. Puedes ponerlo en una lista, compararlo, pasarlo por ahí. Por ahora, simple: cuelga una etiqueta, ponle un número.

Globalmente —bien para nuestros juegos—: `defparameter`. Localmente, «solo aquí»: `let`.

Abre SBCL. En Mac y en WSL es solo `sbcl`. En Windows nativo, el acceso directo, o la misma palabra en una terminal si PATH está vivo. El asterisco `*` es el prompt, no multiplicación.

Teclea esto, **incluidos los paréntesis**:

``` text
(+ 2 3)
```

Deberías obtener `5`. El operador va primero. Eso no es un chiste ni un examen de notación polaca: Lisp es siempre así: «haz esta cosa a esa cosa».

Ahora una etiqueta:

``` text
(defparameter *energy* 100)
```

SBCL responderá algo como `*ENERGY*`. Por defecto, el lector convierte la entrada normal de nombres sin escapar a mayúsculas: `*energy*` y `*ENERGY*` en el mismo paquete dan por tanto la misma etiqueta. Eso es una regla de lectura, no una indiferencia inherente a las mayúsculas: escapar puede preservar letras minúsculas en un nombre de símbolo. Los asteriscos no son sintaxis. Son una costumbre lispera de gritar: «esto es global, no lo pises». Como un cartel de suelo mojado.

Qué acaba de pasar

No «creaste una variable» en el sentido Java. Colgaste el valor `100` en el símbolo `*energy*`. Pregunta al símbolo: obtienes cien. Cuelga otra cosa: el cien desapareció. No hay `int` en la etiqueta. Lisp no vigila si pusiste ahí un perno o una tuerca. Todavía.

Léelo:

``` text
*energy*
```

`100`. Sin los asteriscos no funcionará: el símbolo se llama literalmente `*energy*`. Teclea `energy` y SBCL dirá que la variable no está ligada. Traducción: «no hay etiqueta `energy` en esta bodega. Hay `*energy*`».

Localmente, no para toda la estación:

``` text
(let ((oxygen 40)
      (power 12))
  (+ oxygen power))
```

Despacio

`let` es «haz un bolsillo por la duración de este paréntesis». Dentro del bolsillo, dos nombres: `oxygen` es 40, `power` es 12. El cuerpo es `(+ oxygen power)`. El resultado de todo el `let` es lo que devolvió el cuerpo, que es 52. Fuera, `oxygen` vuelve a significar nadie. Después del `let`, intenta teclear solo `oxygen`. Error. El bolsillo se colapsó. Eso no es un error. Son modales: no dejes tuercas en el suelo del pasillo.

Rómpelo a propósito. Teclea:

``` text
(let ((oxygen 40)
      (power 12))
  (+ oxygen power)
```

Te falta un paréntesis de cierre. SBCL esperará. El cursor parpadea como un sensor al que nadie dijo que parara. Termina con `)` o Ctrl+C / sal del lío con `(abort)` si ya estás miserable. Lección: los paréntesis son un árbol, no decoración. Cuéntalos. Luego dejarás de contarlos con los ojos y empezarás a sentirlos.

Rómpelo otra vez:

``` text
(let (oxygen 40)
  oxygen)
```

Probablemente se quejará. El argumento de `let` es una **lista de ligaduras**, y cada ligadura es su propia listita `(name value)`. Sin los paréntesis internos Lisp no tiene idea de dónde terminó el nombre y dónde empezó el número. Es como escribir «tuercas 40» en una caja sin divisor: el encargado no sabe si son cuarenta tuercas o una tuerca llamada Cuarenta.

Correcto otra vez:

``` text
(let ((oxygen 40))
  oxygen)
```

`; => 40`

Una función es un hechizo con nombre:

``` text
(defun report (energy)
  (if (>= energy 50)
      "reactor stable"
      "low energy"))
```

Despacio

`defun` literalmente se desempaqueta como define function. Luego el nombre `report`. Luego entre paréntesis, la lista de parámetros: aquí, uno: `energy`. Este no es el global `*energy*`. Es una etiqueta local: «lo que me hayan entregado». El cuerpo es un `if`. `if` tiene tres ranuras: la pregunta, qué hacer si sí, qué hacer si no. La pregunta: `(>= energy 50)` : ¿la energía es mayor o igual a cincuenta? Si sí, la cadena sobre un reactor estable. Si no, la cadena sobre energía baja. Todo el `if` **devuelve** una cadena. La función devuelve lo que devolvió el `if`. Sin imprimir. Todavía.

Llámala:

``` text
(report 80)
(report 10)
(report 50)
```

Debería ser: estable, baja, estable. Cincuenta pasa porque es `>=`, no `>`. La clase de cosita que las estaciones convierten en accidentes.

Qué acaba de pasar

`(report 80)` es una **llamada**. Nombre de función delante, argumento después, todo entre paréntesis. Si escribes `report(80)` como Java, Lisp decidirá que `report` es una variable y `(80)` es una lista aparte que tiene que evaluar. Sentimientos heridos por todas partes. Paréntesis fuera, nombre dentro, argumentos junto a él. Siempre.

Olvida la rama «no» de `if`:

``` text
(defun report-broken (energy)
  (if (>= energy 50)
      "reactor stable"))

(report-broken 80)
(report-broken 10)
```

Primera llamada: una cadena. Segunda: `nil`. La estación se queda callada. A veces eso es peor que una sirena. `nil` en Lisp es «no», «vacío», «no funcionó», «no hay lista». Una nada con varios sombreros. No decimos «falso»: la pantalla sigue imprimiendo `nil`.

Varios peldaños: `cond`:

``` text
(defun status (n)
  (cond
    ((>= n 80) 'green)
    ((>= n 40) 'yellow)
    (t 'red)))
```

Despacio

`cond` es una escalera de preguntas. Cada piso: `(question answer)`. La primera que vuelve no-`nil` gana; las demás ni siquiera reciben una mirada. `t` al final es «en cualquier otro caso», el else cósmico. `t` en Lisp es «sí», el universal. No «verdadero». La pantalla dice `t`. `'green` no es una cadena. Es un **símbolo**, una etiqueta. La comilla significa: no evalúes, guárdalo tal cual en el bolsillo. Sin la comilla, Lisp va a buscar una variable llamada `green` y no encuentra ninguna.

Comprueba:

``` text
(status 90)
(status 40)
(status 0)
```

`GREEN`, `YELLOW`, `RED`. SBCL escribiendo en mayúsculas otra vez. Mismos símbolos.

El orden de los peldaños importa. Pon `(t 'red)` primero y todo es siempre rojo. Una escalera cuyo primer peldaño es el suelo. Pruébalo, admíralo, devuélvelo.

Compara cadenas con `(string= a b)`. Números: `=`, `<`, `>`, `<=`, `>=`. El resto puede esperar. La vida es larga.

Tres ejemplos que funcionan, no uno.

Ejemplo A. Acoplamiento:

``` text
(defun dock-comment (speed)
  (if (< speed 5)
      "you can breathe"
      "dent incoming"))
```

Ejemplo B. Oxígeno en un compartimento: no energía, mismo gesto:

``` text
(defun oxygen-ok (percent)
  (cond
    ((>= percent 18) 'ok)
    ((>= percent 12) 'masks)
    (t 'evacuate)))
```

Ejemplo C. Dos sensores a la vez:

``` text
(defun can-open-hatch (energy oxygen)
  (if (and (>= energy 20) (>= oxygen 18))
      'open
      'wait))
```

`and`: ambos. `or`: uno basta. `(not x)`: dale la vuelta. `nil` se vuelve `t`, todo lo demás `nil`. Sí, «todo lo demás» en Lisp cuenta como «sí». Cero también es «sí», a diferencia de algunos lenguajes que tratan el cero como un don nadie. `(if 0 'yes 'no)` devuelve `YES`. Apréndelo el primer día para no sorprenderte a las tres de la mañana.

Pregunta a un humano en el REPL:

``` text
(defun ask-number ()
  (format t "Enter a number: ")
  (finish-output)
  (parse-integer (read-line) :junk-allowed t))
```

Qué acaba de pasar

`format t` escribe en la terminal. `t` aquí es «salida estándar», no «sí», aunque es el mismo símbolo. La vida es complicada. `finish-output`: empuja las letras fuera de la tubería **ahora**, no las acapares hasta el fin de línea. Sin él, en algunos sistemas el prompt aparece **después** de que ya tecleaste algo. Divertidísimo. Una vez. `read-line` escucha hasta Enter y devuelve una cadena. `parse-integer` convierte letras en un número. `:junk-allowed t` significa «si hay basura después de los dígitos, no te caigas, toma lo que puedas». Teclea `12abc`: obtienes 12. Teclea `asdf`: obtienes `nil`. Un encogimiento de hombros.

Llama `(ask-number)`, teclea `42`, obtén `42`. Teclea `hello`, obtén `nil`. Luego escribe un envoltorio que no confíe en `nil`:

``` text
(defun ask-energy ()
  (let ((n (ask-number)))
    (if (numberp n)
        n
        (progn
          (format t "that's not a number~%")
          (ask-energy)))))
```

`numberp`: «¿esto es un número?». La cola `p` en nombres lisperos es predicado, una pregunta sí/no. `progn`: haz varias cosas seguidas, devuelve la última. La recursión «pregunta otra vez» es un spoiler de la lección cuatro, pero para la entrada es honesta: los humanos aporrean teclas. Es su pasatiempo.

Mala idea

Muertes comunes de paréntesis hoy: `(defun report energy ...)` : parámetros sin sus propios paréntesis. Hace falta `(energy)`. `(if >= energy 50 ...)` : `>=` es una función, también la llamas con paréntesis: `(>= energy 50)`. Un `)` de más al final de `defun`: SBCL empieza a leer la línea **siguiente** como basura. Mira **qué** paréntesis odia, no todos a la vez.

Un ritual más del REPL. Teclea esto a propósito:

``` text
(1 2 3)
```

Un error como `undefined function: 1`. Lisp decidió que esto era una **llamada**: función `1`, argumentos `2` y `3`. Uno se ofende. Para mantener una lista como lista, necesitas una comilla: `'(1 2 3)`. Eso es la lección 2, pero el error saldrá hoy si tu mano añade paréntesis sola. Ahora lo reconocerás.

#### 5.1.2 Java: tipos que vigilan para que no mezcles un perno con una tuerca

En Java cada caja dice qué hay dentro. El compilador es un encargado de almacén gruñón. No un REPL en el mismo sentido: escribes un archivo, compilas, ejecutas, recibes un error. A favor: el encargado atrapa parte de la tontería **antes** del vuelo, no durante el acoplamiento.

``` text
int energy = 100;
String name = "MODULE";
boolean ok = energy >= 50;
```

`int`: un número entero. `String`: texto, S mayúscula, porque es una clase, no «solo un dígito». `boolean`: `true` / `false`. No traducimos eso a «verdad/falsedad» en código: el archivo dirá `true` y `false`, y también las ofertas de empleo.

Despacio

La línea `boolean ok = energy >= 50;` no es un «si». Es una **expresión** que ella misma se vuelve `true` o `false`, y pones eso en la caja `ok`. Luego puedes preguntar `if (ok)`. O ir directo a `if (energy >= 50)`. Ambos honestos. El primero es útil cuando luego arrastrarás la condición a otra parte.

``` text
if (ok) {
    System.out.println("reactor stable");
} else {
    System.out.println("low energy");
}
```

Las llaves son un corral para código. El punto y coma es «la frase terminó». Sin él Java no empieza la frase siguiente. Se queja.

La clase `Energy` vive en el archivo `Energy.java`, o Java se ofende. Lo hace mucho.

Entrada desde tierra:

``` text
import java.util.Scanner;

public class Energy {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        System.out.print("Energy (0-100): ");
        int energy = in.nextInt();
        if (energy >= 80) {
            System.out.println("green");
        } else if (energy >= 40) {
            System.out.println("yellow");
        } else {
            System.out.println("red");
        }
    }
}
```

Qué acaba de pasar

`import`: «encargado, trae la caja `Scanner` de la sala `java.util`». Sin el import el compilador no sabe qué es `Scanner`. `public class Energy`: el plano. `main`: la puerta a la que toca la orden `java Energy`. `new Scanner(System.in)`: enchufa una oreja al teclado. `nextInt()`: espera un número entero. `else if`: el peldaño siguiente, como `cond`. El orden importa otra vez: 80 primero, luego 40, luego todo lo demás.

Mac, Windows, WSL

**Mac / WSL.** En la carpeta con el archivo:

``` text
javac Energy.java
java Energy
```

**Windows sin WSL.** Igual, si `javac` está en PATH. Si obtienes «is not recognized as an internal or external command», el JDK nunca se escribió en PATH. Cierra la terminal, ábrela otra vez. Aún no: instala Temurin 21 con la casilla PATH, o ve a WSL, donde `sudo apt install -y openjdk-21-jdk`.

Un bucle, para que haga tic:

``` text
for (int i = 0; i < 3; i++) {
    System.out.println("tick " + i);
}
```

Imprimirá `tick 0`, `tick 1`, `tick 2`. Desde cero, como los arreglos, no como la gente. `i++`: suma uno después de la pasada. Tres partes en los paréntesis del `for`: dónde empezar, cuánto girar, qué hacer después de cada ronda.

Tres ejemplos más, ya no sobre energía.

Ejemplo A. Promedio de tres temperaturas: el mismo gesto que la misión, pero con tus ojos primero:

``` text
int a = 18, b = 21, c = 7;
double avg = (a + b + c) / 3.0;
```

`3.0` para que la división sea fraccionaria. `(a + b + c) / 3` en enteros corta la cola. Regla de Java: enteros entre enteros, entero. El encargado no se queja aquí. **En silencio** roba la fracción. Eso es peor que un error.

Ejemplo B. Compara cadenas con `.equals`, no `==`:

``` text
String cmd = "list";
if (cmd.equals("list")) {
    System.out.println("listing");
}
```

`==` en objetos pregunta «¿es esta la misma caja en memoria?», no «¿dicen las cajas lo mismo?». A veces funciona por accidente. Luego deja de funcionar. Luego pasarás tres horas culpando al universo.

Ejemplo C. Varias órdenes en `main`: ya huele a lección 2, pero deja que `while` pase brillando:

``` text
int n = 3;
while (n > 0) {
    System.out.println("left " + n);
    n = n - 1;
}
```

Mientras `n > 0`: imprime y encoge. Olvida encoger: bucle infinito, la terminal como un sensor al que nadie dijo que parara. Ctrl+C.

#### 5.1.3 Si se rompió: Java se queja, y es normal

El compilador escribe mucho. Lee el **primer** error, no el último. A menudo el primero da a luz a los demás.

**La clase no coincide con el archivo.** En `Energy.java` escribiste `public class Energia`. Se queja: class Energia is public, should be declared in a file named Energia.java. Renombra el archivo o la clase. Son una criatura.

**Olvidaste el punto y coma.** La línea `int energy = 100` sin `;` : ‘;’ expected. Java no puede adivinar dónde terminó el pensamiento. Ponlo ahí.

**Olvidaste el import.** `Scanner` sin `import java.util.Scanner;` : cannot find symbol. Un símbolo es un nombre que no está en alcance. No «la magia se rompió». Te falta un import, o tecleaste mal: `scanner` en minúscula ya es otra bestia.

**Main no encontrado.** Ejecutaste `java Energy`, pero el método se llama `Main` o le falta `String[] args`. La puerta tiene que verse así: `public static void main(String[] args)`. Si no, la JVM se queda en el pasillo y no sabe dónde tocar.

**Llave.** `reached end of file while parsing`: te falta un `}`. Cuenta. En IntelliJ el resaltado ayuda: haz clic en una llave, la otra se enciende. Si no se encendió, no está ahí.

**Tecleaste letras en `nextInt()`.** Ya no compilación, ya vuelo: `InputMismatchException`. Scanner esperaba un número, obtuvo «pshh». Lo atraparemos en la lección 4. Hoy reinicia y teclea dígitos. O lee una cadena y analízala tú mismo, pero eso es un paso después.


Mala idea

No pegues «las piezas que faltan de tres sitios web» en un archivo. Una clase, un `main`, funcionó, luego cámbialo línea a línea. No armas una estación desde tres planos distintos sobre tu rodilla. Bueno, lo haces, pero luego no se acopla.

Tres recorridos con los ojos que funcionan antes de las misiones.

1.  Pon energía en 80, 40, 39, 0. Cuatro respuestas: verde, amarillo, rojo, rojo. Si 40 da rojo, escribiste `>`, no `>=`.
2.  Intercambia los umbrales: `>= 40` primero, luego `>= 80`. Teclea 90. Obtendrás amarillo, porque 90 también es `>= 40`, y el segundo peldaño nunca recibe una mirada. El orden no es estética.
3.  Imprime `energy` antes del `if` y después. El número no cambia solo porque hablaste de él. `if` no gasta energía. Gastar es la lección 3.

Escóndelo en GitHub

En `lisp-experiments`: `module-01.lisp`. En `java-basics`: `Energy`. Un commit como `week1: energy status`.

Misión 1.L1 · Lisp

`dock-ok`: velocidad de acoplamiento. Menos de 5: `"soft"`, si no `"too fast"`. Comprueba en 3 y en 9. La estación te pide que no embistas la esclusa.

Misión 1.L2 · Lisp

`airlock`: dos presiones, dentro y fuera. Iguales: `'open`, si no `'sealed`. Compara con `=`. Abrir la escotilla porque es «casi igual» es una mala comedia.

Misión 1.L3 · Lisp

`lamp`: energía 0..100. Devuelve `'green` / `'yellow` / `'red` con los mismos umbrales que `status` en el texto —80 y 40—. Llámala en 100, 80, 79, 40, 0. Cinco llamadas, cinco respuestas, en un comentario junto a ellas. Si incluso una respuesta está mal: umbrales u orden de `cond`.

Misión 1.J1 · Java

Tres números: temperaturas de compartimentos. Imprime el promedio. Si alguno está bajo cero, también la palabra `ALARM`. Calcula el promedio mediante `3.0`, o Java cortará la fracción como poco interesante.

Misión 1.J2 · Java

Un juego: la máquina elige 1..10 (`Math.random()`), tú adivinas una vez. «correcto» / «bajo» / «alto».

Misión 1.J3 · Java

Energía desde el teclado, hasta que el humano dé un número entero de 0 a 100 inclusive. Letras y números fuera de rango: pregunta otra vez, no te caigas. Por ahora `while (true)` y `break` cuando el número es honesto está bien. `Scanner.nextLine()` más `Integer.parseInt` es más fácil de atrapar que mezclar `nextInt` con cadenas. Si se rompió con letras, eso **es** la misión, no «luego».

SICP · abrir solo si pica

¿Te agarró que `if` en Lisp **devuelve** un valor, en vez de «hacer una cosa»? SICP trata de expresiones. Ahora no: cuando la picazón no te deje dormir.

Sabotaje dominical

En el navegador: `view-source:` y cualquier sitio. Eso no es Java. Es texto que alguien ejecuta luego. Bonito sentirse entre bastidores.

El capitán por el intercomunicador otra vez: «¿y cómo va la energía?». No dices «bien». Dices `green`. La estación empieza a sospechar que puedes leer sensores. Alguien sigue habiéndose bebido el café.

### 5.2 Lección 2. Cajas, listas y un pasillo sin fin

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios abarcan una semana.

Hoy en la estación ·  2 h 40 min

Lisp: `quote`, `first` / `rest`, `cons`, `length`, `member`, `dolist`, un poco de `loop`.  
Java: un arreglo, `ArrayList`, `HashMap`, un bucle sobre una colección.  
La misión de hoy: una lista de tareas en la consola. Después de apagar, todo se olvida. Archivos: después de la lección siguiente. La trama se espesa.

Segunda guardia. El pasillo de la estación no es una metáfora, es literalmente un pasillo: esclusa, luego un tubo, luego el reactor, luego el compartimento que solía ser invernadero y ahora son cajas. En un trozo de papel el último mecánico dejó una lista de salas, escrita tres veces, de tres maneras distintas. Decides que al menos se puede confiar el orden a la computadora.

#### 5.2.1 Lisp: listas, prácticamente todo, en realidad

Escribes una lista entre paréntesis. Si no pones una comilla, Lisp decide que es una **llamada** e intenta llamar `1` como función. `1` se ofende. Ya viste esto ayer. Hoy es una herramienta.

``` text
'(1 2 3)
'(antenna corridor reactor)
```

Qué acaba de pasar

La comilla `'` es azúcar para `(quote ...)`. `(quote (1 2 3))` y `'(1 2 3)` son lo mismo: «aquí hay datos, no los toques como código». Sin la comilla, `(antenna corridor reactor)` significa: llama la función `antenna` con argumentos `corridor` y `reactor`. No hay función `antenna`. Error. Con la comilla son solo tres etiquetas en una caja.

`(list 1 2 3)`: lo mismo, pero evalúa los argumentos primero:

``` text
(list 1 (+ 1 1) 3)
; (1 2 3)

'(1 (+ 1 1) 3)
; (1 (+ 1 1) 3)
```

En el segundo caso `(+ 1 1)` simplemente se sienta ahí como lista. No un dos. `quote` impide la evaluación de la forma citada y su contenido. Esto trata de evaluación, no de un mecanismo que congele objetos. No modifiques destructivamente datos literales citados: las consecuencias son indefinidas. ¿Necesitas cambiar algo? Construye una lista fresca con `list`, o copia primero la estructura que piensas modificar. `list` evalúa las piezas, luego arma una lista nueva.

![Entrega la expresión. No la ejecutes. quote deja (+ 1 1) como datos aquí. Citar no hace seguros de modificar los datos literales.](assets/02-quote.jpg)

Entrega la expresión. No la ejecutes.
quote deja (+ 1 1) como datos aquí. Citar no hace seguros de modificar los datos literales.

Cabeza y cola. Una lista, como un cometa:

``` text
(first '(a b c))  ; A
(rest  '(a b c))  ; (B C)
(first '())       ; NIL
(rest  '(a))      ; NIL
```

Despacio

Una lista no es «un arreglo de tres celdas». Es un par: una cabeza y **el resto de la lista**. `(A B C)` se construye como «A, y también (B C)». `(B C)` es «B, y también (C)». `(C)` es «C, y también vacío». Vacío es `nil` o `'()`. Una nada para todos. Por eso `(rest (rest (rest '(a b c))))` da `NIL`. Quitaste la cabeza tres veces: no queda nadie. Los abuelos decían `car` y `cdr`. Son los mismos `first` y `rest`, solo que suenan como una avería. Los textos viejos son `car`/`cdr` por todas partes. Escribimos `first`/`rest` para que no parezca que la estación se armó en 1959. Aunque MODULE, honestamente, quizá sí.

Teclea la cadena, no seas perezoso:

``` text
(defparameter *rooms* '(airlock corridor reactor))
(first *rooms*)
(rest *rooms*)
(first (rest *rooms*))
(first (rest (rest *rooms*)))
```

`AIRLOCK`, `(CORRIDOR REACTOR)`, `CORRIDOR`, `REACTOR`. Acabas de caminar el pasillo a mano. Eso es toda la poesía de Lisp.

Pega un elemento al frente:

``` text
(cons 'airlock '(corridor reactor))
; (AIRLOCK CORRIDOR REACTOR)
```

`cons` es el constructor jefe del universo. No «añadir al final». Al **frente**. La lista vieja no cambia: obtienes una nueva. Comprueba:

``` text
(defparameter *tail* '(corridor reactor))
(cons 'airlock *tail*)
*tail*
```

`*tail*` sigue siendo `(CORRIDOR REACTOR)`. `cons` no clavó la esclusa en la caja vieja. Construyó una nueva. Eso importa cuando lleguemos a «una función no destroza lo que le entregaste».

Qué acaba de pasar

`(cons 'x nil)` da `(X)`. Un elemento sigue siendo una lista. `(cons 'x 'y)` da `(X . Y)`: un par con punto, no una lista «real». Una lista real termina en `nil`. Aún no construyas pares con punto a propósito. Si un punto aparece en la impresión, le diste a `cons` algo que no es una lista como segundo argumento. Vuelve, pon `'()` u otra lista.

Longitud: `(length lst)`. ¿Hay un reactor?: `(member 'reactor '(corridor reactor))` : devuelve la cola desde el hallazgo, o `nil` si alguien ya se llevó el reactor.

``` text
(member 'reactor '(airlock corridor reactor))
; (REACTOR)
(member 'garden '(airlock corridor reactor))
; NIL
```

No `t`. La cola. Cómodo y molesto a la vez. «¿Lo encontraste? Entonces desde aquí hasta el final». Para una pregunta sí/no la gente normalmente escribe `(not (null (member ...)))` : dos negaciones alrededor del hallazgo. O `if` y a vivir.

Recórrela:

``` text
(dolist (room '(airlock corridor reactor))
  (format t "room: ~a~%" room))
```

`~a`: imprímelo como un humano. `~%`: una línea nueva. `dolist` no construye una lista nueva, **hace**. Para imprimir: exactamente correcto. La recursión la dejamos para la lección cuatro; hoy `dolist` basta, y esto:

``` text
(loop for i from 1 to 5
      collect (* i i))
; (1 4 9 16 25)
```

`loop` en Common Lisp es un lenguajito dentro del lenguaje. Puedes amarlo, puedes temerlo. Para cuadrados: ámalo.

Otro `loop` sobre una lista con números: misión de mañana, pista de hoy:

``` text
(loop for room in '(airlock corridor)
      for i from 1
      do (format t "~a. ~a~%" i room))
```

Dos `for` caminan juntos. `do`: un trabajo secundario —imprimir—. `collect`: reunir valores en una lista resultado.

Tres ejemplos para que una lista se vuelva mano, no teoría.

Ejemplo A. Una sala nueva al frente del mapa:

``` text
(defun add-room (room rooms)
  (cons room rooms))
```

Ejemplo B. La segunda sala, si hay una:

``` text
(defun second-room (rooms)
  (first (rest rooms)))
```

Para `'()` y `'(only)` obtienes `nil`. No te caigas. Un pasillo vacío también es una respuesta.

Ejemplo C. ¿Está el nombre?:

``` text
(defun known-p (room rooms)
  (not (null (member room rooms))))
```

`(known-p 'reactor '(corridor reactor))` → `T`. `(known-p 'garden '(corridor reactor))` → `NIL`.

Mala idea

`(append '(a) '(b))` pega **copiando**. `(cons '(a) '(b))` da `((A) B)`: una lista en la cabeza, no una unión. Si esperabas `(A B)` y obtuviste paréntesis dentro, agarraste la función equivocada. Puedes tocar `append` una vez hoy y no enamorarte: para aprender, `cons` + `reverse` es más honesto, cuando llegues ahí.

Rómpelo. Teclea `(first 5)`. Error: 5 no es una lista. `(rest 'reactor)`: un símbolo no es una lista. `length` en un número: igual. Lisp no adivinará que «quisiste decir una caja». Pon una caja.

#### 5.2.2 Java: un arreglo, una lista que crece, un bolsillo con etiquetas


Un arreglo es una caja con tres nidos, y los nidos no aparecen de la nada:

``` text
int[] temps = {18, 21, 7};
temps[0] = 19;
for (int t : temps) {
    System.out.println(t);
}
```

Despacio

`int[]`: «una fila de enteros». Las llaves al crear: los valores de arranque. Índice desde **cero**: el primer nido es `temps[0]`. El tercero es `temps[2]`. `temps[3]`: `ArrayIndexOutOfBoundsException`, una mano contra la pared. El bucle `for (int t : temps)`: «para cada uno, no pienses en el índice». Cuando necesitas el índice, el viejo `for (int i = 0; i < temps.length; i++)`.

La longitud del arreglo es el campo `.length`, no un método. En una cadena, el método `.length()`. En un `ArrayList`, el método `.size()`. Tres nombres para una misma idea. A Java le gusta que tropieces y recuerdes.

Una lista a la que puedes seguir añadiendo: `ArrayList`:

``` text
import java.util.ArrayList;
import java.util.List;

List<String> rooms = new ArrayList<>();
rooms.add("airlock");
rooms.add("corridor");
rooms.add("reactor");
System.out.println(rooms.get(1));
System.out.println(rooms.size());
```

Qué acaba de pasar

`List<String>`: «una lista de cadenas». Los ángulos: qué bestia metemos dentro. Eso es un **genérico**, palabra para la entrevista. Luego intentas `rooms.add(3)` y el oficinista protesta: 3 no es una cadena. `get(1)`: el segundo elemento, porque cero. `size()`: cuántos hay ahora, no «cuántos caben». Cabrá mucho. Se acaba la memoria antes de que `ArrayList` diga «no». A la izquierda `List`, a la derecha `new ArrayList`. El plano dice «lista», el hierro es «una lista sobre un arreglo». No pienses todavía por qué. Mañana será igual con `Task` y `new Task`.

Tirar por número:

``` text
rooms.remove(0);
```

Cero otra vez: el primero. La gente cuenta desde uno. Tu TODO en la misión tiene que hablar con gente: escriben `del 1`, tú haces `remove(0)` por dentro. Si lo olvidas, borrarás la línea equivocada y la antena esperará otro turno.

Un bolsillo «clave → valor»:

``` text
import java.util.HashMap;
import java.util.Map;

Map<String, Integer> energy = new HashMap<>();
energy.put("reactor", 80);
energy.put("antenna", 20);
System.out.println(energy.get("reactor"));
System.out.println(energy.get("garden"));
```

Qué acaba de pasar

`put` pone, `get` saca. Sin clave: `null`, no un error. `null` es «aquí no hay nadie», primo más malo de `nil`: llámale un método y obtienes `NullPointerException`. La estación no cae del espacio. Cae del «pensé que ahí había un número». `Integer`, no `int`, en los ángulos del mapa: las colecciones guardan objetos. Java envolverá `80` en un objeto y lo desenvolverá solo. No le temas todavía. No metas `null` en un `int`: no cabe. En `Integer` sí cabe, y luego explota en la aritmética.

Recorre el mapa:

``` text
for (Map.Entry<String, Integer> e : energy.entrySet()) {
    System.out.println(e.getKey() + " " + e.getValue());
}
```

Clave, valor, par. No memorices `Entry` como una ciencia aparte. Es «una etiqueta del bolsillo durante el bucle».

Mala idea

No aprendas cada colección como la tabla de multiplicar. `ArrayList` y `HashMap` cubren casi todo el sufrimiento de un júnior. El resto aparecerá cuando de verdad lo necesites.

El juego de Java de hoy es una lista de tareas en la consola. Añadir, mostrar, borrar por número. Como en la nevera, salvo que la nevera es un arreglo en memoria y al apagar se olvida todo.

Un esbozo del bucle de comandos: no lo copies a ciegas, termínalo tú en la misión:

``` text
import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public class Todo {
    public static void main(String[] args) {
        List<String> tasks = new ArrayList<>();
        Scanner in = new Scanner(System.in);
        while (true) {
            System.out.print("> ");
            String line = in.nextLine().trim();
            if (line.equals("quit")) {
                break;
            }
            System.out.println("I only know quit so far, the rest is your quest");
        }
    }
}
```

Despacio

`while (true)`: gira hasta el `break`. `nextLine()`: la línea entera, no una palabra. `.trim()`: corta los espacios de los bordes, la gente los pone. `equals`, no `==`. El prompt `>` es para que se vea que el programa espera, no que se colgó. En la estación, colgado y esperando se parecen si no parpadeas.

Analizar la línea `add fix the airlock`: la primera palabra es el comando, el resto es el texto. `split(" ", 2)` corta en **dos** partes: comando y cola. Sin el dos, `"fix the airlock"` se desarma en tres palabras y la esclusa se pierde.

``` text
String[] parts = line.split(" ", 2);
String cmd = parts[0];
String rest = parts.length > 1 ? parts[1] : "";
```

El ternario `? :` es un `if` de una línea que **devuelve** un valor. Como Lisp. A veces viene bien. A veces la gente escribe una sábana con él. Hoy: dos ramas, perfecto.

#### 5.2.3 Si se rompió: listas y entrada

**`cannot find symbol: ArrayList`.** Falta el import. Dos líneas: `List` y `ArrayList`, ambos de `java.util`.

**`Index 3 out of bounds for length 3`.** Tres elementos: índices 0, 1, 2. ¿Restaste uno? ¿No? Imprime `size()` y el número que envió el humano, **antes** de `remove`.

**`InputMismatchException` de ayer, hoy `nextLine` tras `nextInt`.** Si mezclas `nextInt()` y `nextLine()`, el Enter vive en el búfer y un «comando vacío» llega solo. Hoy toda la entrada es `nextLine`. Números desde texto: `Integer.parseInt`. Atrapa `NumberFormatException`: di «un número, por favor» y sigue girando.

**`add` vacío.** El humano escribió `add` sin texto. Decide: un error, o una tarea con nombre vacío. El nombre vacío te explotará la cabeza después. Mejor «hace falta una palabra» ahora mismo.

Mac, Windows, WSL

Mismo arranque: `javac Todo.java && java Todo` en Mac y en WSL. En Windows, `&&` en cmd.exe funciona en versiones nuevas; si no, dos comandos seguidos. IntelliJ: la flecha verde sobre `main`. No mantengas dos arranques a la vez: dos `Scanner` sobre una entrada, un circo.

Tres pasadas a mano antes de las misiones.

1.  Un arreglo de tres temperaturas, cambia la del medio, imprímelas todas. Asegúrate de que `temps[1]` es la del medio.
2.  `ArrayList`: tres `add`, `get(0)`, `remove(0)`, imprime otra vez. El primero se fue, el antiguo segundo se volvió cero. Las listas son densas, sin huecos.
3.  `HashMap`: dos módulos, `get` de uno real y de uno inventado. El segundo es `null`. Imprime esa palabra con tus ojos, hazte amigo.

Misión 2.L1 · Lisp

`rooms-report`: una lista de salas, cada una con un número desde uno. `loop for room in lst for i from 1` es tu amigo.

Misión 2.L2 · Lisp

`has-reactor-p`: `t` si la lista tiene `reactor`. La cola `-p` en nombres de lisperos significa «una pregunta, sí o no». Lindo, ¿no?

Misión 2.L3 · Lisp

`prepend-airlock`: pega `'airlock` al frente de cualquier lista de salas con `cons` y devuelve la lista nueva. No cambies la vieja: comprueba que la original queda igual tras la llamada. Luego `(length ...)` de la nueva: uno más. Si la longitud es la misma, devolviste lo que no era.

Misión 2.J1 · Java

Comandos: `add text`, `list`, `del number`, `quit`. Viven en `ArrayList<String>`. En `list`, muestra números desde uno, como la gente. Para `del number`, primero comprueba el rango `1..size()`, luego resta uno para obtener el índice de la lista. Mantén distintos el número mostrado y el índice.

Misión 2.J2 · Java

`HashMap` nombre → edad. Imprime a quien tenga más de 18. Datos fijos en el código, no hace falta entrada. La estación comprueba quién puede subir al puente.

Misión 2.J3 · Java

Un mapa sala → energía (`HashMap<String, Integer>`). Imprime solo las de energía estrictamente menor que 30. Al menos tres claves en los datos. La salida vacía también es una respuesta si todos están alimentados; entonces baja un número y vuelve a correr para ver una línea.

Escóndelo en GitHub

Commit `week2: lists and todo`. Sí, un TODO en la semana dos. Todos empezaron así, incluso los que mienten.

Al final del turno el pasillo en la pantalla coincide con el pasillo tras tu espalda. Casi. La lista aún tiene `garden`, y tras la escotilla hay cajas. Los datos aún tienen el pasado viejo. Todavía no reparas la estación. Reparas la lista. Eso ya es el trabajo.

### 5.3 Lección 3. Funciones que no parlotean de más

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

Hoy en la estación ·  2 h 40 min

Lisp: una función, un trabajo, `let` dentro, un poco de `mapcar`.  
Java: una clase `Task`, una caja `TaskStore`, un `main` flaco.  
Ayer las tareas eran cadenas. Hoy son **cosas** con campos.

Tercera guardia. El capitán no quiere «cadenas en la nevera». Un trabajo debe tener número, nombre y marca de «hecho». Y la energía no debe irse a negativo cuando arreglas la antena. Energía negativa en MODULE no es contabilidad. Son ojos de buey oscuros.

#### 5.3.1 Lisp: un trabajo, una función

Una buena función hace una cosa y **devuelve** una respuesta. Imprimir, fuera, si puedes. Si no, nunca reutilizas el código, solo lo admiras en la terminal.

``` text
(defun clamp (n lo hi)
  (cond
    ((< n lo) lo)
    ((> n hi) hi)
    (t n)))

(defun spend (energy cost)
  (clamp (- energy cost) 0 100))
```

Despacio

`clamp`: aprieta un número entre suelo y techo. Bajo el suelo: el suelo. Sobre el techo: el techo. Si no, el número mismo. `spend` no sabe apretar: resta y pregunta a `clamp`. Si mañana hay que apretar 0..1 y no 0..100, arreglas un solo sitio. Llama `(spend 10 40)`. ¿Esperabas −30? Obtienes 0. El reactor no da crédito. `(spend 80 10)` → 70. `(clamp 150 0 100)` → 100. Tres llamadas, tres bordes.

Unos nombres locales para no volverte loco:

``` text
(defun docking-score (speed fuel)
  (let ((speed-part (if (< speed 5) 10 0))
        (fuel-part (if (> fuel 20) 5 0)))
    (+ speed-part fuel-part)))
```

Qué acaba de pasar

`let` calcula los valores iniciales de izquierda a derecha, antes de establecer ninguno de sus nuevos enlaces. Así que un inicializador no puede usar un nombre local nuevo de su vecino. Si necesitas esa cadena: `let*`. Hoy ambas piezas vienen de los argumentos. La suma son puntos de atraque. La función se queda callada. Quien la llame imprimirá.

``` text
(docking-score 3 30)
; 15
(docking-score 9 30)
; 5
(docking-score 3 5)
; 10
(docking-score 9 5)
; 0
```

Cuatro combinaciones de dos interruptores. Una tabla de verdad, solo que sobre la esclusa. Si te da pereza comprobar a mano, comprueba igual. Las funciones mienten más bajo que la gente.

No toques `&optional` todavía. Si te lo encuentras, la vida te lo trajo.

Una función puede recibir **otra** función. Pronto, pero verlo una vez sirve, como un truco de magia:

``` text
(mapcar #'evenp '(1 2 3 4))
; (NIL T NIL T)
```

Despacio

`mapcar` camina y aplica. `#'evenp`: el objeto función, no una llamada. `evenp` pelado aquí es una referencia a variable; sin enlace, da error de variable no enlazada. `'evenp` también funciona aquí como símbolo que nombra la función global, pero `#'evenp` deja clara la intención. El resultado es una lista nueva de respuestas. La original `(1 2 3 4)` queda intacta. Otra vez: no destrozamos la caja, armamos otra.

Si eso te encendió, es un puente a SICP. Si no, vive en paz: llegaremos a `mapcar` a mano después.

Dos gestos vecinos más.

``` text
(defun recharge (energy delta)
  (clamp (+ energy delta) 0 100))

(defun simulate (costs)
  (let ((e 100))
    (dolist (c costs)
      (setf e (spend e c)))
    e))
```

`setf`: cuelga un valor nuevo en un sitio. Aquí el sitio es la local `e`. `(simulate '(10 20 80))`: 100−10=90, 90−20=70, 70−80=0. Nada negativo. `dolist` camina, `setf` actualiza, al final `e` es la respuesta de todo el `let`.

Mala idea

Imprimir dentro de `spend` es un favor que muerde. ¿Quieres sumar los costes sin imprimir? Ya no puedes, `format` está clavado. Separa: calcular / imprimir. `render` devuelve una cadena, `print-...` imprime. La misión 3.L2 trata justo de eso, no de lo bonito.

Rompe `clamp`: intercambia `lo` y `hi`. `(clamp 5 10 0)`. La escalera `cond` puede devolver un milagro. Escribe dos llamadas en el REPL hasta ver que la respuesta está mal. Luego déjalo como estaba.

#### 5.3.2 Java: el plano y el pedazo de metal

Ayer las tareas eran cadenas. Hoy son **cosas** con campos. Cómo distingues una llave de una cuerda, aunque ambas «estén en una caja».

``` text
public class Task {
    private final int id;
    private String title;
    private boolean done;

    public Task(int id, String title) {
        this.id = id;
        this.title = title;
        this.done = false;
    }

    public int getId() { return id; }
    public String getTitle() { return title; }
    public boolean isDone() { return done; }
    public void complete() { this.done = true; }
}
```

Despacio

Una clase es un plano. Hasta que hay un `new`, no hay tarea en memoria. `new Task(1, "fix the antenna")`: ahora es hierro. Tres campos. `private` esconde: desde fuera no puedes escribir `t.id = -7`. Eso no es burocracia. Es para que en un mes tú mismo no asignes `id = -7` a las tres de la mañana. `final` en `id`: colgado una vez en el constructor, no lo toques más. El título puedes cambiarlo (si añades un setter), el número no. `this.id = id`: «el campo de este objeto = el parámetro». Sin `this`, `id = id` asigna el parámetro a sí mismo. Aquí el compilador atrapa el error porque el campo final nunca se inicializó; con un campo no final, ese error podría quedarse callado. Los getters son agujeros hacia fuera «para mirar». `complete()` es un agujero «para hacer». No `setDone(true)` desde la calle: un verbo. La tarea misma sabe volverse hecha.

Dos objetos, dos pedazos de metal:

``` text
Task a = new Task(1, "antenna");
Task b = new Task(2, "airlock");
a.complete();
System.out.println(a.isDone());
System.out.println(b.isDone());
```

`true` y `false`. Arreglar la antena no cierra la esclusa. Obvio en la vida. En código solo es obvio si son **distintos** `new`.

Una caja para tareas:

``` text
import java.util.ArrayList;
import java.util.List;

public class TaskStore {
    private final List<Task> tasks = new ArrayList<>();
    private int nextId = 1;

    public Task add(String title) {
        Task t = new Task(nextId++, title);
        tasks.add(t);
        return t;
    }

    public List<Task> all() {
        return tasks;
    }
}
```

Qué acaba de pasar

`nextId++`: entrega el número actual, luego suma uno. Primera tarea: id 1, segunda: 2. La lista de dentro es `private`. Desde fuera, nada de `tasks.add` saltándose el registro: solo por `add(title)`, para que el número siempre venga de la tienda y no de un invitado de la calle. `all()` por ahora devuelve **la misma** lista, no una copia. Un invitado puede hacer `store.all().clear()` y llorarás. En la lección 7 aparece `List.copyOf`. Hoy nota el olor. Puedes devolver ya una copia si te pica la conciencia: `return new ArrayList<>(tasks)`.

`main` da órdenes. Las reglas viven en `Task` y `TaskStore`. Si `main` es más largo que la pantalla, la estación te mira con reproche.

``` text
public class TodoApp {
    public static void main(String[] args) {
        TaskStore store = new TaskStore();
        store.add("fix the antenna");
        store.add("close the hatch");
        for (Task t : store.all()) {
            System.out.println(t.getId() + " " + t.getTitle());
        }
    }
}
```

Tres archivos: `Task.java`, `TaskStore.java`, `TodoApp.java`. Tres planos. Compílalos todos:

``` text
javac Task.java TaskStore.java TodoApp.java
java TodoApp
```

IntelliJ puede compilarlos por ti. `javac TodoApp.java` también puede encontrar y compilar archivos fuente dependientes en el mismo directorio. `cannot find symbol: class TaskStore` significa que la fuente o la clase compilada requerida no se encontró donde busca el compilador, o su nombre/paquete no coincide. Listar los tres archivos explícitamente hace más fácil ver esta primera corrida.

Ley de la estación

Saca un pedazo a un método en cuanto `main` empiece a dar vergüenza. En dos meses el mismo instinto no te dejará meter una vida entera en un controlador de Spring.

Buscar por id: una mano que necesitarás en la misión `done`:

``` text
public Task findById(int id) {
    for (Task t : tasks) {
        if (t.getId() == id) {
            return t;
        }
    }
    return null;
}
```

Encontrada: devuélvela. No encontrada: `null`. Llama `complete` sobre `null`: pum. Así que en `done`: primero busca, luego `if (t == null) { dilo; } else { t.complete(); }`.

Mala idea

`==` para `int`: correcto, son números. `==` para `String title`: la trampa otra vez. Compara campos cadena con `.equals`. El id es un número, respira.

#### 5.3.3 Si se rompió: objetos y varios archivos

**`The public type Task must be defined in its own file`.** Dos `public class` en un `.java`. O quitas `public` del segundo (no lo hagas), o dos archivos. Una clase pública, un archivo con el mismo nombre.

**`constructor Task in class Task cannot be applied to given types`.** Llamaste `new Task("antenna")` y el constructor quiere `(int, String)`. El número no aparece solo: lo reparte `TaskStore`.

**`id has private access`.** Estás escribiendo `t.id` desde `main`. Ve a `getId()`. Para eso está el agujero.

**Tareas con el mismo id.** Hiciste `new Task` en `main` a mano y pusiste unos tú mismo. Luego `done 1` marca la que no es. Que solo `nextId` reparta números.

**`javac TodoApp.java` solo, sin los demás.** En la misma carpeta tienen que estar los `.java` dependientes, o ya los `.class`. Más fácil compilar `*.java` (Mac/WSL). En Windows en cmd: `javac *.java` también suele funcionar.

Tres corridas.

1.  Dos `add`, imprime los ids. Espera 1 y 2, no 0 y 1. Si salen ceros, `nextId` empezó en cero, la gente en la estación cuenta desde uno, el capitán gritará.
2.  `complete` en la primera, imprime `isDone` de ambas. Solo la primera es `true`.
3.  `findById(99)`: `null`. Imprímelo explícitamente `System.out.println(store.findById(99));`: verás la palabra `null`. Hazte amigo antes de que aparezca en Spring.

Misión 3.L1 · Lisp

`spend` y `recharge`: energía 0..100. `simulate`: una lista de costes, empieza en 100, devuelve lo que queda. No vayas a negativo: el reactor no lo apreciará.

Misión 3.L2 · Lisp

`render-room` devuelve una cadena. `print-rooms` solo imprime. Separa «qué decir» de «cómo imprimir en la terminal».

Misión 3.L3 · Lisp

Lleva `docking-score` del texto a tu propio archivo y añade un tercer parámetro `angle` (ángulo de aproximación). Si el valor absoluto del ángulo es menor que 10: otros +3 puntos. Comprueba cuatro o cinco combinaciones en el REPL, escribe los resultados como comentarios. Valor absoluto: `(abs angle)`.

Misión 3.J1 · Java

El TODO de ayer, sobre `Task` y `TaskStore`. El comando `done number` marca una tarea. El número es ese id, no «la tercera desde el final, lo siento».

Misión 3.J2 · Java

Un campo `priority`. `list` imprime prioridad, id, título. Ordenar puede esperar a mañana. Hoy al menos ves que la antena importa más que «lavar el ojo de buey».

Misión 3.J3 · Java

`TaskStore.findById`. Sin tarea: imprime `missing`, no un NPE. El comando `show number` usa este método. Dos archivos mínimo: lógica en el almacén, entrada en `main`. Si `findById` vive en `TodoApp`, escondiste al oficinista en el guardia de la escotilla.

SICP · ábrelo solo si pica

Esconder campos es el mismo gesto que «constructores y selectores» en SICP. Scheme en vez de Java, misma idea.

Al final de la guardia una tarea tiene nombre y número, la energía tiene suelo y techo, y `main` tiene una oportunidad de adelgazar. El capitán pregunta: «y tras un reinicio, ¿la lista vive?». Honestamente dices «no». Mañana: el disco. Hoy: objetos. No te adelantes, aunque pique.

### 5.4 Lección 4. Recursión, archivos y «dilo en voz alta»

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

Hoy en la estación ·  2 h 40 min

Lisp: parar en una lista vacía, un paso sobre la cola, un papelito.  
Java: `Files`, `Path`, `try` / `catch`, nada de `catch` vacío.  
Control de la semana: diez minutos en voz alta sin espiar el código.

Cuarta guardia. De noche las luces parpadearon: programado, MODULE lo hace una vez al día, nadie sabe por qué. El TODO en memoria murió. El capitán dijo la palabra «archivo» como si fuera un hechizo de una raza antigua. No es un hechizo. Son letras en un disco.

En paralelo, Lisp quiere que aprendas a caminar una lista sin `dolist`, con tus propios pies. No para reemplazar `loop`. Para que algo haga clic en tu cabeza: una lista es una muñeca rusa.

#### 5.4.1 Lisp: una función que se muerde la cola, a propósito

Recursión: te llamas a ti mismo sobre un pedazo **más pequeño**. Una lista: vacía, para; si no, haz algo con la cabeza y repite con la cola. Como limpiar un pasillo: una sala, luego el resto.

``` text
(defun count-rooms (lst)
  (if (null lst)
      0
      (+ 1 (count-rooms (rest lst)))))
```

Despacio

Despliega `'(a b c)` en papel. Despliégalo de verdad. `(count-rooms '(a b c))` = `1 + (count-rooms '(b c))` `(count-rooms '(b c))` = `1 + (count-rooms '(c))` `(count-rooms '(c))` = `1 + (count-rooms '())` `(count-rooms '())` = `0`, porque `(null lst)`: «aquí ya no queda nadie». Montaje hacia atrás: 0, más 1 es 1, más 1 es 2, más 1 es 3. Sin papel, la mitad de la gente decide que esto es magia. No es magia. Son muñecas rusas.

![Lista más pequeña. Más cerca del almuerzo. Cada llamada recibe un problema más pequeño; la lista vacía devuelve 0. Estas bandejas representan llamadas.](assets/03-recursion.jpg)

Lista más pequeña. Más cerca del almuerzo.
Cada llamada recibe un problema más pequeño; la lista vacía devuelve 0. Estas bandejas representan llamadas.

Llámala:

``` text
(count-rooms '())
(count-rooms '(airlock))
(count-rooms '(airlock corridor reactor))
```

0, 1, 3. Si la vacía dio error: no hay parada. Si la de tres gira para siempre: no estás haciendo `rest`, estás mordiendo la misma lista.

Suma con el mismo gesto:

``` text
(defun sum-list (lst)
  (if (null lst)
      0
      (+ (first lst) (sum-list (rest lst)))))
```

`(sum-list '(10 20 80))` → 110. Cabeza más la suma de la cola. La parada es cero, porque la suma de nadie es cero. Para un máximo la parada **no** es cero: el máximo de una lista vacía es una pelea filosófica que perderemos. Así que `max-list` en la misión: la lista no está vacía. Parada: sin cola, la respuesta es la cabeza.

Qué acaba de pasar

Olvida la parada o `rest` y tarde o temprano SBCL escribirá `Control stack exhausted`. Traducción: «me cansé de repetir tu hechizo». La pila es un montón de llamadas sin cerrar. Cada llamada sin `rest` pone otro plato. Los platos se acaban. Ctrl+C, arregla la parada.

Un despliegue más, ya sobre un filtro: la idea de la misión 4.L2:

``` text
(defun filter-positive (lst)
  (cond
    ((null lst) nil)
    ((> (first lst) 0)
     (cons (first lst) (filter-positive (rest lst))))
    (t (filter-positive (rest lst)))))
```

Despacio

Vacía: vacía. Cabeza positiva: `cons` sobre la cola filtrada. Cabeza negativa o cero: **no** la pongas, devuelve solo la cola. `(filter-positive '(3 -1 4 0 -8))` debería dar `(3 4)`. Cero no es mayor que cero, al espacio. Los negativos también. Si olvidaste `cons` y solo escribes recursión, obtienes `nil`, tiraste todo. Si `cons` sin recursión: un elemento. Dos piezas: qué hacer con la cabeza, y siempre la cola.

`mapcar` ya sabe caminar una lista. Escribe tu propia recursión hasta que haga clic. Luego podrás ser perezoso con cultura.

Rómpelo por diversión:

``` text
(defun bad-count (lst)
  (+ 1 (bad-count lst)))
```

No la llames sobre una larga. Llámala sobre `'()` y arrepiéntete rápido. Sin `rest`, sin parada. Un incendio de entrenamiento.

Optimización de llamada de cola, acumuladores: este mes no. Si lo leíste en internet y pica: puedes. Si no lo leíste: vive. Lo principal es la parada y un pedazo más pequeño.

#### 5.4.2 Java: cuando el disco dice «no»

El archivo no se abrió, un humano escribió «pshh» en vez de un número: Java lanza una **excepción**. Atrapa una concreta, no «todo en un saco».

``` text
import java.nio.file.Files;
import java.nio.file.Path;
import java.io.IOException;
import java.util.ArrayList;
import java.util.List;

public class TaskFile {
    public static void save(List<String> lines, Path path) throws IOException {
        Files.write(path, lines);
    }

    public static List<String> load(Path path) throws IOException {
        if (!Files.exists(path)) {
            return new ArrayList<>();
        }
        return Files.readAllLines(path);
    }
}
```

Despacio

`Path` es «dónde vive», no el montón de bytes mismo. `Path.of("tasks.txt")`: un archivo en la carpeta **actual** del proceso. La carpeta actual en IDEA puede no ser la que crees: mira Run Configuration → Working directory. Si no, guardarás en la raíz del proyecto o en `out/`, y luego «el archivo desapareció». `throws IOException`: honesto, «puedo tropezar con el disco». El método no finge ser todopoderoso. Quien lo llama decide. Sin archivo en `load`: lista vacía, no un choque. Primer arranque del programa en una estación fresca: no hay archivo, y eso no es un accidente.

En `main`:

``` text
try {
    TaskFile.save(titles, Path.of("tasks.txt"));
} catch (IOException e) {
    System.err.println("could not write: " + e.getMessage());
}
```

Qué acaba de pasar

`try`: un corral donde puede explotar. `catch`: qué hacer si explotó **exactamente esto**. `System.err`: el flujo para errores, no para la salida ordinaria. En una terminal simple se ve igual. Después en los logs (mes 2) se separarán. `e.getMessage()`: una queja corta. A veces sirve todo el `e.printStackTrace()`: el montón de quién llamó a quién. Esta semana basta un mensaje más «el archivo no se escribió».

En Windows igual puedes escribir la ruta como `tasks.txt` en la carpeta actual. No alimentes a `Path.of` con un `C:\` salvo que debas. Las barras invertidas en una cadena Java son el infierno: `"C:\\Users\\..."` o mejor `"C:/Users/..."`. O no. Una ruta relativa.

Mala idea

Un `catch (Exception e) {}` vacío: esconder el fuego bajo una alfombra. La alfombra arderá después, en la demo. Atrapa `IOException` y `NumberFormatException` donde viven, no «todo».

`Scanner.nextInt()` sobre letras lanza `InputMismatchException` y deja el token malo en la entrada. Si reintentas, consume esa línea mala con `in.nextLine()` en el catch primero, o chocarás con las mismas letras otra vez. Más simple para esta consola: lee una línea y analízala, como se sugirió en la lección 1:

``` text
String raw = in.nextLine().trim();
try {
    int n = Integer.parseInt(raw);
    // n is honest
} catch (NumberFormatException e) {
    System.out.println("that's not a number");
}
```

Mac, Windows, WSL

El archivo aparecerá donde hayas lanzado la JVM. Mac/WSL: `pwd` antes de `java TodoApp`. Windows PowerShell: `pwd` también. Encontraste `tasks.txt` en un sitio raro: no es magia, es el directorio de trabajo. Mueve el arranque o deletrea la ruta una vez, escríbela en el README.

El formato en disco es tonto y honesto: una tarea, una línea. La prioridad después, cuando lo básico respire. Hoy:

``` text
fix the antenna
close the hatch
```

Lees las líneas → para cada una, `store.add(line)`. Los ids se repartirán otra vez 1, 2, 3. Tras un reinicio los números pueden no coincidir con «cómo era en papel ayer» si borraste del medio. Para la semana 4 está bien. Dilo en el README, no lo escondas. Este primer formato conserva solo títulos: `done` vuelve a ser false y la prioridad aún no se guarda. Dilo también en el README; conservar todos los campos necesita un formato más rico.

Escribe al `quit`:

``` text
List<String> titles = new ArrayList<>();
for (Task t : store.all()) {
    titles.add(t.getTitle());
}
TaskFile.save(titles, Path.of("tasks.txt"));
```

No olvides: `save` declara `IOException`. El método que llama debe atraparla o declararla con `throws`, si no el código no compilará. Para esta consola, atrápala alrededor del guardado y dile al humano si el archivo no se escribió.

#### 5.4.3 Si se rompió: archivos y excepciones

**`Unhandled exception: IOException`.** El método llama a `save`, pero él mismo ni `throws` ni `try`. El compilador tiene razón. O propagas, o atrapas. En `main` normalmente atrapas: el usuario no necesita una pila como única respuesta, pero tampoco puedes quedarte callado.

**`NoSuchFileException` al escribir.** El directorio no está. `tasks.txt` en una carpeta `data/`, y nunca creaste `data/`. O escribes en la actual, o `Files.createDirectories`. Por ahora: la actual.

**Cirílico como caracteres basura.** Raro en Java 21, pero si abriste el archivo en Notepad con la codificación equivocada, no culpes a `Files`. IntelliJ y una terminal moderna suelen ser UTF-8. El viejo cmd.exe puede ser un circo. WSL y macOS Terminal están más tranquilos.

**`AccessDeniedException`.** El archivo está abierto en Excel / Notepad con bloqueo, o la ruta está en «Program Files». No escribas en carpetas del sistema.

Dos corridas de disco.

1.  Guarda dos líneas, sal del programa, abre `tasks.txt` con tus ojos en un editor. ¿Las letras bien? Bien. Mal: codificación, o el archivo equivocado.
2.  Borra el archivo, lanza, no choques, añade una tarea, `quit`, el archivo nace. Primer día en la estación.

#### 5.4.4 Control de la semana: un gato servirá

Diez minutos en voz alta: a un gato, a una nota de voz, lo que sea. Cómo está construido `TaskStore`, dónde está la lista, dónde está el archivo, qué pasa si no hay archivo. No puedes sin espiar el código: renombra los métodos para que la historia empiece a moverse. Los nombres que da vergüenza decir en voz alta suelen ser también una mentira.

Una chuleta para la voz, no leas de la página: comprueba que recuerdas:

- Una tarea es un objeto, no una cadena. Tiene id, title, done.
- El almacén guarda la lista y reparte ids.
- El archivo es un cerebro de repuesto para cuando las luces parpadean.
- Una lista Lisp es cabeza y cola, la recursión para en `nil`.

Si te atascas en «bueno, hay un ArrayList»: no basta. Di **por qué** el almacén, no `main`.

Misión 4.L1 · Lisp

`max-list` por recursión, lista no vacía. Sin `apply` y sin `reduce`. A manos desnudas, como un mecánico.

Misión 4.L2 · Lisp

`filter-positive`: solo números mayores que cero. Recursión. Los negativos pueden volar al espacio.

Misión 4.L3 · Lisp

`rooms-length`: tu propio `length` por recursión, sin llamar a `length`. Compara contra `(length lst)` en `'()`, `'(a)`, una lista larga. Si no coinciden: la parada o `rest`. Bonus: `find-room`, que devuelve la cola desde el hallazgo, como `member`, también por recursión.

Misión 4.J1 · Java

Al `quit` escribe `tasks.txt`, al arrancar léelo. Una tarea, una línea. Sin archivo: vive con una lista vacía, no choques.

Misión 4.J2 · Java

README: cómo correr, qué comandos, una sesión de ejemplo. Esto no es «después». Sin README tu programa es una caja sin bisagra.

Misión 4.J3 · Java

En el README un párrafo aparte «si se rompió»: sin JDK, `cannot find symbol`, sin archivo al arrancar, `InputMismatch` / entrada no numérica. Una frase por desastre: qué **ver** y qué **hacer**. Comprueba abriendo el README en un teléfono: ¿se entiende sin IDEA en la pantalla?

Escóndelo en GitHub

Commit `week4: standalone java program`. Que otro lo abra (o tú desde otra máquina: Mac, Windows, da igual) y desde el README entienda dónde apretar.

SICP · ábrelo solo si pica

Recursión sobre listas: pedazos de 1.1–1.2, si tú mismo preguntaste «por qué funciona esto», no «tengo que pasar SICP».

Sabotaje del domingo

Dibuja en papel la lista `'(airlock corridor reactor)` como una cadena de cajas con flechas «cola». Al lado pon un `ArrayList` de tres cadenas: celdas en fila numeradas 0, 1, 2. No son lo mismo. Pero ambas responden «qué hay en nuestro pasillo».

Las luces parpadearon otra vez. Reiniciaste el programa: la lista está ahí. El capitán no te elogió: en MODULE, el elogio se parece a la ausencia de sirena. Cuatro semanas. Tu propia consola. GitHub. Sin Spring. Puedes exhalar y no instalar Kafka «para engordar el currículum». El mes que viene la Tierra empezará a tocar por HTTP. Por ahora: té. Alguien igual se tomó el café.

## 6 Mes 2. Ya responde por la red

Para la semana ocho tienes un pequeño servidor web en Spring Boot. Los datos aún están en memoria: reinicio y todo olvidado, como un sueño tras un turno de noche. Pero puedes ver HTTP, y dejas de creer que «internet» es un botón. Lisp: lambdas, caminatas sobre listas, bolsillitos alist. Y tests: un programa que agarra a tu programa de la oreja.

La estación MODULE aprendió a recordar una lista de tareas en disco. La Tierra no puede ver eso. La Tierra envía cartas. Las cartas se llaman HTTP, y no son magia, son texto. Si el texto asusta, léelo en voz alta. No asustará más. Se aclarará.

Cuatro guardias. Tras ellas: una dirección en el navegador que responde no «no se puede acceder a este sitio», sino JSON. Una fiesta modesta. No pongas Kafka en el pastel.

Hoy en la estación ·  2 h 40 min

Lisp: `lambda`, `mapcar`, alist, tu propia «respuesta del servidor» como cadena, un poco de logging.  
Java: JUnit, una rama de Git, Spring Web, un controlador delgado, un servicio, un log.  
Al final del mes: un README con curl, tests, `GET`/`POST`, un filtro `done`. Memoria, no una base de datos. La base de datos es el mes que viene, cuando te la hayas ganado.

### 6.1 Lección 5. Tests y git que no da miedo abrir

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

Hoy en la estación ·  2 h 40 min

Lisp: una función sin nombre, `remove-if` / `find-if`, pares en una alist.  
Java: Maven, un test rojo, luego verde. Una rama, no directo a `main`.  
Un inspector de la Tierra prometió «mirar el repo». El inspector eres tú, en una semana.

Quinta guardia. Alguien (no tú) arregló `complete` para que no haga nada, pero compila. En la estación eso se llama «optimismo». Un test es el derecho a decir «eso está mal» sin gritar por el intercomunicador.

#### 6.1.1 Lisp: una función sin nombre, porque da pereza

A veces necesitas una función una vez, como un vaso de papel. Un nombre para ella es burocracia. Entonces `lambda`:

``` text
(mapcar (lambda (n) (* n 10)) '(1 2 3))
; (10 20 30)
```

Despacio

`lambda`: «aquí hay un cuerpo, no le daré nombre». Lista de parámetros `(n)`, cuerpo `(* n 10)`. `mapcar` toma cada elemento, se lo da a la lambda, reúne las respuestas. El mismo gesto que `#'evenp` en la lección 3, solo que la función no está en el manual de la estación: la pegaste en el sitio. Llama también `(mapcar (lambda (n) n) '(1 2 3))`. Obtienes una copia. La lambda identidad. Inútil y tranquilizadora: ves que camina un elemento, no «magia de mapcar».

Más:

``` text
(remove-if (lambda (n) (< n 0)) '(3 -1 4 0 -8))
; (3 4 0)

(find-if (lambda (room) (eq room 'reactor))
         '(airlock corridor reactor))
; REACTOR
```

Qué acaba de pasar

`remove-if` tira a quien la lambda dé no-`nil`. Los negativos volaron, el cero se quedó: `(< 0 0)` es `nil`. `find-if`: el primero que coincidió. Ninguno: `nil`. `eq` compara símbolos. Cadenas: no `eq`, para cadenas `string=`. Ahora tenemos símbolos-etiqueta, `eq` es honesto.

Un umbral de energía con una lambda, sin `defun` aparte:

``` text
(remove-if (lambda (n) (< n 30)) '(80 20 55 10))
; (80 55)
```

Y al revés, quédate con los hambrientos:

``` text
(remove-if-not (lambda (n) (< n 30)) '(80 20 55 10))
; (20 10)
```

`remove-if-not`: doble negación en el nombre, pero se lee «quédate con los que…». Dos nombres, una familia. No aprendas cada `*-if` de golpe. Estos dos durarán la guardia.

Una lista de asociación es una lista de pares. El bolsillo de los pobres:

``` text
(defparameter *energy*
  '((reactor . 80) (antenna . 20) (life-support . 55)))

(assoc 'antenna *energy*)
; (ANTENNA . 20)

(cdr (assoc 'antenna *energy*))
; 20

(assoc 'garden *energy*)
; NIL
```

Despacio

El punto en `(reactor . 80)` es un par cons. No una lista de dos elementos con `nil` en la cola, sino «cabeza y cola, y la cola es un número». Parece un error tipográfico. No es un error tipográfico. Así es Lisp siendo él mismo. `assoc` busca un par por la **cabeza**. Encontrado: el par entero. No encontrado: `nil`. Luego `(cdr pair)`: el valor. Si vas directo a `(cdr (assoc ...))` con una clave ausente, `(cdr nil)` da `nil`. Útil. No puedes distinguir «no hay tal módulo» de «la energía es nil», pero nuestra energía es un número, vive en paz. Compara con `HashMap` de Java: ahí `get` es el valor o `null` en un paso. Aquí dos pasos. Pero puedes ver la estructura: el bolsillo también es una lista. Todo son listas, dijimos.

Pon un par nuevo al frente, como `cons` en la lección 2:

``` text
(cons '(garden . 0) *energy*)
```

El viejo `*energy*` no cambió. Para colgarlo en la global:

``` text
(setf *energy* (cons '(garden . 0) *energy*))
(assoc 'garden *energy*)
```

Ahora el jardín está, energía cero. Invernadero, te recordamos.

Tres ejemplos, no uno.

Ejemplo A. Doble, pero techo 100: eso es la misión 5.L1, primero con tus ojos:

``` text
(mapcar (lambda (n) (min 100 (* n 2))) '(10 60 40))
; (20 100 80)
```

`min` de dos toma el menor. `(* 60 2)` = 120, `min` lo corta a 100. El reactor no es de goma.

Ejemplo B. Nombres de módulos desde una alist:

``` text
(mapcar #'car *energy*)
```

`car`: la cabeza del par, o sea el nombre. `#'car` está bien, una lambda está bien. Ambos honestos.

Ejemplo C. Solo `'down`:

``` text
(defparameter *module-statuses*
  '((reactor . up) (antenna . down) (airlock . up)))

(mapcan (lambda (pair)
          (if (eq (cdr pair) 'down)
              (list (car pair))
              nil))
        *module-statuses*)
; (ANTENNA)
```

`mapcan` pega las listas-respuesta. La lambda devolvió `(ANTENNA)` o `nil` (vacío, nada que pegar). Obtienes una lista de nombres, no una lista de pares. Si usaste `mapcar`, obtendrás `(NIL (ANTENNA) NIL)` y te preguntarás. La misión 5.L2 trata de eso. Rómpelo primero con `mapcar`, luego arréglalo con `mapcan` o `loop`.

Mala idea

`(lambda n (* n 10))` sin paréntesis alrededor de `n`: los parámetros tienen que ser una lista `(n)`. El mismo hueco que `defun` el primer día. SBCL se quejará de que `n` no está en una lista. Paréntesis alrededor de los nombres, aunque haya un solo nombre.

#### 6.1.2 Java: un test que tiene derecho a ofenderte

Un test es un programa aparte. Llama al tuyo y se queja si la respuesta está mal. Esto no es «comprobar con los ojos». Los ojos mienten cuando están cansados. Un test no se cansa. Solo molesta.

Un proyecto Maven en IntelliJ: New Project → Maven → JDK 21. Coordenadas como `com.example` / `taskstore`. En Windows sin WSL luego correrás `mvnw.cmd test`, en WSL y en Mac: `./mvnw test`. Un `pom.xml` para todos. Si falta `mvnw`, genera el wrapper una vez: corre `mvn wrapper:wrapper` con Maven instalado, o corre la meta `wrapper:wrapper` desde la ventana de herramientas Maven de IntelliJ usando su Maven incluido. Luego haz commit de `mvnw`, `mvnw.cmd` y `.mvn/`.

Mac, Windows, WSL

**Mac / WSL.** En la raíz del proyecto tras generar el wrapper:

``` text
chmod +x mvnw
./mvnw test
```

`chmod` en Mac y en Ubuntu hace falta una vez, si obtienes «Permission denied».  
**Windows cmd.** `mvnw.cmd test`. No mezcles barras.  
**IntelliJ.** La flecha verde sobre la clase `...Test` puede usar el corredor JUnit del IDE. Corre también la meta `test` de Maven: importar un proyecto Maven por sí solo no garantiza que ambas rutas de lanzamiento usen el mismo corredor de tests.

Para este ejercicio Maven pelado, usa este `pom.xml` completo. Fija una base de aprendizaje: Java 21, JUnit 5, el plugin del compilador y Surefire, que de verdad corre los tests. Son versiones de ejemplo fijas, no una afirmación de que sean las más nuevas. Después, conserva el POM generado del propio proyecto Spring Boot; no lo reemplaces con este.

``` text
<project xmlns="http://maven.apache.org/POM/4.0.0">
    <modelVersion>4.0.0</modelVersion>
    <groupId>com.example</groupId>
    <artifactId>taskstore</artifactId>
    <version>1.0-SNAPSHOT</version>
    <properties>
        <maven.compiler.release>21</maven.compiler.release>
        <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
    </properties>
    <dependencies>
        <dependency>
            <groupId>org.junit.jupiter</groupId>
            <artifactId>junit-jupiter</artifactId>
            <version>5.10.2</version>
            <scope>test</scope>
        </dependency>
    </dependencies>
    <build>
        <plugins>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <version>3.13.0</version>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-surefire-plugin</artifactId>
                <version>3.2.5</version>
                <configuration>
                    <failIfNoTests>true</failIfNoTests>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

`scope>test`: no entrará en el programa real. No metes un martillo de test en un traje espacial.

`maven.compiler.release` selecciona compatibilidad de lenguaje/API Java 21; Maven mismo también debe correr aquí con JDK 21. Comprueba `./mvnw -v` (Windows: `mvnw.cmd -v`). Tras añadir `TaskStoreTest` abajo, corre `./mvnw test` otra vez. Lee el resumen: al menos un test corrió, cero fallos/errores, cero saltados. `BUILD SUCCESS` sin tests ejecutados no es la victoria. `failIfNoTests` hace que una corrida de tests vacía falle.

Pon `Task` y `TaskStore` en `src/main/java/...`. El test, en `src/test/java/...` **el mismo paquete o un import**. Nombres: clase `TaskStore`, test `TaskStoreTest`. No necesariamente `TestTaskStore`, pero el sufijo `Test` Maven/JUnit lo encuentran con calma.

``` text
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class TaskStoreTest {
    @Test
    void addIncreasesSize() {
        TaskStore store = new TaskStore();
        store.add("antenna");
        assertEquals(1, store.all().size());
        assertEquals("antenna", store.all().get(0).getTitle());
    }
}
```

Despacio

`@Test`: «esto no es un método ordinario, es una misión para la máquina». El nombre del método es una frase: lo que debería ser verdad. `assertEquals(expected, actual)`: ese orden. Intercámbialos y el mensaje de error se burlará de ti. Cada test: un `TaskStore` **nuevo**. Con el ciclo de vida por defecto de JUnit Jupiter, un campo de instancia ordinario inicializado con `new TaskStore()` también recibe un almacén fresco para cada test. La trampa es un almacén `static` compartido, o `@TestInstance(PER_CLASS)` sin reiniciar el estado. Entonces los tests pueden depender del orden. La estación ya va con cinta adhesiva. No añadas flakes.

Escribe un test **que falle**, luego arregla el código. Si no, estás probando el compilador, no a ti.

El ritual del test que falla:

1.  En `complete`, temporalmente no hagas nada (método vacío, no toques `done`).
2.  Test: añade, `complete(id)`, `assertTrue(task.isDone())`.
3.  Corre: el test falla. Lee el mensaje. Debe hablar de `true` contra `false`, no de «no compila».
4.  Devuelve la línea que marca hecho. Verde.

Lindo, ¿no? Esto no es sadismo. Es la prueba de que el test **puede** fallar. Un test verde que está verde incluso cuando el código está muerto: decoración.

Tres tests, tres bordes, no tres copias de `add`.

- Añadida: tamaño 1, el título es ese.
- `complete` de una existente: `isDone()`.
- `complete` de una ausente: **tu** decisión: una excepción o `false`. Comprueba eso, no «cómo es en internet».

``` text
@Test
void completeMissing() {
    TaskStore store = new TaskStore();
    assertThrows(NoSuchElementException.class, () -> store.complete(99));
}
```

O:

``` text
assertFalse(store.complete(99));
```

No ambas. Elige un contrato, escríbelo en el README en una línea, el test lo sostiene.

Qué acaba de pasar

La lambda `() -> store.complete(99)`: «aquí hay código que debería explotar». JUnit lo llamará y lo atrapará. Si **no** explotó: el test está rojo. Si explotó con otra excepción: también rojo. Una clase concreta, no «cualquier problema».

![Primero, asegúrate de que la alarma puede quejarse. Rompe a propósito el comportamiento comprobado, mira fallar el test, luego repáralo.](assets/04-test.jpg)

Primero, asegúrate de que la alarma puede quejarse.
Rompe a propósito el comportamiento comprobado, mira fallar el test, luego repáralo.

#### 6.1.3 Git que no da miedo abrir

Hasta ahora podías vivir en `main` y fingir que las ramas son para adultos. Hoy es una guardia de adultos. Al inspector (tu yo futuro) le gusta una historia donde se ve **por qué**, no `asdf`.

``` text
git status
git checkout -b feat/tests
```

Git viejo entiende `checkout -b`, Git nuevo también tiene `git switch -c feat/tests`. Ambos bien. Nombre de rama: `feat/tests`, no `tmp` ni `aaa`.

Arreglas tests y código. Te miras al espejo:

``` text
git diff
```

Despacio

`git diff`: qué cambió **ahora**, no en tu cabeza. Rojo se fue, verde llegó. Antes de un commit, léelo como miras el sensor de oxígeno antes de salir de la esclusa: no «sí, probablemente». ¿Hiciste commit de una contraseña por accidente? Eso ya es una carta. ¿De un `.class` por accidente? Vergonzoso, pero tratable. `.gitignore` de la lección 0: `*.class`, `.idea/`, `target/`.

``` text
git add -A
git commit -m "week5: tests for task store"
git switch main
git merge feat/tests
```

En GitHub: `git push -u origin HEAD` desde la rama, luego un Pull Request, o fusiona localmente y `push` de `main` si estás solo en el repo. Ambos caminos son honestos para un manual. No honesto: editar `main` mezclado con el experimento «y si complete no hace nada» y empujar rojo como si ese fuera el punto.

Mac, Windows, WSL

Git es el mismo en Mac, en WSL y en Git for Windows. La terminal difiere. Si PowerShell se come las comillas en `-m`: usa simples, o IDEA: la casilla Commit. No hagas un commit con `git commit --amend` si ya empujaste, y en este libro tampoco celebramos amend: un commit nuevo es más simple que el heroísmo.

`git log --oneline` debería leerse como un diario de estación: `week4: standalone java program`, `week5: tests for task store`. No `fix`, `fix2`, `asdf`. Tu yo futuro dirá gracias. O al menos no dirá algo malo.

#### 6.1.4 Si se rompió: tests y Maven

**`Cannot resolve symbol Test`.** Sin dependencia JUnit, o IDEA no importó Maven. Clic derecho en `pom.xml` → Reload. Terminal: `./mvnw test`. Si la terminal está verde e IDEA rojo: es el IDE, no Java.

**`Error: Java version`.** Proyecto en 17, JDK 21, o al revés. En `pom.xml`, `maven.compiler.release` (o source/target) = 21. File → Project Structure → SDK 21.

**Test no encontrado.** La clase no está en `src/test/java`, o el método no es `@Test`, o no es `void`. O el nombre es `testAdd` sin anotación: JUnit 5 no recoge por prefijo, eso es el abuelo JUnit 3.

**`assertEquals` rojo con un montón de líneas.** Lee Expected / Actual. A menudo 0 contra 1: `add` pegó en la lista equivocada. A menudo referencias: comparaste objetos con `==` dentro de tu propio código, no en el assert.

**`BUILD SUCCESS` con cero tests.** No los pusiste ahí, o el nombre `TaskStoreTestsBackup.java` no se recogió. En el log, la línea `Tests run:`. Cero no es una victoria.

Misión 5.L1 · Lisp

`mapcar` y `lambda`: multiplica energías por 2, pero no por encima de 100. `(min 100 x)`. El reactor no es de goma.

Misión 5.L2 · Lisp

Alist módulo → estado. `offline-modules`: los de `'down`. Alguien olvidó apagar la luz en un compartimento ya muerto.

Misión 5.L3 · Lisp

`energy-of`: una alist como `*energy*` en el texto, nombre de módulo un símbolo. Devuelve un número o `nil`. Por `assoc` y `cdr`. Comprueba reactor, antenna y `'observatory`, que no está. Tres llamadas, tres respuestas, en comentarios. El jardín ya tiene energía 0 tras el `setf` anterior.

Misión 5.J1 · Java

Tres tests: añadir; complete por id; complete de una ausente: decide si eso es `false` o una excepción, y comprueba **tu** decisión, no «cómo es en internet».

Misión 5.J2 · Java

Rompe `complete`, asegúrate de que falla, devuélvelo. En el README una frase: cómo correr tests en tu máquina (Mac / WSL / `mvnw.cmd`).

Misión 5.J3 · Java

Rama `feat/tests`, al menos un commit en ella, fusión en `main`. En el README: tres líneas de `git log --oneline` (puedes copiarlas a mano). Si cada commit es `asdf`: reescribe los mensajes **antes** del push, o vive con la vergüenza. Un diario de guardia, no un chat.

Escóndelo en GitHub

Un commit en la rama, luego a main. `git log` debería leerse como un diario de estación, no como `asdf`.

El inspector miró. Tests verdes. `complete` vuelve a fallar si apagas una línea, y el test lo ve. En MODULE ese es el primer sensor que salta **antes** de la explosión. Puedes acostumbrarte.

### 6.2 Lección 6. HTTP es solo texto fingiendo ser internet

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

Hoy en la estación ·  2 h 40 min

Lisp: pega una «respuesta del servidor» como cadena, un poco de JSON a mano.  
Java: start.spring.io, tres agujeros, curl desde la ventana vecina.  
Reiniciaste: las tareas murieron. Ese es el punto. La base de datos viene cuando te la hayas ganado.

Sexta guardia. La Tierra no envió un astronauta. Envió una carta. Primera línea de la carta: `GET /health HTTP/1.1`. El capitán pregunta: ¿es un virus? Son modales. Un navegador toca así. Spring escucha así. Hoy ves la carta desnuda, luego pones un traje Boot a la estación.

#### 6.2.1 Lisp: imprime tú mismo una «respuesta del servidor»

HTTP son cartas. No una nube. No magia de Spring. Cartas.

``` text
(defun http-ok (body)
  (format nil "HTTP/1.1 200 OK~%Content-Type: text/plain~%~%~a" body))
```

Despacio

`format nil` no escribe en la terminal. **Devuelve una cadena**. Como `render-room` contra `print-rooms`. Primero la línea de estado: versión, código, frase. Luego cabeceras. Luego una **línea en blanco**. Luego el cuerpo. `~%`: línea nueva. Dos `~%~%` seguidos tras la cabecera: esa línea en blanco. Olvida uno y el cliente esperará cabeceras para siempre, o pegará el cuerpo a `Content-Type`. Recuérdalo como un hechizo: método, ruta, estado, cabeceras, cuerpo. Este es un modelo de exhibición de HTTP/1.1, no un serializador de socket: los mensajes reales usan finales de línea CRLF y una regla definida de longitud del cuerpo o de cierre de conexión. La biblioteca HTTP maneja esos detalles en los ejemplos Java.

Llámala:

``` text
(http-ok "reactor stable")
```

Imprime el resultado con `format t` y `~s`, o solo mira. Entre `plain` y `reactor` debería haber una línea en blanco. JSON también es texto, solo que con llaves y rencores sobre las comas.

Una petición de la Tierra (eres tú fingiendo ser el cliente):

``` text
GET /health HTTP/1.1
Host: localhost:8080
```

Otra vez una línea en blanco al final de las cabeceras. Método `GET`: «déjame mirar». `POST`: «aquí hay un cuerpo, ponlo». No escribas «give/send» en código y en curl: escribe `GET` y `POST`, como en la RFC y en las ofertas de trabajo.

Códigos que durarán el mes:

- 200: aquí, tómalo.
- 201: creado.
- 204: lo hice, sin cuerpo (borrado y se queda callado).
- 400: enviaste basura.
- 404: no hay tal agujero, o no hay tal tarea.
- 500: los idiotas somos nosotros.

Quinientos es vergonzoso. Cuatrocientos es una conversación normal. La diferencia es como «el reactor explotó» contra «olvidaste cerrar la escotilla».

Arma la carta entera, como si fueras una tubería, no un framework. La petición:

``` text
POST /tasks HTTP/1.1
Host: localhost:8080
Content-Type: application/json
Content-Length: 27

{"title":"fix the airlock"}
```

La respuesta que pegarás tú en Lisp y que Spring repartirá después:

``` text
HTTP/1.1 201 Created
Content-Type: application/json

{"id":1,"title":"fix the airlock"}
```

Qué acaba de pasar

La misma línea en blanco en ambas cartas es la frontera. Arriba: palabras de servicio. Abajo: carga. No tienes que contar `Content-Length` a mano ahora: curl y Boot pueden. Pero ver que existe sirve: es «cuántos bytes hay en el cuerpo», no magia. Un carácter UTF-8 puede usar más de un byte. Aquí el cuerpo termina justo tras `}`, sin línea nueva final. `GET` normalmente no lleva cuerpo. `POST` sí. Así que curl sin `-d` en POST es una carta con la bodega vacía. El servidor tiene derecho a ofenderse.

Tres corridas de ojo antes de Spring.

1.  `(http-ok "UP")`: ¿hay `200` y una línea en blanco? Imprime por `format` con `~s`: deberían verse dos líneas nuevas seguidas.
2.  Cambia `200 OK` a `200OK` sin espacio. Eso ya no es una línea de estado, es papilla. Devuelve el espacio.
3.  Evalúa primero la definición de `json-task` de abajo, luego prueba `(json-task 1 "airlock")`: cuenta las comillas. Si rompiste el escape en `format`, obtienes JSON torcido. En Common Lisp una comilla dentro de una cadena se escribe con barra invertida.

JSON de enseñanza sin biblioteca:

``` text
(defun json-task (id title)
  (format nil "{\"id\":~a,\"title\":\"~a\"}" id title))

(json-task 1 "airlock")
; {"id":1,"title":"airlock"}
```

Las comillas en `title` romperán la hojalata. La misión dice: no escapes, esto es JSON de hojalata de enseñanza, no para producción. No tienes que casarte con él. Después Jackson en Spring lo hará por ti, y ni darás las gracias.

Un sobre más:

``` text
(defun http-created (body)
  (format nil "HTTP/1.1 201 Created~%Content-Type: application/json~%~%~a" body))
```

Pega: `(http-created (json-task 2 "antenna"))`. Léelo con tus ojos como un cartero.

Mala idea

El espacio en `HTTP/1.1 200 OK` es obligatorio. `200OK` sin espacio: no es una carta, es papilla. El código es un número, la frase son palabras. Tres piezas de la primera línea, no dos.

#### 6.2.2 Java: Spring Boot, tres agujeros en el casco

<https://start.spring.io>: Maven, Java 21, marca **Spring Web**. Group `com.example`, Artifact `task-manager`. Se descarga un zip. Descomprímelo en `task-manager`. Los ejemplos de este libro usan APIs de Spring Boot 3.x con Java 21. En la comprobación de octubre de 2026 de esta edición, el soporte de código abierto para la línea 3.5 había terminado. No despliegues públicamente estos ejemplos con dependencias sin soporte. Para un proyecto nuevo en línea, elige una versión Boot 4.x actualmente soportada y consulta la guía oficial de migración: <https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide> . Las coordenadas de dependencias y los nombres de paquetes pueden diferir. La verificación del curso completo en Boot 4.x aún está pendiente; registra la versión exacta y corre todas las comprobaciones.

Mac, Windows, WSL

**Mac.** zip en Downloads, descomprime con doble clic o `unzip task-manager.zip`.  
**WSL.** Descarga en Windows, copia a Linux, o `unzip` en Ubuntu: `sudo apt install -y unzip` si hace falta.  
**Windows sin WSL.** Explorer → Extract. Lanza después con `mvnw.cmd`.  
Abre la carpeta en IntelliJ como proyecto Maven. Espera hasta que las dependencias a la derecha dejen de girar. La primera vez descarga internet. Sin internet, Boot no se levantará: eso no es «lo descomprimiste mal».

Tres agujeros. No treinta.

``` text
@RestController
public class TaskController {
    private final List<Task> tasks = new ArrayList<>();
    private int nextId = 1;

    @GetMapping("/health")
    public Map<String, String> health() {
        return Map.of("status", "UP");
    }

    @GetMapping("/tasks")
    public List<Task> all() {
        return tasks;
    }

    @PostMapping("/tasks")
    public Task create(@RequestBody TaskRequest req) {
        Task t = new Task(nextId++, req.title());
        tasks.add(t);
        return t;
    }
}

record TaskRequest(String title) {}
```

Despacio

`@RestController`: «respondo HTTP, el cuerpo es datos, no una página HTML». `@GetMapping("/health")`: si la carta es `GET /health`, llama este método. Devolver un `Map`, Spring lo convierte en JSON él solo. No escribes `{"status":"UP"}` a mano, aunque en Lisp acabas de hacerlo, y por eso no tienes miedo. `@PostMapping`: una carta `POST`. `@RequestBody`: desenvuelve el cuerpo de la carta en `TaskRequest`. `record` en Java 21: una clase corta: campo `title`, constructor, getter `title()`. No copies diez líneas de boilerplate si una basta. La lista aún está **en el controlador**. Mañana eso da vergüenza. Hoy: que respire al menos. Un guardia de escotilla gordo que también acarrea cajas. La lección 7 lo adelgazará. Este es un modelo de enseñanza local para peticiones secuenciales: `ArrayList` y `nextId++` aquí no están protegidos contra acceso concurrente. Envía peticiones curl una a una; un servidor multiusuario aún necesita estado respaldado por base de datos y manejo correcto de cambios concurrentes.

La clase `Task` es tuya, con id, title, done, getters. Spring serializa getters a JSON. Sin getter: el campo no estará en la respuesta, y culparás a Boot. Getter ahí: `"id":1`. Magia que en realidad es una convención.

Lanza:

``` text
./mvnw spring-boot:run
```

En Windows sin WSL: `mvnw.cmd spring-boot:run`. En IDEA: la flecha verde sobre la clase `...Application` con `@SpringBootApplication`. En el log, espera algo sobre `Tomcat started on port 8080`. Sin esa línea: no «arrancó». Lee el error **arriba**. A menudo: puerto ocupado, Java no es 21, un error tipográfico en el paquete.

Luego en **otra** ventana:

Mac, Windows, WSL

En Mac y en WSL, un comando largo se parte con barra invertida `\`. En cmd.exe: `^`. En PowerShell, una línea larga es más fácil. `curl` ya existe en Windows 10+ (`curl.exe`). Si PowerShell reemplaza `curl` con su `Invoke-WebRequest`: llama `curl.exe`. Si se queja raro: entra en Ubuntu (WSL) y toca desde ahí, `localhost` se comparte si Java también está en WSL. Java en Windows, curl en WSL: `localhost` a veces es ese, a veces no. Mantén cliente y servidor en un universo.

``` text
curl -s localhost:8080/health
curl -s localhost:8080/tasks
```

Primero: `{"status":"UP"}`. Segundo: `[]`. Lista vacía, no un error. La estación vive, sin trabajos.

``` text
curl -s -X POST localhost:8080/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"fix the airlock"}'
```

Qué acaba de pasar

`-X POST`: el método. Sin él, `curl` con `-d` a menudo hace POST igual, pero mejor ser adulto a propósito. `-H`: una cabecera: «el cuerpo es JSON, no un formulario de un sitio web». `-d`: el cuerpo. Las comillas alrededor de JSON muerden en shells distintas. En bash, simples fuera, dobles dentro del JSON. En cmd.exe: un circo con `\"`. En WSL, más tranquilo. La respuesta es una tarea con un `id`. Luego `GET /tasks` otra vez: un arreglo de una. Reinicia Boot: el arreglo vacío otra vez. Memoria del proceso. Apagaste la JVM: la bodega olvidó. Los archivos de la lección 4 no están conectados aquí. No los conectes «por si acaso». Mes 3: un disco real, Postgres.

Una tarea por id: misión 6.J1, la idea:

``` text
@GetMapping("/tasks/{id}")
public ResponseEntity<Task> one(@PathVariable int id) {
    // find in the list, ok or 404
}
```

`{id}` en la ruta: un agujero. `@PathVariable`: saca el número. `ResponseEntity`: «no solo el cuerpo, también un estado». Encontrada: 200 y el objeto. Ninguna: 404 sin tarea inventada. Una tarea inventada con id 0 es peor que 404: la Tierra pensará que la esclusa está arreglada.

Mala idea

No arrastres JPA, Security y Kafka «porque estaban en la guía». Hoy tres agujeros. La codicia de anotaciones es el camino al lado oscuro y a un currículum que miente.

#### 6.2.3 Si se rompió: Boot, puerto, curl

**`Port 8080 was already in use`.** El `spring-boot:run` anterior vive. Encuentra la ventana, Ctrl+C. O en `application.properties` / yml otro puerto: entonces curl a ese también. No engendres tres servidores «quizá este».

**`Whitelabel Error Page` en el navegador.** Esa página sola no te dice el estado. Una ruta ausente es 404; GET en una ruta que solo soporta POST es 405. Comprueba con `curl -i`, y revisa `/tasks` por el error `taks`.

**`Content-Type` y 415.** POST sin la cabecera JSON. Añade `-H "Content-Type: application/json"`.

**`JSON parse error`.** El cuerpo `'{"title": "airlock"}'` con comillas inteligentes de un mensajero. Reescribe las comillas a mano, tontas. O un archivo `@body.json`.

**`curl: (7) Failed to connect`.** El servidor no se levantó, o puerto equivocado. Health primero. Sin health: no tiene sentido POST.

**`mvnw: command not found`.** No estás en la raíz del proyecto donde vive `mvnw`. `ls` debería mostrar `pom.xml`. En Mac `./mvnw`, no `mvnw` sin el punto: si no, PATH.

La compilación Java es la misma, más:

- la clase no está en un paquete, y Spring busca en subpaquetes desde `Application`: pon el controlador **abajo** en el árbol de paquetes desde la clase con `@SpringBootApplication`, o fija `@ComponentScan`. Árbol más simple: `com.example.taskmanager`, el controlador ahí o en `.web`.
- `record` está bien en Java 17+, no en 11. JDK 21.

Tres corridas de cartas.

1.  `GET /health` antes y después de POST: siempre UP. Health no trata de tareas.
2.  Dos POST seguidos: id 1 y 2, no 1 dos veces. `nextId++`.
3.  `GET /tasks/99` tras la misión: 404, no un `{}` vacío con ceros.

Misión 6.L1 · Lisp

`http-not-found`: estado 404, cuerpo `missing`. La estación sabe perderse.

Misión 6.L2 · Lisp

`json-task`: id y title → `{"id":1,"title":"..."}`. No escapes comillas en title: JSON de hojalata de enseñanza, no tienes que casarte con él.

Misión 6.L3 · Lisp

`http-created` (201) con `Content-Type: application/json` y un cuerpo de `json-task`. Pega una cadena-carta en el REPL. Comprueba con tus ojos: primera línea tiene `201`, una línea en blanco antes de `{`.

Misión 6.J1 · Java

`GET /tasks/{id}`: una tarea o 404. `ResponseEntity` es tu amigo.

Misión 6.J2 · Java

README: cinco ejemplos curl. Sin eso la lección no cuenta, aunque «a mí me abre en IDEA».

Misión 6.J3 · Java

Compara `POST` sin cuerpo y con `{}` usando `curl -i`. Con el controlador mostrado, sin cuerpo normalmente da 400, mientras `{}` puede crear una tarea con título null y devolver 200: aún falta validación. Registra el estado y cuerpo reales de cada uno en el README. Lección siguiente, un título ausente también debe volverse 400. Si tu código modificado da 500, regístralo e investígalo también.

Sabotaje del domingo

Escribe `Hello` en un `ServerSocket` desnudo (un hilo, una respuesta). Entonces Spring dejará de parecer un sacerdote. Es solo un `ServerSocket` muy gordo con traje.

La Tierra obtuvo `UP`. El capitán dijo «no está mal»: en MODULE eso es una medalla. La lista de tareas aún vive en el guardia de escotilla. Mañana arrastramos al guardia fuera de las cajas.

### 6.3 Lección 7. Quién responde la llamada y quién piensa

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

Hoy en la estación ·  2 h 40 min

Lisp: `error`, `handler-case`, un cortés `'bad-request`.  
Java: `@Service`, un constructor, 400 no 500, `DELETE`.  
La regla «title no está vacío» vive en el servicio. Entonces un test la comprobará, y una futura consolita, y tú a las tres de la mañana.

Séptima guardia. El controlador engordó: lista, números, crear, buscar. El guardia de escotilla en la esclusa también funde acero. El capitán no grita porque sea cruel: porque cuando la Tierra envíe una segunda puerta (una consola, un bot, «un controlador más»), las reglas se separarán. Mete el cerebro dentro una vez.

El controlador es la guardia en la esclusa. El servicio es el mecánico dentro.

El pedazo gordo de ayer, para que tengas algo que raspar con los ojos:

``` text
@PostMapping("/tasks")
public Task create(@RequestBody TaskRequest req) {
    if (req.title() == null || req.title().isBlank()) {
        // return what? null? an empty Task? 500?
    }
    Task t = new Task(nextId++, req.title());
    tasks.add(t);
    return t;
}
```

Despacio

Tres trabajos pegados aquí: entender la carta, comprobar el título, ponerlo en la caja. El segundo y el tercero no tratan de HTTP. Viven igual si una tarea la crea la consola de la lección 4. Por eso un servicio. El controlador tras la dieta: sacó el cuerpo, llamó `service.create`, empaquetó 201 o 400. Eso es todo. El guardia de escotilla no funde acero.

Tres comprobaciones de que no solo se separó en tu cabeza.

1.  Busca en el proyecto: `new ArrayList` en el controlador: cero. Si hay uno: la lista aún está ahí.
2.  Un test unitario `TaskService` con `new TaskService()`: verde sin `spring-boot:run`. Si el test necesita el puerto 8080, estás probando HTTP, no reglas.
3.  Título vacío por curl: 400. El mismo título vacío por `service.create("")` en un test: una excepción. Una regla, dos puertas.

``` text
@Service
public class TaskService {
    private final List<Task> tasks = new ArrayList<>();
    private int nextId = 1;

    public List<Task> findAll() {
        return List.copyOf(tasks);
    }

    public Task create(String title) {
        if (title == null || title.isBlank()) {
            throw new IllegalArgumentException("title required");
        }
        Task t = new Task(nextId++, title.strip());
        tasks.add(t);
        return t;
    }
}
```

Despacio

`@Service`: una etiqueta para Spring: «esto es un bean, ponlo en el estante». No una palabra sagrada. Podría haber sido `@Component`. Service es el sentido: reglas y datos viven aquí. `List.copyOf` da una **instantánea de la membresía de la lista**: no puedes añadir, quitar ni reemplazar elementos por ella; `clear()` lanza `UnsupportedOperationException`. Pero sus referencias apuntan a los mismos objetos `Task` mutables: no hay copia profunda, y cambiar una tarea se ve también por la instantánea. Mudarse a un servicio no hizo `ArrayList` y `nextId++` seguros para hilos. Esto aún es un ejercicio local con peticiones secuenciales; estado respaldado por base de datos y cambios concurrentes vienen después. `isBlank()`: vacío o solo espacios. `"  "` no es un título de tarea. `strip()`: recorta los bordes de un título honesto. A la Tierra le encantan los espacios. Una excepción es la señal «eso no puedes hacerlo». No devuelvas `null` «probablemente lo entenderán». El controlador entenderá el tipo concreto y lo convertirá en 400.

Spring deslizará el servicio en el controlador por el constructor. No escribas `new TaskService()` a mano: si no, ¿para qué empezamos toda esta religión de beans?

``` text
@RestController
public class TaskController {
    private final TaskService service;

    public TaskController(TaskService service) {
        this.service = service;
    }
}
```

Qué acaba de pasar

Un constructor: Spring encontrará `TaskService` en el estante y lo insertará. El campo es `final`: colgado para siempre, nadie lo cambia a medianoche. Ya no hay lista en el controlador. Si la hay: hiciste trampa, el guardia de escotilla funde acero otra vez. Comprueba: busca en el proyecto `new ArrayList` en el controlador. Cero hallazgos. Si hay algunos: sácalos.

Título vacío: 400, no 500. Quinientos significa «los idiotas somos nosotros». Cuatrocientos: «enviaste basura».

``` text
@PostMapping("/tasks")
public ResponseEntity<?> create(@RequestBody TaskRequest req) {
    try {
        return ResponseEntity.status(201).body(service.create(req.title()));
    } catch (IllegalArgumentException e) {
        return ResponseEntity.badRequest().body(Map.of("error", e.getMessage()));
    }
}
```

Despacio

201: creado, no solo «ok, 200». Una cosita que en una entrevista distingue a una persona que ha visto HTTP de una que solo ha visto la flecha verde. `?` en `ResponseEntity`: «el cuerpo difiere: a veces una Task, a veces un mapa de error». No es arquitectura ideal, pero honesta para una guardia. Después puedes `@ControllerAdvice`. Hoy no. Si funciona, no engendres anotaciones.

`TaskRequest` es lo que llegó de la calle. `Task` es lo que vive en casa. Aunque los campos se parezcan, no empujes el de casa a la calle. Después el de casa crecerá secretos (quién es el autor, una bandera interna), y los repartirás por accidente en JSON.

Borrado:

``` text
public boolean delete(int id) {
    return tasks.removeIf(t -> t.getId() == id);
}
```

`removeIf`: una lambda, acabas de acariciarlas en Lisp. Devuelve `true` si tiró a alguien. El controlador: `true` → 204 sin cuerpo, `false` → 404.

``` text
@DeleteMapping("/tasks/{id}")
public ResponseEntity<Void> delete(@PathVariable int id) {
    if (service.delete(id)) {
        return ResponseEntity.noContent().build();
    }
    return ResponseEntity.notFound().build();
}
```

curl:

``` text
curl -i -X DELETE localhost:8080/tasks/1
```

`-i` mostrará el estado. 204 no tiene cuerpo de respuesta: normal. El mismo id una segunda vez: 404. Idempotencia de mecánico pobre: no puedes borrarlo otra vez, ya se fue.

Un test de servicio **sin HTTP**. No levantes todo Boot para aprender que un título vacío es malo.

``` text
class TaskServiceTest {
    @Test
    void emptyTitleRejected() {
        TaskService s = new TaskService();
        assertThrows(IllegalArgumentException.class, () -> s.create("  "));
    }

    @Test
    void deleteMissing() {
        TaskService s = new TaskService();
        assertFalse(s.delete(99));
    }
}
```

`new TaskService()` en un test: bien. Esto no es un controlador, es una clase pelada. Spring no hace falta para una unidad de reglas. `@SpringBootTest` en cada estornudo: lento y frágil. Guárdalo para el mes en que aparezca una base de datos.

![Dos puertas. Una regla. El código HTTP y el de consola pueden usar el mismo servicio dentro de una aplicación.](assets/05-service.jpg)

Dos puertas. Una regla.
El código HTTP y el de consola pueden usar el mismo servicio dentro de una aplicación.

#### 6.3.1 Lisp: los mismos modales sin Spring

``` text
(defun create-task (title)
  (if (or (null title) (string= title ""))
      (error "title required")
      (list :title title :done nil)))

(defun try-create (title)
  (handler-case (create-task title)
    (error () 'bad-request)))
```

Qué acaba de pasar

`error` lanza. Sin atrapador SBCL abre el depurador: ya estuviste en él por accidente. `handler-case`: «si explotó, devuelve un símbolo». `'bad-request` como 400. Éxito: una lista con claves. Las claves `:title` son otro tipo de etiqueta, útiles en una plist. No tienes que entender cada tipo. Entiende: la regla vive en `create-task`, la traducción a «una respuesta a la calle» está fuera. El mismo gordo / flaco que Java.

Espacios: `(string= title "")` no atrapará `"  "`. Puedes `(string= (string-trim '(#\Space) title) "")`. Misión 7.L2, si la tomas.

#### 6.3.2 Si se rompió: beans y 400

**`required a bean of type TaskService`.** Sin `@Service`, o la clase no se escanea (paquete equivocado). Pon el servicio junto a `Application` en el árbol.

**`NullPointerException` en el controlador.** ¿Olvidaste el constructor, hiciste `new` a mano sobre un servicio vacío? O `@Autowired` en un campo, y el test crea el controlador él mismo. El manual quiere un constructor. Síguelo.

**POST título vacío, y el estado es 500.** No atrapaste la excepción, Boot la envolvió en 500. Eso **es** «los idiotas somos nosotros». Atrapa `IllegalArgumentException`. No atrapes `Exception`: esconderás bugs reales.

**400, pero el cuerpo es HTML.** Devolviste una cadena no por `ResponseEntity` / `@RestController`. O el error ocurrió antes del método. Mira `curl -i`, no solo el navegador.

**`List.copyOf` y luego `UnsupportedOperationException`.** Alguien fuera intenta `add` a lo que devolvió `findAll`. Bien: el sensor funcionó. Cambia la lista solo por métodos del servicio.

Ley de la estación

La regla «title no está vacío» vive en el servicio. Entonces un test la comprobará, y una futura consolita, y tú a las tres de la mañana.

Misión 7.L1 · Lisp

`create-task`: título vacío: `(error "title required")`. Atrapa con `handler-case`, devuelve `'bad-request`. Modales en órbita.

Misión 7.L2 · Lisp

Vacío tras recortar también es `'bad-request`. `(try-create "  ")` no debería devolver una tarea. Compara con `(try-create "airlock")`. Dos llamadas en el REPL: dos mundos distintos.

Misión 7.J1 · Java

El servicio está sacado. El controlador no tiene `List` propia. Si la tiene: hiciste trampa, el guardia de escotilla funde acero otra vez.

Misión 7.J2 · Java

`DELETE /tasks/{id}` → 204 o 404. Un test de servicio sin HTTP: borrada, y ausente.

Misión 7.J3 · Java

POST con `{"title":""}` y POST con espacios: ambos 400, un cuerpo con la clave `error`. `curl -i` en el README, dos sábanas de respuesta reales, no «bueno, 400». Si 500: no cuenta, arregla el catch.

El capitán caminó el pasillo y no encontró la lista de tareas en el controlador. Asintió. Un asentimiento en MODULE es raro, regístralo en el diario de la estación. O sea git.

### 6.4 Lección 8. Un susurro en los logs y entregar la guardia

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

Hoy en la estación ·  2 h 40 min

Lisp: tu propio `log-info`, llámalo desde la creación de tareas.  
Java: `application.yml`, `Logger`, un filtro `?done=`.  
Control de la semana: una carpeta fresca, README, curl. No «funcionaba en mi máquina».

Octava guardia, noche. `System.out.println` en el servicio es ruido en el pasillo. El compartimento vecino duerme. Un log es una entrada en el diario: quién creó, quién borró, qué id. La Tierra preguntará después «qué pasó a las 03:12». No recordarás. El diario sí.

`application.yml` (o `.properties`, si start.spring.io te entregó eso: no engendres ambos):

``` text
server:
  port: 8080
logging:
  level:
    com.example.taskmanager: INFO
```

Despacio

A YAML le encanta la sangría. Dos espacios, no un tabulador. Rompe la sangría y Boot no se levantará, quejándose del análisis. El puerto 8080 es el por defecto de todos modos, pero deletrearlo es honesto para el README. `logging.level.package: INFO`: qué escribir desde **tus** clases. `DEBUG`: parlanchín, bien una semana, ruidoso para entregar la guardia. `ERROR`: solo incendios, te perderás la creación de tareas. INFO: «created id=3», una guardia normal.

En vez de `System.out`: un log:

``` text
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

private static final Logger log = LoggerFactory.getLogger(TaskService.class);

log.info("created task id={}", t.getId());
log.info("deleted task id={}", id);
log.warn("task not found id={}", id);
```

Qué acaba de pasar

`{}`: un agujero, el argumento se sustituye. No pegues `"id=" + id` como en el pasillo: el log puede ser perezoso, y no pagarás concatenación en una ruta caliente. Aún no hay ruta caliente, pero el hábito es barato. `getLogger(TaskService.class)`: el diario tendrá el nombre de la clase. Después harás grep de `TaskService`, no de toda la sábana de Tomcat. `warn`: no lo encontró para borrar / no lo encontró para entregar. No `error`: un cliente tonto no es un reactor. Guarda `error` para «esto nunca debió pasar».

Lanza, haz un POST, mira la misma ventana negra donde vive `mvnw`. Una línea `created task id=1`. Sin línea: el logger es el paquete equivocado, o el nivel es WARN globalmente, o estás registrando en el controlador y llamando otra clase. Busca.

Una escalera de volumen, sin tabla de multiplicar:

- `ERROR`: un incendio. No se pudo escribir. No que el cliente envió un título vacío.
- `WARN`: raro, pero vivimos: borró un id que no está.
- `INFO`: la guardia: creado, borrado, arranque del servidor.
- `DEBUG`: para ti de noche. Lo encendiste en yml, lo arreglaste, lo apagaste. No lo guardes para entregar la guardia.

Rompe el log a propósito: fija el nivel en `ERROR` en tu paquete, haz un POST, la línea `created` no estará. Devuelve `INFO`. El mismo ritual que un test rojo: asegúrate de que el sensor puede quedarse callado cuando lo silenciaste.

Mala idea

No registres contraseñas, tokens, cuerpos de cartas ajenas. Los títulos de tareas de ejemplo son ficticios; un `title` real también puede contener información privada o confidencial. El hábito: al diario, un id y un hecho, no toda la vida de la petición. En una entrevista eso suena como «no expongas contraseñas», aunque aún no haya contraseña.

El filtro al final de la semana: misión 8.J2, la idea no está escondida:

``` text
@GetMapping("/tasks")
public List<Task> all(@RequestParam(required = false) Boolean done) {
    if (done == null) {
        return service.findAll();
    }
    return service.findAll().stream()
        .filter(t -> t.isDone() == done)
        .toList();
}
```

Despacio

`@RequestParam(required = false)`: el parámetro puede faltar. Entonces `done` es `null`, no `false`. Un agujero importante: sin parámetro: **todas**, hechas y no. `?done=true`: solo hechas. `?done=false`: solo vivas. `Boolean`, no `boolean`: un primitivo no puede «no lo enviaron». Un objeto puede `null`. `stream().filter(...).toList()`: Java 16+, tenemos 21. Una lambda otra vez. El cerebro Lisp asiente.

curl:

``` text
curl -s "localhost:8080/tasks?done=true"
curl -s "localhost:8080/tasks"
```

Comillas alrededor de una URL con `?`: para que la shell no se la coma. En Mac y en bash sin comillas, `?` a veces expande archivos. Si de pronto obtienes «no file done=true»: es eso, comillas.

Necesitas `complete` por HTTP, o el filtro es aburrido. Mínimo: `POST /tasks/{id}/complete` o `PATCH` con un cuerpo. No tiene que ser ideal REST. `isDone` tiene que poder volverse `true` sin reinicio y sin reflexión. Si no llegas a REST: un método de servicio + un endpoint temporal. Lo principal: un filtro que puedas comprobar con curl.

#### 6.4.1 Lisp: un diario de guardia en una función

``` text
(defun log-info (fmt &rest args)
  (format t "INFO ")
  (apply #'format t fmt args)
  (terpri))
```

Qué acaba de pasar

`&rest args`: «los argumentos restantes como una lista». `apply` desenvuelve la lista en argumentos para `format`. `(log-info "created id=~a" 3)` imprimirá `INFO created id=3` y una línea nueva. `terpri`: ter-mi-nate print, una línea nueva, una palabra corta vieja. Llámalo desde `create-task` en la rama de éxito. En `'bad-request` mejor `WARN`, si empiezas un `log-warn`. Misión 8.L2.

#### 6.4.2 Entregar la guardia: máquina ajena, tu README

Control de la semana: una carpeta fresca. No aquella donde «tengo todo abierto en IDEA hace tres días».

1.  `git clone` de ti mismo en `/tmp` (Mac/WSL) o en otro directorio Windows.
2.  ¿JDK 21 ahí? `java -version`.
3.  `./mvnw test` (o `mvnw.cmd test`): verde.
4.  `./mvnw spring-boot:run`.
5.  curl del README, **copiar-pegar**, no «lo recuerdo de memoria».

No voló: arregla el README, no digas «bueno, a mí me funcionaba». Funcionaba en **tu** montón de accidentes: puerto, JDK de IDEA, carpeta de trabajo, una dependencia en la caché Maven. El README es para una persona con su propio montón.

Mac, Windows, WSL

En Windows el log está en la misma ventana negra que `mvnw.cmd`. En Mac: la misma ventana Terminal. En IDEA: la pestaña Run. No busques `log.txt` en la raíz hasta configurar un archivo tú mismo. Hoy la consola. Cuando llegue Docker Compose, inspecciona la salida del contenedor con `docker compose logs`. Eso no crea automáticamente un archivo de log de la aplicación. La profesión: saber dónde mirar.

Lista de entrega, en voz alta:

- Health vive.
- POST crea, GET lista lo ve.
- GET por id: ahí / 404.
- POST de título vacío: 400.
- DELETE: 204 luego 404.
- Log: crear/borrar visible.
- `?done=` no choca.
- Tests sin un manual «lo toqué».

Si un punto miente: eso no es «una cosita». Es un agujero en la esclusa.

#### 6.4.3 Si se rompió: logs y el filtro

**Sin log.** El paquete en yml no coincidió con el real (`com.example.taskmanager` contra `com.example.demo`). Cópialo del `package ...` de la clase.

**Demasiados logs de Hibernate.** Aún no hay, no tienes JPA. Si añadiste JPA «para leer»: bórralo. Mes 3.

**`?done=true` siempre vacío.** Nadie puede `complete` por la red, todo es `done=false`. Haz un endpoint, o un `store.complete` temporal en un `CommandLineRunner`: no, no un Runner. Un endpoint. Honesto.

**`done=maybe`.** 400 de Boot: no es un `Boolean`. O atrápalo, o escribe `true`/`false` en el README, no «maybe».

**Clon fresco, sin `mvnw`.** No hiciste commit del wrapper. O haz commit de `mvnw`, `mvnw.cmd`, `.mvn/`, o en el README honestamente `mvn test` y exige Maven instalado. El wrapper es más amable con el inspector.

Misión 8.L1 · Lisp

`log-info`: imprime `INFO ` y luego como `format`. Llámalo desde `create-task`. Un diario de guardia.

Misión 8.L2 · Lisp

`log-warn` con el mismo gesto, prefijo `WARN `. En `try-create` en la rama `'bad-request`: warn, en éxito: info. Dos llamadas, dos líneas en el REPL de otro color… bueno, otro texto. Color en la terminal no se requiere, la estación ya está amarilla de cinta adhesiva.

Misión 8.J1 · Java

Logs al crear/borrar. README: dónde mirar. En Windows el log está en la misma ventana negra que `mvnw.cmd`.

Misión 8.J2 · Java

`GET /tasks?done=true`: un filtro. Sin parámetro: todas, incluso las que prometimos arreglar hace mucho.

Misión 8.J3 · Java

`WARN` en el log cuando `GET /tasks/{id}` o `DELETE` pegan en vacío. No `ERROR`. En el README una línea de ejemplo de la consola. Si no puedes sacarla: no hay log, la misión 8.J1 aún vive.

Escóndelo en GitHub

Commit `week8: rest in memory`. Puedes etiquetar `v0.1`, como un juego lanzado.

SICP · ábrelo solo si pica

Si de pronto te gustó que HTTP es texto, y JSON es texto, y un log es texto: bienvenido. Mucho backend son acuerdos sobre texto. SICP no tiene nada que ver, pero la picazón «qué hay bajo la anotación» sirve. El `ServerSocket` del domingo la rasca.

Guardia entregada. En órbita aún huele a cinta adhesiva, alguien igual se tomó el café, pero `curl localhost:8080/health` responde `UP`. Datos en memoria son un sueño. Mes que viene: Postgres, y el sueño aprenderá a vivir en una tabla. No instales Hibernate esta noche «adelantándote». Adelantarse en MODULE termina con una abolladura en la esclusa.

Té. Commit. Dormir. La Tierra puede esperar hasta la mañana. Tiene latencia.

## 7 Mes 3. Memoria que no se desinfla

Para la semana doce: PostgreSQL, un conjunto real crear-leer-actualizar-borrar, migraciones Flyway, tests. Sin microservicios, y si alguien susurra «añadamos Kafka»: es una sirena de la estación vecina, no escuches. ¿Atascado en Hibernate tres días? Bienvenido a la profesión. Te quedas aquí. No saltas «adelante».

Hasta ahora las tareas vivían en un `ArrayList`. Reinicia Spring: la lista vacía, como el pasillo tras la guardia nocturna. El archivo del mes 1 ya sabía sobrevivir al botón de cerrar. Una base de datos es el mismo gesto, solo que con un lenguaje que puede buscar sin leer todo desde el inicio, y con una regla de hierro: dos personas no deben destrozar la misma fila al mismo tiempo para que la estación se parta en dos.

Hoy en la estación ·  2 h 40 min

**Lun–Jue:** 40 min Lisp (archivos, listas anidadas, «transacciones» de juguete) + 120 min Java (psql, JPA, tests).  
**Viernes:** termina el Hibernate rojo. Sin nuevos starters Spring.  
**Sábado:** tu CRUD entero: esquema en el README, curl para cuatro gestos, una docena de tests.  
**Domingo:** sabotaje: una «base de datos» chiquita en un archivo. Tras eso, Postgres parecerá cortés.

Ley de la estación

Manos en `psql` primero. Luego Java. Quien pegue `@Entity` en una tabla que solo existe en su cabeza pasará tres días leyendo `Caused by` y culpando al universo. El universo es inocente. Falta la columna.

### 7.1 Lección 9. Manos en la base de datos primero, luego Java

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

#### 7.1.1 Lisp: guardar en un archivo ya es inmortalidad

El proceso murió: la memoria murió. El archivo vive. En Lisp se ve casi indecentemente simple: imprime un valor para poder leer el mismo valor de vuelta.

``` text
(defun save-tasks (path tasks)
  (with-open-file (out path :direction :output :if-exists :supersede)
    (print tasks out)))

(defun load-tasks (path)
  (with-open-file (in path :direction :input :if-does-not-exist nil)
    (if in (read in) nil)))
```

`print`/`read`: Lisp hablándose en texto. Esto no es Postgres. Es el mismo gesto: el estado sobrevive al botón de cerrar.

Guarda las dos formas `defun` de arriba en `task-files.lisp`, luego carga ese código con `(load "task-files.lisp")`. Ahora teclea los datos en el REPL:

``` text
(defparameter *board*
  '((1 . "fix the airlock")
    (2 . "check the antenna")
    (3 . "do not open airlock 3")))

(save-tasks "module-tasks.lisp-data" *board*)
```

Sal de SBCL. Ábrelo otra vez en el mismo directorio y corre `(load "task-files.lisp")` para restaurar las funciones. Los datos de tareas aún están solo en el archivo de datos; ahora léelos:

``` text
(load-tasks "module-tasks.lisp-data")
; ((1 . "fix the airlock") (2 . "check the antenna") (3 . "do not open airlock 3"))
```

Qué acaba de pasar

`with-open-file` abre un flujo y lo **cierra**, incluso si pegas un error en el medio. El mismo gesto que Java `try-with-resources`. Un archivo que olvidaste cerrar después se niega a abrir en la estación «sin razón».

Mira el archivo con tus ojos: un editor de texto ordinario, no brujería. Paréntesis y comillas. Si añades basura a mano, `read` se ofenderá. Ofensa honesta: «esperaba un valor Lisp y obtuve papilla».

Compara con el archivo Java del mes 1: ahí decidías cómo acostar una línea. Aquí Lisp ya sabe serializar listas. Postgres sabe serializar **tablas** y responder preguntas como «toda tarea sin terminar de esta persona». Un archivo responde eso solo si escribes el bucle tú. La base de datos responde en una frase en su lenguaje raro.

#### 7.1.2 SQL, ese lenguaje raro sobre tablas

SQL no es Java. No Lisp. Es un lenguaje sobre «muéstrame las filas que se ven así». Escribes **qué** quieres, no **cómo** caminar un arreglo. Postgres decide si caminar toda la tabla con los ojos o espiar una chuleta (índices: mes que viene, no te apures).

Instala Postgres **localmente** primero. No «en la nube en el nivel gratuito». La estación se repara a mano.

Mac, Windows, WSL

**Mac:** `brew install postgresql@16`. Brew te dirá cómo arrancar el servicio (`brew services start postgresql@16` o `pg_ctl`). Cliente: `psql postgres`.  
**WSL (Ubuntu):** `sudo apt install -y postgresql postgresql-contrib`, luego `sudo service postgresql start`. Crea un usuario y una base de datos vía `sudo -u postgres psql`.  
**Windows sin WSL:** instalador de <https://www.postgresql.org/download/windows/>: casilla pgAdmin al gusto, **escribe la contraseña en papel**, escríbela de verdad. Luego pgAdmin o `psql` del menú.  
Contraseña de superusuario: no `1234` ni vacía, ni en localhost. Hábito. En un mes el mismo dedo alcanzará `application.yml`.

Base de datos `taskdb`. En `psql`:

``` text
CREATE DATABASE taskdb;
```

Postgres responde `CREATE DATABASE`. Eso no es un error ni una pregunta. Es «hecho». Luego cámbiate a ella:

``` text
\c taskdb
```

El prompt se vuelve `taskdb=#`. Si aún es `postgres=#`, aún estás en la base de datos de mantenimiento y estás a punto de crear una tabla en el sitio equivocado. Luego Java buscará `tasks` en `taskdb`, no la encontrará, y discutirás con el vacío media hora.

#### 7.1.3 Una sesión que tienes que teclear con los dedos

No leas. Teclea. Si pegaste todo: tecleálo otra vez, al menos `INSERT` y `SELECT`.

``` text
CREATE TABLE tasks (
    id         BIGSERIAL PRIMARY KEY,
    title      TEXT NOT NULL,
    done       BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

Respuesta: `CREATE TABLE`. Mira lo que obtuviste:

``` text
\dt
```

``` text
         List of relations
 Schema | Name  | Type  |  Owner
--------+-------+-------+----------
 public | tasks | table | you
```

`\d tasks`: el plano de la tabla: columnas, tipos, por defecto, clave primaria. Ese es el mapa del compartimento. Sin el mapa después adivinarás dentro de Hibernate.

Ahora tres tareas: los sagrados cuatro gestos empiezan con «poner»:

``` text
INSERT INTO tasks (title) VALUES ('fix the airlock');
INSERT INTO tasks (title) VALUES ('check the antenna');
INSERT INTO tasks (title) VALUES ('do not open airlock 3');
```

Cada vez: `INSERT 0 1`. El uno es cuántas filas llegaron. El cero del medio es cortesía sobrante sobre OIDs, ignóralo.

``` text
SELECT id, title, done FROM tasks;
```

``` text
 id |        title              | done
----+---------------------------+------
  1 | fix the airlock           | f
  2 | check the antenna         | f
  3 | do not open airlock 3     | f
(3 rows)
```

`f` es false. Postgres no dibuja marcas. `id` creció solo: `BIGSERIAL` es un contador. No lo pasaste. No lo pases hasta entender por qué.

Marca la primera hecha:

``` text
UPDATE tasks SET done = TRUE WHERE id = 1;
```

`UPDATE 1`: una fila. Si escribiste `WHERE id = 99`, obtienes `UPDATE 0`. Silencio. No un error. No se encontró a nadie. En Java después te sorprenderá que «actualizaste» y la base de datos calla.

``` text
SELECT id, title, done FROM tasks WHERE id = 1;
```

``` text
 id |     title        | done
----+------------------+------
  1 | fix the airlock  | t
```

Borra:

``` text
DELETE FROM tasks WHERE id = 1;
SELECT id, title FROM tasks;
```

``` text
 id |        title
----+----------------------
  2 | check the antenna
  3 | do not open airlock 3
(2 rows)
```

La fila 1 se fue. Huecos en ids son normales. Una clave primaria no es «el número en el informe al capitán». Es una etiqueta. Tiraste la caja con etiqueta 1: las siguientes aún son 4, 5, 6. No intentes «apretarlas». La estación odia cuando repegas etiquetas a posteriori.

Despacio

Cuatro gestos, recuérdalos en el cuerpo. `INSERT`: poner. `SELECT`: mirar. `UPDATE`: cambiar **lo que ya está**. `DELETE`: tirar. HTTP del mes pasado: los mismos cuatro, solo que por la red: POST, GET, PUT/PATCH, DELETE. CRUD no es una palabra sagrada de una oferta de trabajo. Son estos cuatro gestos con una tabla. Si puedes hacerlos en `psql`, Java es un traductor, no un mago.

Intenta romperlo. Eso importa más que un `SELECT` bonito.

``` text
INSERT INTO tasks (title) VALUES (NULL);
```

Postgres se quejará algo como:

``` text
ERROR:  null value in column "title" of relation "tasks"
violates not-null constraint
```

`NOT NULL` rechaza SQL `NULL`, incluso si Java olvidó comprobar. Aún acepta `''` y espacios: un título no blanco necesita una comprobación aparte en el servicio, y una restricción `CHECK` si la base de datos también debe imponerlo. La base de datos es la última esclusa, pero tienes que decirle qué pernos comprobar.

``` text
INSERT INTO tasks (id, title) VALUES (2, 'duplicate tag');
```

Si id=2 aún vive:

``` text
ERROR:  duplicate key value violates unique constraint "tasks_pkey"
```

Una clave primaria es una etiqueta que no debe repetirse. Dos tareas con un id: como dos compartimentos con la misma placa en la puerta. El equipo de incendios atracará en la escotilla equivocada.

#### 7.1.4 Un bolsillo de supervivencia en psql

Esto no es «aprende cada comando con barra». Son cinco cosas sin las cuales estás ciego:

- `\c name`: cambiar a una base de datos
- `\dt`: qué tablas
- `\d tasks`: el plano de la tabla
- `\q`: salir
- Flecha arriba: comando anterior, como en la terminal

El punto y coma al final de SQL es **obligatorio**. Olvídalo y psql espera y te mira con el prompt `taskdb-#` (menos en vez de igual). Añade `;` y Enter. Todos han estado sentados ahí. Incluso los que después escriben sobre «SQL nativo».

Cadenas en SQL: comillas simples `'fix the airlock'`. Comillas dobles `"title"` son nombres, y en Postgres también congelan el caso. Por ahora vive en minúsculas sin comillas: `title`, `tasks`, `done`. Java después peleará `"Title"` contra `title`, y ese es un circo aparte.

#### 7.1.5 Desde Java: aún sin magia, JDBC pelado

Cuando la consulta vive en `psql`, puedes llamarla desde Java. Starter `spring-boot-starter-jdbc` más el driver Postgres. En `pom.xml` (Spring Boot 3.x, Java 21):

``` text
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-jdbc</artifactId>
</dependency>
<dependency>
    <groupId>org.postgresql</groupId>
    <artifactId>postgresql</artifactId>
    <scope>runtime</scope>
</dependency>
```

Antes de Java, verifica tu inicio de sesión local en la base de datos. Los comandos de instalación Mac/WSL de arriba no establecen una contraseña `postgres` común. Este paso requiere un rol dedicado no superusuario ya configurado, con contraseña y acceso a `taskdb`, sus tablas/secuencias y los cambios de esquema usados en los ejercicios siguientes. Si ese rol no está listo, termina su configuración local antes de continuar; el YAML no lo crea. Prueba la misma conexión TCP que usará Java: `psql -h localhost -p 5432 -U YOUR_APP_ROLE -d taskdb -W`, reemplazando `YOUR_APP_ROLE` con tu rol real. Ingresa la contraseña en el prompt, luego corre `SELECT current_user, current_database();` y `SELECT id, title, done FROM tasks LIMIT 1;`. Un inicio de sesión exitoso por socket local solo no prueba que esta conexión funciona.

Fija `TASK_DB_USER` y `TASK_DB_PASSWORD` en el entorno de la aplicación, por ejemplo en su configuración local de corrida IDE excluida de git. Deben contener el rol y la contraseña verificados. `application.yml` los lee; no hay superusuario por defecto ni contraseña inventada:

``` text
spring:
  datasource:
    url: jdbc:postgresql://localhost:5432/taskdb
    username: ${TASK_DB_USER}
    password: ${TASK_DB_PASSWORD}
```

En el README, usa una contraseña de ejemplo desechable claramente marcada, nunca la contraseña real de tu cuenta local Postgres. Pon credenciales reales en configuración local excluida de git o en variables de entorno. Una contraseña reutilizada en otro sitio nunca debe ir a git, ni temporalmente. Git recuerda más que tú.

`JdbcTemplate` es un traductor delgado: aquí hay SQL, aquí cómo convertir una fila en un objeto.

``` text
record TaskRow(long id, String title, boolean done) {}

@Repository
public class TaskJdbcRepository {
    private final JdbcTemplate jdbc;

    public TaskJdbcRepository(JdbcTemplate jdbc) {
        this.jdbc = jdbc;
    }

    public List<TaskRow> findAll() {
        return jdbc.query(
            "SELECT id, title, done FROM tasks ORDER BY id",
            (rs, rowNum) -> new TaskRow(
                rs.getLong("id"),
                rs.getString("title"),
                rs.getBoolean("done")
            )
        );
    }
}
```

`rs` es la fila de resultado actual. `rowNum` es el ordinal, a menudo sin usar, pero esa es la firma. Un `findAll` con un `SELECT`. Controlador como el mes pasado: `GET /tasks` llama al repositorio, no guarda una lista en un campo de clase. `TaskRow` es el record de respuesta JDBC de esta lección; `GET /tasks` ahora devuelve `List<TaskRow>`. No llama al viejo constructor `Task` de consola.

Cuando esta consulta vive: lección siguiente, JPA, esa anotación voladora. Hoy el punto es ver: Java no «guarda en la base de datos». Java **pregunta** a la base de datos en texto. El mismo texto que acabas de teclear en `psql`.

Mac, Windows, WSL

En `application.yml` la url es `localhost` en Mac, en WSL y en Windows: si Postgres escucha localmente. Si Java está en WSL y Postgres se instaló con un MSI **nativo** de Windows, `localhost` a veces se enfurruña: o ambos en WSL, o ambos en Windows. No mezcles sin razón. La estación odia dos capitanes.  
Puerto por defecto `5432`. Si el instalador ofreció otro: anótalo. `Connection refused` casi siempre significa: el servicio no corre, o el puerto está mal, o tocas en la máquina equivocada.

#### 7.1.6 Cuando se queja, no leas desde abajo primero, ni desde arriba tampoco

Papilla típica al arranque de Spring:

``` text
org.postgresql.util.PSQLException: FATAL: password authentication failed
```

Contraseña equivocada. No «recrea el proyecto». No «probablemente Hibernate». La contraseña.

``` text
org.postgresql.util.PSQLException: FATAL: database "taskdb" does not exist
```

No creaste la base de datos, o la creaste en otro Postgres (MSI Windows contra WSL: dos servidores, dos vacíos).

``` text
Connection to localhost:5432 refused
```

El servicio no corre. Mac: brew services. WSL: `sudo service postgresql start`. Windows: Services, o el icono del elefante.

``` text
ERROR: relation "tasks" does not exist
```

Sin tabla. ¿Estás en la base de datos correcta? `\c taskdb`, `\dt`. La gente a menudo crea la tabla en `postgres` mientras Java mira `taskdb`.

Mala idea

No fijes `ddl-auto: create` «para que lo haga él solo». Hoy tu mano en `psql` hace tablas. Mañana: Flyway. Hibernate que garabatea el esquema a medianoche es un mecánico que aprieta pernos sin diario. En la mañana nadie sabe qué pernos.

Misión 9.L1 · Lisp

Guarda una alist de tareas en un archivo y abre una sesión SBCL **nueva**, cárgala. Inmortalidad en cinco minutos. Si lo cargado es lo guardado: ya entiendes bases de datos mejor que la mitad de las guías con `@Entity` en la página uno.

Misión 9.J1 · Java

En `psql` (o pgAdmin) crea la tabla y tres tareas. Copia el `SELECT` al README. Salida honesta, no «sí, lo hice». Tres filas, una cabecera, `(3 rows)`: eso es la cosa.

Misión 9.J2 · Java

`GET /tasks` desde la base de datos vía `JdbcTemplate`. El README explica configuración con marcadores o credenciales de ejemplo explícitamente desechables. Contraseñas reales de base de datos se quedan fuera de git, incluso para localhost.

Misión 9.J3 · Java

Rómpelo a propósito: contraseña equivocada en el yml, arranca, **una** línea de excepción: al README. Luego devuélvela. Luego una base de datos que no existe. Luego una tabla que no existe. Tres errores distintos, tres sentidos distintos. Esto no es sadismo. Es un mapa de accidentes.

Escóndelo en GitHub

Commit `week9: psql and jdbc`. En el commit: el SQL que crea la tabla, no solo Java. El esquema también es código.

### 7.2 Lección 10. JPA: la tabla finge ser un objeto

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

Ayer Java preguntaba a la base de datos en texto. Hoy un objeto finge ser una fila. Eso es cómodo hasta que miente. Miente bonito: «pero tengo el campo», y la columna no está.

``` text
@Entity
@Table(name = "tasks")
public class Task {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private String title;
    private boolean done;

    protected Task() {}

    public Task(String title) {
        this.title = title;
    }

    public Long getId() { return id; }
    public String getTitle() { return title; }
    public boolean isDone() { return done; }
    public void setTitle(String title) { this.title = title; }
    public void setDone(boolean done) { this.done = done; }
}
```

Necesitas un constructor sin argumentos: JPA lo llama desde el subsuelo, luego rellena los campos. `protected` basta para JPA. Restringe una llamada directa ordinaria `new Task()` desde otro paquete, pero código en el mismo paquete aún puede llamarlo; una subclase puede invocarlo por `super()`. No impide cada tarea sin nombre. Getters/setters: sí, verboso, estamos en Java. `record` como entidad: aún no: JPA quiere mutar campos en un objeto vivo, y un record es un congelado.

`GenerationType.IDENTITY`: «Postgres repartirá el id, tenemos `BIGSERIAL`». No `AUTO` «lo que sea». No `SEQUENCE` hasta que tú mismo entiendas por qué una secuencia aparte. La estación se sostiene en IDENTITY, y se sostiene bien.

#### 7.2.1 Una interfaz vacía que miente sobre estar vacía

``` text
public interface TaskRepository extends JpaRepository<Task, Long> {}
```

Una interfaz vacía, y Spring escribe la implementación. Parece fraude. Dentro: no fraude, generación de código, pero se siente igual.

`JpaRepository<Task, Long>` significa: entidad `Task`, clave primaria `Long`. Los métodos ya están: `save`, `findById`, `findAll`, `deleteById`. Nombres como `findByTitle`, `findByDone` Spring también los armará desde el nombre del método. No armes diez `findBy` todavía. Un CRUD.

Servicio:

``` text
@Service
public class TaskService {
    private final TaskRepository tasks;

    public TaskService(TaskRepository tasks) {
        this.tasks = tasks;
    }

    public Task create(String title) {
        if (title == null || title.isBlank()) {
            throw new IllegalArgumentException("title required");
        }
        return tasks.save(new Task(title.strip()));
    }

    public List<Task> findAll() {
        return tasks.findAll();
    }
}
```

Controlador como el mes 2, solo que la lista vive no en un campo del servicio sino en Postgres. Reinicia Spring: las tareas aún están. Por eso trajimos al elefante.

#### 7.2.2 Flyway: esquema desde archivos, no desde adivinanzas de medianoche

Archivo `src/main/resources/db/migration/V1__tasks.sql`:

``` text
CREATE TABLE tasks (
    id         BIGSERIAL PRIMARY KEY,
    title      TEXT NOT NULL,
    done       BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

Dos guiones bajos tras la versión. `V1__tasks.sql`: sí. `V1_tasks.sql`: Flyway no lo comerá y se ofenderá misteriosamente. El nombre de archivo es un contrato.

En `application.yml`:

``` text
spring:
  jpa:
    hibernate:
      ddl-auto: validate
    show-sql: true
  flyway:
    enabled: true
```

`validate`: «comprueba las anotaciones contra el esquema vivo, no garabatees nada». Desajuste: no arrancamos. Eso es bueno. Un arranque rojo vence a una columna fantasma callada.

Ley de la estación

El esquema vive en migraciones SQL. Las anotaciones describen lo que **ya existe**. Si cambiaste un campo: escribe `V2__...sql`, no esperes que Hibernate adivine y todos alrededor te den las gracias.

Starter: `spring-boot-starter-data-jpa` más Flyway (`flyway-core` y para Postgres: `flyway-database-postgresql` en versiones recientes). Comprueba la versión en **tus** docs de Spring Boot, no en un artículo de 2019.

**Advertencia de pérdida de datos:** borrar una base de datos elimina todos sus datos y no puede deshacerse. Ensaya solo en una base de datos de ejercicio local desechable cuyo contenido puedes perder. Si `taskdb` contiene algo valioso, déjala en paz: crea una base de datos de ejercicio vacía fresca y apunta la URL del datasource ahí. Solo para una base de datos desechable, bórrala, crea una vacía y arranca la app. Flyway corre V1, una fila aparece en `flyway_schema_history`. Ese es el diario de la esclusa: qué migraciones ya pasaron. No edites a mano un V1 que ya voló a otra máquina. Solo una versión nueva. Si no, la historia de tu amigo diverge, y ambos tendrán razón, y ambos rojos.

#### 7.2.3 Tres días de Hibernate rojo: sigue la cadena `Caused by`

Una pila Spring es como un anuncio de estación: primero «atención», luego diez aclaraciones, y solo al fondo «la escotilla está abierta». Sigue la cadena `Caused by`: el primer mensaje puede ser solo un envoltorio. Encuentra la causa que explica el fallo y un marco de pila relevante cercano de tu propio código, si hay uno. Ni la línea de más arriba ni la de más abajo siempre dan toda la respuesta.

Aquí hay una sesión de horror hipotética: añadiste un campo `createdAt` con `@Column(name = "created_at")` a la entidad pero te conectaste a una tabla vieja sin esa columna. La entidad de arriba aún no tiene ese campo, y V1 ya crea la columna; ese par en sí no debería producir el error mostrado aquí. En esta versión hipotética, arranque de app significa media pantalla de rojo.

``` text
org.springframework.beans.factory.BeanCreationException:
Error creating bean with name 'entityManagerFactory' defined in class path resource
[org/springframework/boot/autoconfigure/orm/jpa/HibernateJpaConfiguration.class]:
Failed to initialize dependency 'flywayInitializer' (or similar)
...
Caused by: org.hibernate.tool.schema.spi.SchemaManagementException:
Schema-validation: missing column [created_at] in table [tasks]
```

Despacio

La primera línea dice: «el bean no se creó». Eso es clima. La noticia concreta en esta cadena: la entidad espera `created_at`, pero la tabla `tasks` no tiene tal columna. Tratamiento: `\d tasks` en psql, compara con la clase, añade un `V2` o arregla V1 **si nadie más ha usado este V1 aún**. No «recrea el proyecto». El proyecto es inocente. Falta la columna.

Otro golpe:

``` text
Caused by: org.hibernate.InstantiationException:
No default constructor for entity:  : com.example.taskmanager.Task
```

Falta el constructor sin argumentos. JPA no puede crear la entidad desde el subsuelo. Añade `protected Task() {}`: ese acceso basta para JPA. `public` lo abriría a todos; `protected` restringe llamadas directas ordinarias desde fuera del paquete, pero aún permite código del mismo paquete y la llamada `super()` de una subclase. Tareas sin nombre aún son posibles.

Otro:

``` text
Caused by: org.springframework.beans.factory.BeanCreationException:
Error creating bean with name 'taskController'
...
Caused by: ... No default constructor for ... TaskService
```

Esto ya no es Hibernate, es Spring: un servicio sin constructor que tome el repositorio, y sin uno vacío. Un constructor con dependencias: bien, Spring lo tomará. Dos: se confunde. No los críes.

Otro, el circo amado con nombres:

``` text
Caused by: org.hibernate.tool.schema.spi.SchemaManagementException:
Schema-validation: missing column [done] in table [tasks]
```

En SQL lo llamaste `is_done`, en Java: `done`. O al revés. O Postgres guardó `"Done"` con comillas, y Hibernate busca `done`. `\d tasks` es la verdad. Anotación `@Column(name = "done")`: si lo quieres explícito.

Mala idea

Tres días de Hibernate rojo: sigue la cadena `Caused by` hasta la causa que explica el fallo. En estos ejemplos es «sin columna» o «sin constructor»; otro fallo puede tener otra causa. No «recrea el proyecto». Recrear el proyecto es como salir al espacio sin traje porque la esclusa pitó.

#### 7.2.4 Un proyecto contiene tareas, JSON no debe comerse su propia cola

La relación «proyecto contiene tareas»:

``` text
@Entity
@Table(name = "projects")
public class Project {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private String name;

    @OneToMany(mappedBy = "project")
    private List<Task> tasks = new ArrayList<>();
}

@Entity
@Table(name = "tasks")
public class Task {
    // ...
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "project_id")
    private Project project;
}
```

Migración V2 (ya que V1 ya hizo tasks sin proyecto: no reescribas V1, añade):

``` text
CREATE TABLE projects (
    id   BIGSERIAL PRIMARY KEY,
    name TEXT NOT NULL
);

ALTER TABLE tasks
    ADD COLUMN project_id BIGINT REFERENCES projects (id);
```

No devuelvas un ciclo en JSON «project → tasks → project → …». Jackson caminará los getters como un robot aspiradora en un compartimento de espejos. El navegador se cuelga, culparás al universo.

Devuelve un DTO sin referencia hacia atrás:

``` text
public record TaskView(Long id, String title, boolean done) {}
public record ProjectView(Long id, String name, List<TaskView> tasks) {}
```

El servicio construye `ProjectView` a mano. El controlador no devuelve la entidad. Una entidad es una bata en casa. JSON es lo que puedes mostrar a un invitado.

Qué acaba de pasar

`mappedBy = "project"` significa: «compañero, la columna de relación vive del lado Task, no dibujes una segunda». Sin él Hibernate a veces inventa una tabla puente extra, y en `\dt` ves `projects_tasks` como un pariente no invitado.

`FetchType.LAZY` en `Task.project` pide a Hibernate no traer el proyecto hasta que se necesite. La colección `Project.tasks` también es perezosa por defecto. Caminar esa colección para cada proyecto puede traer N+1; esa es la lección siguiente. Hoy, no fijes `EAGER` por si acaso. Por si acaso puede acarrear todo cuando solo querías un nombre.

#### 7.2.5 Repara la estación cuando «pero ayer funcionaba»

- La app arrancó, sin tablas: Flyway está apagado, o pone archivos en otro sitio que `db/migration`.
- Flyway escribe `checksum mismatch`: editaste un V1 que ya corrió. Devuelve el archivo, haz un V3. Solo para una **base de datos de ejercicio local desechable** cuyos datos puedes perder puedes borrarla y correr desde cero. Localhost solo no hace segura la eliminación: todos los datos se pierden. Nunca uses esta reparación en una base de datos con datos valiosos o en prod.
- `failed to connect`: contraseña, puerto, WSL contra Windows otra vez.
- Guardaste una entidad, psql está vacío: miras la base de datos equivocada / el esquema `public` equivocado. O la transacción revirtió: eso es mañana.

Misión 10.L1 · Lisp

Proyectos como listas anidadas. `tasks-of` por id de proyecto. Un mapa de estación, no una hoja Excel. Por ejemplo `'((1 . (airlock antenna)) (2 . (coffee)))`.

Misión 10.J1 · Java

Entidad, repositorio, CRUD por HTTP, Flyway V1. Para que tras borrar la base de datos el mundo se levante desde SQL, no desde memoria. Comprueba solo en una base de datos de ejercicio local desechable: borrarla pierde todos los datos. Si `taskdb` contiene algo valioso, usa una base de datos de ejercicio vacía fresca y cambia la URL del datasource en cambio. En esa base de datos vacía, `spring-boot:run`: las tablas están.

Misión 10.J2 · Java

`Project` y `GET /projects/{id}/tasks`. JSON sin anidamiento infinito. La estación no es recursiva. Bueno, casi.

Misión 10.J3 · Java

Diverge el esquema a propósito: añade un campo a la entidad, no escribas migración, `ddl-auto: validate`. El arranque es rojo. Encuentra el mensaje de desajuste de esquema en la cadena `Caused by` y cítalo en el README. Luego escribe V2 y arréglalo. Esta lección trata de leer errores, no de «para que esté verde».

### 7.3 Lección 11. Todo o nada, y el olor de consultas extra

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

#### 7.3.1 Una esclusa y dinero: para qué un «trato» siquiera

La estación tiene dos escotillas de esclusa. Abre ambas a la vez: el aire se va, tú también. La regla: o ambas están cerradas, o una está abierta y la otra sostiene. No hay intermedio «estoy justo en el medio» para el aire.

El dinero es la misma esclusa. Debita 100 de la cuenta de Alex, acredita 100 a Borya. Si tras el débito las luces parpadearon y el crédito nunca pasó: 100 desaparecieron. No «temporalmente en tránsito». Desaparecieron. El capitán estará descontento, y eso es decir poco.

``` text
start of deal
  Alex:  500 → 400
  Borya: 100 → 200
end of deal  → both changes visible
```

Si chocó entre los dos UPDATE:

``` text
start of deal
  Alex: 500 → 400
  BOOM
rollback → Alex is 500 again, Borya 100, as if nothing happened
```

Despacio

Una transacción no es «rápida». Una transacción es **todo o nada**. O ambas escotillas están en la posición correcta, o la estación finge que nunca tocaste la palanca. `@Transactional` en un método de servicio dice a Spring: cada SQL dentro es un trato. Una excepción (no comprobada, una RuntimeException ordinaria): reversión. Llegaste al final del método: commit, `COMMIT`. Hasta que haya commit, otra sesión en psql puede no ver esos cambios. Eso no es un bug. Es la esclusa aún no cerrada.

Primero, en la base de datos de práctica, crea las dos cuentas una vez y deja que estos comandos de configuración hagan commit:

``` text
CREATE TABLE accounts (name TEXT PRIMARY KEY, balance INTEGER NOT NULL);
INSERT INTO accounts (name, balance) VALUES ('alex', 500), ('borya', 100);
```

Ahora usa dos sesiones psql conectadas a esa misma base de datos. Sesión 1:

``` text
BEGIN;
UPDATE accounts SET balance = balance - 100 WHERE name = 'alex';
-- no COMMIT yet
```

Sesión 2, otra ventana psql:

``` text
SELECT name, balance FROM accounts WHERE name = 'alex';
```

Antes de que la sesión 1 haga commit, la sesión 2 no puede ver su cambio sin confirmar. En el aislamiento por defecto READ COMMITTED de PostgreSQL, tras `COMMIT;` un nuevo `SELECT` en la sesión 2 ve 400. Si la sesión 1 en cambio dice `ROLLBACK;`, Alex se queda en 500. Un aislamiento más fuerte puede guardar una instantánea más vieja por más tiempo; no expone escrituras sin terminar.

Igual para tareas: crea un proyecto y la primera tarea. Si el título de la tarea está vacío: el proyecto tampoco debe quedarse en la base de datos. Si no, `\dt` hospeda un proyecto huérfano, y juras «pero el método falló». Falló. Pero sin trato logró confirmar la primera mitad.

#### 7.3.2 `@Transactional`: en público, no en secreto

``` text
@Service
public class ProjectService {
    private final ProjectRepository projects;
    private final TaskRepository tasks;

    public ProjectService(ProjectRepository projects, TaskRepository tasks) {
        this.projects = projects;
        this.tasks = tasks;
    }

    @Transactional
    public Project createWithFirstTask(String projectName, String taskTitle) {
        Project p = projects.save(new Project(projectName));
        if (taskTitle == null || taskTitle.isBlank()) {
            throw new IllegalArgumentException("title required");
        }
        tasks.save(new Task(taskTitle.strip(), p));
        return p;
    }

    @Transactional
    public void completeAll(Long projectId) {
        List<Task> found = tasks.findByProjectId(projectId);
        found.forEach(t -> t.setDone(true));
    }
}
```

En `completeAll` no hay `save` explícito. El truco sucio de JPA: un objeto que trajiste dentro de una transacción saldrá como UPDATE al commit. Eso se llama dirty checking, «espiar qué se manchó». Cómodo. Y aterrador cuando no esperabas un UPDATE y salió igual.

No lo cuelgues en `private`: Spring mira por un proxy y no ve private. Magia con un agujero.

Despacio

Spring desliza un **envoltorio** en lugar de tu servicio. Llamada desde fuera: el envoltorio abre una transacción, llama tu método, cierra. Una llamada a `this.createWithFirstTask(...)` desde un método vecino de la misma clase: salta el envoltorio, vas directo. Sin transacción. Como tocar en tu propia esclusa desde dentro: puerta equivocada. Así que `@Transactional` vive en un método **público** que se llama desde fuera: desde un controlador, desde un test. No en `private void helper()`.

Comprueba con tus ojos. Un test o curl: crea un proyecto con título de tarea vacío. En psql:

``` text
SELECT * FROM projects;
SELECT * FROM tasks;
```

Compara con lo que había antes de la llamada fallida: ningún proyecto o tarea nuevo debería quedarse. Ambas tablas están vacías solo si estaban vacías para empezar. Un proyecto nuevo se queda sin primera tarea: acabas de inventar un huérfano. Busca una excepción comprobada que no revirtió, un método privado, una llamada que saltó el proxy, o guardados fuera de la transacción compartida.

Mala idea

No atrapes `Exception` dentro de un método transaccional y la tragues. Tragada: Spring piensa que todo está bien, hace COMMIT. El incendio se registra como «guardia exitosa».

#### 7.3.3 N+1: cincuenta proyectos, cincuenta y una consultas, cinta quemada

Encendiste `spring.jpa.show-sql=true` (y mejor también `logging.level.org.hibernate.SQL: DEBUG`). Hiciste `GET /projects`. En el log:

``` text
Hibernate:
    select p1_0.id, p1_0.name from projects p1_0
Hibernate:
    select t1_0.id, t1_0.done, t1_0.project_id, t1_0.title
    from tasks t1_0 where t1_0.project_id=?
Hibernate:
    select t1_0.id, t1_0.done, t1_0.project_id, t1_0.title
    from tasks t1_0 where t1_0.project_id=?
Hibernate:
    select t1_0.id, t1_0.done, t1_0.project_id, t1_0.title
    from tasks t1_0 where t1_0.project_id=?
```

Y así. Un `select` de proyectos. Luego **para cada** proyecto: su propio `select` de tareas, porque la lista de tareas es perezosa: Jackson (o tu bucle) tocó `getTasks()`, Hibernate fue a la base de datos. 50 proyectos: 51 consultas. Eso es N+1. Huele a cinta adhesiva quemada.

Despacio

Por qué «más uno»: N proyectos padres, una consulta por cada colección de tareas, más una consulta para la lista de proyectos. No «la base de datos es lenta». Le preguntaste cincuenta y una veces en vez de un JOIN. En tres filas no lo notarás. En tres mil el capitán lo notará, el usuario lo notará, y tu portátil empezará a aullar como una bomba.

La cura viene después, pero hoy al menos aprende el olor y ve **una vez** la medicina:

``` text
@Query("select distinct p from Project p left join fetch p.tasks")
List<Project> findAllWithTasks();
```

`JOIN FETCH`: «trae las tareas en la misma consulta». En el log tras eso a menudo obtienes **un** `select ... from projects ... left join tasks`. No siempre SQL bonito. Pero uno. Usa `findAllWithTasks()` para la misma lista `GET /projects` que mediste, luego construye los DTO.

No trates todo con `EAGER`. EAGER es «arrastra siempre». Entonces `findAll` de proyectos para un desplegable acarreará toneladas de tareas que nadie pidió. Trata la consulta concreta que huele.

Un JOIN en psql, para que veas qué quiere Hibernate:

``` text
SELECT p.id, p.name, t.id, t.title
FROM projects p
LEFT JOIN tasks t ON t.project_id = p.id
ORDER BY p.id, t.id;
```

Una tabla a la izquierda, tareas a la derecha, tareas vacías: `NULL` en las columnas de la derecha. Ese es el mismo JOIN FETCH, solo que a mano. Si este SELECT tiene sentido: la anotación ya no es una oración.

Cuenta las consultas: un `GET`, ojos en el log, marcas de conteo en los márgenes del README. Si hay tantas consultas como compartimentos: ahí está, N+1, di hola.

![Una petición. ¿Cuántos viajes? Para cincuenta padres: una consulta más cincuenta consultas extra hacen 51. Elige un plan de traída para los datos que necesitas.](assets/06-nplusone.jpg)

Una petición. ¿Cuántos viajes?
Para cincuenta padres: una consulta más cincuenta consultas extra hacen 51. Elige un plan de traída para los datos que necesitas.

#### 7.3.4 Aislamiento: una palabra en la entrevista, no un botón esta semana

Pueden preguntar «qué es aislamiento». Respuesta corta honesta: cuánto un trato ve las esclusas sin cerrar ajenas. Por defecto Postgres es `READ COMMITTED`: ves solo lo confirmado. `SERIALIZABLE` es más estricto y más caro. No enciendas serializable «por seguridad» en un CRUD de manual. Seguridad hoy es `@Transactional` en el método donde dos cambios deben vivir o morir juntos.

Misión 11.L1 · Lisp

Una lista de operaciones. Si `'fail` está entre ellas: no apliques ninguna. Una «transacción» de juguete: o la esclusa cerró, o nunca la tocaste. Sin escotilla medio abierta.

Misión 11.J1 · Java

Un método: proyecto + primera tarea. Título de tarea vacío: el proyecto tampoco debe quedarse en la base de datos. Comprueba con tus ojos en `psql`. No confíes solo en un test que mira el mismo EntityManager: mira con otro ojo, desde otra ventana.

Misión 11.J2 · Java

Log SQL, un `GET` de la lista, conteo de consultas en el README. Si hay tantas consultas como compartimentos: ahí está, N+1, di hola.

Misión 11.J3 · Java

El mismo `GET`, pero por un método con `JOIN FETCH` (o una consulta DTO sin colección perezosa). Cuenta `select` en el log otra vez. Dos números lado a lado en el README: antes y después. Si «después» no es menor: atornillaste fetch en el sitio equivocado, o Jackson aún toca otra relación.

### 7.4 Lección 12. Tests que pegan en una base de datos real

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

Un test unitario de un servicio con repositorio simulado comprueba que llamaste `save`. No comprueba que Postgres tragó la fila, que Flyway corrió, que `NOT NULL` vive. Para fin de mes necesitas tests que **toquen**. Si no, tienes una barra verde y una base de datos muerta: como una luz verde en una escotilla abierta.

#### 7.4.1 El ideal: Postgres en una caja por la duración del test

Testcontainers: Docker levanta un Postgres real, el test corre migraciones, luego la caja muere. Para este ejemplo Boot 3 / Testcontainers 1.x, conserva `spring-boot-starter-test` y añade `org.testcontainers:postgresql` más `org.testcontainers:junit-jupiter`, todo en alcance test. El último suministra `@Testcontainers` y `@Container`; no es la dependencia JUnit de nombre parecido. `spring-boot-testcontainers` sirve para las funciones de integración extra de Boot, pero este ejemplo `@DynamicPropertySource` no lo requiere. Deja que tu BOM de Boot gestione versiones compatibles.

``` text
@SpringBootTest
@Testcontainers
class TaskServiceIntegrationTest {

    @Container
    static PostgreSQLContainer<?> postgres =
        new PostgreSQLContainer<>("postgres:16-alpine");

    @DynamicPropertySource
    static void props(DynamicPropertyRegistry r) {
        r.add("spring.datasource.url", postgres::getJdbcUrl);
        r.add("spring.datasource.username", postgres::getUsername);
        r.add("spring.datasource.password", postgres::getPassword);
    }

    @Autowired TaskService service;

    @Test
    void createThenFind() {
        Task t = service.create("airlock");
        assertTrue(service.findById(t.getId()).isPresent());
        assertEquals("airlock", service.findById(t.getId()).get().getTitle());
    }
}
```

Esto no es «magia Docker». Es un elefante honesto, solo temporal. Si el test está verde aquí, hay buena oportunidad de que tampoco mienta en tu `localhost:5432`.

Mac, Windows, WSL

Docker Desktop en Mac: normalmente simplemente funciona. En Windows: instala con el backend WSL2, no Hyper-V «por la casilla». En WSL `docker ps` debería ver los mismos contenedores. Si IDEA está en Windows y Docker solo en Ubuntu: dos capitanes otra vez.  
Sin Docker y aún con miedo: un perfil `test` y H2. En el README **honestamente**: «prod es Postgres, tests son un atajo». Una mentira en el README sale en una entrevista más rápido de lo que puedes decir «en realidad». H2 no es Postgres. `TIMESTAMPTZ`, arreglos, un montón de funciones: un dialecto distinto. Para un júnior en el mes 3: una muleta aceptable, si está firmada.

#### 7.4.2 Cuatro gestos, cuatro tests, no «bueno, lo toqué con los ojos»

``` text
@Test
void unknownIdIsEmpty() {
    assertTrue(service.findById(9_999_999L).isEmpty());
}

@Test
void updateChangesTitle() {
    Task t = service.create("old");
    service.rename(t.getId(), "new");
    assertEquals("new", service.findById(t.getId()).get().getTitle());
}

@Test
void deleteThenGone() {
    Task t = service.create("temporary");
    service.delete(t.getId());
    assertTrue(service.findById(t.getId()).isEmpty());
}
```

Rojo/verde, no «bueno, lo toqué con los ojos». Los ojos mienten cuando quieres dormir. `assertTrue(true)` es un crimen contra la estación: un test que no puede fallar.

Para HTTP por un servidor real, usa `@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)` y `TestRestTemplate`. Para un entorno servlet simulado, usa `@SpringBootTest` más `@AutoConfigureMockMvc` y `MockMvc`. Al menos crear, y get de un desconocido. Cuatrocientos en título vacío, no quinientos.

El test transaccional de la lección 11 también pertenece aquí. Registra `projectRepository.count()` antes de la llamada fallida; tras la excepción esperada, afirma que el conteo no cambió. `assertEquals(0, projectRepository.count())` es correcto solo con un fixture explícitamente vacío. Luego echa un vistazo a psql una vez en tu vida, para creer que la reversión pasó.

#### 7.4.3 El README de esta semana es un diario de barco, no poesía

Cómo levantar Postgres en Mac **y** en WSL/Windows. Qué url en el yml. Cómo correr migraciones (corren solas al arrancar: escribe eso). Cómo probar: `./mvnw test` / `mvnw.cmd test`. Cinco curl: health si lo tienes, POST, GET de la lista, GET de una, DELETE. JSON de ejemplo. Si Docker se requiere para Testcontainers: una línea «sin Docker los tests de integración no se levantarán».

Máquina ajena (o tu segundo SO) es el criterio. «Funciona en mi IDEA» no es una guardia completada.

#### 7.4.4 Qué debería haber en cubierta al final de la semana 12

Un CRUD vivo. Esquema en SQL, no en tu cabeza. Entidades sin salir como ciclo en JSON. Al menos un escenario `@Transactional` que revierte. Un log SQL que viste con tus propios ojos. Una docena de tests, y no todos simulados. Un commit. Eso es un «monolito». Un programa. No un zoológico.

No pongas Kafka en este commit, ni «para leer». Puedes leer en un navegador, no en `pom.xml`.

Misión 12.L1 · Lisp

Un «test de integración» de juguete sin JUnit: guarda tareas, arranca un SBCL **nuevo**, carga, comprueba `equal` contra lo esperado. Si no igual: `(error "station lost the log")`. La misma sensación que un IT verde: un segundo proceso, no la misma memoria.

Misión 12.J1 · Java

crear; get de un desconocido; actualizar título; borrar. Rojo/verde, no «bueno, lo toqué con los ojos».

Misión 12.J2 · Java

README: cómo levantar Postgres en Mac **y** en WSL/Windows, migraciones, tests, curl.

Escóndelo en GitHub

Commit `week12: crud postgres`. No pongas Kafka en este commit, ni «para leer».

Sabotaje del domingo

Tu propia «base de datos» chiquita: añades a un archivo, en memoria un mapa de id → sitio en el archivo. `insert` escribe al final. `select` por id salta. Luego compara con Postgres y respétalo un poco: acabas de esbozar un pedazo de aquello por lo que a la gente le pagan, y hasta tienen vacaciones.

SICP · ábrelo solo si pica

Estado que sobrevive a un proceso es una pregunta vieja: qué son datos si el programa se apagó. Un archivo, una tabla, un log. Si pica «puede una base de datos ser una lista de pares»: puede, ya hiciste una alist. Postgres es una lista de pares que aprendió a responder preguntas y a no perder su cola en una corriente.

## 8 Mes 4. Lo que preguntan en la sala con pizarra

Llevamos el monolito a «esto puedes mostrarlo a un humano». Usuarios, contraseñas (no en claro, no somos bárbaros), índices, páginas de veinte. En paralelo: colecciones y los rompecabezas simples sin los cuales una entrevista se vuelve lotería. Lisp: puedes empezar un lenguajito propio. Eso es legal e incluso deseable.

Para el final de la semana dieciséis no «conoces Spring Security». Puedes explicar **en voz alta** por qué una contraseña no se sienta como texto, por qué `?userId=` en la URL es un agujero del tamaño de una esclusa, por qué un `HashMap` perdió una clave, y por qué un contador de dos hilos falla. A las pizarras les encanta eso. Kafka en una pizarra sin eso es un silbato sin aire.

Hoy en la estación ·  2 h 40 min

**Lun–Jue:** 40 min Lisp (registro, hash-table, pila, pureza) + 120 min Java (auth, índice, colecciones, carreras).  
**Viernes:** termina Security hasta «el id ajeno no lee».  
**Sábado:** paginación, EXPLAIN, tres rompecabezas de entrevista.  
**Domingo:** una grabadora de voz, ocho preguntas. Vergüenza escuchar: buena señal: las orejas aún viven.

Ley de la estación

La entrada aquí es con un CRUD vivo y Postgres. Sin base de datos: vuelve al mes 3. Contraseñas en memoria vacía son teatro: reiniciaste, y cada usuario murió con el decorado.

### 8.1 Lección 13. Quién eres, y por qué la contraseña no es «1234»

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

#### 8.1.1 Un cuento de volcado que cuentan demasiado tarde

Imagina: alguien filtró la tabla `users`. No «hackeó prod en una película». Filtró. Una copia de seguridad en un pendrive, logs, un interno con `SELECT *`, una copia «para mirar». ¿Qué hay en el archivo?

Si es esto:

``` text
 id | email              | password
----+--------------------+----------
  1 | alex@module.space  | 1234
  2 | borya@module.space | qwerty
```

Felicidades. El villano no tiene «hashes». Tiene **contraseñas**. Alex usa `1234` también en el correo, y en ese foro raro de antenas. Borya usa `qwerty` en todas partes. Un volcado: llaves a media vida de gente que confió en ti. Un código de esclusa pegado fuera al menos puedes verlo. Una contraseña como texto en la base de datos es cinta que pegaste tú mismo y olvidaste.

Un hash es una picadora de carne de un sentido. No puedes deshacer la salchicha. La base de datos guarda salchicha. Al iniciar sesión pasas la contraseña por la picadora otra vez y comparas salchicha con salchicha. Ni tú, capitán de estación, deberías poder «recordar la contraseña». Solo restablecerla.

``` text
password "comet" → BCrypt → $2a$10$...long mush...
```

En el volcado: papilla. Un arcoíris de «1234» precomputado → md5 no ayuda si hay **sal**: un pedazo de aleatoriedad, distinto por usuario, mezclado en el hash. BCrypt pone la sal dentro de la propia cadena `$2a$10$...`. Así dos personas con contraseña `1234` obtienen un hash **distinto**. Bonito y malo.

Despacio

«¿Por qué no cifrar la contraseña en vez de hashearla?» Un cifrado es de dos sentidos: tienes la llave, puedes recuperar el texto. Así la llave se sienta en algún sitio, y quien tomó la base de datos **y** la llave lee contraseñas otra vez. Un hash no se abre con una llave. Se abre solo con un nuevo «prueba esta contraseña: ¿coincide?». Por eso `matches`, no `decrypt`.

No escribas tu propio hash vía `String.hashCode()` o MD5 «para el manual en prod». El manual es Lisp `sxhash` abajo, y diremos enseguida que es un muñeco. En Java: BCrypt.

``` text
@Bean
PasswordEncoder passwordEncoder() {
    return new BCryptPasswordEncoder();
}
```

Registro: `encode`. Inicio de sesión: `matches`. Nunca registres una contraseña, ni «por un minuto», ni en DEBUG, ni una de manual. El hábito es contagioso. En seis meses encenderás DEBUG en prod y enviarás contraseñas a Grafana. La estación no perdona eso, y seguridad tampoco.

#### 8.1.2 Una tabla de personas, no «solo un campo en tasks»

Flyway `V3__users.sql` (elige tu número si V2 ya es índices o proyectos):

``` text
CREATE TABLE users (
    id            BIGSERIAL PRIMARY KEY,
    email         TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL
);

ALTER TABLE tasks
    ADD COLUMN user_id BIGINT REFERENCES users (id);
```

Email único: dos Alex con una dirección: un lío de qué esclusa es de quién. `UNIQUE` lo atrapará incluso si el servicio olvidó comprobar.

``` text
@Entity
@Table(name = "users")
public class UserAccount {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private String email;
    private String passwordHash;
    // empty constructor, getters...
}
```

No llames la clase `User` enseguida: Spring Security ya tiene `User`. Una colisión de nombres es un circo aparte a las tres de la mañana.

Registro:

``` text
public void register(String email, String rawPassword) {
    if (users.existsByEmail(email)) {
        throw new IllegalArgumentException("email taken");
    }
    String hash = encoder.encode(rawPassword);
    users.save(new UserAccount(email, hash));
}
```

Inicio de sesión: encontrado por email, `encoder.matches(raw, account.getPasswordHash())`. Sin coincidencia: 401, la misma redacción para «no hay tal usuario» y «contraseña equivocada». Si no, sondean qué emails viven desde la respuesta.

Luego JWT o una cookie de sesión. **Uno**. No ambos, no eres un bufé.

- Sesión: el servidor recuerda «este navegador es Alex», un número aleatorio en una cookie. Simple. Escalar después duele más; hoy tienes un servidor.
- JWT: el servidor entrega un boleto firmado. El cliente lleva el boleto en la cabecera `Authorization: Bearer <token>`. El servidor no guarda sesión, comprueba la firma. Boleto robado: caminan como Alex hasta que caduca.

Mala idea

La primera guía «JWT en 15 minutos» de 2018 puede estar ya muerta. Comprueba los docs para **tu** versión Spring Boot. Hechizos viejos a veces abren la puerta equivocada. `WebSecurityConfigurerAdapter` es un museo. Busca `SecurityFilterChain` y `http.authorizeHttpRequests`.

Un esqueleto mínimo en Boot 3 / Java 21: públicos `POST /auth/register` y `POST /auth/login`, más el diagnóstico inofensivo `GET /health`. Las rutas de tareas requieren autenticación. El punto de entrada abajo da a un llamante no autenticado 401; la verificación JWT aún necesita conectarse.

El esqueleto de cadena se ve más o menos así. Esto no es texto sagrado: comprueba los docs para **tu** Boot.

``` text
@Bean
SecurityFilterChain api(HttpSecurity http) throws Exception {
    http
        .csrf(csrf -> csrf.disable())
        .sessionManagement(s ->
            s.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
        .exceptionHandling(ex -> ex.authenticationEntryPoint(
            (request, response, error) -> response.sendError(401)))
        .authorizeHttpRequests(auth -> auth
            .requestMatchers(org.springframework.http.HttpMethod.GET, "/health").permitAll()
            .requestMatchers("/auth/**").permitAll()
            .anyRequest().authenticated());
    // later: JWT filter before UsernamePasswordAuthenticationFilter
    return http.build();
}
```

`csrf.disable()` en una API JWT de manual está bien, porque CSRF trata de una cookie de navegador, y tenemos un boleto en una cabecera. No lo mates así en sesiones con cookie. `STATELESS`: el servidor no pone una sesión HTTP; cada petición lleva el boleto otra vez. El punto de entrada arriba suministra 401 para peticiones no autenticadas. Esto aún es un esqueleto: el paso de validación JWT y autenticación debe implementarse antes de que un boleto válido pueda abrir la puerta.

#### 8.1.3 Una sesión de inicio que tienes que ver con tus ojos

``` text
curl -s -X POST localhost:8080/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"alex@module.space","password":"comet"}'
```

Una respuesta como `201` o un cuerpo `{"id":1}`. En psql:

``` text
SELECT id, email, password_hash FROM users;
```

``` text
 id | email              | password_hash
----+--------------------+----------------------
  1 | alex@module.space  | $2a$10$N9qo8uLOickgx2ZMRZoMye...
```

No `comet`. Si ves una contraseña clara: olvidaste `encode`. Para. No hagas commit.

``` text
curl -s -X POST localhost:8080/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"alex@module.space","password":"comet"}'
```

El cuerpo tiene la forma `{"token":"header.payload.signature"}`; estas palabras son marcadores, no un token que funcione. Un JWT firmado tiene tres partes codificadas Base64url separadas por puntos. La del medio es la carga: decodifícala y puedes ver `sub` / email. Codificar no es cifrar. La tercera parte es la firma. Valídala, la caducidad y las afirmaciones esperadas antes de confiar en el boleto. La llave de firma pertenece a configuración local o al entorno, no a git.

``` text
curl -s localhost:8080/tasks \
  -H "Authorization: Bearer <token>"
```

Sin cabecera: 401. Con boleto: la lista de Alex, vacía o no. Tareas de nadie más, aunque estén en la base de datos. Comprueba con un segundo usuario.

#### 8.1.4 Por qué no `?userId=1`

Aquí hay un agujero que un júnior lleva a prod más a menudo que un `console.log` sobrante:

``` text
GET /tasks?userId=7
```

El servicio confía en el parámetro. Un vecino sustituye `?userId=1` y lee la lista titulada «no se lo digas a nadie». En la estación eso es como escribir el código de la esclusa en la escotilla y sorprenderse de que entró la gente equivocada.

Correcto: `Task` tiene un campo usuario. El servicio toma el actual del contexto, **no de la URL**.

``` text
public List<Task> myTasks(Authentication auth) {
    Long me = currentUserId(auth);
    return tasks.findByUserId(me);
}
```

Un id en la ruta `GET /tasks/42` es el id de una **tarea**, no del dueño. El dueño lo obtienes del boleto. Tarea 42 encontrada, el dueño no eres tú: 403 o 404. Elige uno y mantente leal.

Despacio

404 «no hay tal cosa» a un extraño es una mentira cortés: no confirmas que la tarea existe. 403 «sé que está ahí, no te lo daré» es más honesto para tus propias UI de admin, más parlanchín para extraños. Monolito de manual: elige 404 para ids ajenos y escríbelo en el README para que en un mes no olvides qué cara lleva la estación.

Un test con dos usuarios. Dos trajes espaciales, un ojo de buey que no es tuyo. Sin este test Security es decorado: un health verde y una escotilla con fuga.

``` text
@Test
void cannotReadForeignTask() {
    String alex = token("alex@module.space", "secret1");
    String borya = token("borya@module.space", "secret2");
    long id = createTask(alex, "airlock secret");
    getTask(borya, id).expectStatus().isNotFound(); // or 403
}
```

No pongas userId en el cuerpo JSON de `POST /tasks` «para hacerlo más fácil». El cliente miente. Siempre. Incluso si el cliente eres tú.

El mismo pecado en vestido bonito: `GET /users/7/tasks`. Parece RESTful. Si 7 viene de la URL y no se comprueba contra el boleto: mismo agujero, solo que de gala. La estación no tiene que tener «usuarios anidados» en la ruta. `GET /tasks` y «quién eres» desde SecurityContext: aburrido y hermético.

#### 8.1.5 Cuando Security se queja y tú te quejas de vuelta

- `403` en todo, incluido login: `requestMatchers("/auth/**")` es el prefijo equivocado, o el filtro JWT se traga login demasiado pronto.
- `401` con un boleto correcto: la cabecera no es `Authorization: Bearer <token>`, o una línea nueva extra, o pusiste comillas dentro. A PowerShell le encanta destrozar comillas: entra en WSL.
- Tras un reinicio todos están desconectados: el secreto JWT cambió (aleatorio en cada arranque). Pon el secreto en yml en localhost, no en git, junto a la contraseña de base de datos en `.gitignore`.
- Hash en la base de datos, login siempre false: comparaste cadenas hash a mano en vez de `matches`. BCrypt hace salchicha nueva en cada `encode`. Comparar dos hashes con `equals` es caminar contra una pared.
- Dos usuarios, ambos ven cada tarea: `findAll()` en vez de `findByUserId`. Security los dejó entrar por la puerta, el servicio abrió cada casillero.

#### 8.1.6 Lisp: un «hash» de juguete que no debes llevar a prod

``` text
(defun hash-dummy (password)
  (sxhash password))
```

Esto no es criptografía. `sxhash` es un número rápido para tablas en memoria. Dos contraseñas distintas pueden colisionar. Sin sal. El gesto: **secreto ≠ contraseña**. No enviamos bcrypt real en Lisp en este curso. La estación ya se sostiene con cinta adhesiva.

``` text
(defparameter *users* (make-hash-table :test 'equal))

(defun register (email password)
  (when (gethash email *users*)
    (error "exists"))
  (setf (gethash email *users*) (hash-dummy password))
  t)

(defun login (email password)
  (eql (gethash email *users*) (hash-dummy password)))
```

`(register "alex@module.space" "comet")`  
`(login "alex@module.space" "comet")` → `T`  
`(login "alex@module.space" "nope")` → `NIL`

No imprimas la contraseña al log. Ni `(format t "~a~%" password)` «para comprobar». Comprobado: bórralo.

Misión 13.L1 · Lisp

Registro: email → «hash». Email repetido: error. `login` compara hashes. Sin contraseñas en logs, ni de manual, el hábito es contagioso.

Misión 13.J1 · Java

Registro e inicio de sesión. `GET /tasks`: solo las tuyas. Las ajenas no brillan ni como «una lista vacía con una pista».

Misión 13.J2 · Java

Un id ajeno: 403 o 404. Elige uno y mantente leal. Un test con dos usuarios. Dos trajes espaciales, un ojo de buey que no es tuyo.

Misión 13.J3 · Java

Tres curl en el README: sin boleto; con boleto ajeno en id ajeno; con el tuyo. Tres estados. Si todos son 200: la escotilla está abierta, no celebres.

### 8.2 Lección 14. Un índice no acelera todo: acelera esto

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

Un libro sin índice: para encontrar el capítulo sobre la esclusa, hojeas desde la página uno. Un índice es una chuleta «esclusa → p. 214». Escribir el libro toma un poco más (tienes que actualizar el índice). Buscar es más rápido.

``` text
CREATE INDEX idx_tasks_user ON tasks (user_id);
```

Flyway `V4__idx_tasks_user.sql`: una línea, una personalidad grande. Sin un índice adecuado, `WHERE user_id = 1` normalmente necesita un escaneo completo. Con un índice, PostgreSQL gana otra ruta: un Index Scan o un Bitmap Index Scan. Aún elige por coste estimado; el índice es una opción, no una orden.

Esto no acelera `SELECT * FROM tasks`. Esto acelera **esta** condición. Un índice en cada columna «por si acaso» es un índice que lista cada palabra: el libro es más grueso, escribir duele más, y el beneficio vale un gato.

#### 8.2.1 Una sesión EXPLAIN, con miles de filas, si no falla

En tres filas Postgres puede saltarse el índice: «puedo verlo con mis ojos». Vierte miles.

``` text
INSERT INTO tasks (title, user_id)
SELECT 'task ' || g, 1
FROM generate_series(1, 5000) AS g;

INSERT INTO tasks (title, user_id)
SELECT 'foreign ' || g, 2
FROM generate_series(1, 5000) AS g;
```

Diez mil filas. No asusta. Basura de manual. Los usuarios referenciados con ids 1 y 2 ya deben existir; comprueba `SELECT id, email FROM users` y sustituye sus ids reales si hace falta.

**Antes** del índice (si aún no lo creaste, o bórralo con `DROP INDEX idx_tasks_user` en localhost):

``` text
EXPLAIN ANALYZE SELECT * FROM tasks WHERE user_id = 1;
```

Un pedazo de verdad que se ve como:

``` text
Seq Scan on tasks  (cost=0.00..188.00 rows=5000 width=...)
  Filter: (user_id = 1)
  Planning Time: 0.1 ms
  Execution Time: 2.3 ms
```

`Seq Scan`: caminamos toda la tabla. En diez mil, 2 ms. En diez millones deja de ser chiste, y eso es justo lo que pregunta la entrevista.

Crea el índice, otra vez:

``` text
CREATE INDEX idx_tasks_user ON tasks (user_id);
EXPLAIN ANALYZE SELECT * FROM tasks WHERE user_id = 1;
```

``` text
Index Scan using idx_tasks_user on tasks  (cost=0.29..140.00 rows=5000 width=...)
  Index Cond: (user_id = 1)
  Execution Time: 1.1 ms
```

Tus números y plan pueden diferir. Corre `ANALYZE tasks;` y compara los planes reales. Aquí el usuario 1 posee la mitad de las filas: incluso a diez mil filas, Seq Scan puede ser la elección más barata. Escaneos bitmap también son válidos. Para ver el efecto de la selectividad, repite en datos donde el usuario pedido posee una fracción pequeña. Registra lo que PostgreSQL eligió de verdad, no la palabra que esperabas ver.

Despacio

`EXPLAIN` sin `ANALYZE` es el plan, cómo Postgres **pretende** hacerlo. Con `ANALYZE`: también cuánto tomó de verdad, con números vivos. Para el README necesitas ambas corridas: antes y después, en el mismo volumen. Tres filas en la tabla: la comparación falla como un sensor cortés: «todo nominal», y el oxígeno ya silba.

No indexes `title` «porque podríamos buscar». Podríamos: cuando aparezca un `WHERE title = ...` o `LIKE 'foo%'` (prefijo). `LIKE '%foo%'` un índice normal a menudo no lo salvará. Di honestamente en la entrevista «depende de la consulta», esa es una respuesta adulta, no «un índice siempre es más rápido».

#### 8.2.2 Páginas de veinte, no cien mil en un JSON

``` text
GET /tasks?page=0&size=20
```

Spring Data conoce `Pageable`. Déjalo.

``` text
@GetMapping("/tasks")
public Page<TaskView> mine(Authentication auth, @PageableDefault(size = 20, sort = "id") Pageable pageable) {
    Long me = currentUserId(auth);
    return tasks.findByUserId(me, pageable).map(this::toView);
}
```

`Page` en JSON traerá `content`, `totalElements`, `totalPages`. El navegador y tú merecen una muerte mejor que cien mil tareas en una respuesta. La memoria del servidor también. Importa `org.springframework.data.web.PageableDefault`. El explícito `sort = "id"` da a estos ejemplos un orden por defecto estable; paginación sin orden especificado no es una promesa sobre qué filas caen en cada página.

Mac, Windows, WSL

curl con paginación es el mismo en Mac y en WSL:  
`curl -s -H "Authorization: Bearer <token>" "localhost:8080/tasks?page=0&size=20"`  
Comillas alrededor de la URL en zsh/bash ayudan por `?`. En cmd.exe: comillas distintas, WSL es más fácil. PowerShell a veces se traga `?`: entonces comillas también, o `curl.exe`.

Página cero es la primera página, estilo Spring. Si quieres «página 1 para humanos»: traduce tú, no te enojes con el framework.

Índice y paginación son amigos: `WHERE user_id = ? ORDER BY id LIMIT 20 OFFSET 0`. Sin índice: Seq otra vez, luego ordenar, luego cortar 20. Con índice en `user_id` ya está más caliente. Un compuesto `(user_id, id)` está más caliente aún, cuando crezcas a él. Hoy un `user_id` pelado basta si el README es honesto.

Enciende `show-sql` y pega `page=2&size=20`. En el log algo como:

``` text
select t.id, t.title, t.done, t.user_id
from tasks t
where t.user_id=?
order by t.id
limit 20 offset 40
```

`offset 40`: «salta dos páginas». En tablas enormes OFFSET se vuelve caro: la base de datos aún camina las filas saltadas. Para un júnior y diez mil filas: bien. En una entrevista puedes decir «cursor/keyset después, página por ahora». Honesto.

Mala idea

`@PageableDefault(size = 20)` es el por defecto, no un techo. Fija la propiedad Boot `spring.data.web.pageable.max-page-size` a, digamos, `100`; en `application.yml`, bajo `spring.data.web.pageable`, eso es `max-page-size: 100`. El techo por defecto habitual de Boot 3 es 2000, así que `size=100000` ya está tapado, pero deberías elegir y probar tu propio límite. La estación no está obligada a acarrear toda la bodega.

Misión 14.L1 · Lisp

10000 pares (persona . tarea). Buscar caminando. Segunda versión: una hash-table por adelantado. Siente la diferencia en tu cuerpo, no en un artículo. `(get-internal-real-time)` antes y después.

Misión 14.J1 · Java

Paginación + un índice en Flyway `V2`. Si V2 ya está tomado por proyectos: el siguiente número libre. El archivo importa, no un dos mágico.

Misión 14.J2 · Java

README: `EXPLAIN` antes y después en los mismos datos. Usa suficientes filas y nota qué fracción coincide con la condición. Seq Scan tras añadir el índice también es un resultado para explicar, no automáticamente un experimento roto.

Misión 14.J3 · Java

`GET /tasks?page=0&size=5` dos veces: segunda página `page=1`. En el README dos JSON: al menos los ids. Si las páginas son idénticas, olvidaste Pageable o siempre usas page=0.

### 8.3 Lección 15. Bolsillos, igualdad y rompecabezas en tus dedos

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

A las entrevistas les encantan los mismos rastrillos. No porque sean villanos. Porque ya pisaste estos rastrillos en prod, solo que aún no sabías los nombres.

#### 8.3.1 Dos cajas con un número, y un mapa que te traicionó

``` text
class UserId {
    private final long value;
    UserId(long value) { this.value = value; }
}
```

Lo pones en un mapa:

``` text
Map<UserId, String> cabin = new HashMap<>();
cabin.put(new UserId(1), "Alex");
System.out.println(cabin.get(new UserId(1)));
```

Imprime `null`. Alex está en la cabina. La clave «mismo número» es, para el mapa, **una caja distinta**. Por defecto `equals` es `==`: el mismo objeto en memoria, no «parecido dentro». `Object.hashCode()` no promete una dirección de memoria ni un valor único: dos objetos distintos pueden tener el mismo hash. Dos `new UserId(1)` aún son objetos distintos.

Despacio

HashMap primero calcula `hashCode`, corre a un cubo, luego en el cubo compara `equals`. Si `equals` dice «somos el mismo» y `hashCode` es distinto, la búsqueda puede fallar: claves iguales ya no obedecen el contrato hash. El contrato: objetos iguales deben tener el mismo hashCode. Lo inverso es falso: un hashCode no es aún igualdad (una colisión). Rompe uno sin arreglar el otro: el mapa falla más bajo que Hibernate.

Un arreglo a mano:

``` text
@Override
public boolean equals(Object o) {
    if (this == o) return true;
    if (!(o instanceof UserId other)) return false;
    return value == other.value;
}

@Override
public int hashCode() {
    return Long.hashCode(value);
}
```

O, Java 21, sin vergüenza:

``` text
record UserId(long value) {}
```

`record` ya da `equals`/`hashCode`. Eso no es trampa, es el siglo 21. En una entrevista di «record»; si preguntan «escribe equals»: escríbelo, para que vean que entiendes, no solo la sintaxis.

Mala idea

No cambies un campo clave usado por `equals` o `hashCode` mientras la clave está en el mapa. La entrada guardada no se reindexa automáticamente cuando el campo cambia; una búsqueda posterior puede usar un hash distinto y fallar. Campos `final`. Una clave mutable es dolor. Como una etiqueta en una caja que repegan mientras la caja está en tránsito.

`==` para objetos: «¿misma caja?» `equals`: «¿parecido dentro?» Para cadenas casi siempre `equals`. `==` en cadenas a veces funciona por accidente desde el intern pool, y creerás en el éxito. No. Para `int`, `==` está bien. Para `Integer` con un número grande `==` es una trampa otra vez: el boxing de las constantes mostradas de −128 a 127 garantiza objetos compartidos; más allá, compartir depende de la implementación. A las entrevistas les encanta esto hasta temblar.

Tecleálo, no lo tomes por fe:

``` text
Integer a = 127;
Integer b = 127;
System.out.println(a == b);        // true, guaranteed for this boxing
Integer c = 128;
Integer d = 128;
System.out.println(c == d);        // implementation-dependent; often false
System.out.println(c.equals(d));   // true, same number inside
```

`int` es solo un número en un registro, `null` no puede pasar. `Integer` es una caja, puede estar vacía, viaja en colecciones. Una frase para el gato: «int es un valor, Integer es un objeto envoltorio».

#### 8.3.2 Cubos: cómo un mapa pierde una clave, paso a paso

Imagina un armario con 8 estantes. Para este modelo de juguete, `Math.floorMod(hashCode(), 8)` da un estante de 0 a 7, incluso para un hash negativo. `HashMap` real usa su propio esparcido de hash e indexación; esto es un modelo, no su implementación.

1.  `put(new UserId(1), "Alex")`. Supón que el hash de juguete envía esta clave al estante 3. Alex yace en 3.
2.  `get(new UserId(1))`. Un objeto nuevo. Supón que su hash lo envía al estante 6: `null`. Incluso si los hashes colisionan, `equals` por defecto aún trata los objetos como distintos.
3.  Arreglaste solo `equals`, dejando `hashCode` heredado. Claves iguales aún pueden tener hashes distintos, así que la búsqueda puede fallar.
4.  Arreglaste ambos: ambos `UserId(1)` dan hash, digamos, `1`, un estante, equals dice «sí». Alex está en casa.

Qué acaba de pasar

Rómpelo al revés: `hashCode` siempre `42`, `equals` normal. El mapa funciona, pero cada clave está en un estante. Colisiones pesadas pueden ralentizar la búsqueda. En Java 21, un cubo ocupado puede volverse un árbol, así que «cada hash malo convierte HashMap en una lista enlazada» es demasiado fuerte. Buena distribución de hash aún importa.

![La etiqueta cambió. La caja no se movió. Cambiar estado de clave relevante para hash tras inserción puede enviar la búsqueda al cubo equivocado.](assets/07-mutablekey.jpg)

La etiqueta cambió. La caja no se movió.
Cambiar estado de clave relevante para hash tras inserción puede enviar la búsqueda al cubo equivocado.

#### 8.3.3 La lista que casi siempre quieres

`ArrayList`: un arreglo bajo el capó, crece. Obtener por índice es rápido. Insertar en el medio: desplaza la cola. `LinkedList`: vagoncitos. Barato al medio **si ya estás parado en el vagón**. Desde un índice: camina primero. En la práctica un júnior acarrea `LinkedList` «por belleza» y obtiene un `get(i)` lento en un bucle. Un invitado raro. No lo acarrees por belleza.

`HashMap`: clave, cubo, get promedio es rápido. Peor cuando todos tienen el mismo hash: un cubo, como una cola en la única esclusa.

Complejidad en voz alta, más o menos, sin teatro de examen:

- lista, encontrar un elemento: camina con tus ojos, cuanto más larga más lenta;
- mapa por clave: rápido en promedio;
- poner al final de un ArrayList: normalmente barato.

Streams `.filter().map()`: con moderación. Un stream por el stream se lee como poesía de la que te avergonzarías. Un bucle `for` no es vergonzoso. Vergonzoso es no entender qué hace el stream.

``` text
List<String> titles = tasks.stream()
    .filter(t -> !t.isDone())
    .map(Task::getTitle)
    .toList();
```

Tres líneas: ok. Doce operaciones con `collectingAndThen`: no, no esta semana ni en una entrevista «escríbelo en papel».

#### 8.3.4 Lisp: la misma frecuencia de palabras, el mismo bolsillo

``` text
(defun freq (lst)
  (let ((h (make-hash-table :test 'equal)))
    (dolist (x lst)
      (incf (gethash x h 0)))
    h))
```

`:test 'equal` compara contenidos de cadenas. La prueba por defecto es `eql`; cadenas creadas aparte con las mismas letras pueden entonces ser claves distintas. Java `HashMap` para cadenas ya llama `equals`. Lisp te hace elegir. Eso es honesto.

``` text
(freq '("airlock" "antenna" "airlock"))
; table: "airlock" → 2, "antenna" → 1
```

Una pila para paréntesis es una lista ordinaria: `push` sobre la cabeza, `pop` desde la cabeza. Abriste `(`: pon el esperado `)`. Llegó un `)`: sácalo, ¿coincide? No: la estación se inclinó. Al final la pila debe estar vacía, si no la escotilla nunca cerró.

#### 8.3.5 Algoritmos: dibujos, no un maratón medium

**Grokking Algorithms** (hay dibujos) y 3–4 problemas fáciles a la semana. No mediums en lotes. Mediums en lotes es cómo te quemas y empiezas a odiar paréntesis ya en Java.

Tres cosas que de verdad preguntan con dedos:

1.  Invertir un arreglo en el sitio: dos índices desde los extremos, intercambia hasta encontrarse.
2.  Frecuencia de caracteres: `HashMap<Character, Integer>` o un arreglo de 26 si la entrada está restringida a letras ASCII minúsculas `a`–`z`.
3.  Paréntesis: una pila, ver arriba.

Escríbelo en papel. Luego en el IDE. Luego rompe la entrada `"]"` y `""`. Vacío: paréntesis están balanceados, por cierto. Una estación sin escotillas también es hermética. Filosóficamente debatible, cómodo en un test.

Misión 15.L1 · Lisp

Balance de `()` `[]`. La pila es una lista ordinaria, `push`/`pop`. Si quedan extras: la estación se inclinó.

Misión 15.J1 · Java

Clave de mapa `UserId`. Dos objetos con un número dentro: una clave. `record` ya da `equals`/`hashCode`, eso no es trampa, es el siglo 21.

Misión 15.J2 · Java

Tres cosas: invertir un arreglo en el sitio; frecuencia de caracteres; paréntesis. Sin «diez más de LeetCode mientras está caliente».

Misión 15.J3 · Java

Rómpelo a propósito: una clase clave **sin** equals/hashCode, `put` y `get` con `new` distintos. README: qué `null` viste. Luego un record. El mismo `get`: no null. Dos líneas de salida. Esa es una historia que después contarás en la pizarra.

### 8.4 Lección 16. Dos peticiones a la vez, y por qué el contador falla

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

Tomcat es multihilo de todos modos: dos peticiones HTTP pueden tocar el servicio al mismo tiempo. No ordenaste esto. Ya es así. En nuestro manejo síncrono ordinario, un hilo está ocupado por la petición, no asignado permanentemente a un usuario. Incluso un usuario puede enviar dos peticiones a la vez. Si ambas llegan al mismo `Counter`, los hilos que manejan esas peticiones lo comparten.

#### 8.4.1 Una carrera con números, no eslóganes

``` text
class Counter {
    int n;
    void inc() { n++; }
}
```

`n++` se ve como un paso. Para el hierro es más o menos:

1.  leer `n` a un registro;
2.  sumar 1;
3.  escribirlo de vuelta.

Dos hilos, `n` es actualmente 42:

``` text
thread A read 42
thread B read 42
thread A wrote 43
thread B wrote 43
```

Dos sumas. El contador creció en **uno**. La segunda suma fue comida. Eso es una carrera. No «Java falla a veces». Es tú dejando que dos mecánicos giren una válvula sin mirarse.

Otra vez, más despacio, con números de paso. Meta es 2, dos hilos un `inc` cada uno, inicio `n = 0`:

``` text
time   | thread A             | thread B             | n in memory
-------+----------------------+----------------------+-----------
 t1    | read 0               |                      | 0
 t2    |                      | read 0               | 0
 t3    | 0+1, writes 1        |                      | 1
 t4    |                      | 0+1, writes 1        | 1
```

Esperado 2. Obtuvo 1. Escala eso a 100000 tales cruces: un agujero de decenas de miles. No cada `inc` tiene que cruzar. Una fracción basta.

Córrelo:

``` text
Counter c = new Counter();
Thread a = new Thread(() -> { for (int i = 0; i < 100_000; i++) c.inc(); });
Thread b = new Thread(() -> { for (int i = 0; i < 100_000; i++) c.inc(); });
a.start();
b.start();
a.join();
b.join();
System.out.println(c.n);
```

Esperaste 200000. Viste, digamos, 143882. O 178001. O un raro premio 200000, y decidiste que no hay carrera. No: tuviste suerte con el tiempo. En Windows los hilos son los mismos, sorpresa. En Mac también. El número diferirá de corrida a corrida. Escribe tres corridas en el README. La dispersión es evidencia, no vergüenza.

Despacio

Por qué «a veces 200000»: pedazos de los bucles no siempre cruzan en el mismo `n`. El planificador a veces da a A cien pasos seguidos, a veces baraja. Una carrera no es «siempre roto». Es «no prometido entero». La estación no puede vivir de «bueno, ayer sumó». Un ascensor que a veces cae es un ascensor roto.

Un arreglo de manual:

``` text
synchronized void inc() { n++; }
```

En un momento un hilo gira la válvula. El otro espera. 200000 otra vez. Aburrido. Correcto.

En la vida real para un contador: `AtomicInteger` (`incrementAndGet`), para dinero y tareas: la base de datos y una transacción. Un `synchronized` artesanal en todo el servicio es una cola en una esclusa: seguro y lento. `new Thread` artesanal en prod es como soldar en traje espacial: puedes, pero para qué.

Un pool de hilos: `ExecutorService`. No críes un ejército infinito.

``` text
ExecutorService pool = Executors.newFixedThreadPool(4);
pool.submit(() -> System.out.println("watch"));
pool.shutdown();
```

Cuatro trabajadores. Tantas tareas como quieras en la cola. Mil `new Thread` para mil tareas: mil trajes espaciales, el oxígeno se acaba.

![Dos recibos. Un incremento. Una posible intercalación: ambos leen 42, luego ambos escriben 43. La actualización completa necesita sincronización compartida.](assets/08-race.jpg)

Dos recibos. Un incremento.
Una posible intercalación: ambos leen 42, luego ambos escriben 43. La actualización completa necesita sincronización compartida.

#### 8.4.2 Dónde está la carrera en la web si yo «solo Spring»

Dos `POST /tasks` a la vez: normalmente bien: dos filas distintas, `BIGSERIAL` reparte ids. La carrera empieza cuando dos personas cambian **lo mismo**:

- un contador «cuántas tareas tiene el proyecto» en un campo Java, no en `COUNT`;
- «transferir dinero» con dos UPDATE y sin transacción;
- `if (tasks.size() < 10) tasks.add(...)`: ambos ven 9, ambos añaden, se volvió 11.

Una base de datos con `@Transactional` y un `UPDATE accounts SET balance = balance - 100 WHERE id = ? AND balance >= 100` adecuado es una válvula adulta. Una comprobación «hay suficiente dinero» en Java, luego UPDATE: infantil: entre la comprobación y la escritura un vecino ya debitó.

En números. Alex tiene 100. Dos peticiones «debita 100» a la vez:

``` text
A read balance=100, 100 >= 100? yes
B read balance=100, 100 >= 100? yes
A writes 0
B writes 0   // both "succeeded," money gone twice, lucky it was zero
```

O peor: ambos escriben `100-100`, pero si la lógica es «suma a la otra cuenta», Borya obtiene 200 de la nada, Alex cero. Una transacción + una condición en SQL: el segundo UPDATE pega 0 filas, el servicio dice «no alcanza». No `Thread.sleep(50)`.

No arregles una carrera con «simplemente esperaremos Thread.sleep». Sleep en una entrevista es una luz roja. Sleep en prod es cinta adhesiva en un sensor.

#### 8.4.3 Ocho preguntas para el gato (sí, el gato otra vez)

Para el final de la semana responde **en voz alta**:

- cómo `int` difiere de `Integer` en una frase;
- por qué no puedes cambiar una cadena «desde dentro»;
- colecciones y «esto es rápido / esto no»;
- comprobada contra no comprobada;
- `try-with-resources`;
- herencia contra «incrustar un objeto» en tu propio `Task`;
- qué revierte `@Transactional`;
- por qué `equals` junto con `hashCode`.

No puedes sin espiar: no «otro capítulo». Vuelve a contar tu propio código. Los nombres de campos son una chuleta. Si te avergüenza decir `mgr` en voz alta, renómbralo a `manager`, la historia irá.

Lisp esta semana es pureza: sin `defparameter` global, solo argumentos. No hay carrera en SBCL de un hilo, pero el hábito «el estado fluye por argumentos» después ayuda a no criar un campo compartido `int n` para todo el servidor.

Puedes empezar un lenguajito propio: números y `+`. Si es un número: devuélvelo. Si es una lista con `+`: suma `ev` de la cola. Eso es legal. Eso es incluso deseable. Java aún se queda en el horario.

``` text
(defun ev (form)
  (if (numberp form)
      form
      (let ((op (first form))
            (args (mapcar #'ev (rest form))))
        (cond
          ((eq op '+) (apply #'+ args))
          ((eq op '-) (apply #'- args))
          (t (error "unknown ~a" op))))))

(ev 3)            ; 3
(ev '(+ 1 2 3))   ; 6
(ev '(+ 1 (- 5 2))) ; 4
```

Qué acaba de pasar

`mapcar #'ev`: calcula los hijos primero, luego suma. Como Lisp en general: paréntesis internos antes. Acabas de escribir un Lisp chiquito dentro de Lisp. A la estación le encanta ese tipo de recursión. No lo arrastres a Spring. Arrástralo a `lisp-experiments`.

Misión 16.L1 · Lisp

Reescribe un estudio de estación sin `defparameter` global, solo argumentos. Pureza. Entonces pensar en carreras es más fácil.

Misión 16.J1 · Java

Una carrera y `synchronized`: una clase aparte en `java-basics`, no en el servidor vivo. README: qué números viste. En Windows los hilos son los mismos, sorpresa.

Misión 16.J2 · Java

Cuarenta y cinco minutos, una grabadora de voz, ocho preguntas de la lista. Escucharte es vergonzoso. En la entrevista hay menos sorpresas.

Misión 16.J3 · Java

El mismo contador vía `AtomicInteger`. Tres números en el README: carrera / synchronized / atomic. Los dos últimos deberían coincidir con 200000. Si atomic mintió: llamaste `get`+`set`, no `incrementAndGet`.

SICP · ábrelo solo si pica

Un objeto como un manojo de funciones con un secreto dentro. Si de pronto se volvió interesante por qué `private`.

Sabotaje del domingo

Dibuja en papel dos hilos y `n++` en celdas: lee / más / escribe. Etiqueta 42 y 43. Esa es la mejor chuleta para la lección 16, y la pizarra no te la quitará: la pizarra la está esperando.

Escóndelo en GitHub

Commit `week16: auth indexes races`. En el README: EXPLAIN, tres números de carrera, dos usuarios. Eso es un portafolio, no «un poco más de Kafka».

## 9 Mes 5. Palabras de vacante, en tu propio hierro

Las ofertas de trabajo de este mes suenan como una lista de piezas de la estación de otro: Redis, una cola, Kafka, Docker, CI. Palabras bonitas. En entrevistas la gente las dice con cara inteligente. Tu trabajo no es memorizar las palabras. Es tocar cada cosa **en tu propio** monolito, mientras falla, se queja y se niega a arrancar.

Si la caché falla: lo verás con curl. Si la cola no drena: lo verás en el log. Si en Docker la base de datos «no se encuentra»: casi seguro escribiste `localhost` dentro del contenedor. Esto no es teoría. Es una tarde con una tetera.

Ley de la estación

La entrada aquí es con un monolito vivo: una base de datos, inicio con contraseña, tests, un README. Si no, termina el mes 4. Mejor un retraso que Kafka en un CRUD vacío. CRUD vacío más Kafka es una estación sin paredes y un altavoz.

Mac, Windows, WSL

Redis, Postgres y la app este mes viven en Docker. En Mac: Docker Desktop o Colima, el que ya tengas. En Windows: Docker Desktop + WSL2. Un YAML. Los mismos comandos `docker compose up`. No instales Redis «también brew, y MSI, y apt en WSL» todo a la vez: tres Redis en una máquina es una misión que nadie ordenó.

### 9.1 Lección 17. Caché: rápida, descarada, a veces fallona

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

Una caché es una copia más cerca. Más rápida que la base de datos. También puede contar un cuento sobre una tarea que ya borraste. En la estación MODULE eso es una placa en la pared de la esclusa: «oxígeno: nominal». Cuelgan la placa para que no corras a la bodega cada vez. Si el tanque ya está vacío y la placa es vieja: abrirás la escotilla igual. Eso es una caché.

La base de datos es la bodega. La caché es la placa. HTTP sin caché baja a la bodega cada vez. Con caché: mira la pared. Mientras la placa está fresca, la vida es hermosa. Luego alguien cambió el tanque, olvidó la placa, y la entrevista pregunta: «actualizaste, la caché está vieja: ¿qué pasa?»

Si respondes «bueno, lo hace ella sola»: no lo hace. Sola solo caduca por TTL, si fijaste un TTL. O se queda vieja para siempre, si fijaste «para siempre» y olvidaste la expulsión.

#### 9.1.1 Para qué molestarse, si la base de datos es «rápida de todos modos»

En tres tareas Postgres responde al instante, y una caché parece teatro. En tres mil tareas que se leen cien veces por segundo, la bodega empieza a jadear. Una caché tiene sentido cuando:

- los mismos datos se leen a menudo;
- puedes escribir menos a menudo de lo que lees;
- **aceptas** a veces mostrar algo ligeramente viejo, o sabes tirar la clave al escribir.

Una lista de tareas de usuario por 30 segundos es un techo de manual. No caches «cada tarea de cada persona para siempre». Eso no es velocidad. Es un museo de datos viejos.

#### 9.1.2 Redis en una caja, no «lo instalaré en el sistema»

Imagen `redis:7`. No latest. Latest es «el entorno que sea», y ya tienes edad para enojarte con sorpresas repentinas.

En `docker-compose.yml` por ahora puedes tener **solo** Redis, si Postgres aún es local. Después, en la lección 20, pondrás a todos en una obra. Hoy esto basta:

``` text
services:
  redis:
    image: redis:7
    ports:
      - "127.0.0.1:6379:6379"
```

`docker compose up -d redis`. Luego:

``` text
docker compose exec redis redis-cli ping
```

Debería responder `PONG`. Eso no es un chiste ni una contraseña. Es Redis diciendo «vivo».

Mac, Windows, WSL

Puerto 6379 en Mac y en Docker Desktop en Windows es el mismo: desde el anfitrión, `localhost:6379`. Java en el anfitrión (IDEA) habla a `localhost`. Java **dentro** del contenedor app en la lección 20 irá al anfitrión `redis`, no `localhost`. Escríbelo a lápiz en tu frente. En dos semanas la frente servirá.

En Spring Boot 3 / Java 21 normalmente un starter de caché más Redis. Comprueba nombres de propiedades contra **tu** versión, no una guía 2019. Más o menos:

``` text
spring:
  cache:
    type: redis
  data:
    redis:
      host: localhost
      port: 6379
```

Cachea la lista de tareas por 30 segundos. Tras una escritura confirmada: tira las claves de lista afectadas, incluidas sus variantes de filtro y página. No «actualices la caché a mano con el mismo JSON»: tírala. Que el siguiente GET vaya a la base de datos y ponga algo fresco. Dos acciones, no doce.

#### 9.1.3 Historia uno: la placa está vieja (caché vieja)

Alguien creó una tarea «fix the antenna». GET `/tasks`: la ve. Luego la renombró a «fix the antenna now». GET: aún «fix the antenna», sin «now». Pasaron diez segundos. La persona se queja de que el servidor está roto. El servidor no está roto. **Tú** sí: cacheaste la lista y olvidaste tirar la clave al actualizar.

Esa es la pregunta principal de entrevista sobre caché. No «qué es Redis». Es: actualizaste, la caché está vieja: qué pasa, y cómo lo arreglas.

Arréglalo así:

1.  En cualquier escritura (crear / actualizar / borrar), invalida cada variante de lista afectada tras un commit exitoso de base de datos. Una tarea puede cambiar filtros, contenidos de página y totales. Para este ejercicio pequeño, limpiar toda la caché nombrada de lista de tareas es aceptable; borrar la clave de una página no basta. Esto significa la caché de lista, no toda la base de datos Redis. Un callback tras commit se muestra en la lección 18; `@CacheEvict` por sí solo no significa «tras commit».
2.  Un TTL, para que incluso una clave olvidada muera sola. 30 segundos para estudiar. En batalla eliges un TTL, no es magia del número 30.
3.  No caches cosas que son distintas cada vez (una cita aleatoria del día: bien; «el usuario actual acaba de guardar»: no).

Despacio

Reproduce la caché vieja a propósito. Comenta la tirada de clave. Crea una tarea. GET. Actualiza el título. GET inmediatamente: el nombre viejo. Espera 31 segundos. GET: el nuevo. Ahí, **viste** TTL en tu cuerpo, no en un artículo. Devuelve la tirada. Ahora el segundo GET es inmediatamente fresco. README: cómo repetir ambas variantes. Sirve saber romper tu propia estación a propósito. Si no, en la entrevista dirás «bueno, en teoría», y la teoría te sonreirá con una tarjeta amarilla.

#### 9.1.4 Historia dos: cien elefantes en una pasarela (estampida de caché)

La caché caducó. Sin clave. En ese milisegundo llegaron cien GET `/tasks`. Cien peticiones no encontraron la placa, cien bajaron a la bodega. Postgres obtuvo una manada. Eso se llama cache stampede o thundering herd: una manada ruidosa. En la estación: el sensor se apagó, y toda la tripulación corrió a una escotilla.

Con tres usuarios puede que no veas esto. Para la demo, mantén Redis corriendo, espera a que una clave caliente caduque, luego envía varios GET para esa clave en paralelo. Si la carga de base de datos es demasiado rápida, añade temporalmente un retraso de enseñanza antes. Cuenta `SELECT` idénticos en el log. Parar Redis es un fallo distinto: sin un respaldo explícitamente configurado puedes obtener un error de caché en vez de una lectura de base de datos.

No lo arreglas con «instala Redis otra vez». Redis simplemente caducó, ese es el chiste. Lo arreglas así:

- **tirar al escribir** importa más que un TTL corto «para que siempre esté fresco». Fresco y estampida son vecinos;
- un recálculo: quien primero no encontró la clave va a la base de datos, los demás esperan (en Java eso ya es un bloqueo / `synchronized` en la clave, o bibliotecas como Caffeine con refresco; en prod también singleflight: recuerda la palabra, no escribas la implementación desde cero hoy);
- a veces honestamente sirve algo ligeramente viejo mientras la clave nueva se calcula. Esos son juegos adultos. Para el manual basta saber el **nombre del problema**.

En una entrevista esto basta: «si muchas peticiones pegan una clave vacía a la vez: todas van a la base de datos; mantendría un bloqueo corto en recálculo o no fijaría un TTL de un segundo en una clave caliente». Eso es mejor que «Redis es muy rápido».

#### 9.1.5 Lisp: un Redis de palo y cuerda

No necesitamos un socket. Necesitamos una hash-table y tiempo. Tiempo en Common Lisp es `(get-universal-time)`, segundos desde 1900, como un reloj de barco al que no le importa tu zona horaria.

``` text
(defstruct centry value expire)

(defun cset (h key value ttl)
  (setf (gethash key h)
        (make-centry :value value
                     :expire (+ (get-universal-time) ttl))))

(defun cget (h key)
  (let ((e (gethash key h)))
    (when (and e (< (get-universal-time) (centry-expire e)))
      (centry-value e))))
```

`cset` pone un valor y escribe en la caja «bueno hasta». `cget` mira el reloj. Caducado: `nil`, como si la clave nunca estuvo. No tiene que borrar: puedes borrar, puedes dejar un cadáver. Para el estudio `nil` basta.

Qué acaba de pasar

Pon `'tasks` por 2 segundos. `cget` inmediato: la lista. Espera tres segundos en el REPL: `(sleep 3)`. `cget` otra vez: `nil`. Acabas de tocar TTL sin Docker. Redis en prod hace más o menos este gesto, solo que con red, persistencia y un montón de botones que aún no necesitas.

Tirar al escribir es solo `(remhash key h)`. Olvidaste `remhash`: obtienes un cuento hasta la fecha límite. La misma mentira que en Java, solo que sin YAML.

Misión 17.L1 · Lisp

Una hash-table que caduca por tiempo. `get` tras la fecha límite: `nil`. Un Redis de palo y cuerda.

Misión 17.J1 · Java

Cachea la lista, 30 segundos, invalida sus variantes tras una escritura confirmada. Calienta dos páginas y las variantes `done=true` / `done=false`; comprueba que no comparten resultados, luego cambia una tarea y comprueba cada variante afectada otra vez. README: cómo ver la caché mentir **si olvidas** la tirada. Sirve saber romper tu propia estación a propósito.

Misión 17.J2 · Java

Usa un TTL corto (un segundo o dos). Espera a que la clave caduque, luego envía veinte `curl` en paralelo (`xargs -P` o varias ventanas). Cuenta llamadas a base de datos en el log. Un bucle secuencial normalmente da un fallo seguido de aciertos; eso es esperado. Si peticiones paralelas aún dan un SELECT, comprueba si se solaparon y si la carga se coalesce. Esto es una observación, no un benchmark.

Mala idea

No caches respuestas con datos personales «para todos» bajo una clave `tasks`. La clave debe saber **de quién** es esto y **qué lista**: el ID del usuario autenticado más cada argumento que da forma al resultado (`done`, `page`, `size`, y los campos de orden y direcciones ordenados), tras aplicar por defecto y límites. Por ejemplo: `tasks:user:42:done:all:page:0:size:20:sort:id,asc`. Aquí `all` significa sin filtro `done`; es distinto de `false`. Toma el usuario de autenticación, no un parámetro arbitrario de petición. Si no, un vecino en la estación lee tu lista titulada «no se lo digas a nadie», o la página dos se vuelve página uno. Una caché no es donde los permisos de pronto desaparecen.

Escóndelo en GitHub

Un commit como `week17: redis cache ttl 30s`. En el README: dos escenarios: la mentira sin tirada y la verdad con tirada. Una captura de log es opcional. Las palabras «vi viejo» son obligatorias.

### 9.2 Lección 18. «Hazlo después»: una cola, no un segundo servidor

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

Un correo «se creó una tarea» no debe tumbar HTTP si el correo está caído. Imagina: estás de guardia, alguien pide «anota la tarea y dile a tierra». Si llamas a tierra primero y la antena calla tres minutos, la persona en la esclusa se queda ahí y te odia. Correcto: escribe la tarea, responde «recibido», y pon la nota «dile al humano» en una bandeja. La bandeja es una cola.

Primero un evento Spring o una `BlockingQueue` en el mismo proceso. Luego RabbitMQ: **un** escenario. Kafka no se necesita hoy, por muchas veces que aparezca en la vacante soñada. Kafka es un diario en la lección siguiente. Una cola es una bandeja. Esos son objetos distintos, aunque los currículums los escriban por coma como hermanos.

#### 9.2.1 Primero una bandeja en la cabina: `BlockingQueue`

Java tiene una cola que puede **esperar**. No girar en `while (true)` y quemar CPU, sino dormir hasta que alguien ponga una nota.

``` text
import java.util.concurrent.ArrayBlockingQueue;
import java.util.concurrent.BlockingQueue;

BlockingQueue<String> q = new ArrayBlockingQueue<>(16);
```

Capacidad 16: en la estación la bandeja no es de goma. Si pones una 17ª mientras nadie tomó una, `put` **para y espera**. Eso no es un bug. Es «no pierdas notas y no infles memoria».

Despacio

Dos personajes. El productor es el oficial de guardia. El consumidor es el mensajero.

``` text
Thread producer = new Thread(() -> {
    try {
        q.put("tell ground: task 7");
        System.out.println("put");
    } catch (InterruptedException e) {
        Thread.currentThread().interrupt();
    }
}, "producer");

Thread consumer = new Thread(() -> {
    try {
        String note = q.take();
        System.out.println("took: " + note);
    } catch (InterruptedException e) {
        Thread.currentThread().interrupt();
    }
}, "consumer");

consumer.start();
producer.start();
```

`take` sin nota: espera. `put` sin sitio: espera. `InterruptedException` es «me pidieron parar»; devolvemos la bandera y no fingimos que nada pasó. Córrelo en `java-basics`, no en el servidor vivo. Mira el orden de las líneas: a veces «put» antes de «took», a veces al revés: son dos hilos, no una historia de detectives.

`offer` no espera: no cupo: `false`. `poll` no espera: vacío: `null`. Para «hazlo después» en el mismo proceso normalmente quieres `put`/`take`: mejor quedarse que perder «dile al humano».

¿Por qué no un `ArrayList` más tu propio hilo con `sleep(100)`? Porque `sleep` es adivinación. `take` es un contrato. En una entrevista «giré sleep en un bucle» suena como «arreglé la esclusa con un martillo». Un martillo a veces funciona. Luego la escotilla se cae.

#### 9.2.2 Spring: un evento, no un segundo microservicio

En un monolito un evento puede separar el código: crea una tarea, publica un evento, y deja que un oyente lo registre tras commit. En la versión mostrada el oyente es síncrono: HTTP aún espera a que termine. Este es un primer paso hacia notificaciones, pero aún no es una cola de fondo.

Un esqueleto áspero:

``` text
public record TaskCreatedEvent(long id, String title) {}
```

En un método público de servicio anotado con `@Transactional`, tras `save` pero antes de devolver, publica por un `ApplicationEventPublisher publisher` inyectado. La publicación debe ocurrir dentro de esa transacción: sin una transacción activa este oyente no se invoca por defecto.

``` text
publisher.publishEvent(new TaskCreatedEvent(saved.getId(), saved.getTitle()));
```

Oyente:

``` text
@Component
public class NotifyListener {
    private static final Logger log = LoggerFactory.getLogger(NotifyListener.class);

    @TransactionalEventListener(phase = TransactionPhase.AFTER_COMMIT)
    public void on(TaskCreatedEvent e) {
        log.info("tell ground: task {} \"{}\"", e.id(), e.title());
    }
}
```

`AFTER_COMMIT`: no grites «creado» si la transacción revirtió. Este es un manejador tras commit en el mismo proceso, sin almacenamiento ni garantías de entrega. Trabajo de fondo necesita un ejecutor / `@Async` configurado aparte o una cola; sobrevivir a un choque también necesita almacenamiento durable de eventos. Hoy quédate con una línea corta de log.

No conectes correo real. Un log basta. SMTP en una estación de manual es una invitación a pasar el viernes en una contraseña Gmail.

#### 9.2.3 Cuando RabbitMQ ya, y cuando aún no

RabbitMQ es un broker aparte: pones un mensaje, otro proceso lo toma, incluso si tu servidor murió y volvió. Eso ya es «una bandeja en la habitación vecina». Tiene sentido cuando:

- «dile al humano» debe sobrevivir a un reinicio JVM;
- o otro servicio lo hará (no estás recortando eso hoy).

Un escenario: tras crear pones JSON en cola `task-created`. Un `@RabbitListener` aparte escribe el mismo log. Imagen Docker `rabbitmq:3-management`. Si el broker no se levanta en una tarde: retrocede a `BlockingQueue` / un evento Spring y escribe eso honestamente en el README. La honestidad es más bonita que una casilla otra vez.

Mala idea

No levantes un «microservicio de notificaciones» como repositorio aparte mientras el compose del monolito no se levanta. Recortar un servicio es fácil. Luego arreglar «la tarea está en la base de datos pero el correo salió sobre una reversión» no. Dolor de transacciones entre dos bases de datos no ordenamos.

#### 9.2.4 Lisp: una cola como lista con mal genio

``` text
(defparameter *q* nil)

(defun enqueue (x)
  (setf *q* (append *q* (list x))))

(defun dequeue ()
  (let ((x (first *q*)))
    (setf *q* (rest *q*))
    x))
```

`append` camina toda la lista cada vez. Para un estudio está bien. Para una estación en batalla: como acarrear pernos uno a uno desde la bodega a la nariz, empezando desde la escotilla cada vez. En Java para una cola: `ArrayDeque` o `ArrayBlockingQueue`, no inventes `append`.

`drain`: hasta vacío, imprime:

``` text
(defun drain ()
  (loop while *q*
        do (format t "~a~%" (dequeue))))
```

Qué acaba de pasar

Tres `(enqueue ...)`, luego `(drain)`. La cola está vacía. Otro `(drain)`: silencio. FIFO: quien yació en la bandeja primero se lee primero. Esto no es prioridad «la antena vence a lavar un ojo de buey». Prioridad es otra historia, no la de hoy.

Misión 18.L1 · Lisp

Una cola de notificaciones. `drain` las imprime todas. Como un oficial de guardia que por fin llegó al montón de notas.

Misión 18.J1 · Java

Tras crear: un evento, el oyente escribe al log «tell ground …». Un test de oyente es opcional. Código que funciona es obligatorio.

Misión 18.J2 · Java

Una clase aparte en `java-basics`: una `BlockingQueue` de 4 ranuras, el productor pone 8 notas, el consumidor las toma. Log: cuándo `put` esperó, cuándo `take` esperó. README: cinco líneas «qué es una cola bloqueante». Sin Spring. A mano.

Sabotaje del domingo

Dibuja en papel: petición HTTP → servicio → base de datos → evento → bandeja → «correo». ¿Dónde el humano ya obtuvo 201? Si tras la base de datos: bien. Si tras el correo: la antena sostiene la esclusa otra vez. El papel es más barato que Kafka.

### 9.3 Lección 19. Kafka: un diario, no un teléfono

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

Kafka no es «llama al servicio vecino». Es un diario: un escritor añadió a un tema, un lector se arrastra desde un desplazamiento. Como un diario de barco que no puedes borrar con goma. En MODULE guardan un diario así en el reactor: la guardia escribió «presión 1.2», la guardia siguiente lee **desde un marcador**, no llama a la anterior y pregunta «repite, no lo anoté».

Si Docker ya es amigo: un broker, un tema `task-events`, un productor desde el servicio, un consumidor que registra. Si es duro: un esbozo honesto en `docs/kafka.md` y **no rompas** el monolito. Kafka en un currículum solo si **este** código abre. Una palabra sin repositorio es un silbato sin aire.

#### 9.3.1 Cómo un diario no es un teléfono (Kafka contra HTTP)

HTTP es un teléfono. Llamas, esperas tono, oyes «201» o «500», cuelgas. Si la otra parte duerme, cuelgas u obtienes un error **ahora**. Dos servicios por HTTP se conocen por nombre y por el contrato «espero una respuesta».

Kafka es un diario en el escritorio de guardia.

- El escritor no sabe si alguien lee. Añadió una línea: fue a arreglar la antena.
- El lector viene cuando quiere. Durmió una hora: alcanzará. El marcador (offset) recuerda hasta dónde leyó.
- Las líneas no son «reescribe». Normalmente añades. Lo viejo se queda. Eso enfurece hasta que entiendes por qué: puedes repetir el día, puedes depurar «quién puso qué a las 03:12».
- Si dos lectores tienen marcadores distintos: ambos leen lo mismo, cada uno a su ritmo. Un teléfono no puede eso salvo que sea una conferencia del infierno.

Así la frase de vacante «integración vía Kafka» no significa «en vez de REST». A menudo REST se queda para el humano y para «hazlo ahora». El diario es para «pasó, ya lo resolverás». Creó una tarea: HTTP 201 al humano. Al diario: evento `TaskCreated`, para después correo, búsqueda, analítica, quien sea, **sin sostener el auricular**.

Despacio

Compara en voz alta, incluso al gato:

1.  Un humano hace POST `/tasks`. El servicio escribe a Postgres. Respuesta 201. Eso es HTTP.
2.  El mismo servicio además pone JSON `{ "id": 7, "title": "airlock" }` en tema `task-events`. Eso es un productor. No espera a que el correo salga.
3.  Otro proceso (o hilo) lee el tema desde offset 0, luego 1, luego 2. Eso es un consumidor. Chocó: se levantó, preguntó al broker «estoy en 2», sigue leyendo.
4.  Una llamada HTTP directa a un «servicio de correo» fallido puede hacer que el POST de tarea espere o falle; la aplicación elige el estado exacto. Si el broker reconoció el evento y aún lo retiene, el consumidor de correo puede alcanzar después. Pero la escritura Postgres y el envío Kafka no son una operación atómica aquí: un fallo entre ellos puede perder la notificación.

Si los mezclas: vuelve al papel. Teléfono contra diario de barco. No «otra cola, solo que de moda».

Una cola entrega una nota a un trabajador. Leer Kafka no borra un registro: el offset se mueve. Pero el papel no es eterno: la retención limita tiempo o tamaño de almacenamiento, y la compactación puede quitar valores más viejos para una clave. Un offset pertenece a una partición; grupos de consumidores independientes guardan sus propios marcadores. Nuestro vector abajo modela solo añadir/leer, sin esas reglas de almacenamiento.

#### 9.3.2 Un broker, un tema, sin clústeres en la cocina

En Docker para estudiar la gente a menudo toma una imagen donde Kafka ya no necesita un ZooKeeper aparte (versiones cambian, lee el README de la imagen hoy, no «como el artículo 2020»). Un broker. Un tema `task-events`. Replicación «tres brokers, conciencia de rack» no es tu guardia.

Un productor desde Spring (nombres de clases otra vez, comprueba la versión):

``` text
kafkaTemplate.send("task-events", String.valueOf(id), json);
```
```

`send` es asíncrono: volver de la llamada aún no confirma que el broker guardó el registro. Comprueba el resultado futuro o callback y maneja el fallo. Este fragmento de enseñanza no implementa entrega segura ante choques.

Consumidor:

``` text
@KafkaListener(topics = "task-events")
public void on(String payload) {
    log.info("from the log: {}", payload);
}
```

Si esto se levanta: en el README: cómo `compose up`, cómo ver una línea en el log tras POST. Si no se levanta en una tarde: **para**. El monolito no es culpable. Escribe `docs/kafka.md`.

#### 9.3.3 Un esbozo honesto si el broker te comió

En `docs/kafka.md` en tus propias palabras, no un pegado Wikipedia:

- por qué un diario si ya tienes HTTP;
- qué es un tema, una partición (al menos: «una carpeta del diario» y «varios cuadernos para poder escribir en paralelo»);
- qué es un offset;
- cómo un grupo de consumidores difiere de «solo dos lectores»;
- qué **no** levantaste (un clúster, exactly-once, Schema Registry).

Eso es más fuerte en una entrevista que «tomé un curso». Un curso no abre en GitHub. Tu archivo sí.

#### 9.3.4 Lisp: un Kafka chiquito en el REPL

Un vector, solo añadir, leer desde un índice. No borres lo viejo.

``` text
(defparameter *log* (make-array 0 :adjustable t :fill-pointer 0))

(defun produce (x)
  (vector-push-extend x *log*))

(defun consume (offset)
  (when (< offset (length *log*))
    (aref *log* offset)))
```

`produce` siempre al final. `consume` desde cero, desde uno, desde siete: como un marcador. Sin clave «borra evento 3». Quieres «no leer»: mueve el offset.

Qué acaba de pasar

`(produce 'airlock)` `(produce 'alarm)` `(consume 0)` → `AIRLOCK`. `(consume 1)` → `ALARM`. `(consume 2)` → `nil`. El diario aún tiene longitud 2. No borraste el aire. Solo miraste.

Haremos un diario. El juego puede esperar hasta el domingo.

Misión 19.L1 · Lisp

Un vector-diario: solo añadir, leer desde un índice. No borres lo viejo. Un Kafka chiquito en el REPL. Haremos un diario.

Misión 19.J1 · Java

O un productor/consumidor vivo, o una página en tus propias palabras: por qué un diario, cómo no es HTTP. La honestidad importa más que una casilla. La verdad se ve mejor en una entrevista que «bueno, tomé un curso».

Misión 19.J2 · texto

En `docs/kafka-vs-http.md` una tabla de cinco filas: la acción del humano, HTTP, el diario. Ejemplo: «el servicio de correo está caído». Qué ve POST `/tasks` en cada mundo. Sin muro de jerga prestada. Tus propias palabras, como mecánico de barco, no como página de aterrizaje.

SICP · ábrelo solo si pica

Un diario como secuencia es pariente del «flujo de eventos» de los capítulos sobre flujos. Si de pronto pica, no en vez de Docker. Después. La estación primero tiene que salir en una caja.

### 9.4 Lección 20. La caja en la que sale la estación

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

Hasta ahora la estación vivía en la cabina: IDEA, Postgres local, «funciona en mi máquina». Hoy tiene que salir para otra persona (o para ti en otro SO) con un comando del README. La caja es Docker. El horario de cajas es Compose. En Windows Docker Desktop es el mismo compose, los mismos archivos. YAML acepta LF y CRLF. Pero guarda un script `mvnw` corrido por Linux con LF: CRLF puede romper ese lanzamiento. Comprueba también que nadie olvidó `.dockerignore`.

La comprobación: otra persona hace `docker compose up` y camina los curl del README. Si es solo «funciona en mi IDEA»: eso aún no es una estación, es una maqueta en la cabina.

#### 9.4.1 Dockerfile, línea por línea

Un archivo sin extensión, nombre `Dockerfile`, en la raíz de `task-manager`. Las instrucciones definen pasos de construcción. `RUN` y `COPY` pueden añadir capas de sistema de archivos, mientras `CMD`, por ejemplo, fija metadatos de lanzamiento. No cada línea crea una capa nueva de sistema de archivos. Los resultados de pasos de construcción se cachean: cambiaste código Java: no tienes que descargar el JDK otra vez si `FROM` y las dependencias arriba no se movieron. Así que **manifiesto primero**, luego fuentes. No al revés.

De manual, honesto, Java 21:

``` text
FROM maven:3.9-eclipse-temurin-21 AS build
WORKDIR /src
COPY pom.xml .
COPY src ./src
RUN mvn -q -DskipTests package

FROM eclipse-temurin:21-jre
WORKDIR /app
COPY --from=build /src/target/*.jar app.jar
EXPOSE 8080
ENTRYPOINT ["java", "-jar", "/app/app.jar"]
```

Despacio

Léelo como un diario de guardia, no como un hechizo.

`FROM maven:3.9-eclipse-temurin-21 AS build`: una imagen con Maven y JDK 21: necesitas tanto la herramienta de construcción como el compilador. Nombre de etapa `build`. No `latest`.

`WORKDIR /src`: «desde aquí cada comando es desde esta carpeta». Como `cd`, solo que en una capa.

`COPY pom.xml .`: descripción del proyecto primero, luego fuentes. En esta versión simple Maven corre tras `COPY src`, así que cambiar `.java` vuelve a correr la construcción y resolución de dependencias. Un `RUN mvn dependency:go-offline` aparte antes de `COPY src` cachearía dependencias aparte. Hoy lo principal: el jar se construye en Linux, no «traje un jar de un Mac».

`RUN ... package`: construye el jar dentro de Linux. `skipTests` en la imagen es debatible: los tests deberían vivir en CI, no necesariamente dentro de una construcción de imagen. Si tests tocan localhost-Postgres, la imagen simplemente no se construirá. Así que tests: fuera, en GitHub Actions.

El segundo `FROM eclipse-temurin:21-jre` es una imagen **distinta**, sin compilador. En prod (y en prod de manual) un JRE es más ligero. Eso es multi-etapa: de la primera etapa tomamos solo el jar.

`COPY --from=build ... app.jar`: mueve el artefacto. No las fuentes. No `.git`. No el `target/` del anfitrión entero.

`EXPOSE 8080`: una placa «escucho en 8080». Por sí solo no abre un agujero al anfitrión. `ports:` en compose abre el agujero.

`ENTRYPOINT ["java", "-jar", ...]`: **forma exec** (un arreglo JSON). No `java -jar` como cadena por una shell, salvo que lo necesites. Así las señales «para» llegan a la JVM, no a `/bin/sh`.

Al lado, `.dockerignore`:

``` text
.git
target
.idea
*.md
.env
.env.*
```

Si no, medio disco y tus secretos de `.env` viajan al contexto, si casualmente se sientan cerca. No copies `.env` a la imagen. Nunca. Incluso una contraseña de manual `postgres/postgres` es mejor alimentarla como variable que hornearla.

Mac, Windows, WSL

Construir la imagen: `docker build -t task-manager:dev .` en la carpeta del proyecto. Igual en Mac y en WSL. En PowerShell también, si Docker Desktop corre. La etapa de construcción mostrada ya incluye Maven. Si en cambio usas una imagen JDK pelada y Maven Wrapper, copia tanto `mvnw` como `.mvn`, y da al script finales de línea LF y permiso de ejecución. Un JDK solo no suministra `mvn`.

#### 9.4.2 Compose: tres inquilinos, una red, y la trampa `localhost`

``` text
services:
  db:
    image: postgres:16
    environment:
      POSTGRES_DB: taskdb
      POSTGRES_USER: task
      POSTGRES_PASSWORD: task
    volumes:
      - pgdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U task -d taskdb"]
      interval: 5s
      timeout: 3s
      retries: 10
    ports:
      - "127.0.0.1:5432:5432"

  redis:
    image: redis:7
    ports:
      - "127.0.0.1:6379:6379"

  app:
    build: .
    depends_on:
      db:
        condition: service_healthy
    environment:
      SPRING_DATASOURCE_URL: jdbc:postgresql://db:5432/taskdb
      SPRING_DATASOURCE_USERNAME: task
      SPRING_DATASOURCE_PASSWORD: task
      SPRING_DATA_REDIS_HOST: redis
    ports:
      - "8080:8080"

volumes:
  pgdata:
```

Nombres de servicio `db`, `redis`, `app` son DNS dentro de la red Compose. El contenedor `app` toca en el anfitrión **`db`**, no `localhost`.

Despacio

Por qué todos caen en un hoyo.

Dentro de un contenedor `localhost` es **él mismo**. La app pregunta a Postgres en `localhost:5432`: toca en su propio bolsillo vacío. No hay Postgres ahí. Postgres está en el contenedor vecino llamado `db`.

Desde el anfitrión (tu curl, tu IDEA) `localhost:5432` es el reenvío `ports:`. Así **desde un Mac** `psql -h localhost -U task -d taskdb` funciona, y **desde la app en Docker** no.

Dos mundos, dos nombres:

- Java en IDEA en el anfitrión → `localhost`
- Java en contenedor `app` → `db` y `redis`

La URL de base de datos es del entorno, no horneada. Un `application.yml` con un por defecto para la cabina, en compose: variables que sobrescriben. Dentro de una imagen con un `localhost` sin marcar: una trampa. Casi todos caen. Ahora conoces la señal «suelo mojado».

`depends_on` sin healthcheck significa que el contenedor arrancó, no que Postgres está listo para aceptar conexiones. `pg_isready` comprueba preparación del servidor; no valida la contraseña de la aplicación. Conserva el healthcheck, y prueba aparte la URL, usuario y contraseña con una conexión real de aplicación.

Contraseña `task/task` es aceptable solo para una base de datos de estudio desechable. Por eso los puertos de base de datos y Redis están atados a `127.0.0.1`: sin dirección Docker normalmente publica en todas las interfaces del anfitrión. Mantén datos reales fuera de la caja de arena también. Una contraseña real no pertenece a GitHub público, ni en un `docker-compose.override.yml` que «por accidente» comprometiste.

![Aquí depende de dónde estás parado. En esta configuración Compose, app alcanza la base de datos en db:5432. localhost apunta de vuelta al contenedor que llama.](assets/09-localhost.jpg)

Aquí depende de dónde estás parado.
En esta configuración Compose, app alcanza la base de datos en db:5432. localhost apunta de vuelta al contenedor que llama.

#### 9.4.3 CI: un robot al que no le importa qué IDEA tienes

Archivo `.github/workflows/ci.yml`. No «algún día». En cada push. Una marca verde en GitHub es más bonita que la autoestima.

``` text
name: ci

on:
  push:
  pull_request:

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: "21"
          cache: maven
      - name: tests
        run: mvn -B test
```

Despacio

`name: ci`: como firmar la guardia. La pestaña Actions mostrará este nombre.

`on: push`: cualquier empujón al repositorio. `pull_request`: también en un PR, para que veas el error **antes** de la fusión. Puedes estrechar ramas después. Ahora mismo deja que falle siempre.

`jobs.build`: un trabajo. Puedes tener varios, no necesitas.

`runs-on: ubuntu-latest`: máquina ajena, Linux. Así «en mi Mac» no interesa al robot. Los tests deben estar verdes sin clics de ratón.

`actions/checkout@v4`: trae el código. Sin esto el robot se sienta en una cabina vacía.

`actions/setup-java@v4` + `temurin` + `21`: el mismo JDK que en el libro. `cache: maven`: no descargues medio internet cada vez.

`mvn -B test`: `-B` es batch: menos interactivo, menos «aprieta Enter». Tests. No `package` saltando tests. Si un test necesita Postgres, o Testcontainers, o H2 **solo** en `src/test`, y el README lo dice. Mentir al robot «verde, pero no levanté la base de datos» funciona exactamente hasta la primera persona que cree la marca.

No pongas secretos en el YAML. El robot no necesita tu contraseña a la Tierra. Si alguna vez se necesita un token: GitHub Secrets, no una cadena en un archivo.

Mac, Windows, WSL

Primer push desde Windows: usa UTF-8 y LF para un `ci.yml` consistente, aunque YAML mismo acepta CRLF también. Si Actions reporta un carácter raro, inspecciona su sitio exacto, sangría y codificación; un BOM al inicio de YAML tampoco es inherentemente inválido. Mantén scripts Linux como `mvnw` en LF. No cada construcción roja es una guerra de sistemas operativos.

#### 9.4.4 Una comprobación de que la estación salió

Usa una carpeta fresca y un proyecto Compose de estudio aparte en otro portátil o SO. Para un reinicio ordinario, `docker compose down` y luego `up` bastan. Cuidado: `docker compose down -v` también borra el volumen `pgdata` y todos los datos en esa base de datos. Eso es un reinicio de caja de arena desechable, no un reinicio ordinario.

``` text
docker compose up --build
```

Luego desde el anfitrión:

``` text
curl -s localhost:8080/health
```

Inicio de sesión, lista de tareas: como en el README. Si health vive y la base de datos no: `localhost` dentro otra vez. Si el puerto está tomado: un Postgres viejo del mes 3 ya se sienta en el anfitrión. Apaga el local o cambia el reenvío a `5433:5432` y **escribe eso en el README**. Un puerto silencioso es un enemigo.

Misión 20.J1 · Java

Compose levanta la base de datos y la app. La URL de base de datos es del entorno, no un `localhost` horneado dentro de la imagen sin nota. Dentro de la red Docker el anfitrión de base de datos a menudo se llama `db`, no `localhost`. Sí, eso es una trampa. Casi todos caen.

Misión 20.J2 · Java

`.github/workflows/ci.yml`: construcción y tests. Una marca verde en GitHub es más bonita que la autoestima.

Misión 20.J3 · texto

En el README una sección «Por qué no localhost»: cinco a siete frases. Anfitrión contra contenedor. Nombres `db` y `redis`. Adónde va curl desde un Mac. Adónde va la JVM dentro de `app`. Si un compañero aún escribe `localhost` en la imagen tras eso: esa es su guardia, no la tuya.

Mala idea

No recortes un «microservicio de notificaciones» mientras el compose del monolito no se levanta. Si lo recortaste: escribe en el README qué se volvió más doloroso: datos, transacciones, depuración. El dolor es material de estudio, no vergüenza.

Escóndelo en GitHub

Commit `week20: compose postgres redis app`. Una etiqueta si quieres. El README empieza con `docker compose up`, no «abre IDEA». Si no, la etiqueta es una mentira.

Sabotaje del domingo

Rompe una línea Dockerfile a propósito (`FROM` una etiqueta inexistente, o un error en `ENTRYPOINT`). Lee el error en voz alta. Arréglalo. El miedo «Docker es demasiado grande» pasa cuando el error se volvió concreto, no cósmico.

Ley de la estación

Para el final del mes puedes honestamente subrayar en una vacante: caché, una cola **o** un diario, una caja. Subrayar significa abrir un archivo. No subrayes una palabra que no está en `git log`.

## 10 Mes 6. Salir al espacio abierto, o sea el mercado

Casi sin nuevas tecnologías sagradas. Hay un producto, y hay correos a extraños. Cuarenta minutos de Lisp se quedan: cuando te rechacen (lo harán), los paréntesis aún escuchan, a diferencia de Recursos Humanos.

Este es un mes raro. Ya sabes más de lo que se siente a las 2 a.m. El mercado no sabe eso hasta que escribes un README para que un extraño entienda, en minuto y medio, **qué abrir**, y hasta que envías una carta que tiene verdad, no «resistente al estrés». La estación MODULE no tiene nada que ver con esto. El calendario y tu voz sí.

Ley de la estación

La medida del mes es huecos en el calendario y cartas enviadas, no un capítulo nuevo sobre Kubernetes. Kubernetes puede esperar. Recursos Humanos no esperará «un poco más de Kafka»: simplemente tomarán a otro cuyo README abre.

### 10.1 Lección 21. README como ojo de buey, no como ático

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

La persona al otro lado mira un minuto y medio. A veces cuarenta segundos. No lee tu monólogo interno sobre «lo terminaré después». Mira la parte superior de la pantalla. Si está vacía, o «task manager on spring boot» sin verbo, o un muro de emoji: cierra la pestaña. Como un ojo de buey manchado desde dentro: desde fuera parece que no hay estación.

El orden que funciona:

1.  README `task-manager`: qué hace, un curl o una captura, cómo correrlo en Mac **y** en Windows/WSL, de qué está hecho.
2.  El repo no tiene `.env` con secretos ni carpeta `target/`.
3.  Los commits no son `asdf`.
4.  Deja vivir `java-basics`: eso es un camino, no una vergüenza. Vergüenza es fingir que Hello nunca pasó.

Currículum: una página. Stack, dos proyectos con enlaces, cómo alcanzarte. Cursos al fondo o nada. Lisp: bajo «también».

#### 10.1.1 La caja negra que tienes que arrastrar al sol

Abre tu README ahora, antes de ediciones. Cronometra un minuto. Finge que eres un compañero en Windows, Docker Desktop instalado ayer, un IDEA distinto. ¿Qué se rompe primero?

Normalmente:

- sin comando de corrida, solo «abre el proyecto»;
- Postgres es «ya sabes, el de siempre»;
- curl solo para GET, e inicio de sesión es silencio;
- Java 17 en el texto, 21 en el `pom`, o al revés;
- una captura de 2024, los endpoints se han movido desde entonces.

Eso no es vergüenza. Es un ático. Todos tienen un ático. Limpias un ojo de buey con un trapo, no con autoestima.

#### 10.1.2 README de ejemplo (roba la estructura, no la biografía)

Abajo hay un texto **de enseñanza**. Pon tus URL, tus endpoints, tu contraseña de base de datos de estudio. Si tienes JWT: muestra dos curl: registro y «la lista con tu token». Si tienes sesión: muestra la cookie. No escribas «etc.». «Etc.» en una entrevista significa «no comprobé».

``` text
# task-manager

Personal tasks over HTTP. Not a tracker for a million people — a study
monolith you can poke CRUD, login, and tests on.

## What it does

- registration and login (JWT)
- your tasks: create / list / update / delete
- list with pagination
- list cache in Redis for 30 seconds, drop on write

## Run (Docker)

You need Docker Desktop (Mac or Windows+WSL2) and free
ports 8080, 5432, 6379.

    docker compose up --build

Check:

    curl -s localhost:8080/health

Then registration, login, POST /tasks. Examples below.

## Run without Docker (cabin)

JDK 21, PostgreSQL 16, Redis 7. Create a database `taskdb`.
Copy `src/main/resources/application-example.yml`
to `src/main/resources/application.yml`. The committed template contains
only settings and environment placeholders, no secrets.
Set the verified `TASK_DB_USER` and `TASK_DB_PASSWORD` in the launch environment;
keep any local files with real passwords out of git.

    ./mvnw spring-boot:run          # Mac, WSL
    mvnw.cmd spring-boot:run        # Windows

## Stack

Java 21, Spring Boot, PostgreSQL, Flyway, Redis, JUnit.

## What isn't here (so we don't lie)

Kafka is not running in production. Notifications use a synchronous
after-commit handler inside the monolith and a log line. No background queue.
```

Una captura Postman o una captura curl es un plus, no un requisito. El requisito es que un compañero **sin ti en chat** vea health `UP`.

Mac, Windows, WSL

Dos columnas de comandos en el README son supervivencia. Mac y WSL: `./mvnw`, barra invertida en curl multilínea. Windows cmd: `mvnw.cmd`, `^`. PowerShell a menudo es más simple como una línea usando `curl.exe`. No prometas `localhost` compartido en cada modo WSL2: con NAT por defecto, WSL necesita la IP del anfitrión para alcanzar un servidor Windows; red espejada soporta `localhost`. Empieza corriendo el servidor y curl en el mismo entorno.

#### 10.1.3 Un repositorio que no huele a dormitorio

`.gitignore` tiene que existir: `target/`, `.idea/`, `.env`, `*.iml`, `.DS_Store`. Si `target/classes` está en GitHub: un reclutador puede no entenderlo, pero un desarrollador en la entrevista lo entenderá y suspirará. Un suspiro en una entrevista es mala moneda.

Secretos: un estudio `task/task` en compose: bien, eso es una caja de arena. Un token de correo, una contraseña «como producción», una llave AWS que dejaste caer «por un segundo»: no bien. Ni en historia git. Si ya empujaste: rótala, no finjas «nadie vio». Los bots vieron.

Commits: `week12: flyway tasks table` se lee. `fix`, `asdf`, `doesn't work`: el diario de una guardia borracha. No reescribas toda la historia por belleza. Desde el lunes que viene, escríbelos bien.

Deja `java-basics` y `lisp-experiments` públicos. Ese es el camino desde Hello. Una persona que esconde el primer programa a menudo esconde el segundo. Tú no escondes.

#### 10.1.4 Un currículum en una página, no una novela

Nombre, ciudad (o «remoto»), correo, GitHub, teléfono si estás listo para oír números desconocidos.

Luego **no** «meta: crecer en un equipo amistoso». La meta ya está clara: un trabajo. Luego el stack en una línea: Java 21, Spring, PostgreSQL, Docker, Git.

Dos proyectos:

- task-manager: qué hace, un enlace, un detalle («JWT, caché Redis, compose»).
- un segundo, si tienes uno: tienda, android-calc, incluso una lista de consola. Mejor uno pequeño vivo que «microservicios planeados».

Experiencia: escuela, un trabajo lateral, «escribí tal y tal». No mientas sobre fechas. Cursos: al fondo, una línea, o nada. Lisp: «para mí, Common Lisp, estudios» bajo «también», no en la cabecera en vez de Java.

Misión 21.J1 · Java

Reescribe el README para que un compañero pueda levantar el proyecto sin ti en chat. Mac y Windows. Si aparece «bueno, eso es obvio»: no es obvio.

Misión 21.J2 · texto

Ocho a doce líneas sobre task-manager: por qué, qué construiste, qué usaste, un enlace. Sin «comunicativo, resistente al estrés».

Misión 21.J3 · texto

Un currículum en una página. Fotográfialo o PDF. Léelo en voz alta en cuarenta segundos. Si en cuarenta segundos no está claro **cómo eres útil**: corta adjetivos, no el stack.

Escóndelo en GitHub

Comprueba con tus ojos, no «git status está verde»: abriste GitHub en incógnito, README, sin `target/`, hay compose, hay una marca CI. Incógnito: para no confundir «estoy conectado y sé todo» con «un extraño».

### 10.2 Lección 22. Ensayo en la cabina

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

Tres pedazos de quince a veinte minutos. No «cuando me apetezca». La sensación no llegará a la entrevista. Llegará una persona con un portátil, y la pregunta «cuéntame del proyecto».

1.  Java y SQL (unir tablas, un índice, una transacción, cómo 401 no es 403).
2.  «Cuéntame de task-manager» sin pantalla, tres minutos, luego «y si la base de datos muere».
3.  Un problema de veinte minutos en voz alta. Silencio en una entrevista se lee como «morí».

Graba tu voz. Escucharte es vergonzoso. La vergüenza es más barata que un rechazo donde nunca descubriste **dónde** te desviaste.

#### 10.2.1 Un pitch malo, tres minutos (no hagas esto)

«Bueno, es como un gestor de tareas en Spring. Bueno, Boot más o menos lo levanta solo, y Java, y una base de datos Postgres. Añadí endpoints. Y Redis, porque Redis está en las ofertas. También quería Kafka pero no tuve tiempo. En fin, CRUD regular. Y hay tests, más o menos».

Lo que oye el otro lado:

- no eres el autor, eres un testigo de Spring;
- Redis «porque ofertas»: una bandera roja;
- Kafka, que no está, tomó tiempo de historia de lo que **sí** está;
- «CRUD regular»: te encogiste, aunque tienes JWT y las tareas ajenas no se filtran.

Spring **no** contará la entrevista solo. Tú sí.

#### 10.2.2 Un pitch bueno, los mismos tres minutos (roba el marco)

«Construí un servicio de tareas personales: REST, Java 21, Spring Boot, PostgreSQL.

El problema es de estudio, pero real: una lista de tareas que sobrevive a un reinicio, y no puedes leer ítems ajenos. Así una tarea tiene dueño: el id de usuario desde inicio de sesión, no desde un parámetro URL.

Las piezas móviles: registro e inicio, JWT, CRUD, paginación. Migraciones Flyway: el esquema está en git, no “en mi cabeza”. En lecturas de lista hay Redis por 30 segundos; la clave incluye usuario, filtros, página y orden, y tras una escritura confirmada invalido variantes afectadas; sin la tirada la caché falla, rompí eso a propósito y lo escribí en el README.

Notificaciones usan un evento tras commit de transacción y un manejador síncrono corto que registra “dile al humano”. Aún no construí una cola de fondo. No puse Kafka en producción: entiendo un diario contra HTTP, y el repo tiene o un broker chiquito o notas, lo que sea honesto.

Si la base de datos no está disponible, peticiones que la necesitan pueden devolver 5xx. Aciertos de caché aún pueden servir datos viejos hasta que TTL caduca; eso no es recuperación de base de datos, solo un retraso limitado. Compose levanta app, Postgres y Redis; el README tiene curl desde Mac y desde Windows.

Testcontainers ya corre las comprobaciones de base de datos del mes 3 sin “la base de datos en mi escritorio”. Después expandiría los tests de reversión y separaría notificaciones más limpio».

Usa solo afirmaciones de este marco que tu repositorio pueda demostrar. Si los tests del mes 3 están sin terminar, dilo explícitamente. Cronométralo. Si pasa de cuatro minutos: corta. Si es menos de minuto y medio y no hay una sola decisión **tuya**: añade no tecnologías, sino «por qué».

Despacio

Un marco en papel, cuatro bloques, una frase cada uno, luego hazlos crecer:

1.  Qué es, para quién.
2.  Una regla de la que estás orgulloso (tus propias tareas, una transacción, tirar la caché).
3.  Qué **no** es (no microservicios, no Kafka en producción).
4.  Cómo levantarlo y qué se rompe si Postgres cae.

Sin pantalla. Manos permitidas. Un portátil no. En una entrevista pueden no darte pantalla para tocar: pueden darte «cuéntame». La historia tiene que sostenerse sola.

#### 10.2.3 Un pedazo Java y SQL, para no murmurar

Habla verdades cortas. No una clase.

- **Unir tablas:** `tasks.user_id` apunta a `users.id`. JOIN es «ponlas una junto a otra». Sin JOIN obtienes o un id crudo o N+1, que ya oliste en el mes 3.
- **Índice:** una chuleta para «dónde están las tareas de este usuario». Escribir un poco más lento, encontrar más rápido. En tres filas Postgres puede saltarse el índice: ya escribiste eso en el README también.
- **Transacción:** varias escrituras como un gesto. Cayó: nada pasó. `@Transactional` en un método público de servicio, no en `private`, no «en cada controlador por si acaso».
- **401 y 403:** 401 es «no sé quién eres» (sin token / caducado). 403 es «sé quién, no puedes entrar aquí». Mezclarlos es como mezclar «la esclusa está cerrada porque no diste un nombre» y «diste un nombre, pero no puedes ir al reactor».
- **equals y hashCode:** `==` es la misma caja. Para una clave de mapa: los contenidos. Un `record` ya te da ambos.

Si no recuerdas: di «no puedo frasearlo exacto ahora, así lo hice en código» y describe tu archivo. «No sé» más un mapa vence a un cuento sobre MVCC desde el medio.

#### 10.2.4 Lisp: un `eval` chiquito, la razón de que los paréntesis están en el horario

No todo el lenguaje. Una tarde de alegría. Poder evaluar `(+ 1 2)` y `(- 5 3)` y anidamiento. Eso no es «escribe SBCL». Es entender que paréntesis son un árbol, y un árbol puede caminarse.

Despacio

Una forma es o un número, o una lista cuya cabeza es una operación y cuya cola son argumentos. Los argumentos también son formas: por eso anidar funciona.

``` text
(defun ev (form)
  (if (numberp form)
      form
      (let ((op (first form))
            (args (mapcar #'ev (rest form))))
        (cond
          ((eq op '+) (apply #'+ args))
          ((eq op '-) (apply #'- args))
          (t (error "unknown ~a" op))))))
```

`(ev 3)`: un número, devuélvelo tal cual. `(ev '(+ 1 2))`: no un número, cabeza `+`, cola `(1 2)`, corre cada cola por `ev` (son números), suma. `(ev '(+ 1 (- 5 3)))`: el interno `(- 5 3)` se vuelve `2`, luego `(+ 1 2)`.

Rómpelo: `(ev '(+ 1 foo))`. Error. Arréglalo o no aceptando símbolos, o enseñando a `foo` a ser variable: eso ya es la tarde siguiente, no seas codicioso.

Quieres un poco más de lenguaje: añade `*` con el mismo `cond`. Quieres menos unario `(- 3)`: recuerda que `apply #'-` en Common Lisp ya puede. No arrastres `lambda` y `defun` a `ev` la misma tarde: obtendrás un manual de compiladores, y mañana tienes una carta. Un dedal. No una estación dentro de una estación.

Dibuja el árbol en papel. Sin papel, la mitad de la gente decide que `eval` es magia REPL. No es magia. Es `first`/`rest` y la fe de que un pedazo más pequeño evalúa.

Qué acaba de pasar

`(ev '(+ 1 2))` → `3`. `(ev '(- 5 3))` → `2`. `(ev '(+ 1 (- 5 3)))` → `3`. Acabas de escribir un lenguaje del tamaño de un dedal. El dedal importa más que «leí sobre compiladores». En una entrevista puedes sonreír: «evalué paréntesis para mí». Alguien sonreirá de vuelta. Eso basta.

Misión 22.J1 · práctica

Graba una charla sobre el proyecto. Escucha. Si cada cinco segundos es «bueno, Spring hace eso solo»: vuelve a contar hasta que aparezcas **tú**.

Misión 22.L1 · Lisp

Un `eval` chiquito: `(+ 1 2)`, `(- 5 3)`, anidamiento. No todo el lenguaje. Una tarde de alegría. Ese es el juego por el que Lisp está en el horario.

Misión 22.J2 · texto

En una página: un pitch malo (el tuyo, honestamente, cómo hablas ahora) y uno bueno (desde el marco en este capítulo). No inventes tecnologías que no están en el repo. Si no hay Kafka, déjalo fuera: describe el manejador de evento tras commit y di «aún no construí una cola de fondo».

Sabotaje del domingo

Llama a un humano vivo por quince minutos. Deja que pregunte «y si la base de datos muere» y «cómo 401 no es 403». Un humano vivo es peor que un gato: un gato no hace muecas. Hacer muecas sirve.

### 10.3 Lección 23. Cartas a lo desconocido

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

Cinco a diez aplicaciones a la semana. No cincuenta por copiar-pegar. No una «cuando la carta sea perfecta». Cartas de presentación tratan de **tu** servidor, no «aprendo rápido». Una oferta con Kafka y kube: puedes escribir si estás listo para decir la verdad: «no lo puse en producción, aquí hay un monolito y aquí una cola». Una mentira arde en la segunda pregunta. A veces en la primera.

Recursos Humanos no lee un alma. Lee si hay Java, si hay un enlace, si la carta grita «¡¡¡LISTO PARA DESAFÍOS!!!» Luego la carta llega a una persona que **puede** abrir GitHub. Necesitan un gancho, no una novela.

#### 10.3.1 Carta de ejemplo (corta, con una verdad)

Asunto: Java / junior, task-manager: aplicando a «Backend Java, team X»

``` text
Hello.

I saw the "Java developer" posting at N: you have PostgreSQL,
REST, and a message queue.

I've spent six months building a study monolith: Java 21, Spring Boot,
PostgreSQL, JWT, tests, Docker Compose.
Tasks are yours only, Redis cache dropped on write.
Notifications use a synchronous after-commit event handler, not a background queue.

I haven't put Kafka in production. I understand a log vs HTTP; the repo
has honest notes / a study broker (as in the README).
Happy to talk about what's missing for your posting.

GitHub: https://github.com/<nick>/task-manager
Email / telegram: ...

Name
```

Qué funciona aquí: el nombre de la empresa, **un** detalle de la oferta que de verdad tienes (Postgres, REST), un detalle que no tienes: honesto enseguida. Un enlace. Cómo alcanzarte.

Qué no funciona: «Soy una persona orientada a metas». «Consideraré prácticas y junior y middle». «Kafka, Kubernetes, AWS, Grafana» como lista, si de esos solo tienes la palabra Grafana en un título de curso.

#### 10.3.2 Una carta mala (para tener con qué comparar)

``` text
Hello!!! My name is Alex.
I really want to work at your company, I learn fast,
I'm stress-resistant, communicative, ready for challenges.
I've studied Java, Spring, Kafka, Docker, k8s, React.
Please find my résumé attached.
```

Tres signos de exclamación: un sensor de pánico. Un muro de stack: un sensor mentiroso: React junto a k8s sin enlace significa «leí palabras». Sin nombre de empresa. Sin GitHub. Ni **una** frase sobre lo que **construiste**. Puedes no enviar una carta así: ahorra tiempo ajeno y tu propia vergüenza.

El segundo género malo: una hoja de tres pantallas: infancia, cursos, «me gustaba matemática en la escuela». La persona al otro lado no contrata una escuela. Contrata si el enlace abre y si mientes sobre Kafka.

#### 10.3.3 Respuestas honestas que puedes decir en voz alta

En una entrevista (y en una carta, si preguntan) una verdad corta vence a un cuento largo. Aquí hay borradores. Dilos en tus propias palabras, no los memorices como juramento.

**«¿Cuál es tu experiencia Kafka?»**

«No lo puse en producción. Levanté un broker de estudio / leí el modelo de diario: tema, offset, cómo no es HTTP. En el proyecto, eventos van por un evento Spring tras commit. Si tienen Kafka: necesitaré tiempo para aprender **su** clúster y convenciones, no Wikipedia».

Si el broker de verdad está en tu compose y mensajes aparecen en el log: di eso. No te vendas por debajo. No te vendas por debajo **y** no digas «bueno, básicamente producción».

**«¿Por qué Redis?»**

«La lista de tareas se lee a menudo, se escribe menos. La cacheé por 30 segundos, con usuario, filtros, paginación y orden en la clave. Tras una escritura confirmada, invalido las variantes de lista afectadas. Rompí la tirada a propósito: vi viejo. No atrapé una estampida con tres usuarios, pero sé que un TTL corto más una multitud de GET simultáneos pegará en la base de datos».

**«¿Microservicios?»**

«Un proceso, una base de datos. No recorté notificaciones: si no, el correo sale en una reversión. Cuando un gesto compuesto sobreviva a una transacción: entonces hablamos».

**«¿Por qué Lisp está en el currículum?»**

«Cuarenta minutos al día para no aburrirme y ver listas. No aplico como lispero. Puedo mostrar un eval chiquito. Si eso no interesa: bien, hagamos Java».

**«¿Dónde te ves en cinco años?»**

No «CTO de su empresa». «Escribo un backend que no me avergüenza arreglar de noche, y entiendo lo que hago». Aburrido. Aburrido vence a ciencia ficción.

**«¿Alguna pregunta para nosotros?»**

Sí. «¿Cómo se ve el primer mes de un júnior?» «¿Quién revisa?» «¿En qué está prod, y llegaré a los logs?» La pregunta «¿tienen Kafka?» tiene sentido si estás listo para la respuesta. La pregunta «cuánto pagan»: mejor después, cuando la saquen, o muy tranquilo si esta ya es la segunda conversación.

**«Cuéntame de HashMap»**

«Una clave, un cubo, en promedio lo obtienes rápido. Dos objetos con el mismo sentido deben ser iguales vía equals y tener el mismo hashCode, o el mapa los pondrá en estantes distintos. Una clave mutable es dolor: la pones, cambias un campo, no puedes encontrarla. Para ids uso un record».

**«¿Qué es una transacción?»**

«Varias escrituras a la base de datos como un gesto. O todas, o ninguna. En Spring: `@Transactional` en un método de servicio. Si creo un proyecto y una tarea, y el título está vacío: quiero el proyecto ido también. Eso está en mi código del mes 3, puedo abrirlo».

Si no puedes abrirlo: no lo cites. Di la idea. Un enlace a un archivo que no está arde más rápido que una mentira Kafka.

#### 10.3.4 Adónde enviar para no gritar en un vacío

Sitios de empleo, chats telegram de prácticas, gente del curso, cartas **cálidas** («dijiste que contrataban»). Cinco a diez frías a la semana. Si enviaste cincuenta copias de noche: no eres héroe, eres spam. El spam se marca.

Una oferta «tres años de experiencia, Kafka, k8s, highload»: puedes enviar una carta honesta si el resto (Java, SQL) coincide. No puedes pasar diez horas atornillando Kafka para esa única oferta. El calendario importa más que su stack soñado.

Una práctica no pagada: decide tú, no la heroices por vergüenza. Tres meses «por experiencia» sin mentor y sin código en git a menudo es más caro que diez cartas más. Si hay mentor, hay código, Java vive: quizá. Si es «haz café y mira Jira»: no, aunque diga Kafka en la puerta.

Misión 23.J1 · texto

Una plantilla de carta: nombre de empresa + un detalle de la oferta que **de verdad** tienes. No «listo para desafíos».

Misión 23.J2 · práctica

En voz alta, en grabadora: la respuesta Kafka (no lo puse / aquí lo que sí puse), Redis, microservicios. Tres minutos para las tres. Escucha. Si suena como disculpa por estar vivo: reescribe el tono. Verdad sin erizo en la voz.

Mala idea

No pegues README ajeno y curl ajenos en la carta. En la segunda entrevista te pedirán «abre tu repo y cambia esto». Repo ajeno no abrirá con tus manos.

### 10.4 Lección 24. Tras un fallo: el mismo día, no un mes de vergüenza después

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

Te rechazarán. A veces con silencio, que es peor que palabras. A veces «hemos decidido avanzar con otro candidato». A veces en una pregunta HashMap donde empezaste un cuento. Eso no es una sentencia en la estación. Es un sensor.

Una lista de preguntas donde te desviaste. Normalmente SQL, `HashMap`, transacciones, códigos HTTP. Cierra el agujero localmente. No «relee todo el manual desde la lección 0». Reparan la estación por el sensor también, no reconstruyen desde la quilla cada guardia.

El mismo día, mientras la memoria está caliente:

1.  Qué preguntaron (literalmente, incluso torcido).
2.  Qué respondiste (honestamente, «murmuré»).
3.  Qué respuesta no habría sido vergonzosa: cinco a ocho frases.
4.  Un enlace a tu archivo si el tema está en tu código. Si no: un estudio pequeño en `java-basics`, no un framework nuevo.

La tarjeta vive en una carpeta `interview-log/` o en un cuaderno de papel. El papel no se avergüenza. No tienes que empujar a GitHub si dentro dice «fui tonto». Puedes empujar sin lo tonto: solo la pregunta y una respuesta cuidadosa. Como un diario de estación.

#### 10.4.1 Agujeros típicos y cómo no tratarlos

Te desviaste en JOIN: no compres un curso «SQL en 48 horas». Escribe tres consultas en **tus** tablas: tareas de un usuario, tareas con nombre del dueño, conteo de tareas por persona. En voz alta.

Te desviaste en «y si dos peticiones a la vez»: vuelve al contador y `@Transactional`, no a un libro entero sobre JMM.

Te desviaste en «cuéntame del proyecto»: eso es lección 22, no Kafka. Kafka no tiene nada que ver, por mucho que quieras esconderte en un tema nuevo.

Silencio tras diez cartas también es un sensor. Comprueba: hay enlace, compose se levanta, README se queja en Windows. A veces el mercado simplemente es lento. A veces el ojo de buey está sucio. Suciedad la arreglas. Mercado lento: más cartas, no «lo esperaré en vergüenza».

#### 10.4.2 Tarjeta de ejemplo (casi puedes copiar la forma)

``` text
Date: 2026-08-13
Where: company N, screen
Question: how is 401 different from 403?
What I said: "well both are errors"
How it should go:
  401 — didn't identify (no token, expired).
  403 — identified, can't go here (someone else's task).
  In task-manager a foreign id gives 403 or 404 —
  see TaskService.java, method getOwned.
Étude: no, the code is already there.
```

Tres hojas así en un mes: ya no «siempre soy tonto», es un mapa de agujeros. Un mapa puede arreglarse. Tontería eterna no.

Misión 24.J1 · Java

Una tarjeta para un agujero: la pregunta, una respuesta de cinco a ocho frases, un enlace a tu archivo si hay uno. Ese es tu nuevo diario de estación.

Misión 24.J2 · texto

Tres tarjetas por adelantado, antes del primer fallo: 401 contra 403; por qué un índice; qué hace una transacción al crear un proyecto con una tarea. Escribe cómo hablas, no como Wikipedia. Luego, cuando salga en una entrevista, no será «debí prepararme», será «ya dije esto en voz alta».

Ley de la estación

Prohibido tras un rechazo: borrar el repo, callar un mes, empezar una «reescritura completa en microservicios». Permitido: una tarjeta, un estudio, la siguiente carta esta semana.

### 10.5 Lección 25. Código a mano, sin botón mágico

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

Cuarenta y cinco minutos, un problema fácil, la biblioteca estándar, incluso en Notepad. En Windows: Notepad++ o IDEA sin autocompletar, si tienes nervio. En voz alta: cuál es el invariante, cuál es un ejemplo, qué tan rápido es esto.

Una pizarra (o Miro, o una hoja A4) no es un sitio para mostrar que memorizaste streams. Es un sitio para mostrar que **piensas**: un ejemplo, un borde, complejidad «caminaré la lista / lo pondré en un mapa».

Tres de estudio, malos con temporizador:

- anagramas: las mismas letras, orden distinto;
- fusionar dos arreglos ya ordenados en un arreglo ordenado;
- correos únicos (como dice el problema: puntos, más: lee el enunciado, no adivines Gmail).

Despacio

Antes de que el temporizador haga tic, ensaya el ritual:

1.  Reformula el problema en tus propias palabras. Si no reformulaste: ya un fallo, resolviste el problema equivocado.
2.  Ejemplo: `"ab"`, `"ba"`: sí; `"ab"`, `"abc"`: no.
3.  Borde: cadena vacía, un carácter, caso distinto: pregunta, o elige y dilo en voz alta.
4.  Idea: ordena los caracteres o un arreglo de frecuencia. Complejidad.
5.  Código. No calles. «Pondré frecuencias en un HashMap»: pueden oír que vives.
6.  Camina el ejemplo con un dedo. Encuentra el agujero tú, antes del entrevistador.

Si estás atascado cinco minutos: di «veo dos caminos, tomo el más simple, este». Silencio se lee como «morí». Un bug en el código se lee como «una persona con la que puedes arreglar cosas».

En Java 21 puedes usar un `record`, puedes usar arreglos `char[]`. No necesitas `Stream` por Stream. En una pizarra un stream a menudo es torcido y no puedes correrlo.

Una versión Lisp de anagramas es el mismo gesto, paréntesis distintos. En una entrevista eso es un chiste al final, no el acto principal. El acto principal es Java, para lo que contratan.

#### 10.5.1 Anagramas con un dedo, mientras el temporizador aún no es malo

El problema: dos cadenas están hechas de las mismas letras.

``` text
static boolean anagram(String a, String b) {
    if (a.length() != b.length()) {
        return false;
    }
    char[] x = a.toCharArray();
    char[] y = b.toCharArray();
    Arrays.sort(x);
    Arrays.sort(y);
    return Arrays.equals(x, y);
}
```

En voz alta: «longitud distinta: no enseguida. Si no, ordeno los caracteres y comparo los arreglos». Ejemplo: `listen` / `silent`: sí. Complejidad: ordenar, no «caminaré todas las permutaciones». Permutaciones son un camino a heroísmo y morir en `abcd`.

Segundo camino: frecuencias en `HashMap<Character,Integer>`: más en la primera cadena, menos en la segunda, todo ceros. En una pizarra ordenar es más corto. En la entrevista di ambos, toma uno, escribe uno. Dos caminos sin terminar son peores que uno que funciona.

Fusionar arreglos: dos índices `i` y `j`, un tercer arreglo, quien sea menor: pon ese, avanza. Escribe la cola. No `sort` todo tras `concat`: comprueban si puedes usar el hecho de que **ya** está ordenado.

Mac, Windows, WSL

Practica en la distribución en la que entrarás. Si la entrevista es en Windows en su oficina y has vivido en Mac: una tarde en Notepad no te matará. Paréntesis y puntos y coma son los mismos. Los botones son distintos. Mejor jurar en casa que en una sala con marcador.

Misión 25.J1 · Java

Tres con temporizador: anagramas; fusionar dos arreglos ordenados; correos únicos. El temporizador es malo. Ese es el punto.

Misión 25.L1 · Lisp

Los mismos anagramas en Lisp. Luego en una entrevista puedes decir: «también hice esto con paréntesis». Alguien sonreirá. Eso basta.

### 10.6 Lección 26. Camina, no «un poco más de Kafka»

Práctica diaria: Lisp  40 min · Java  120 min. Este tema y sus ejercicios ocupan una semana.

La medida del mes es huecos de calendario, no un capítulo nuevo. Lisp cuarenta minutos. Domingo: un paseo. En serio, un paseo.

«Camina» significa: una aplicación salió, un hueco está en el calendario, dormiste, el README abre, el pitch se dijo en voz alta al menos dos veces. No significa: aprendiste un broker más la noche antes de la llamada. Un broker nocturno en una entrevista huele a miedo. El miedo se oye.

#### 10.6.1 Cómo se ve una semana cuando ya estás en el mercado

Lunes: dos aplicaciones desde la plantilla, ofertas distintas, en cada carta una verdad de **su** texto.

Martes: una tarjeta del último rechazo o una pregunta de práctica. Cuarenta y cinco minutos de pizarra.

Miércoles: un hueco, si te dieron uno. Si no: dos cartas más. No «esperando el destino».

Jueves: Lisp, un bug pequeño en task-manager que te prometiste tras el pitch («una comprobación de reversión con Testcontainers», «un error 401 más claro»). Un bug, no una refactorización universo.

Viernes: termina lo roto. No abras manuales nuevos. Especialmente sobre Kubernetes.

Sábado: el proyecto como proyecto, no como sacrificio a la entrevista.

Domingo: piernas, aire, estación MODULE sin portátil. Un cerebro sin aire miente que «un capítulo más te salvará». No lo hará.

#### 10.6.2 En el día de la entrevista mismo

Portátil cargado. IDE abierto en el proyecto, si piden «muestra». Zoom/Meet comprobado ayer, no cinco minutos antes. Auriculares. Un vaso de agua. Conoces el README de memoria: no porque lo memorizaste, porque lo escribiste.

Tres minutos tarde: escribe. Silencio es peor que tres minutos.

Preguntaron algo que no sabes: «no lo sé en producción, así lo entiendo, aquí mi modelo miente». Luego puedes preguntar «cómo es para ustedes». Una conversación. No un examen de expulsión, aunque se sienta así.

Tras la llamada: una tarjeta el mismo día. Incluso si se siente «todo fue bien». Bien también tiene que ser repetible.

#### 10.6.3 Una llamada, una oficina, una pizarra en sala ajena

Zoom: cámara a nivel de ojos, no arriba de las fosas nasales. Un fondo tranquilo. Pon el teléfono en No molestar; si es tu punto de acceso de respaldo, mantén datos móviles activados y prueba la conexión antes. El enlace Meet abierto diez minutos antes, no diez segundos: una actualización de navegador ama coincidir con tu entrada.

Oficina: pasaporte, si hay insignia. Un cuaderno. Tu propio bolígrafo. Agua. Auriculares no hacen falta si te llevan a una sala de reuniones. Portátil: si dijeron «tráelo», y un cargador para **sus** enchufes. En Rusia los enchufes normalmente son los mismos; en un coworking a veces no.

En la pizarra escribe grande. Letra chiquita en una esquina es «me avergüenza mi código». Arriba, el problema en tus propias palabras. A la izquierda, un ejemplo. A la derecha, código. Borra no por pánico, por «este pedazo miente, aquí uno nuevo». Pedir un minuto para pensar: normal. Pedir una pista tras siete minutos de lucha honesta: también normal. Pedir una pista tras treinta segundos de silencio: demasiado pronto.

Si comparten pantalla y piden abrir IDEA: apaga autocompletar si tienes nervio, o déjalo y **no** aceptes la primera tontería que el IDE sugiere. El entrevistador puede ver cuando aprietas Tab sin mirar.

#### 10.6.4 Cuando el libro termina

Terminaste el libro cuando:

- en GitHub puedes ver el camino desde Hello a un servidor con base de datos;
- arreglas tu monolito sin teatro;
- honestamente dices lo que no has hecho.

Una oferta no es un botón al final de un capítulo. Es una probabilidad. Un plan la sube. No promete una fecha. Nadie prometió que la estación MODULE no se desarmaría tampoco: y aún está ahí. De algún modo.

La tarde antes de un hueco: no Kafka. README en voz alta. Un curl. El pitch una vez en grabadora. Dormir. Si no puedes dormir: un papelito con los cuatro bloques de pitch bajo la almohada, no un artículo Habr «cómo funciona Raft». Raft puede esperar al martes tras un rechazo. O tras una oferta. No le importa.

Si las cartas callan: no es necesariamente otros seis meses de Kafka. Más adelante en el libro hay una escotilla de repuesto corta: Android, una calculadora, Studio desde developer.android.com. Mismo Java. Pantalla distinta.

Misión 26.J1 · práctica

Un calendario por dos semanas: huecos de aplicación (fechas), un hueco «ensaya el pitch», un hueco «tres problemas con temporizador». Cuélgalo en la pared o ponlo en un calendario que **ves**. Un plan invisible es un sueño, no una guardia.

Misión 26.L1 · Lisp

Cuarenta minutos en el día que te rechazaron. Cualquier estudio de estación, incluso `ev`, incluso un sensor de oxígeno. Los paréntesis no saben de Recursos Humanos. Ese es el punto de los cuarenta minutos.

Escóndelo en GitHub

En el perfil GitHub: fija `task-manager`. Bio de perfil: una línea, no una cita sobre pasión por código. El enlace en el currículum abre. Comprueba desde un teléfono.

Un perfil sin repo fijado es un ático. La persona al otro lado no cazará `task-manager` en una lista de veinte forks de tutoriales ajenos. Fíjalo. Desfija el fork `spring-petclinic` si no lo arreglaste. Un fork sin commits no es un proyecto.

Comprueba los enlaces desde un teléfono: GitHub, PDF currículum, correo en el perfil. Un reclutador a menudo se sienta en el metro, no en un monitor grande. Si el README en una pantalla estrecha es un muro: corta. Si el correo tiene un error: las cartas «fueron al espacio», y la estación no tiene nada que ver.

Y con eso el libro como manual termina. Siguiente: salas ajenas, preguntas ajenas, tus archivos. La estación MODULE no va a ningún sitio. Los paréntesis tampoco. Ve.

Si tienes miedo: eso es normal. Da miedo arreglar un reactor en el mes uno, da miedo apretar Enviar. Apriétalo igual. Una carta que no salió no abre. Una estación que no se encendió no pita con sensores: y eso no es calma, es el silencio de un pasillo vacío.

Té. Envía. Una tarjeta. Paréntesis.

Mala idea

No desaparezcas en «reescribiré todo en Kotlin + Kafka + k8s en agosto». Agosto terminará, no habrá cartas, el monolito estará muerto en una rama `rewrite`. El mercado toma lo vivo. Vivo es lo que se levanta hoy.

## 11 Si no te toman para backend

A veces el mercado backend mira a un júnior como una esclusa mira un meteoro: cortésmente, pero no abre. Kafka en la oferta, «un año de experiencia», silencio tras diez cartas. Eso no significa que tiraste seis meses. Java no fue a ningún sitio. La puerta simplemente es distinta: un **bolsillo**. Un teléfono en tu mano es la misma computadora, solo que sin sala de servidores y con botón Back.

Apps Android se han escrito en Kotlin por un tiempo, pero Java vive ahí, y Studio lo come. Ya conoces clases, `if`, y «por qué está subrayado como error». Eso basta para construir una calculadora y no morir. Si va bien: atraparás Kotlin en un par de semanas: es de la misma familia que Java, solo menos agua.

No tienes que poner Lisp en un teléfono. Los cuarenta minutos de paréntesis pueden quedarse. A la estación MODULE no le importa desde qué pantalla arreglas sensores.

Esto no es «deja backend». Es una escotilla de repuesto. Una calculadora en una tarde es más barata que otros tres meses de «ajustaré Kafka y luego definitivamente me tomarán». La gente necesita teléfonos cada día. Necesita servidores también, pero Recursos Humanos de servidores es más quisquilloso.

### 11.1 Dónde obtener Studio (y por qué la primera tarde es dolor)

El sitio: [developer.android.com/studio](https://developer.android.com/studio): oficial, para Mac, Windows y Linux. No descargues «android studio cracked» de la página catorce de búsqueda. Eso no es ahorro, es una aventura con virus. La estación ya va con cinta adhesiva; no necesita un virus.

Toma mucho instalar: Studio mismo, el SDK Android, un emulador, imágenes de sistema. Espacio en disco son gigabytes, no «un VS Code más». Veinte gigabytes es una cuenta normal, no un bug. Si el disco es cien y noventa y ocho están usados: o limpia, o un teléfono USB sin emulador. Un emulador en un disco lleno muere tímidamente, con errores android-30 que no tratan de android-30.

Mac, Windows, WSL

En Mac, Studio es nativo; Apple Silicon (M1/M2/M3) quiere una imagen de emulador **arm**, no un x86 viejo «porque la guía 2019 lo dijo». Studio normalmente sugiere él mismo. Si descargaste x86 en un chip M: o será lento por traducción, o nada. No lo heroices.

En Windows esta es una ventana **nativa**, no WSL: el emulador necesita Hyper-V o su propio motor, y dentro de Ubuntu-en-Windows a menudo se enfurruña. WSL corre tu Spring hermosamente. Un emulador de teléfono: no, no mezcles las puertas.

Linux: posible, pero drivers GPU y KVM son una guardia aparte. Si Linux es «para tenerlo» y el portátil principal es Windows: pon Studio en Windows. Un dolor es mejor que dos.

Primer lanzamiento: un asistente, un inicio Google es opcional para una calculadora (puedes saltarlo). Luego SDK Manager descargará otro pedazo de internet. Té. No dos tés y «probablemente lo rompí»: así respira una barra de progreso Android.

New Project → **Empty Views Activity** (no Compose, no entres en pánico por la palabra Jetpack aún). Lenguaje: **Java**. SDK mínimo: lo que Studio sugiera, no el más antiguo ni el más nuevo «píxeles del futuro solo». Un nombre de paquete como `com.example.calc`: lo reemplazarás después si `example` avergüenza. Para estudiar, `example` no avergüenza.

El proyecto indexa por minutos la primera vez. La franja Gradle abajo se retuerce. Una `R` roja en los primeros dos minutos a menudo es «aún no despertó», no «eres un idiota». Build → Make Project. Espera. Si tras Make `R.id` aún está rojo: Build → Clean Project, luego Make otra vez. A veces Studio simplemente no despertó. Como un sensor en MODULE.

#### 11.1.1 Emulador contra cable: dos maneras de ver un botón

Emulador: Device Manager → Create → algún Pixel sin pantalla 16K y sin alas plegables. Imagen de sistema: una estable fresca, con APIs Google, no «Android Canary de Marte». Primer arranque: té. A veces dos. Un arranque frío de emulador en un portátil débil es un pequeño pecado de la industria, no tuyo.

Si el portátil es débil, el ventilador aúlla, el emulador dibuja una presentación: **no lo heroices**. Enciende depuración USB en tu propio teléfono y corre en hierro:

1.  Settings → About phone → siete toques en Build number. Aparece «You are now a developer». Sí, siete. Eso no es un chiste 2012, aún es así.
2.  Developer options → USB debugging.
3.  Un cable que **mueve un archivo**, no «solo carga» de un cajón.
4.  Permite depuración en la pantalla del teléfono cuando pregunte. La casilla «siempre desde esta computadora»: al gusto.
5.  Arriba de Studio el dispositivo debería cambiar nombre del emulador al modelo del teléfono.

No vergonzoso. En una estación real también miran el sensor en el pasillo primero, no construyen un simulador de pasillo.

Mala idea

Un teléfono de trabajo es un mundo aparte: perfiles corporativos, «no». Para estudiar, tu propio dispositivo está bien. No pongas depuración en el teléfono de la abuela «por un minuto». La abuela no se apuntó a esta misión.

Si Studio no ve el teléfono: otro cable, otro puerto, en Windows: el driver del fabricante, modo File transfer / PTP, no Charge only. Ese es el dolor más aburrido del capítulo. Dolor aburrido se trata probando cosas, no con un manual nuevo.

#### 11.1.2 Licencias, un hipervisor, y Gradle que «aún descarga»

La primera construcción puede pasar media hora descargando internet a `~/.gradle`. No está atascada si la barra se mueve. Si no se ha movido en diez minutos: mira la red, un proxy de empresa, una VPN que corta dl.google.com. En Windows antivirus a veces pasa mucho escaneando jars en la caché Gradle. Primero comprueba sus logs y la guía oficial para una instalación Studio confiable. No desactives protección ni excluyas toda la caché «por si acaso»; en una computadora de trabajo, resuelve con el administrador.

Licencias SDK: Studio normalmente pide Accept. Si el log dice `You have not accepted the license agreements`: SDK Manager, casillas, Accept. En línea de comandos algún día encontrarás `sdkmanager --licenses`. Hoy un botón GUI basta.

Un emulador en Windows sin virtualización es una presentación o una negativa. En BIOS/UEFI enciendes VT-x / AMD-V. En un portátil casero eso a veces es «no sé qué es BIOS». Los docs Microsoft sobre Hyper-V y WSL2 ya están en la máquina si instalaste Docker Desktop: virtualización a menudo ya está encendida. Si Docker vive y el emulador no: no es necesariamente BIOS; comprueba si Hyper-V se comió todo, y qué imagen descargaste.

En Mac «el emulador no arranca» a menudo se arregla: descarga la imagen de sistema, Cold Boot Now en Device Manager, no entres en pánico en el primer `Waiting for target device`. Arranque frío es como reiniciar la estación, no como «borra todo».

#### 11.1.3 Errores que no significan «eres un idiota»

`SDK location not found`: Studio no sabe dónde está el SDK. File → Settings → Appearance & Behavior → System Settings → Android SDK (en Mac eso es Android Studio → Settings). La ruta tiene que existir. Si te mudaste a un disco nuevo: la ruta es vieja, Studio se queja. Apúntala a la nueva, no reinstales todo desde cero.

`Failed to install the following Android SDK packages`: red, licencia, o el disco se acabó. Descarga por SDK Manager. No descargues un zip «sdk-tools» de la página catorce.

`INSTALL_FAILED_INSUFFICIENT_STORAGE` en el emulador: puedes crear un AVD nuevo, más grande. Wipe Data en Device Manager reinicia el emulador existente: sus apps instaladas y sus datos se borrarán. Guarda lo que necesites primero. Teléfono: limpia la caché, eso es vida diaria, no Java.

`Duplicate class` / conflicto Gradle: añadiste una biblioteca que Studio ya trae. Para una calculadora apenas necesitas bibliotecas. Si vagaste a Firebase «por cinco minutos»: ahí está. Tíralo hasta que la calculadora cuente.

Una `R` roja tras renombrar un id en XML: Make Project. El nombre en XML y `R.id.name` tienen que coincidir letra por letra. `plus` y `Plus` son distintos. Android no perdona caso, como clases Java, solo más malo, porque el error no sale enseguida.

Invalidate Caches es el último botón, no el primero. Primero Make, Clean, «estás corriendo el módulo correcto». Invalidate es como reiniciar toda la estación: ayuda cuando nada tiene sentido ya, y a veces no ayuda.

También: corres la Run Configuration equivocada: la flecha verde está en una biblioteca, no en `app`. A la izquierda elige `app`. O el dispositivo es «No devices»: el emulador no esperó, el teléfono se cayó. Eso no es Java. Es un enchufe en la toma equivocada.

### 11.2 Una calculadora armada con lo que hay

Dos números, más y menos, luego multiplicar y dividir, la respuesta en pantalla. No un banco ni Telegram. Pero verás: un botón → tu código Java → dígitos. Como `Scanner` en consola, solo que con un dedo.

En `activity_main.xml` (pestaña Code, no solo Preview):

``` text
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:padding="24dp">

    <EditText
        android:id="@+id/a"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="first number"
        android:inputType="numberDecimal|numberSigned" />

    <EditText
        android:id="@+id/b"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="second number"
        android:inputType="numberDecimal|numberSigned" />

    <Button
        android:id="@+id/plus"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="+" />

    <Button
        android:id="@+id/minus"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="-" />

    <Button
        android:id="@+id/mul"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="×" />

    <Button
        android:id="@+id/div"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="÷" />

    <TextView
        android:id="@+id/out"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:textSize="24sp"
        android:text="?" />
</LinearLayout>
```

`LinearLayout`: cajas en columna. `orientation="vertical"`: como una lista en un pasillo. `EditText`: un campo que tocas. `inputType` pide un teclado numérico con signos y decimales, no una novela entera. El separador decimal del teclado depende de su idioma y ajustes. `TextView`: solo muestra, no tecleas ahí con un dedo.

La pestaña Preview se equivoca menos que antes, pero Code es la fuente de verdad. Si Preview es bonito y el teléfono no tiene botón: mirabas el XML equivocado.

`dp` significa píxeles independientes de densidad, para que un botón no sea microscópico en un teléfono y enorme en otro. `sp` significa píxeles independientes de escala: unidades de tamaño de texto que cuentan tanto densidad de pantalla como el ajuste de tamaño de fuente del usuario. No fijes tamaño de texto en `dp` sin razón: una persona con mala vista tiene derecho a letras grandes. `match_parent`: toma ancho/alto del padre. `wrap_content`: por contenidos. Si todo es `wrap_content` en una columna: los campos están bien. Si un `ListView` también es `wrap`, puede encogerse y decidirás que la lista «no funciona».

En `MainActivity.java`: el mismo Java, solo que la entrada no es `Scanner`, son campos en pantalla:

``` text
package com.example.calc;

import android.os.Bundle;
import android.widget.Button;
import android.widget.EditText;
import android.widget.TextView;
import androidx.appcompat.app.AppCompatActivity;

public class MainActivity extends AppCompatActivity {
    private EditText a;
    private EditText b;
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        a = findViewById(R.id.a);
        b = findViewById(R.id.b);
        TextView out = findViewById(R.id.out);
        Button plus = findViewById(R.id.plus);
        Button minus = findViewById(R.id.minus);
        Button mul = findViewById(R.id.mul);
        Button div = findViewById(R.id.div);

        plus.setOnClickListener(v -> show(out, num(a) + num(b)));
        minus.setOnClickListener(v -> show(out, num(a) - num(b)));
        mul.setOnClickListener(v -> show(out, num(a) * num(b)));
        div.setOnClickListener(v -> {
            double y = num(b);
            if (y == 0) {
                out.setText("can't");
                return;
            }
            show(out, num(a) / y);
        });
    }

    private void show(TextView out, double value) {
        out.setText(String.valueOf(value));
    }

    private double num(EditText field) {
        String s = field.getText().toString().trim();
        if (s.isEmpty()) {
            return 0;
        }
        try {
            return Double.parseDouble(s);
        } catch (NumberFormatException e) {
            return Double.NaN;
        }
    }
}
```

Reemplaza el paquete `com.example.calc` con el que Studio eligió él mismo. Flecha verde. Si `R.id` está rojo: Clean; a veces Studio simplemente no despertó.

#### 11.2.1 Campo vacío, letras, y dividir por cero: esto no es «después»

Entrada vacía: una persona abrió la app e inmediatamente tocó `+`. Sin comprobación, `parseDouble("")` lanza `NumberFormatException`, la actividad muere, Android dibuja «la app se detuvo». Así no arreglas un sensor de oxígeno en la estación: no explotas el compartimento porque alguien olvidó un dígito.

En el código arriba, vacío → `0`. Eso es un gesto de enseñanza, como en consola «cero si callan». Puedes hacer otra cosa: escribe «enter two numbers» en `out` y no calcules. Elige uno y mantente. Lo principal es **no chocar**.

`NumberFormatException`: `inputType` no es una cortina de hierro. Cosas raras aún se filtran del teclado a veces, y de pegar aún más. `parseDouble` tiene derecho a ofenderse. Atrápalo. `NaN` en la respuesta vence a un choque; aún mejor: la palabra «nope» en pantalla. `Double.NaN` en `+` infecta la suma, el usuario verá `NaN`. Puedes comprobar `Double.isNaN` y escribir «not a number». Haz eso cuando la calculadora ya sume.

En este ejercicio, `Double.parseDouble` espera un punto decimal: ingresa `1.5`, no `1,5`. No traduce una coma decimal local, aunque el teclado ofrezca una. Una app localizada necesita análisis de números consciente de locale; ese es un paso aparte.

División por cero con `double` no lanza excepción: un número finito no cero dividido por cero da `Infinity` o `-Infinity`, mientras `0.0 / 0.0` da `NaN`. La comprobación `y == 0` arriba para ambos casos. El usuario está mejor con «can't» que con un resultado sin explicación. No usamos división entera: los campos son decimales.

Despacio

Con un dedo, no con ojos.

1.  Ingresa `2` y `3`, toca `+`. Debería ser `5.0` o `5`.
2.  Limpia ambos campos, toca `+`. No debe chocar. O `0.0`, o tu mensaje.
3.  Ingresa `8` y `0`, toca `÷`. «can't», no un choque, no `Infinity`.
4.  Multiplica `1.5` y `2`. Si obtuviste `2`: cortaste la fracción a `int` en algún sitio. Vuelve a `double`.

Misión A.J1 · Java

Los botones `×` y `÷` viven. Dividir por cero: el texto «can't», la app vive. Una captura en el README del repo `android-calc`.

Misión A.J2 · Java

Un campo vacío no mata la actividad. Atrapa `NumberFormatException`. Escribe en `out` que la entrada es mala, o trata cuidadosamente vacío como cero: pero entonces **escribe en el README** qué regla. Un «vacío es cero» escondido sin palabras es una trampa para tu yo futuro.

Puedes ser explícito, sin NaN:

``` text
private Double parseOrNull(EditText field) {
    String s = field.getText().toString().trim();
    if (s.isEmpty()) {
        return null;
    }
    try {
        return Double.parseDouble(s);
    } catch (NumberFormatException e) {
        return null;
    }
}
```

En el oyente: si `null`: `out.setText("enter numbers")` y `return`. Vacío y «asdf» se comportan igual de honestamente. Cero como «el humano calla» a veces miente: `2+` vacío se volvió `2+0`. Para una calculadora de estación, muestra un error y vuelve del oyente en vez de inventar un número o chocar la app.

### 11.3 Ciclo de vida: por qué una actividad no es «solo main»

En consola había `main`. Lo llamabas: vive hasta que termina. En un teléfono la pantalla es más longeva y más quisquillosa: la persona minimizó, alguien llamó, giraron el teléfono, el sistema está bajo de memoria. Una actividad no es un proceso eterno. Es una guardia con un diario «estoy en pantalla ahora / no estoy».

Más o menos, sin disertación:

- `onCreate`: nacida. Aquí `setContentView`, aquí encuentras botones. Para cada instancia nueva, incluso cuando la pantalla se recrea.
- `onStart`: **pueden** verme ahora.
- `onResume`: estoy en primer plano, me tocan.
- `onPause`: la actividad deja el estado Resumed, por ejemplo cuando otra actividad toma el control; parte de la pantalla aún puede ser visible. No calcules sumas grandes aquí, aquí es «pausa».
- `onStop`: no soy visible (fueron a otra pantalla, apretaron Home).
- `onDestroy`: la instancia de actividad está terminando o siendo recreada, por ejemplo en rotación. Si el sistema mata todo el proceso para reclamar memoria, este callback no está garantizado.

Rotación de pantalla por defecto a menudo **mata** la actividad y la crea otra vez. Así un campo que guardaste en una variable ordinaria puede olvidar el dígito. Para una calculadora de cinco minutos eso es tolerable. Para una lista de tareas: ya insultante. Después habrá `ViewModel` y «estado sobrevive rotación». Hoy basta saber el nombre del problema: «giré el teléfono y el contador se reinició: eso no es magia: crearon una Activity nueva y llamaron `onCreate`».

Despacio

Pon un log en cada método:

``` text
Log.d("CALC", "onCreate");
```

Lo mismo en `onStart`, `onResume`, `onPause`, `onStop`. Logcat abajo de Studio, filtro `CALC`. Aprieta Home. Vuelve. Gira el teléfono. Lee la cinta. Esto no es ritual por ritual: verás que Home no es igual a «el proceso murió», y rotación a menudo es igual a «la actividad murió, una nueva nació».

Si Logcat está vacío: pestaña Logcat a la derecha, el dispositivo es el mismo que la flecha verde, nivel Debug, no Error. El paquete de la app en el filtro si hay demasiados logs: el emulador es parlanchín, como sensores de MODULE en luna llena. `Log.d` no es visible en nivel Error: miras el estante equivocado.

Oficialmente y sin nuestros chistes: la [guía de ciclo de vida](https://developer.android.com/guide/components/activities/activity-lifecycle) en los docs Android.

Rotación y muerte de una actividad no son la única trampa. El sistema puede matar el proceso cuando has estado en fondo mucho tiempo, y luego devolverte a `onCreate` con `savedInstanceState`. El sistema normalmente restaura el texto de vistas `EditText` con ids únicos él mismo. Pon tu propio estado transitorio, como el resultado calculado, en un `Bundle` en `onSaveInstanceState` y léelo en `onCreate` si `savedInstanceState != null`. Esto no sustituye guardar datos importantes a disco. Eso ya es «estado sobrevive la guardia». No requerido la primera tarde. Requerido saber que una variable de clase no es una caja fuerte.

Misión A.J3 · Java

Logs en `onCreate` / `onStart` / `onResume` / `onPause` / `onStop`. README: qué imprime si aprietas Home y vuelves, y qué si giras el teléfono. En tus propias palabras, cinco frases. No un pegado de la guía.

### 11.4 Una lista de tareas en el teléfono: un esbozo, no un tercer manual

La calculadora cuenta. Ya escribiste una lista de tareas en consola y por HTTP. En un teléfono es el mismo `ArrayList<String>`, solo que la lista se **dibuja**. No arrastres Firebase, mapas y «como Instagram» enseguida. Primero una lista que **muestra**.

Un esbozo para una o dos tardes, no para arquitectura Google:

1.  Una pantalla nueva o la misma: un `EditText` «title», un botón «add», un `ListView` o `RecyclerView`. La primera vez, `ListView` + `ArrayAdapter` es más simple. `RecyclerView` es más correcto y más malo. Si `ListView` funcionó: ya ganaste. Luego `RecyclerView`.
2.  En memoria, `ArrayList<String> tasks`. Añade un ítem, llama `adapter.notifyDataSetChanged()`. Simplemente minimizar normalmente conserva la lista. Recreación de actividad o muerte de proceso pierde ese estado salvo que lo guardes.
3.  Quieres inmortalidad: `SharedPreferences` (un montoncito clave-valor) o un archivo, como `tasks.txt`. SQLite / Room: cuando la lista vive y estás enojado con el archivo. No la primera tarde.
4.  Después puedes tocar un ítem y marcarlo hecho. Después: habla a **tu** `task-manager` por HTTP. Eso ya es «el teléfono como cliente a tu servidor». Bonito para un portafolio. Primero deja la lista vivir sin red: en el metro, el servidor MODULE no responde.

XML para el esbozo (no copies ids a ciegas si ya están tomados):

``` text
<EditText
    android:id="@+id/title"
    android:hint="task"
    android:layout_width="match_parent"
    android:layout_height="wrap_content" />

<Button
    android:id="@+id/add"
    android:text="add"
    android:layout_width="match_parent"
    android:layout_height="wrap_content" />

<ListView
    android:id="@+id/list"
    android:layout_width="match_parent"
    android:layout_height="0dp"
    android:layout_weight="1" />
```

`layout_weight` en un `LinearLayout` vertical es «toma el resto de la pantalla». Sin él la lista a veces se encoge a una franja y piensas que Android está roto. El diseño está aplastado, no Android.

En Java: un esbozo, no código sagrado:

``` text
List<String> tasks = new ArrayList<>();
ArrayAdapter<String> adapter = new ArrayAdapter<>(
        this, android.R.layout.simple_list_item_1, tasks);
list.setAdapter(adapter);
add.setOnClickListener(v -> {
    String t = title.getText().toString().trim();
    if (t.isEmpty()) {
        return;
    }
    tasks.add(t);
    adapter.notifyDataSetChanged();
    title.setText("");
});
```

No añadas una tarea vacía. Ya fijaste esa regla en el servicio del servidor. Igual aquí: el guardián no toma una nota vacía. Aquí usamos `trim()` y `TextUtils.join`: un método estar disponible en el JDK de la computadora no garantiza que exista en Android viejo. `String.strip()` requiere API 33 y `String.join()` API 26 salvo que desugaring adecuado esté configurado.

Quieres que la lista sobreviva al botón Back: un esbozo en `SharedPreferences`:

``` text
prefs.edit().putString("tasks", android.text.TextUtils.join("\n", tasks)).apply();
```

Lee al arrancar: `getString`, `split`, a la lista. Eso no es una base de datos. Es `tasks.txt` en un bolsillo. Para diez ítems basta. Para mil: Room, cuando vivas tanto. No escribas tu propio SQL «porque en backend es Postgres»: en un teléfono la vida diaria es distinta, el disco es distinto, «el proceso fue matado» es distinto.

Red a tu `task-manager`: en el emulador `localhost` es **el emulador mismo**, no tu Mac ni Docker. La gente a menudo escribe `10.0.2.2` como «la máquina anfitriona del emulador». En un teléfono real en el mismo Wi‑Fi: la IP LAN de la computadora, y el servidor tiene que escuchar en más que `localhost`. Esa es la misma trampa que `db` contra `localhost` en Compose, solo que en un bolsillo. Mientras la lista no tiene red: aún no te debes esa trampa. Cuando vayas ahí: un README, no «bueno, es local».

HTTP en claro: a Android por defecto no le gusta `http://` sin TLS. Un servidor de estudio en `http://10.0.2.2:8080` puede obtener `Cleartext HTTP traffic not permitted`. Para estudiar, `usesCleartextTraffic` o una network-security-config: sí, con una nota en el README «solo local». No llevas eso a prod. Como la contraseña de estudio `task/task`: bien en casa, no a la Tierra.

Misión A.J4 · Java

Un esbozo de lista: un campo, un botón, un `ListView`, tres tareas con un dedo. Una captura. No tiene que sobrevivir rotación y disco. En el README, honestamente: «solo memoria por ahora». La honestidad es otra vez más bonita que una casilla «casi como Todoist».

Escóndelo en GitHub

Repo `android-calc`. README: cómo abrirlo en Android Studio, qué API, una captura. Eso también es un portafolio: «no solo toqué JSON en Postman». Si llegaste a la lista: o un segundo repo `android-tasks`, o una carpeta en el mismo. No mezcles calculadora y lista en un caos sin palabras salvo que debas.

Mala idea

No arrastres Firebase, mapas y «como Instagram» enseguida. Primero una calculadora que **cuenta**. Luego una lista de tareas en el teléfono: ya la escribiste en consola.

### 11.5 Manifest, cadenas, y una segunda puerta

`AndroidManifest.xml` es el pasaporte de la app. Sin él el sistema no sabe cómo se llama la actividad y cuál arrancar. Studio lo escribe él mismo. Entras ahí cuando:

- añades una **segunda** actividad: tienes que declararla, o «activity not found»;
- necesitas internet: `<uses-permission android:name="android.permission.INTERNET" />`;
- quieres que el icono y el nombre en pantalla de inicio no sean `com.example.calc`.

No fijes el nombre de pantalla de inicio como cadena en el manifest. Ponlo en `res/values/strings.xml`:

``` text
<resources>
    <string name="app_name">MODULE calculator</string>
    <string name="hint_a">first number</string>
</resources>
```

En el XML de pantalla: `android:hint="@string/hint_a"`. Por qué: mañana una traducción, pasado una fuente grande, y no estás arrastrándote por cada diseño. Para estudiar, dos cadenas ya son un gesto adulto. Para Instagram: requerido. No somos Instagram. Dos cadenas aún valen.

Una segunda actividad es una segunda guardia. New → Activity → Empty Views Activity, nombre `AboutActivity`. Studio normalmente la escribe en el manifest él mismo. El salto:

``` text
startActivity(new Intent(this, AboutActivity.class));
```

`Intent` es una nota: «abre esta clase». Puedes poner datos extra:

``` text
Intent i = new Intent(this, AboutActivity.class);
i.putExtra("last", out.getText().toString());
startActivity(i);
```

Al otro lado: `getIntent().getStringExtra("last")`. Estos son parámetros de lanzamiento de pantalla, no HTTP ni una base de datos. No uses un Intent como almacenamiento para una lista de tareas cambiante. Usa estado de instancia guardado o un ViewModel para estado de pantalla, y un archivo o base de datos para almacenamiento durable.

Despacio

Un botón «sobre la estación» en la calculadora. Segunda pantalla: dos frases y el último número calculado. Back: la flecha del sistema, no la programas la primera tarde. Si el número en la segunda pantalla está vacío: olvidaste `putExtra` o erraste la clave. Las claves son cadenas, Java no las comprobará. Un error `last` / `Last` es un clásico, como `R.id.plus` y `Plus`.

Misión A.J5 · Java

Una segunda actividad, Intent, `putExtra` con la última respuesta de la calculadora. Una captura de ambas pantallas. Si el Back del sistema no vuelve a la calculadora: probablemente vagaste a algún launchMode raro en el manifest. Devuélvelo como Studio lo fijó.

### 11.6 Gradle: por qué la flecha verde a veces piensa media hora

Un proyecto Android no es un `javac Hello.java`. Es Gradle: un script que descarga el SDK, dependencias, recursos, pega un APK. Dos archivos que tocas:

- `build.gradle.kts` (o `.gradle`) del **módulo** `app`: `minSdk`, `targetSdk`, dependencias;
- a veces el raíz: repositorios desde donde descargar.

`minSdk` es el Android más viejo que aceptarás. Cuanto más bajo, más teléfonos de abuela, más «esta API no está». Para estudiar, deja lo que Studio sugirió. No fijes 14 «para cubrir a todos»: no los cubrirás, pero `HttpURLConnection` de pronto será de 2009.

Dependencias para una calculadora casi no se necesitan. `implementation(...)` aparece cuando vas a la red o a Room. Cada línea es una promesa de descargar internet y algún día atrapar un conflicto de versiones. Una calculadora vacía con veinte bibliotecas es una estación sin paredes pero con catálogo de repuestos.

La primera construcción descarga el mundo. La segunda es más rápida. `Build → Clean`: cuando Studio está perdiendo la cabeza, no cada vez «por si acaso». Clean cada vez es como reconstruir el reactor antes de cada comprobación de sensor.

Mac, Windows, WSL

La caché Gradle vive en la carpeta hogar: `~/.gradle` en Mac y en WSL, `C:\Users\<you>\.gradle` en Windows nativo. Android Studio es una ventana Windows nativa, no WSL: no busques la caché dentro de Ubuntu, no está ahí. El disco se acabó: más a menudo es `.gradle` que se hinchó, más emuladores en `Android/Sdk`.

### 11.7 Memoria de rotación y SharedPreferences sin misticismo

Con los ajustes usuales, rotación a menudo recrea la actividad. Los campos ordinarios de la instancia nueva empiezan frescos; un `ArrayList` sin guardar en un campo `MainActivity` se pierde. Así una lista «tres tareas con un dedo» vacía tras rotación no es un bug Android, eres tú guardando vida diaria en una criatura que el sistema tiene derecho a matar.

Una caja fuerte mínima para una pantalla. `a` y `b` son los campos `MainActivity` del ejemplo anterior, inicializados tras `setContentView`; variables locales de `onCreate` no son accesibles aquí. Un `EditText` con id único normalmente tiene su texto guardado por el sistema ya. Abajo hay un uso explícito de enseñanza de `Bundle`; puedes guardar el resultado calculado igual para demostrar tu propio estado.

``` text
@Override
protected void onSaveInstanceState(Bundle outState) {
    super.onSaveInstanceState(outState);
    outState.putString("a", a.getText().toString());
    outState.putString("b", b.getText().toString());
}
```

En `onCreate`, tras `setContentView` y asignar `a` y `b` por `findViewById`:

``` text
if (savedInstanceState != null) {
    a.setText(savedInstanceState.getString("a", ""));
    b.setText(savedInstanceState.getString("b", ""));
}
```

Un `Bundle` es una bolsa clave-valor que el sistema **puede** devolver en recreación. No una base de datos. No un archivo. Rotación y «no suficiente memoria en fondo»: sí. Reinstalaste la app: no.

Para sobrevivir a ser cerrada: `SharedPreferences`:

``` text
SharedPreferences prefs = getSharedPreferences("station", MODE_PRIVATE);
prefs.edit().putString("tasks", android.text.TextUtils.join("\n", tasks)).apply();
```

Lee: `getString("tasks", "")`, `split`, a la lista. `apply()` programa la escritura a disco asíncronamente; eso no es promesa de que escrituras grandes frecuentes nunca puedan retrasar la UI. `commit()` espera disco, raramente necesario para estudiar. No pongas contraseñas ahí «como en Spring Security». Eso es una nota en la nevera, no una caja fuerte.

ViewModel es un bolsillo que sobrevive rotación pero no sobrevive muerte de proceso. Para una lista de una tarde puedes saltarlo. Para una entrevista de júnior Android la palabra sirve saber: «estado de pantalla está en el ViewModel, disco está en el repositorio, la actividad solo dibuja». Ya oíste esto como controlador / servicio. Mismo gesto, escotilla distinta.

Misión A.J6 · Java

Calculadora: dos campos sobreviven rotación por un `Bundle`. README: qué pasa si quitas la tarea de la app de Recents y la abres otra vez (los campos **no** están requeridos a sobrevivir: eso es honesto). Luego, si quieres: una lista de tareas en SharedPreferences, para que Recents ya no la borre.

![Misma pantalla. Nuevo guardián. Una Activity puede recrearse. Estado UI guardado y datos persistentes de aplicación tienen vidas distintas.](assets/12-activity.jpg)

Misma pantalla. Nuevo guardián.
Una Activity puede recrearse. Estado UI guardado y datos persistentes de aplicación tienen vidas distintas.

### 11.8 El teléfono como cliente a tu servidor

Cuando una lista en memoria se vuelve aburrida, puedes visitar **tu** `task-manager`. Eso es bonito para un portafolio: «aquí el backend, aquí el bolsillo». Lee las trampas primero, luego escribe `HttpURLConnection`.

- Emulador: `localhost` es el emulador mismo, no el Mac ni Docker. La máquina anfitriona a menudo es `10.0.2.2`. Un teléfono real en Wi‑Fi: la IP LAN de la computadora, el servidor escucha en `0.0.0.0`, no solo `127.0.0.1`.
- HTTP sin TLS Android lo corta. Una bandera cleartext de estudio: en el README «solo local».
- No puedes hacer red desde el hilo UI: `NetworkOnMainThreadException`. O `new Thread`, o (mejor) un ejecutor. Si no, la calculadora «se congeló» en Wi‑Fi lento, y eres tú yendo a la red desde `onClick`.
- JSON: el mismo texto que curl imprimió en el mes 2. `org.json.JSONObject` está incluido. Arrastrar Jackson a un teléfono por dos campos es codicia.

Un esbozo, no un cliente sagrado:

``` text
new Thread(() -> {
    HttpURLConnection c = null;
    try {
        URL url = new URL("http://10.0.2.2:8080/health");
        c = (HttpURLConnection) url.openConnection();
        c.setConnectTimeout(3000);
        c.setReadTimeout(3000);
        int code = c.getResponseCode();
        runOnUiThread(() -> out.setText("health " + code));
    } catch (Exception e) {
        runOnUiThread(() -> out.setText(e.getMessage()));
    } finally {
        if (c != null) {
            c.disconnect();
        }
    }
}).start();
```

`runOnUiThread`: de vuelta a la pantalla: puedes tocar un `TextView` solo desde la guardia UI. Si no, un choque raro que en el emulador es «a veces». A la estación no le gustan esos «a veces».

El tiempo límite de conexión limita esperar la conexión; el tiempo límite de lectura limita esperar datos después. `finally` libera la conexión incluso en fallo. Esta pequeña demostración asume que la pantalla se queda abierta: un hilo crudo no está atado al ciclo de vida Activity y puede enviar su resultado a una pantalla vieja tras rotación. Un cliente real necesita cancelación consciente de ciclo de vida y entrega a la pantalla actual; `runOnUiThread` solo no suministra eso.

Misión A.J7 · Java

Un botón «ping»: GET `/health` de tu servidor desde el emulador **o** desde el teléfono. En el README: qué URL y por qué no `localhost`. Si el servidor no corre: un error en pantalla, no un choque. Eso es un cliente.

### 11.9 Kotlin desde el mismo botón, no desde un manual nuevo

Studio puede mezclar Java y Kotlin en un módulo. No lo hagas. Pero ver una vez cómo se ve un oyente sirve: para que «Kotlin requerido» en una oferta no suene como otro lenguaje de Marte.

``` text
plus.setOnClickListener {
    out.text = (num(a) + num(b)).toString()
}
```

El mismo `setOnClickListener`, menos letras, `text` en vez de `setText`. Ideas viejas. Sintaxis nueva. Apréndelo cuando la calculadora Java **cuente**, la lista **muestre**, rotación **no borre** los campos. Antes: tres magias, cero arreglos.

Cursos oficiales: [developer.android.com/courses](https://developer.android.com/courses): a menudo Kotlin enseguida. Puedes mirarlos como subtítulos: «ajá, ese es mi `onCreate`». No como orden de tirar Java.

### 11.10 Una entrevista desde un teléfono, si la escotilla se volvió puerta

No preguntarán Kafka. Preguntarán:

- cómo una actividad no es `main`, qué pasa en rotación;
- por qué `strings.xml`, por qué el manifest;
- por qué red no es desde el hilo UI;
- cómo `ListView` difiere de `RecyclerView`: ambos reutilizan filas; RecyclerView tiene un `ViewHolder` explícito, gestores de diseño flexibles y actualizaciones de ítem individual;
- dónde poner estado: pantalla / ViewModel / disco.

Las respuestas ya están en este capítulo más mes 1 (la lista) y mes 2 (HTTP). No aprendas «Android Architecture Components» como paquete antes de la primera pantalla. Una pantalla que abre, más un README honesto: otra vez más fuerte que un certificado.

Un APK a tu teléfono sin tienda: Build → Build APK(s). El archivo está en `app/build/outputs/apk/`. En el teléfono, permite instalaciones desde esta fuente. Eso no es publicar a Google Play. Play es una consola, una firma, tarifas, moderación. Para un júnior, «aquí un APK y aquí una captura» basta. La tienda puede esperar una oferta o terquedad.

#### 11.10.1 `RecyclerView` en dos palabras, cuando ListView ya no avergüenza

`ListView` es honesto para estudiar y también reutiliza filas por `convertView`. La respuesta corta a «por qué RecyclerView» es un `ViewHolder` explícito, diseños flexibles y actualizaciones convenientes de ítem individual. Ninguno tiene que crear mil filas a la vez. Para tres tareas la opción simple basta; después elige para el trabajo.

Es más malo de escribir: tu propio `Adapter`, tu propio `ViewHolder`, `onCreateViewHolder` / `onBindViewHolder`. Studio puede andamiarlo. No copies la primera guía 2016 con `android.support`: ese es un paquete muerto. Ahora es `androidx.recyclerview`.

Regla de escotilla: ListView vivo → luego RecyclerView. No al revés. Si no, pasarás una semana haciéndote amigo de un holder, y el botón más aún no añadirá.

#### 11.10.2 Cuando la app «se ha detenido»

Un diálogo rojo en el teléfono no es misticismo. En Logcat busca `FATAL EXCEPTION` y la primera línea de **tu** paquete, no tres pantallas de `android.view`. Luego Java ordinario: NPE, el id equivocado, red desde el hilo UI, `findViewById` devolvió null porque el diseño es distinto.

`NullPointerException` en `plus.setOnClickListener`: el botón no está en **este** XML. Miras `activity_main`, y `setContentView` trae otro diseño. O el id `plus` está en Preview, y en Code hay un error. Coincide `R.id` y XML letra por letra.

`CalledFromWrongThreadException`: tocaste un `TextView` desde `new Thread`. Devuélvelo por `runOnUiThread`. Eso no es «Android es duro». Son dos guardias: red y pantalla, y no son la misma.

Lee la pila de arriba abajo, como en Spring: la primera línea **tuya** importa más que `Handler.dispatchMessage`. Pégala en búsqueda sin el nombre de paquete `com.example.calc` si eso avergüenza. El error no cambia por eso.

### 11.11 Siguiente: los docs, no un tercer manual

Oficial y al punto:

- [developer.android.com/docs](https://developer.android.com/docs): cómo se construyen una actividad, un diseño, un ciclo de vida.
- [developer.android.com/courses](https://developer.android.com/courses): cursos Google, a menudo con Kotlin. No entres en pánico: sintaxis nueva, ideas viejas.
- Buscar en Studio: doble Shift, el nombre `findViewById`: saltarás a las fuentes. Eso no es magia, es Java.

Si backend te tomó después de todo: puedes dejar Android en paz. Si no: una calculadora en una tarde es más barata que otros tres meses de «ajustaré Kafka y luego definitivamente me tomarán». La gente necesita teléfonos cada día. Necesita servidores también, pero Recursos Humanos de servidores es más quisquilloso.

Kotlin, cuando la calculadora se vuelva aburrida: el mismo `onCreate`, los mismos ids, menos palabras alrededor. No aprendas Kotlin **en vez de** la primera pantalla. La pantalla importa más que el dialecto.

View Binding y Jetpack Compose son palabras que Studio susurra desde la puerta. Binding: para no escribir `findViewById` a mano. Compose: otra manera de dibujar una pantalla, sin XML. Ambos pueden esperar hasta que `findViewById` y XML tengan sentido para ti. Si no, aprenderás tres magias a la vez y arreglarás ninguna. A la estación le gusta un sensor por tarde.

Tema oscuro: un `Theme` en `themes.xml`, o solo un fondo oscuro en el `LinearLayout` y texto claro. Para un portafolio, una captura «claro / oscuro» se ve más adulta que una dependencia más. No instales una biblioteca de tema por dos colores.

Sabotaje del domingo

Añade un botón `×` y `÷` si de algún modo aún no están. Luego un tema más oscuro. Luego «oye, esto podría ser una calculadora de estación: vatios y oxígeno». Si te deslizas a un juego: eso es normal. Una calculadora de estación aún es más honesta que una biblioteca más.

Ley de la estación

Una escotilla de repuesto no es vergüenza. Vergüenza es un año fingiendo «un poco más de backend» y no tener una sola pantalla que abra sin ti. Una flecha verde en un teléfono cuenta. Incluso si solo calcula `2+2`.

Si en una semana la calculadora es aburrida y backend aún calla: no es vergonzoso quedarse en el teléfono más tiempo. Mismo Java. Una entrevista de júnior Android también pregunta sobre listas, ciclo de vida y «por qué chocó». Ya sabes qué decir sobre entrada vacía. Eso es más que «descargué Studio».

Cuarenta minutos de Lisp caben en esta escotilla también. Los paréntesis no compiten con XML. Tarde: XML y botones. Mañana: `ev` o un sensor de oxígeno. La estación MODULE no está celosa de un Pixel.

Una captura en el README no es vanidad. Es prueba de que **tuviste** una flecha verde, no «bueno, más o menos lanzó». Un teléfono en el escritorio, una calculadora con `2+2`, una fecha. Como curl en el mes 2. Mismo gesto, ojo de buey distinto.

Si Studio aún descarga el SDK mientras lees esto: déjalo descargar. Té. Luego Empty Views Activity, Java, dos botones. No un tercer manual. No Firebase. Dos botones. La estación MODULE también una vez empezó con un sensor que mentía, y una persona que notó.

Lista de escotilla, si olvidaste:

- Studio desde developer.android.com, no «cracked»;
- Empty Views Activity, Java;
- emulador o depuración USB;
- más, menos, multiplicar, dividir, vacío no choca;
- una captura en `android-calc`.
- una segunda puerta (`AboutActivity`): si ya no asusta;
- campos sobreviven rotación: si de verdad ya no asusta.

Siguiente, docs Google, no un tercer manual ni Firebase «por cinco minutos». La estación MODULE también una vez empezó con un sensor.

## 12 Respuestas

Inténtalo tú primero. De verdad. Si saltas directo aquí: el cerebro no obtiene nada, solo la sensación cálida de «más o menos sé esto». Abajo hay una versión que funciona, no escritura sagrada.

#### 12.0.1 Lección 0

Respuesta 0.L1

``` text
(+ 1 2 3 4 5)        ; 15
(* 2 3 4)            ; 24
(* (- 10 3) 2)       ; 14
```

Respuesta 0.J1

``` text
public class Hello {
    public static void main(String[] args) {
        System.out.println("Name: Alex");
        System.out.println("Date: 2026-08-13");
    }
}
```

En la terminal: `javac Hello.java && java Hello`.

Respuesta 0.G1

`git add -A && git commit -m "week0: hello name" && git push`. En el navegador en GitHub puedes ver los archivos en rama `main`.

Respuesta 0.L2

`(+ 2 "station")`: error de tipo: `+` come números. `(concatenate 'string "MODULE-" "1")` → `"MODULE-1"`. Diario: el error y el resultado exitoso lado a lado, para que en un mes no estés cazando por memoria.

Respuesta 0.J2

Un segundo `println` con el número de compartimentos. Sin correr `javac` otra vez la pantalla aún muestra el número viejo: la JVM corre el `.class`, no el `.java`. Tras `javac`: el nuevo. Por eso hay dos pasos.

#### 12.0.2 Lección 1

Respuesta 1.L1

``` text
(defun dock-ok (speed)
  (if (< speed 5) "soft" "too fast"))
```

Respuesta 1.L2

``` text
(defun airlock (inside outside)
  (if (= inside outside) 'open 'sealed))
```

Respuesta 1.J1

``` text
Scanner in = new Scanner(System.in);
int a = in.nextInt(), b = in.nextInt(), c = in.nextInt();
double avg = (a + b + c) / 3.0;
System.out.println(avg);
if (a < 0 || b < 0 || c < 0) System.out.println("ALARM");
```

División entera `(a+b+c)/3` tira la fracción: para un promedio usa `3.0`.

Respuesta 1.J2

``` text
int secret = 1 + (int) (Math.random() * 10);
int g = new Scanner(System.in).nextInt();
if (g == secret) System.out.println("right");
else if (g < secret) System.out.println("too low");
else System.out.println("too high");
```

Respuesta 1.L3

``` text
(defun lamp (energy)
  (cond
    ((>= energy 80) 'green)
    ((>= energy 40) 'yellow)
    (t 'red)))
; (lamp 100) GREEN, (lamp 80) GREEN, (lamp 79) YELLOW,
; (lamp 40) YELLOW, (lamp 0) RED
```

Respuesta 1.J3

``` text
while (true) {
    System.out.print("Energy 0..100: ");
    String raw = in.nextLine().trim();
    try {
        int n = Integer.parseInt(raw);
        if (n >= 0 && n <= 100) {
            System.out.println(n);
            break;
        }
    } catch (NumberFormatException e) {
        // prompt again
    }
}
```

#### 12.0.3 Lección 2

Respuesta 2.L1

``` text
(defun rooms-report (lst)
  (loop for room in lst
        for i from 1
        do (format t "~a. ~a~%" i room)))
```

Respuesta 2.L2

``` text
(defun has-reactor-p (lst)
  (not (null (member 'reactor lst))))
```

Respuesta 2.J1

Bucle `while (true)`, `String line = in.nextLine()`, `split(" ", 2)`. `add`: `tasks.add(parts[1])`. `list`: `for` numerado. `del`: `remove(Integer.parseInt(n) - 1)` con comprobación de límites. `quit`: `break`.

Respuesta 2.J2

``` text
Map<String, Integer> ages = Map.of("Ann", 20, "Bob", 15, "Cyd", 33);
ages.forEach((name, age) -> {
    if (age > 18) System.out.println(name);
});
```

`Map.of`: un mapa inmutable; basta para una impresión de enseñanza.

Respuesta 2.L3

``` text
(defun prepend-airlock (rooms)
  (cons 'airlock rooms))
; (defparameter *r* '(corridor))
; (prepend-airlock *r*) => (AIRLOCK CORRIDOR), *r* is still (CORRIDOR)
```

Respuesta 2.J3

``` text
Map<String, Integer> energy = new HashMap<>();
energy.put("reactor", 80);
energy.put("antenna", 20);
energy.put("garden", 0);
energy.forEach((room, n) -> {
    if (n < 30) System.out.println(room);
});
```

#### 12.0.4 Lección 3

Respuesta 3.L1

``` text
(defun clamp (n lo hi)
  (min hi (max lo n)))
(defun spend (energy cost) (clamp (- energy cost) 0 100))
(defun recharge (energy delta) (clamp (+ energy delta) 0 100))
(defun simulate (costs)
  (let ((e 100))
    (dolist (c costs) (setf e (spend e c)))
    e))
```

Respuesta 3.L2

``` text
(defun render-room (room) (format nil "[~a]" room))
(defun print-rooms (lst)
  (dolist (r lst) (format t "~a~%" (render-room r))))
```

Respuesta 3.J1

`done 2` → `store.complete(2)` encuentra la `Task` con `id == 2` y llama `complete()`. Imprime: id, título, la bandera hecho.

Respuesta 3.J2

Campo `private int priority` por defecto `0` en el constructor. Un setter o un parámetro `add(title, priority)`. `list` imprime `priority + " " + id + " " + title`.

Respuesta 3.L3

``` text
(defun docking-score (speed fuel angle)
  (let ((speed-part (if (< speed 5) 10 0))
        (fuel-part (if (> fuel 20) 5 0))
        (angle-part (if (< (abs angle) 10) 3 0)))
    (+ speed-part fuel-part angle-part)))
```

Respuesta 3.J3

En `TaskStore`: bucle sobre `tasks`, `t.getId() == id`, si no `null`. En `main`: `show 2` → `findById(2)`, en `null` imprime `missing`.

#### 12.0.5 Lección 4

Respuesta 4.L1

``` text
(defun max-list (lst)
  (if (null (rest lst))
      (first lst)
      (let ((m (max-list (rest lst))))
        (if (> (first lst) m) (first lst) m))))
```

Respuesta 4.L2

``` text
(defun filter-positive (lst)
  (cond
    ((null lst) nil)
    ((> (first lst) 0)
     (cons (first lst) (filter-positive (rest lst))))
    (t (filter-positive (rest lst)))))
```

Respuesta 4.J1

Al arrancar `titles = TaskFile.load(Path.of("tasks.txt"))`, reconstruye `Task` con ids nuevos en orden. Al `quit`: `titles` desde `store.all()` vía `getTitle()`, `save`. Archivo vacío / sin archivo → lista vacía.

Respuesta 4.J2

README: JDK 21, `javac`/`java` o IDEA, una tabla de comandos, un diálogo de ejemplo. Sin eso, la semana 4 no está cerrada.

Respuesta 4.L3

``` text
(defun rooms-length (lst)
  (if (null lst) 0 (+ 1 (rooms-length (rest lst)))))
(defun find-room (room lst)
  (cond
    ((null lst) nil)
    ((eq (first lst) room) lst)
    (t (find-room room (rest lst)))))
```

Respuesta 4.J3

Cuatro desastres en el README: sin `javac` → instala JDK 21 y PATH; `cannot find symbol` → import o compila cada `.java`; sin `tasks.txt` → lista vacía, no un choque; letras en vez de un número → pide otra vez.

#### 12.0.6 Lección 5

Respuesta 5.L1

``` text
(mapcar (lambda (n) (min 100 (* n 2))) '(10 60 40))
; (20 100 80)
```

Respuesta 5.L2

``` text
(defun offline-modules (alist)
  (mapcan (lambda (pair)
            (if (eq (cdr pair) 'down) (list (car pair)) nil))
          alist))
```

Respuesta 5.J1

`addIncreasesSize`; `completeMarksDone`; `completeMissing`: `assertThrows(NoSuchElementException.class, () -> store.complete(99))` o `assertFalse(store.complete(99))`, si elegiste `boolean`.

Respuesta 5.J2

Comenta temporalmente `task.setDone(true)`. Test rojo. Devuélvelo. README: `mvn test` o la flecha verde de IDEA.

Respuesta 5.L3

``` text
(defun energy-of (module alist)
  (cdr (assoc module alist)))
; (energy-of 'reactor *energy*) => 80, 'observatory => NIL
```

Respuesta 5.J3

`git checkout -b feat/tests`, commit, `git switch main`, `git merge feat/tests`. En el README tres líneas de `git log --oneline`.

#### 12.0.7 Lección 6

Respuesta 6.L1

``` text
(defun http-not-found ()
  (format nil "HTTP/1.1 404 Not Found~%Content-Type: text/plain~%~%missing"))
```

Respuesta 6.L2

``` text
(defun json-task (id title)
  (format nil "{\"id\":~a,\"title\":\"~a\"}" id title))
```

Respuesta 6.J1

``` text
@GetMapping("/tasks/{id}")
public ResponseEntity<Task> one(@PathVariable int id) {
    return tasks.stream()
        .filter(t -> t.getId() == id)
        .findFirst()
        .map(ResponseEntity::ok)
        .orElse(ResponseEntity.notFound().build());
}
```

Respuesta 6.J2

Cinco curl: health, lista vacía, POST, lista una, GET por id. JSON esperado, corto.

Respuesta 6.L3

``` text
(defun http-created (body)
  (format nil "HTTP/1.1 201 Created~%Content-Type: application/json~%~%~a" body))
; (http-created (json-task 2 "antenna"))
```

Respuesta 6.J3

`curl -i -X POST ... -d '{}'`: copia la línea `HTTP/1.1 ...` al README. Antes de la lección 7 a menudo es 500; tras atraparlo: 400. Honestamente registra lo que ves.

#### 12.0.8 Lección 7

Respuesta 7.L1

``` text
(defun create-task (title)
  (if (or (null title) (string= title ""))
      (error "title required")
      (list :title title :done nil)))

(defun try-create (title)
  (handler-case (create-task title)
    (error () 'bad-request)))
```

Respuesta 7.J1

Un controlador con `private final TaskService service` y un constructor. Anotaciones `@RestController`, `@Service`. Sin lista en el controlador.

Respuesta 7.J2

Servicio `boolean delete(int id)` / `void` + una excepción. Controlador 204 `noContent` o 404. Un test unitario del servicio sin `@SpringBootTest`.

Respuesta 7.L2

``` text
(defun blank-p (s)
  (or (null s) (string= (string-trim '(#\Space) s) "")))
(defun create-task (title)
  (if (blank-p title)
      (error "title required")
      (list :title (string-trim '(#\Space) title) :done nil)))
```

Respuesta 7.J3

`create` atrapa `IllegalArgumentException` → 400 y `{"error":"title required"}`. Dos `curl -i` en el README: `""` y `"  "`.

#### 12.0.9 Lección 8

Respuesta 8.L1

``` text
(defun log-info (fmt &rest args)
  (format t "INFO ")
  (apply #'format t fmt args)
  (terpri))
```

Respuesta 8.J1

`LoggerFactory.getLogger`. `log.info("created id={}", id)`.

Respuesta 8.J2

``` text
@GetMapping("/tasks")
public List<Task> all(@RequestParam(required = false) Boolean done) {
    if (done == null) return service.findAll();
    return service.findAll().stream()
        .filter(t -> t.isDone() == done)
        .toList();
}
```

Respuesta 8.L2

``` text
(defun log-warn (fmt &rest args)
  (format t "WARN ")
  (apply #'format t fmt args)
  (terpri))
; in try-create: success — log-info, error — log-warn and 'bad-request
```

Respuesta 8.J3

`log.warn("task not found id={}", id)` en el servicio o el controlador en 404. En el README una línea de la consola Run / `mvnw`.

#### 12.0.10 Lección 9

Respuesta 9.L1

Ver `save-tasks` / `load-tasks` en el texto del capítulo. En una sesión nueva `(load-tasks "module-tasks.lisp-data")`.

Respuesta 9.J1

Tres `INSERT`, `SELECT id, title FROM tasks;`, copia la salida al README en un bloque de código.

Respuesta 9.J2

`spring.datasource.url=jdbc:postgresql://localhost:5432/taskdb`. `JdbcTemplate.query` con un `RowMapper`. `GET /tasks` lee la BD.

Respuesta 9.J3

Contraseña equivocada: `password authentication failed`. Sin base de datos: `database "taskdb" does not exist`. Sin tabla: `relation "tasks" does not exist`. Tres citas en el README, luego un yml que funciona.

#### 12.0.11 Lección 10

Respuesta 10.L1

``` text
(defun tasks-of (pid projects)
  (cdr (assoc pid projects)))
; example: '((1 . (a b)) (2 . (c)))
```

Respuesta 10.J1

`JpaRepository<Task, Long>`, `POST` → `save`, Flyway `V1__tasks.sql` coincide con `@Table`. `ddl-auto: validate`.

Respuesta 10.J2

`GET` construye un DTO: id de proyecto, nombre, una lista de `{id,title}` sin un proyecto anidado en cada tarea.

Respuesta 10.J3

Un campo en la entidad sin columna → `Schema-validation: missing column [...]`. Sigue la cadena `Caused by` hasta el mensaje de desajuste de esquema y cita esa causa en el README. Luego `V2__...sql` con `ALTER TABLE ... ADD COLUMN`.

#### 12.0.12 Lección 11

Respuesta 11.L1

``` text
(defun apply-ops (state ops)
  (if (find 'fail ops)
      state
      (append state ops)))
```

Modelo de enseñanza: «todo o nada».

Respuesta 11.J1

Un método `@Transactional`: `projectRepository.save` luego `taskRepository.save`. Título vacío: `IllegalArgumentException` antes del segundo save o tras una comprobación. Test: el conteo de proyectos no creció.

Respuesta 11.J2

En el log, cuenta los `select`. Pon el número en el README. Si es una consulta por ítem: viste N+1.

Respuesta 11.J3

`JOIN FETCH` o una consulta DTO. En el log uno (o dos: conteo + datos) `select` con un `join`, no un rocío de `where project_id=?` idénticos. Dos números: antes / después.

#### 12.0.13 Lección 12

Respuesta 12.L1

``` text
(save-tasks "t.dat" '((1 . "airlock")))
; new SBCL session:
(equal (load-tasks "t.dat") '((1 . "airlock")))
; T, otherwise (error "station lost the log")
```

Respuesta 12.J1

Cuatro tests: crear devuelve un id; get de desconocido: vacío/404; actualizar cambia el título; borrar luego get está vacío.

Respuesta 12.J2

README: versión Postgres, `flyway`, `mvn test`, curl CRUD, la limitación H2 si hay una.

#### 12.0.14 Lección 13

Respuesta 13.L1

Solo modelo de enseñanza: `sxhash` no es protección de contraseña. Cuentas reales necesitan un hash de contraseña dedicado con sal, como en la lección Java.

``` text
(defparameter *users* (make-hash-table :test 'equal))
(defun register (email password)
  (when (gethash email *users*) (error "exists"))
  (setf (gethash email *users*) (sxhash password))
  t)
(defun login (email password)
  (eql (gethash email *users*) (sxhash password)))
```

Respuesta 13.J1

`Task.userId` desde `Authentication`. Repositorio `findByUserId`. Security: autenticado para `/tasks/**`.

Respuesta 13.J2

Servicio: si `!java.util.Objects.equals(task.getUserId(), current)` → 404 (escondiendo el hecho) o 403. Un test con dos usuarios.

Respuesta 13.J3

Sin `Authorization`: 401. Id ajeno: 404 o 403 (como elegiste en 13.J2). El tuyo: 200 y un cuerpo. Tres curl en el README.

#### 12.0.15 Lección 14

Respuesta 14.L1

Escaneo: `(loop for (u . tid) in pairs if (eql u user) collect tid)`. Índice: `gethash user table`. Para 10000 eso ya es notable en el REPL si lo giras miles de veces.

Respuesta 14.J1

`V2__idx_tasks_user.sql`: `CREATE INDEX ...`. Controlador `Page<Task>` + `Pageable`.

Respuesta 14.J2

Dos bloques `EXPLAIN ANALYZE` en el README: Seq Scan contra Index Scan (depende de volumen; en tres filas el optimizador puede saltarse el índice: vierte miles de filas).

Respuesta 14.J3

`page=0&size=5&sort=id,asc` y `page=1&size=5&sort=id,asc`, contra los mismos datos sin cambiar. Ids en `content` no deberían solaparse. Si lo hacen, comprueba el orden único estable, cambios concurrentes de datos, y si Pageable llegó al repositorio.

#### 12.0.16 Lección 15

Respuesta 15.L1

``` text
(defun balanced-p (s)
  (let ((st nil))
    (loop for ch across s do
      (cond
        ((char= ch #\() (push #\) st))
        ((char= ch #\[) (push #\] st))
        ((member ch '(#\) #\]) :test #'char=)
         (unless (and st (char= ch (pop st)))
           (return-from balanced-p nil)))))
    (null st)))
```

Respuesta 15.J1

``` text
record UserId(long value) {}
// a record already gives equals/hashCode.
// If you write your own class — Objects.equals / Objects.hash(value).
```

Respuesta 15.J2

Invertir: dos índices `i,j`. Frecuencia: `HashMap<Character,Integer>`. Paréntesis: `ArrayDeque<Character>` como pila.

Respuesta 15.J3

Una clase sin equals: `get(new UserId(1))` → `null` tras `put(new UserId(1), ...)`. `record UserId(long v)`: lo encuentra. Dos `println` en el README.

#### 12.0.17 Lección 16

Respuesta 16.L1

En vez de `*energy*`: `(defun tick (energy cost) ...)`. La cadena de llamadas pasa el valor nuevo. La global no se lee.

Respuesta 16.J1

Dos `Thread`, 100000 `inc` cada uno. Imprime `n`. Luego `synchronized void inc()`. Compara.

Respuesta 16.J2

No código: un archivo `core-answers.md` o tu voz. La lista del texto de la lección 16.

Respuesta 16.J3

`AtomicInteger n = new AtomicInteger();` en `inc`: `n.incrementAndGet()`. Tres corridas: el agujero / 200000 / 200000.

#### 12.0.18 Lecciones 17–20

Respuesta 17.L1

``` text
(defstruct centry value expire)
(defun cget (h key)
  (let ((e (gethash key h)))
    (when (and e (< (get-universal-time) (centry-expire e)))
      (centry-value e))))
(defun cset (h key value ttl)
  (setf (gethash key h)
        (make-centry :value value
                     :expire (+ (get-universal-time) ttl))))
```

Respuesta 17.J1

`@Cacheable` / un `RedisTemplate` artesanal. La clave incluye el usuario autenticado y `done` efectivo, página, tamaño, y campos/direcciones de orden ordenados; un filtro `done` ausente es distinto de `false`. Tras commits de crear / actualizar / borrar, invalida cada variante de lista afectada. Para este ejercicio, limpia toda la caché nombrada de lista de tareas, no toda la base de datos Redis. `convertAndSend` no expulsa entradas. `@CacheEvict(allEntries = true)` limpia su caché nombrada cuando se invoca por el proxy de caché; arregla ejecución tras commit explícitamente, como en lección 18. README: resultados distintos de página/filtro y reproducir viejo cuando la invalidación se omite.

Respuesta 17.J2

TTL 1–2 s, la clave se vuelve vieja, una ráfaga de GET. En el log varios SELECT idénticos: estampida. README: el número y cómo lo lanzaste (`xargs -P` o dos ventanas).

Respuesta 18.L1

`enqueue` vía `append` o una cola. `drain`: `dolist` mientras la cola no está vacía, `format t`.

Respuesta 18.J1

Publica una carga `TaskCreatedEvent` con `ApplicationEventPublisher.publishEvent(...)` dentro del método público de servicio `@Transactional`. Manéjalo con `@TransactionalEventListener` y regístralo. El oyente por defecto necesita una transacción activa; corre síncronamente tras un commit exitoso salvo que ejecución asíncrona se configure explícitamente.

Respuesta 18.J2

`ArrayBlockingQueue<>(4)`, productor `put` 8 veces, consumidor `take`. Log «waiting on put» / «took». Sin Spring.

Respuesta 19.L1

``` text
(defparameter *log* (make-array 0 :adjustable t :fill-pointer 0))
(defun produce (x) (vector-push-extend x *log*))
(defun consume (offset)
  (when (< offset (length *log*)) (aref *log* offset)))
```

Respuesta 19.J1

O `KafkaTemplate.send("task-events", json)`, o un honesto `docs/kafka.md`.

Respuesta 19.J2

Una tabla: POST de tareas mientras el correo está muerto: HTTP 201 contra el diario alcanzando. Cinco líneas en tus propias palabras, no Wikipedia.

Respuesta 20.J1

Compose: servicios `db`, `app`, `depends_on`, un healthcheck Postgres. App: `SPRING_DATASOURCE_URL=jdbc:postgresql://db:5432/taskdb`.

Respuesta 20.J2

``` text
on: [push]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with: { distribution: temurin, java-version: 21 }
      - run: mvn -B test
```

Respuesta 20.J3

Desde el anfitrión, curl → `localhost:8080`. La JVM en el contenedor `app` → anfitrión `db`, no `localhost`. `localhost` dentro de un contenedor es el contenedor mismo.

#### 12.0.19 Lecciones 21–26

Respuesta 21.J1

Comprueba: un directorio nuevo, solo README. Cronómetro. Si te atascas: un agujero en el README, no en «obviedad».

Respuesta 21.J2

Plantilla: «REST para tareas personales. Java 21, Spring Boot, PostgreSQL, JWT. Registro, CRUD, paginación. Enlace: github.com/…/task-manager».

Respuesta 21.J3

Una página: nombre, contacto, stack en una línea, dos proyectos con enlaces. Cursos al fondo. Lisp bajo «también esto». Cuarenta segundos en voz alta.

Respuesta 22.J1

3 minutos: problema → qué demostrar (API, BD, auth) → una elección técnica de la que estás orgulloso → qué reescribirías.

Respuesta 22.L1

``` text
(defun ev (form)
  (if (numberp form)
      form
      (let ((op (first form))
            (args (mapcar #'ev (rest form))))
        (cond
          ((eq op '+) (apply #'+ args))
          ((eq op '-) (apply #'- args))
          (t (error "unknown ~a" op))))))
```

Respuesta 22.J2

Malo: «Spring mismo, CRUD, quería Kafka». Bueno: problema → mis propias tareas/JWT → una caché con invalidación → qué falta (Kafka en prod) → compose. Solo lo que está en git.

Respuesta 23.J1

«Vi vacante N. Construí CRUD con PostgreSQL y tests (enlace). No envié Kafka en prod; cola/eventos viven en el monolito. Feliz de hablar».

Respuesta 23.J2

En voz alta: «no lo envié en prod, aquí diario contra HTTP; Redis: TTL e invalidación, rompí viejo; no recorté microservicios por la transacción». Sin disculpa por existir.

Respuesta 24.J1

Una tarjeta = pregunta + respuesta + un enlace a un archivo de proyecto (`TaskService.java:40`).

Respuesta 24.J2

Tres tarjetas antes de la entrevista: 401 contra 403; un índice; la transacción que crea un proyecto+tarea. En tus propias palabras, no Wikipedia.

Respuesta 25.J1

Anagrama: ordena el arreglo de caracteres o frecuencias. Fusionar: dos índices. Correos: normaliza `+` y puntos en la parte local según el enunciado del problema.

Respuesta 25.L1

``` text
(defun anagram-p (a b)
  (string= (sort (copy-seq a) #'char<)
           (sort (copy-seq b) #'char<)))
```

Código vivo importa más que el ideal: compila, hay ejemplos, puedes decir la complejidad.

#### 12.0.20 Capítulo «cómo se construye una computadora»

Respuesta 0b.1

Mac / WSL:

``` text
mkdir module-cabin
cd module-cabin
echo "station MODULE" > note.txt
pwd
ls
cat note.txt
```

La segunda línea en `note.txt` es exactamente lo que `pwd` imprimió (por ejemplo `/Users/you/dev/module-cabin` o `/home/you/module-cabin`). PowerShell: `New-Item`, `Get-Location`, `Get-Content`. Si la ruta está «mal»: creaste la carpeta desde otro sitio que donde estabas parado. Esa es la respuesta.

Respuesta 0b.2

Despensa: el archivo `Hello.java` (y tras `javac`: `Hello.class`). Mostrador: bytecode y variables del proceso `java` corriendo. Cocinero: la CPU ejecutando instrucciones JVM. El icono Run solo pide al chef (el SO) arrancar esa receta.

Respuesta 0b.3

Los bytes son los mismos. Lo que se rompió es el contrato de cómo leerlos. En UTF-8, `é` usa dos bytes; Windows-1252 lee esos bytes como dos caracteres aparte, así `café` puede aparecer como `cafÃ©`. Reabre los bytes originales como UTF-8 y `café` vuelve. No guardes el mojibake como texto nuevo: eso puede cambiar los bytes mismos.

#### 12.0.21 Diario de estación MODULE

Respuesta S.L1

``` text
(defun ticks (n)
  (loop repeat n do (tick))
  *energy*)
```

Recursión: `(defun ticks (n) (if (<= n 0) *energy* (progn (tick) (ticks (- n 1)))))`. `clamp-energy` ya está en `tick`: no irás bajo cero.

Respuesta S.L2

``` text
(defun exits-report ()
  (dolist (pair *doors*)
    (format t "~a -> ~a~%" (car pair) (cdr pair))))
```

Respuesta S.L3

``` text
(defun drop (item)
  (if (member item *pocket*)
      (progn
        (setf *pocket* (remove item *pocket*))
        (setf (cdr (assoc *here* *at*))
              (cons item (stuff-here)))
        (format t "dropped ~a~%" item))
      (format t "not in pocket: ~a~%" item)))
```

Comprueba: recógelo en el reactor, `walk` al pasillo, `drop`, vuelve: el reactor está vacío.

Respuesta S.L4

``` text
(defparameter *lamp* 'dead)
(defun whack ()
  (cond
    ((not (eq *here* 'galley)) 'wrong-room)
    ((not (member 'wrench *pocket*)) 'need-wrench)
    (t (setf *lamp* 'ok) 'fixed)))
```

En el pasillo `look`: si `*lamp*` es `'ok`: una línea distinta sobre el balasto. Si no, un comentario honesto: es un accesorio.

Respuesta S.L5

``` text
(defun save ()
  (save-world "module-save.lisp-data"))
(defun load-game ()
  (if (probe-file "module-save.lisp-data")
      (load-world "module-save.lisp-data")
      'no-save))
```

`(load-game)` lee tu guardado. `load` se queda el cargador de archivos de Common Lisp; el comando de texto `load` puede despachar a `load-game`.

`probe-file`: «está el frasco en el estante». Tras encintar la fuga, `*fixed*` debe estar en la plist, o la carga olvidará la cinta adhesiva.

Respuesta S.L6

Una fila de una tabla manual, empezando desde `airlock`: airlock 0, corridor 1, galley 2, reactor 2, cupola 3. Una solución de tabla completa necesita una fila para cada posible `*here*`; usa `nil` para un destino inalcanzable. O atraviesa desde `*here*` con un conjunto visitado y un conteo de pasos. El camino no necesita ser más corto. `airlock` → `cupola` es 3 escotillas por el pasillo y la cocina, no 1.

Respuesta S.L7

``` text
(defun coffee ()
  (cond
    ((not (eq *here* 'galley)) 'wrong-room)
    ((< *energy* 4)
     (format t "steam. energy ~a~%" *energy*)
     'steam)
    (t
     (setf *energy* (- *energy* 4))
     (if (member 'mug *pocket*)
         (format t "into Щ's mug. energy ~a~%" *energy*)
         (format t "on the floor. energy ~a~%" *energy*))
     'sludge)))
```

#### 12.0.22 Laboratorio Java

Respuesta J.L1

Primero el hoyo: `nextInt` + `nextLine` → paréntesis vacíos. Luego:

``` text
int energy = Integer.parseInt(in.nextLine().trim());
String cmd = in.nextLine();
```

Comentario: `nextInt` deja el `end of line` en stdin, y el siguiente `nextLine` se lo comerá.

Respuesta J.L2

`split(" ")`, longitud 3, `parseInt` en un `try`. `energy`/`oxygen` 0..100, `temp` −20..40. No un número: un mensaje, `continue`. El proceso no muere.

Respuesta J.L3

`Files.exists`: sin archivo → por defecto y la línea `no station.txt, using defaults`. Cada línea obtiene su propio `try` alrededor de `parseInt`, una rota: `System.err`, las demás claves viven. No un `catch (Exception e)` alrededor de toda la carga.

Respuesta J.L4

``` text
return "{\"energy\":" + e + ",\"oxygen\":" + o + ",\"temp\":" + t + "}";
```

Validador verde. Un nombre de sala con una `quote` y sin escape: rojo. README: Jackson escapa cadenas y anidamiento para que no armes JSON por concatenación.

Respuesta J.L5

`HttpClient.send` GET `https://httpbin.org/get`: estado y `body.substring(0, Math.min(200, body.length()))`. Segunda URL `/status/404`: imprime 404, eso no es un cliente roto. Tercera: `catch`, el nombre de clase de excepción + `getMessage()`.

Respuesta J.L6

Tres archivos, estado solo en `Station`.

``` text
javac Station.java StationFile.java StationDash.java
java StationDash
```

README: esos comandos + un diálogo de `status` / `set energy 55` / `save` / `quit`.

Respuesta 26.J1

Dos semanas en un calendario: fechas de correos, un hueco de pitch, un hueco para tres problemas. Visible al ojo, no «en tu cabeza».

Respuesta 26.L1

En el día del rechazo: cualquier estudio de estación, incluso `(ev '(+ 1 2))`. Los paréntesis no conocen Recursos Humanos.

#### 12.0.23 Android

Respuesta A.J1

Oyentes en `mul` y `div`. Si el divisor es 0: `out.setText("can't")`, no `Infinity` ni un choque.

Respuesta A.J2

Vacío: `trim().isEmpty()` antes de analizar. Atrapa `NumberFormatException`. README: vacío significa cero **o** la etiqueta «enter numbers».

Respuesta A.J3

`Log.d` en `onCreate`/`onStart`/`onResume`/`onPause`/`onStop`. Home: pause+stop, vuelta start+resume. Girar: a menudo destroy+un onCreate nuevo.

Respuesta A.J4

`ArrayList` + `ArrayAdapter` + `ListView`. Tres tareas tamaño dedo. README: «mientras está en memoria». Una captura.

Respuesta A.J5

`AboutActivity`, `Intent` + `putExtra("last", ...)`. Al otro lado `getStringExtra`. El Back del sistema sin magia tuya.

Respuesta A.J6

`onSaveInstanceState` / léelo en `onCreate` para dos campos. Recents matando el proceso: campos pueden desaparecer, eso está en el README. La lista: `SharedPreferences` opcional.

Respuesta A.J7

No el hilo UI, GET health, URL `10.0.2.2` desde el emulador. Un error en pantalla, no un choque. README: por qué no localhost.

#### 12.0.24 Macros, CLOS, la imagen viva

Respuesta M.L1

`macroexpand-1` en `(module-when test a b)` da `if` con `(progn a b)`. Sin `progn`, `if` tiene una forma por rama: `b` se pierde o se vuelve el «else».

Respuesta M.L2

`with-energy`: `gensym` para el coste, compara con `*energy*`, si demasiado bajo `'too-low` sin `decf`. Si alcanza: `decf`, luego el cuerpo. Dos corridas: 10 contra 15 y 20 contra 15.

Respuesta M.L3

`twice-wrong` sustituye el argumento dos veces: dos `tick`. `twice-right`: `let` + `gensym`, un efecto lateral. Mira `macroexpand-1` de ambos, no «sí, se ven iguales».

Respuesta C.L1

`defclass module`, `make-instance`, `setf` vía el accesor, `module-status`: una línea con el nombre y la energía.

Respuesta C.L2

`antenna` hereda de `module`. Su propio `defmethod module-status`. `(mapcar #'module-status (list reactor dish))`: dos líneas distintas.

Respuesta C.L3

`:around` + `call-next-method`, cuando energía es 0 añade ` ALARM`. Un envoltorio para todos, no dos `if` idénticos.

Respuesta C.L4

Clase `station`, una ranura que es lista de módulos, `station-report` = `mapcar #'module-status`. Dos clases distintas en la lista.

Respuesta C.L5

`(defclass comm-antenna (module powered radio) ())`, `typep` en los tres: `t`. Ranuras de ambos lados son legibles. En Java no hay dos clases padre con ranuras, solo un `extends`.

Respuesta C.L6

`sb-mop:finalize-inheritance`, luego `sb-mop:class-precedence-list`, antes y después de intercambiar el orden en `defclass`. Nombres en la CPL se mueven. Eso no es un bug, es una palanca.

Respuesta I.L1

Sin `(quit)`: `defmethod` viejo, una llamada, `defmethod` nuevo, una llamada en la misma instancia. Datos los mismos, cadena de estado distinta. Si solo un `make-instance` nuevo ayudó: mataste la imagen.

## 13 Apéndices

### 13.1 A. Una semana en una servilleta

- **Lun–Jue:** 40 min Lisp (estación MODULE) + 120 min Java (mira un poco, luego hasta que corra).
- **Vie:** Lisp + termina lo que se desarmó.
- **Sáb:** dos o tres horas solo en el proyecto.
- **Dom:** un paseo, o un sabotaje pequeño. No un tercer capítulo.

SICP: cuando te preguntaste tú. Microservicios: tras un programa normal. GitHub: desde la lección 0.

Si la tarde fue comida: no «alcanza tres capítulos». Un pedazo de Lisp **o** un pedazo de Java, y un commit. La servilleta no es un juez.

### 13.2 B. Una chuleta para el pasillo antes de la entrevista

Léela en voz alta, no con ojos. Los ojos mienten: «sí, sé esto». La boca comprueba.

**Java:** `==` y `equals`, cadenas, listas y «esto es rápido / no», `ArrayList` contra `LinkedList`, `HashMap`, genéricos sin fanatismo, comprobada/no comprobada, `try-with-resources`, objetos en tu propio `Task`, `final`. `int` contra `Integer` en una frase. Por qué no puedes cambiar una cadena desde dentro.

**Spring:** una caja de dependencias, un bean, un controlador delgado, un servicio, qué revierte `@Transactional`, el controlador no camina al repositorio él mismo. De dónde viene el objeto en el constructor si nunca escribiste `new`.

**HTTP y SQL:** GET puedes repetir, POST dos veces: cuidado. 401 no es 403, 400 no es 500. Claves, un índice, una transacción, JOIN contra dos consultas. `EXPLAIN`, al menos la idea.

**Hierro:** cómo arranca la app, adónde van logs, por qué Docker, cómo una imagen no es un contenedor, por qué dentro de compose el anfitrión de base de datos es `db`, no `localhost`.

Si la pregunta «qué es una transacción» sale como «bueno, es cuando» y luego silencio: vuelve a la lección 11, no leas sobre Kafka.

### 13.3 C. Qué más leer, si aún no estás aburrido

- Conrad Barski, **Land of Lisp**: orcos, juegos, el mismo Common Lisp. Si quieres otro universo en esos mismos cuarenta minutos.
- Una referencia Java, no tres cursos a la vez. Horstmann o lo que sea, mientras sea **una**.
- Spring Guides: una por tema de semana, no «todas las guías el fin de semana».
- Postgres en tu propia tabla `tasks`. Los docs postgresql.org, sección SQL. Aburrido, útil.
- Aditya Bhargava, **Grokking Algorithms**: dibujos, conciencia limpia.
- SICP: en puntos, cuando tú mismo preguntaste sobre recursión o «datos como código».
- Material oficial de aprendizaje Java: <https://dev.java/learn/> . El más viejo <https://docs.oracle.com/javase/tutorial/> apunta a JDK 8; básicos útiles, pero comprueba funciones modernas contra documentación Java 21.

No leas cinco libros en paralelo. Lee uno, escribe código. Un libro sin código es una serie de TV.

### 13.4 D. El compañero de cuarto IA

Permitido: «por qué no compila», «qué es este muro de texto en el error», «compara mis dos versiones», «explica esta línea como si fuera una persona que acaba de aprender paréntesis».

No permitido: «escribe un task-manager desde cero» y pasar ajeno como portafolio. Preguntarán sobre una línea que nunca tocaste. Será insultante y justo.

Zona gris: «esboza un esqueleto de test, yo rellenaré los asserts». Permitido si los rellenas. No permitido si el esqueleto ya tiene toda la lógica y solo renombraste variables.

Ley de la estación

La regla del compañero: tras una pista deberías poder **cerrar el chat** y repetir el paso con tus manos. Si no puedes: eso no era un compañero, era un genio, y debes una deuda que saldrá en una sala con pizarra.

### 13.5 E. Sobre copiar

Código del manual: a tus repos de estudio, por favor. Respuestas de misiones no son un producto comercial sin tu propio trabajo. La estación MODULE ya va con cinta adhesiva; saltemos las demandas.

Código ajeno de GitHub en un portafolio sin nota: una mentira. Un fork firmado «cambié esto aquí»: bien. La diferencia es una frase en el README.

### 13.6 F. Mac, Windows, WSL: una chuleta de comandos

Desde aquí, «como el libro» = Mac o Ubuntu dentro de WSL2. Windows nativo es la columna derecha, cuando de verdad debes.

| **Para qué**       | **Mac / WSL (Ubuntu)**          | **Windows sin WSL**                     |
|--------------------|---------------------------------|---------------------------------------------|
| Paquetes           | `brew` / `sudo apt`             | Instaladores, `winget`, Chocolatey            |
| SBCL               | `brew/apt install sbcl`         | sbcl.org → Windows                          |
| JDK 21             | `openjdk@21` / `openjdk-21-jdk` | Adoptium MSI, PATH                          |
| Git                | `brew/apt install git`          | git-scm.com                                 |
| Postgres           | `brew/apt` + servicio            | Instalador desde postgresql.org               |
| Maven wrapper      | `./mvnw …`                      | `mvnw.cmd …`                                |
| Salto de línea en curl | barra invertida `\`                   | cmd: `^`; mejor PowerShell en una línea     |
| Salir SBCL         | `(quit)` o Ctrl+D              | `(quit)`                                    |
| Docker             | Docker Desktop / motor         | Docker Desktop + WSL2                       |
| Proyecto en IDEA    | abre la carpeta                 | o `\\wsl$\Ubuntu\home\…`                   |
| Dónde estoy         | `pwd`                           | `cd` sin argumentos en cmd; `pwd` en Git Bash |
| Listar archivos         | `ls -la`                        | `dir` / `Get-ChildItem`                     |
| Copiar un archivo        | `cp a b`                        | `copy a b`                                  |
| permisos mvnw   | `chmod +x mvnw`                 | no necesario: `mvnw.cmd`                      |

Una regla que ahorra un mes de vida: en Windows **WSL2 inmediatamente**, copia comandos Java del manual a Ubuntu. IntelliJ puede quedarse «con ventana» y abrir una carpeta dentro de WSL. Postgres y Docker: mejor desde un lado de la pared también: o todo en WSL, o todo nativo. Dos capitanes, recuerda.

Si `localhost` desde WSL no puede ver una base de datos instalada por MSI en Windows: eso no eres tú siendo tonto. Son dos mundos. Instala Postgres en Ubuntu (`apt`) y vive en paz.

PATH se rompió: cierra cada ventana de terminal. No una. Todas. Abre una nueva. Si eso no ayudó: reinicia. Esto no es chamanismo, es una caché de entorno que se aferra a una ruta muerta como tesoro.

### 13.7 G. Si de verdad estás atascado

Orden, no pánico:

1.  Lee el **primer** error entero. No una captura de la mitad superior.
2.  Comprueba la carpeta: `pwd` / `ls`. ¿Está el archivo ahí?
3.  Comprueba que llamaste el programa correcto: `which java`, `java -version`.
4.  Un ejemplo mínimo: una función, no todo el servidor.
5.  Luego el compañero IA o una búsqueda. Pon el error en la consulta, no «mi spring no funciona».

Atascado tres días en Hibernate: eso es la profesión, no una señal para irte. Atascado tres días instalando un JDK: vuelve al taller, no saltes al mes 3.

### 13.8 H. Qué cuenta como «terminé el libro»

No la última página. Esto:

- en GitHub puedes ver el camino desde Hello a un servidor con base de datos;
- el README levanta el proyecto en máquina ajena (o en tu segundo SO);
- honestamente dices lo que no hiciste;
- vas a entrevistas en vez de acumular capítulos.

Una oferta no es un botón. Las páginas tras el mes 6 tratan de cartas y rechazo, no un framework más. Si quieres un framework más en vez de una carta: eso es miedo, no estudio. Miedo comprensible. La carta aún tiene que ir.

## 14 Glosario de estación

No Wikipedia. Wikipedia explica como si ya supieras las treinta palabras vecinas. Aquí: como un mecánico en el pasillo: un chiste para no dormirte, y una explicación que puedes **usar**.

Conserva los nombres que usan las herramientas. Llamar `null` «nada» puede ayudar una vez, en tu cabeza. En código y en entrevistas aún es `null`.

Hojea aquí cuando lo necesites. Memorizar desde el lunes es una mala misión.

### 14.1 REPL

Read-Eval-Print Loop: lee, calcula, imprime, espera otra vez. Un loro con calculadora.

En práctica: la ventana negra de SBCL con una estrella `*`. Tecleas una forma, aprietas Enter, ves la respuesta. No «corre el proyecto». Una conversación. Si no lo tocaste con tus manos: leíste sobre Lisp, no hiciste Lisp.

### 14.2 JDK

Java Development Kit. La caja que guarda la estufa **y** el traductor.

`java` corre lo ya cocinado. `javac` compila la fuente. Sin un JDK a veces solo tienes `java` (JRE / algún runtime): puedes correr cosas ajenas, no puedes construir las tuyas. Este libro quiere 21. No «lo que la tienda de apps tenía».

### 14.3 JVM

Java Virtual Machine. La estufa en la que corre el bytecode. No tu SO, otra capa: «fingiremos ser la misma máquina en Mac, Windows y un servidor».

Por eso un `.class` no es «un programa Windows». Por eso OutOfMemory trata de la memoria de **esta** estufa, no siempre del disco. Por eso «es una cosa en IDEA, otra en la terminal» a menudo significa: dos JVM, distintas.

### 14.4 class

Un plano de una cosa. No la cosa misma.

`class Task` dice: una tarea tendrá un id, un título, una bandera. `new Task(...)`: ya un aparato en memoria. El archivo normalmente se nombra por el plano: `Task.java`. A Java le encanta eso. A la estación también le gustan etiquetas en las cajas.

### 14.5 method

Un verbo en una cosa. «Lo que puede hacer».

`complete()` en una tarea, `add(...)` en el almacén. `main` es un método especial: la JVM entra aquí, como la escotilla principal. Una función en Lisp es un pariente en espíritu, solo que sin el papeleo `public static`.

### 14.6 HTTP

El lenguaje de cartas entre un navegador (o tu `curl`) y un servidor. No «todo internet». Internet es un pasillo. HTTP es el formulario: método, ruta, cabeceras, cuerpo.

GET: «muéstrame». POST: «acepta esta cosa nueva». 200: ok. 404: no hay tal puerta. 500: hay un incendio en su cocina. Hasta que aprendas el formulario, Spring parecerá magia de botón.

### 14.7 JSON

Texto fingiendo ser datos: `{"energy": 80, "room": "reactor"}`. Llaves: objeto, corchetes: lista. Comillas en claves son obligatorias, a diferencia de tu humor.

Esto no es una base de datos. Es un sobre. La base de datos vive en su sitio, JSON viaja por HTTP. Rompe una coma: «su máquina» dirá «no pude masticar eso», y tendrá razón.

### 14.8 Git

No GitHub. Git es un diario de carpetas en tu disco: qué cambió, cuándo, por qué. GitHub es un casillero en internet donde ese diario también se pone.

Sin Git tienes «versión final» y «final2_for_real». Las estaciones no vuelan así. `git status`: mira tus pies. Haz eso más a menudo que `git commit`.

### 14.9 commit

Una instantánea: «la carpeta se veía así, aquí un mensaje sobre por qué». No guardar un archivo. El editor guarda el archivo. Un commit es una marca a la que puedes volver.

Escribe el mensaje para un humano en seis meses. `week4: save tasks` vence a `asdf`. Un commit no tiene que ser bonito. Tiene que existir.

### 14.10 SQL

El lenguaje para hablar a tablas. `SELECT`: dame filas. `INSERT`: pon esto. `UPDATE` / `DELETE`: como suenan, solo que sin «bueno, casi todas».

Esto no es Java. Es un dialecto de almacén aparte. Spring lo esconde hasta que lo esconde mal: entonces abres una consola Postgres igual y escribes `SELECT` a mano. Mejor saber cómo antes de ese día.

### 14.11 JOIN

Pega filas de dos tablas por una clave. Tareas más nombres de personas, compartimentos más sensores.

Sin JOIN un principiante hace dos consultas y las pega en su cabeza. Con JOIN la base de datos las pega, para eso está. Olvida la condición de unión: obtienes un producto cartesiano: cada tarea con cada persona, una fiesta, luego el espacio en disco llora.

### 14.12 index

Un índice para una columna. «Dónde están todas las tareas del usuario 42» sin leer toda la tabla con una linterna.

Un índice toma espacio y ralentiza escrituras un poco: tienes que actualizar la tabla **y** el índice. En tres filas no lo necesitas. En tres millones: muchísimo. `EXPLAIN` mostrará si lo usan. Adivinar por vibraciones: no.

### 14.13 transaction

«Todo o nada». Drena energía del reactor **y** enciende la antena. Si el segundo cae: el primero no debe quedarse medio hecho.

`@Transactional` en un servicio: «este trabajo es una papilla». No magia de velocidad. Magia de honestidad. Dos botones Save sin transacción: una manera de obtener una estación que no existe en la naturaleza: dinero tomado, boleto no emitido.

### 14.14 bean

Un objeto que Spring gestiona: lo creó, lo entregó a otros en un constructor, a menudo uno para todos.

No un grano de café. No el chiste del café, aunque todos lo hacen, incluido yo. Si escribiste `new` en un servicio tú mismo: eso no es un bean, eres tú. El contenedor entonces se encoge de hombros.

### 14.15 controller

Una puerta delgada desde la calle. HTTP llega aquí. Más lejos: no aquí.

El controlador traduce una carta a una llamada de servicio y de vuelta a JSON. Si hay SQL en el controlador: la estación te mira. Si la regla de negocio «sin nombre vacío» vive solo en el controlador: alguien llamará al servicio alrededor, y el nombre estará vacío.

### 14.16 service

Las reglas de la estación. Podemos atracar, hay suficiente energía, la tarea es duplicada.

El sentido va aquí. La transacción va aquí. Tests sin web viven aquí. Si no hay servicio y todo está en el controlador: no tienes arquitectura, tienes un `main` grande con anotaciones.

### 14.17 repository

La puerta a la base de datos. «Pon una tarea», «dame una tarea por id». No «decide si el usuario puede».

Un repositorio JPA a menudo se ve como una interfaz sin cuerpo: Spring escribe la implementación. Eso es cómodo hasta que es demasiado cómodo: entonces escribes la consulta tú y recuerdas SQL sin vergüenza.

### 14.18 Docker

Una manera de decir: «corre esta misma cocina en tu sitio, no solo en el mío». No una máquina virtual con Windows dentro (aunque eso vive cerca). Una caja con un proceso y sus jars.

«Funciona en mi máquina» se cura no con un meme sino con un Dockerfile y `compose`. La primera vez dolerá. La segunda: menos. En Windows ve directo a WSL2, o el dolor es eterno.

### 14.19 image

Una instantánea de la cocina: qué jars poner, qué receta correr. Un archivo (casi) que puedes descargar.

Una imagen no corre. Se sienta. `postgres:16`: imagen de base de datos ajena. Tu imagen app: «JDK + mi jar + cómo arrancar». Fija versiones de imagen. `latest` es una sorpresa de las 3 a.m.

### 14.20 container

Una imagen corriendo. Papilla en la estufa desde esa instantánea.

Para un contenedor: su proceso para, pero su capa escribible se queda. Quítalo y reemplázalo: datos guardados solo en esa capa pueden desaparecer. Datos que te importan van en un volumen. Dos contenedores desde una imagen: dos papillas, no una.

### 14.21 cache

Una chuleta junto al mostrador: «ya calculamos esto recientemente». Rápida. Miente si olvidas tirarla.

Una caché sin invalidación es un sensor mostrando el aire de ayer. `@Cacheable` es bonito. `delete` al actualizar es obligatorio. Si no, la demo: «lo cambié, el sitio no». El sitio es honesto. La chuleta es vieja.

### 14.22 queue

Una cola de trabajo: pones un mensaje, alguien lo toma después. No «hazlo ahora en esta misma petición».

La carta «tarea creada» puede esperar. El usuario ya obtuvo 200. Otro cocinero manejará la carta. Si ese cocinero murió: la carta debe **quedarse**, no disolverse. Si no, la cola es teatro.

### 14.23 Kafka

Una cola que también es un diario: mensajes se recuerdan, puedes releerlos desde un sitio.

No la primera herramienta de un júnior. No prueba de adultez. En un currículum sin código propio: un trapo rojo. En este libro aparece tarde y por una razón: «muchos eventos, no queremos perderlos». Si el trabajo cabe en un monolito: vive sin Kafka, la estación sobrevivirá.

### 14.24 stack trace

Una sábana de «quién llamó a quién cuando cayó». Lee **de abajo arriba** o de arriba abajo: lo que ayude, pero **tu primera línea comprensible** importa más que las tripas de Spring.

Esto no es un cifrado. Es un mapa de pasillos en el momento de un incendio. El número de línea es un regalo. Si no hay uno, miras la construcción equivocada. No temas la longitud. Teme un `catch` vacío.

### 14.25 null

«No hay caja». No cero. No una cadena vacía. Sin caja.

En Java `null` muerde: `NullPointerException`: pediste un método de una ausencia. En Lisp el pariente en espíritu es `nil`, pero con temperamento distinto. En una entrevista «qué es null» no es un chiste. Di: una referencia a ninguna parte. Luego di cómo evitas traerlo al servicio sin necesidad.

### 14.26 exception

Una manera de gritar «eso no puedes hacerlo» en vez de mentir callado.

`throw`: el grito. `try/catch`: lo oíste. Atrapa el concreto. Un `catch` vacío: encintar la sirena. Comprobada en Java (`IOException`): un compilador soplón: admite que el disco a veces está contra ti. Molesto. Útil.

### 14.27 recursive

Una función se llama a sí misma en un pedazo **más pequeño**. Limpias el pasillo: este compartimento, luego el resto.

Sin parada (lista `null`, `n == 0`): `Control stack exhausted` / `StackOverflowError`. No misticismo. Muñecas rusas sin última muñeca. Recursión no es «para gente inteligente». Recursión es para listas y árboles hasta que haga clic. Luego puedes `loop`.

### 14.28 cons

Pega una cabeza y una cola. El constructor principal de listas en Lisp. `(cons 'airlock '(corridor))` → `(AIRLOCK CORRIDOR)`.

Parece un error en manuales del abuelo. No es un error. Una lista es una cadena de cons. Entiende cons: entiende por qué `rest` es barato y «añadir al final» de la manera obvia no.

### 14.29 symbol

Una etiqueta. Un nombre. En Lisp `'reactor` no es la cadena `"reactor"`. Cadenas comparan de una manera, etiquetas de otra.

Un símbolo es una palabra del lenguaje. Puede nombrar una variable o una función, o etiquetar un compartimento. El apóstrofo significa «no evalúes, ponlo tal cual». `reactor` pelado en una expresión busca una variable; una no enlazada causa error. `(reactor)` llama una función. Misma etiqueta, trabajos distintos.

### 14.30 t

Sí. Verdad. «En todos los demás casos» en `cond`.

No el número 1. No la cadena `"true"`. En Lisp solo `t`. No escribes `truth` en el código. Tampoco tienes que escribir `true`: eso es del lenguaje vecino. Aquí es `t`.

### 14.31 nil

No. La lista vacía. «Nada». Un actor, dos papeles, y todos están bien con eso.

`(if nil ...)` no entrará. `(rest '())` da `nil`. Falsedad y vacío se encontraron en la esclusa y no discutieron. Java no puede eso: ahí `false`, `null` y una `List` vacía son tres ciudadanos distintos.

### 14.32 Maven

El constructor de proyectos Java: dependencias, tests, empaquetado. El archivo ritual `pom.xml`.

`./mvnw test`: «instala lo escrito, corre los tests». El wrapper (`mvnw`) va en el repo para que un vecino tenga la misma versión Maven. No hace falta «descargar Maven aparte y configurarlo como sacerdote». En Windows sin WSL: `mvnw.cmd`.

### 14.33 Flyway

Migraciones de base de datos: archivos `V1__tasks.sql`, `V2__idx.sql`. Una historia del esquema, no «ajustado a mano en prod».

El orden importa. Una vez aplicado: no edites el archivo viejo como si nadie vio. Vieron. La base de datos vio. Un archivo nuevo: un número nuevo. Es aburrido y salva estaciones.

### 14.34 JPA

El contrato «clase ↔ tabla». Campos: columnas. `save`: casi INSERT/UPDATE.

Hibernate a menudo está bajo el capó. `@Entity`: «esto es una fila de tabla, no solo un POJO en vacío». Cómodo hasta que llega N+1. Entonces recuerdas que hay SQL bajo la manta, y eso está bien, no es trampa.

### 14.35 equals

«¿Es esta la misma tarea en sentido?», no «¿es esta la misma caja en memoria?»

`==` para objetos en Java: «la misma dirección en el mostrador». `equals`: «los contamos iguales». Para cadenas casi siempre `equals`. Olvida: un bug en la entrevista y en prod. Un record a menudo da `equals` él mismo. Tu propia clase: escríbelo, o vive con el dolor.

### 14.36 thread

Un hilo de ejecución. Varios cocineros en un programa.

Por defecto tu `main` es un hilo. Un servidor web: muchos: por petición. Dos hilos destrozan un contador sin `synchronized` / una cola adecuada: una carrera. No empieces con «paralelismo para el currículum». Empieza cuando un cocinero no puede seguir el ritmo, y mide.

### 14.37 port

Una puerta en la máquina. Un número. 443: https, 8080: el servidor de enseñanza, 5432: Postgres.

Dos procesos no comparten una puerta: «port already in use». Significa el servidor viejo vive o Slack la tomó. `localhost:8080`: esta máquina, esta puerta. No «un sitio en la nube». Una puerta.

### 14.38 localhost

Tú mismo. `127.0.0.1`. La cocina, no la calle.

Un navegador en `localhost` no va «a internet», toca en un proceso en esta misma caja. En WSL a veces «Windows localhost» y «Ubuntu localhost» son dos cocinas con un agujero entre ellas. Si la base de datos «no es visible», comprueba **de quién** es la puerta.

### 14.39 API

Un contrato: cómo llamar al programa de otro. A menudo HTTP+JSON, no siempre.

«Hay una API» significa: puedes hacerlo por carta, no solo por ratón. Tu controlador Spring **es** una API. httpbin ajeno: también. Docs API: qué puertas, qué cartas, qué respuestas. Sin ellos eres un arqueólogo.

### 14.40 REST

Un estilo de API HTTP: recursos, verbos, estados. `/tasks/3`: tarea 3. GET: leer. PUT/PATCH: cambiar.

No una religión. No «microservicios requeridos». En ofertas la palabra significa: «puedes hacer CRUD sin inventar tu propio Skype». Si el argumento «es esto REST real» dura una hora: ve a escribir un GET que funcione.

### 14.41 bytecode

Lo que `javac` mastica `.java` a. Un archivo `.class`. No código máquina de tu CPU, un dialecto JVM.

Por eso un programa Java corre en SO distintos: la estufa se ve distinta fuera, dentro el bytecode es el mismo. No necesitas mirar bytecode cada día. Sí necesitas saber que el botón verde lo produce.

### 14.42 annotation

Una etiqueta sobre código: `@Override`, `@RestController`, `@Test`. El compilador o el framework lee la etiqueta y se comporta distinto.

Esto no es un comentario. La gente miente en comentarios. Una herramienta come la anotación. Un `@Transactional` extra en un método `private` es una etiqueta que **no funcionará**, como una señal «suelo mojado» en un suelo seco. Lee dónde la pegas.

### 14.43 DTO

Data Transfer Object. Una caja de «aquí lo que damos a la calle», no necesariamente toda la entidad desde la base de datos.

Para que JSON no filtre un campo `passwordHash`. Para que no arrastres una asociación perezosa y atrapes un incendio perezoso. Una palabra aburrida. Un hábito adulto. Al principio puedes devolver la entidad: luego te quemas, y el glosario de pronto se siente como casa.

### 14.44 IDE

Un editor que también compila, depura, sugiere. IntelliJ es el nuestro. VS Code también, solo instala los plugins Java.

No un compilador. No Git. No un sustituto de una cabeza. El botón Run dentro llama el mismo `javac`/`java`, solo que sin tu `pwd`. Una vez a la semana corre desde la terminal, para que recuerdes.

### 14.45 PATH

La lista de carpetas donde el sistema busca programas cuando tecleas `javac` sin ruta completa.

«Command not found» a menudo significa: el frasco está ahí, no está en el PATH del pasillo. Instalaste un JDK: fija PATH o cierra y reabre la terminal. En WSL y en Mac esto es dolor ordinario del primer día, no una sentencia.

### 14.46 stdin / stdout

Entrada y salida estándar. Teclado y pantalla por defecto.

`Scanner(System.in)` lee stdin. `System.out.println` escribe stdout. Puedes cambiar a un archivo: `java Energy < input.txt`. Errores a menudo van aparte: stderr. Así «la salida desapareció» a veces significa: miras el flujo equivocado.

### 14.47 hash

Una huella de datos. Misma entrada bajo la misma función hash: misma huella. Entradas distintas pueden compartir una huella: eso es una colisión. Un hash es una pista, no prueba de igualdad.

`HashMap` busca por la huella de la clave, así que la clave debe igualar bien (`equals` + `hashCode`). Contraseñas reales necesitan un esquema dedicado adaptativo de hash de contraseña con sal, como el BCrypt enseñado en el curso; un hash genérico no basta. `sxhash` en Lisp de enseñanza es un juguete, no una caja fuerte.

### 14.48 N+1

Primero una consulta «dame la lista», luego una consulta **por** ítem. Cien tareas: ciento un viajes a la base de datos.

En tres filas no lo ves. En prod sí. Curado por JOIN / `join fetch` / no tocar asociaciones en un bucle. Si el log SQL se ve como una ametralladora: viste N+1. Felicidades. Ahora tiene nombre.

### 14.49 garbage collector

El recolector de basura. La JVM (y SBCL también) tira frascos a los que nadie apunta ya.

No haces `free` de cada objeto. Eso no significa «memoria es infinita». Una fuga en Java es guardar una lista de referencias a todo lo que alguna vez viste. GC es honesto: no toca lo que aún puedes alcanzar.

### 14.50 endpoint

Una puerta API: método + ruta. `GET /tasks`. `POST /tasks`.

No «todo el servidor». Una manija. En Postman / curl tiras de un endpoint. En un controlador un método a menudo = un endpoint. Si la manija hace cinco trabajos distintos según el humor de un parámetro: eso no es una puerta, es un ático.

### 14.51 entity

Un objeto que **vive en la base de datos**. Una fila de tabla como clase.

No cada clase es una entidad. `Task` con `@Entity`: sí. `EnergyReport`, que armaste desde tres tablas solo para devolver JSON: más un DTO. Mézclalos: obtendrás un `save` raro y JSON raro.

### 14.52 primary key

La clave principal de una fila. Normalmente `id`. Única. JOIN va por ella, «dame tarea 3» va por ella.

No el título de tarea: títulos se repiten. No «el número en la lista en pantalla»: la lista miente tras un orden. Un id real. La estación no ha discutido esto en sesenta años.

### 14.53 foreign key

Un puntero a la clave primaria ajena. En una tarea: `project_id`. «Esta fila trata de ese proyecto».

La base de datos puede vigilar que el proyecto existe. Eso es una restricción, no un capricho. Sin ella obtienes tareas de proyectos fantasma. Con ella: un error al insertar, y eso es un regalo.

### 14.54 log

Un diario de proceso: líneas durante su vida. No `print` para ti en `main`, sino niveles adecuados: info, warn, error.

Logs se leen cuando ya duele. Escribe para que tu yo futuro entienda **qué id** y **qué querías**. No escribas contraseñas. No escribas datos personales «para depurar». La estación registra energía, no la correspondencia de la tripulación.

### 14.55 pom.xml

El pasaporte del proyecto Maven. Coordenadas, versión Java, dependencias, plugins.

XML es malo sobre espacios en tu alma; en hecho solo es verboso. No copies `pom` ajeno entero «por si acaso». Cada dependencia es código ajeno en tu estación. A veces necesario. A veces un circo transitivo.

### 14.56 Spring

Un marco donde cuelgas web, beans, acceso a base de datos. Boot: «el marco ya tiene baterías, aprieta Run».

No un lenguaje. No un reemplazo Java. Una capa de comodidad y sorpresas. Hasta que puedas armar una clase, una lista y un archivo sin Spring: demasiado pronto. Cuando puedes: Spring ahorra semanas. Cuando no puedes: ahorra comprensión.

### 14.57 constructor

Una declaración especial que inicializa una instancia nueva en `new`, con el mismo nombre que la clase. No es un método ordinario. Para una clase ordinaria sin constructor declarado, Java suministra un constructor por defecto sin argumentos, siempre que la superclase tenga un constructor sin argumentos accesible. Campos primero obtienen por defecto como cero o `null`; inicializadores explícitos de campo luego corren también.

Chiste de estación: el constructor es el único momento en que puedes honestamente decir «no naces sin id». Tras eso setters empiezan a mentir.

### 14.58 static

«Pertenece al plano, no a un aparato». `main` es static porque la JVM aún no hizo `new` de tu clase, y aún tiene que entrar.

Abusa `static` en todo: tienes globales con estrellas otra vez, solo que sin estrellas. A veces lo necesitas. A menudo es pereza.

### 14.59 package

Un pasillo de nombres. `com.module.tasks`. Para que dos clases `Task` no peleen. Primera línea del archivo. La carpeta en disco debe coincidir, o Java se ofende como un almacenero.

No una religión de «cómo hacen las empresas grandes». Solo no pongas cien clases en la raíz sin señal.

### 14.60 import

«Toma el plano de ese pasillo». No copiar-pegar código. No «descargar de internet». Sin import: escribe el nombre completo, como una dirección con código postal.

Una estrella `import java.util.*` funciona. Luego en el IDE no puedes ver de dónde vino `List`. Para estudiar, imports explícitos son mejores.

### 14.61 boolean

Sí/no. `true` / `false`. No `t` ni `nil`. No 1 y 0, aunque otros lenguajes mienten que es lo mismo.

`if (energy)` en Java no volará si `energy` es un `int`. El almacenero quiere una pregunta explícita. A veces molesto. Menos a menudo mentiroso.

### 14.62 String

Texto. Un objeto, no «un arreglo de letras que sueldas tú», aunque dentro es casi eso.

Pegar con `+` es cómodo y a veces vergonzoso por velocidad. Para un tablero basta. `equals` para comparación, ya dijimos eso. Comillas solo dobles: `'a'` en Java es un carácter, no una cadena.

### 14.63 int

Un entero en una caja de tamaño fijo. División `7 / 2` da `3`. La fracción salió por la esclusa sin sirena.

Para un promedio escribe `3.0` o `double`. Para dinero en el trabajo: no `double`, pero eso no es el primer mes, gracias a Dios.

### 14.64 array / list

Un arreglo: una caja de N ranuras, N decidido al nacer. `ArrayList`: una caja que puede añadir más.

Índices desde cero. Gente desde uno. El traductor eres tú. `IndexOutOfBounds` es un regalo: no hay ranura, no «el elemento es null».

### 14.65 404 / 500

404: sin puerta. 500: hay una puerta, incendio detrás.

Mezclarlos es vergonzoso en una entrevista y en logs. A veces mientes 404 a un cliente en vez de 403, para no anunciar que el secreto existe. Eso es política, no romance HTTP.

### 14.66 cookie / session / JWT

Maneras de recordar quién eres entre cartas. HTTP mismo es olvidadizo, como una CPU sin RAM.

Cookie: una nota en el navegador. Sesión: una nota en el servidor más un número. JWT: una nota que el servidor firmó y te entregó para llevar. Para el glosario: **no un inicio de sesión en cada clic**. Detalles: cuando llegues a Spring Security. No antes, por favor.

### 14.67 curl

Un navegador de terminal sin dibujos. `curl URL`: envía GET, imprime el cuerpo.

Banderas después: `-i` cabeceras, `-X POST`, `-d` cuerpo. Si puedes curl, puedes comprobar una API sin Postman. Postman es más bonito. curl aparece en un servidor sin ratón.

### 14.68 WSL

Windows Subsystem for Linux. Ubuntu a menudo vive **dentro** de Windows. No un segundo Windows en una ventana ni «instala Linux en cambio». Una terminal Linux y archivos al lado, con un agujero al exterior.

Este libro en Windows vive aquí: `sbcl`, `javac`, `./mvnw`: en WSL, no en CMD. El disco Windows sobresale como `/mnt/c/`. Puedes. Permisos de archivo ahí son payasos. Pon código de estudio en el directorio hogar Ubuntu, `~/dev/...`. Si «lo veo en Explorer, no en WSL»: miras **dos** cocinas. PATH también es dos: el en PowerShell no alimenta la estación.

### 14.69 SDK

Software Development Kit. Una caja para **construir** software para una plataforma: compilador, bibliotecas, docs, a veces un emulador.

El JDK es un SDK para Java. El Android SDK: para el teléfono. Un runtime (`java` sin `javac`) es una estufa sin soldador: puedes correr ajeno, no puedes cocinar el tuyo. Un IDE no es un SDK. Un IDE es un taller que **llama** al SDK. En una oferta «experiencia con SDK» a menudo significa: instalaste la caja y construiste algo, no solo abriste un editor.

### 14.70 JAR

Java ARchive. Casi un zip: `.class`, recursos, un manifiesto. Extensión `.jar`.

`java -jar app.jar`: corre lo cocinado como programa. Maven `package` pone ese archivo en `target/`. Lo que va al servidor es un jar, no una carpeta de `.java`. Puedes descomprimir un jar como zip para mirar. Parchear `.class` con editor hex es circo. Parcheas la fuente, luego `package` otra vez.

### 14.71 classpath

La lista de sitios donde la JVM busca clases y jars **cuando el programa ya corre**.

`ClassNotFoundException` a menudo significa: el archivo está en disco, no está en el pasillo classpath. En el IDE el botón verde construye el classpath él mismo. En la terminal `java -cp "lib/*:classes" Main`: eso eres tú. Con el Exec Maven Plugin configurado, Maven añade dependencias a esa lista, así `./mvnw compile exec:java -Dexec.mainClass=Main` y un `java` «pelado» se comportan distinto. Hasta que eso haga clic, la frase «funciona en IDEA» visitará una vez a la semana, como una fuga en el reactor.

### 14.72 new

El operador «haz un aparato desde el plano». `new Task()`: un objeto en memoria, eres el dueño.

Cerca: bean. Spring crea el servicio **él mismo** y lo entrega al constructor. Si en el controlador escribiste `new TaskService()`: eso no es un bean, es una segunda estación paralela en tu bolsillo. Tests mienten, la transacción es la equivocada, la base de datos es otra. Regla: `new` para tus propios datos (`Task`, `ArrayList`, DTO). Para un servicio y un repositorio: el contenedor. Esa es toda la diferencia bean contra `new`, no una filosofía de granos de café.

### 14.73 migration

Un script «el esquema de base de datos se volvió distinto». Un archivo con un número. Flyway o Liquibase lo aplican **una vez** y lo recuerdan en una tabla de contabilidad.

Esto no es `UPDATE` a mano en prod. Prod ya masticó V3, y ajustaste V1: localmente «servirá», para el equipo es infierno. Un archivo nuevo: un número nuevo. Reversión a menudo es otra migración que arregla, no una máquina del tiempo. Una réplica lee la misma historia. Si no, los nodos derivan, y eso ya no es un chiste de cinta adhesiva.

### 14.74 replica

Una copia de una base de datos (o un servicio): para que puedas leer desde varios mostradores y no morir solo.

Normalmente escribes al primario / líder. A veces lees desde una réplica. Chiste de física: la copia se retrasa un segundo, y `GET` «no ve» la fila que acabas de guardar. Eso es retraso de replicación, no un bug en tu `save`. En la estación de enseñanza un Postgres: no necesitas una réplica. En una entrevista la palabra significa «una copia», no «un segundo Docker para el currículum».

### 14.75 offset

Un marcador en un diario Kafka: «leí hasta aquí». Un número. No un id de tarea ni un número de fila en SQL.

El consumidor mueve el offset cuando ha procesado. Muévelo temprano: perdiste el mensaje para ti. No lo muevas: tras un reinicio lo comerás otra vez. Por eso «al menos una vez» e idempotencia vienen en par. Hasta que haya Kafka: imagina un marcador en el diario de estación: página 47, no «en algún sitio sobre cinta adhesiva».

### 14.76 consumer group

Varios comedores Kafka que comparten **un** diario para que un mensaje dentro del grupo lo coma **uno**.

Dos grupos: dos lecturas independientes: tanto el tablero como facturación pueden comer el mismo evento. Dos comedores **en un** grupo: dividen particiones, no el trabajo. El nombre de grupo es parte del contrato: cambia la cadena: offsets distintos, «como si no hubieras leído nada». Depurar empieza con «¿qué grupo?», no reiniciando el broker en pánico.

### 14.77 CI

Continuous Integration. Un robot corre tests en cada push o PR, no «está verde en mi portátil».

GitHub Actions, GitLab CI, Jenkins: cocinas distintas, una idea: un clon fresco, `./mvnw test`, una marca o una cruz. CI rojo, el tuyo verde: la cocina de **alguien** miente. A menudo: un archivo no en git, una versión JDK distinta, un test que mira el reloj. Curado no por el botón «Run again». Curado por el log del robot. CD (entrega/despliegue) es el vecino: también **envíalo**. Primero aprende para que el robot pueda decir «tests fallaron».

### 14.78 linter

Un programa que regaña sobre estilo y errores tontos **antes** de una corrida.

No un compilador. El compilador dice «esto no es Java». El linter dice «esto es Java, pero `==` en cadenas, y una variable cuelga». Checkstyle, SpotBugs, ESLint en el mundo vecino. Reglas viven en el repo, no en «está amarillo en mi IDE». Apaga todo el linter: cinta adhesiva en la sirena. Una regla es tonta: apaga **esa**. Un formateador (espacios, saltos de línea) es un pariente, no un enemigo. Peleas «tabs contra espacios» se curan con un archivo en el repo, no un chat hasta la mañana.

### 14.79 PR

Pull Request. En GitLab más a menudo Merge Request. Una petición: «toma mi rama en la compartida».

No un commit. Un PR puede tener un montón de commits. Hay un diff, una descripción, un bot CI, comentarios de gente. Un PR pequeño es más fácil de mirar. Un PR de tres mil líneas «hice todo»: nadie lo lee, fusionan por fatiga, luego cazan el incendio. Para estudiar: un PR a ti mismo también enseña escribir «qué y por qué», no solo código. Revisión: un humano mira el diff. No un juicio. No «encuentra diez detalles».

### 14.80 rebase

Acuesta tus commits sobre un `main` fresco, como si empezaras hoy.

La historia se vuelve una línea recta. `merge` hace un nudo: «dos líneas se encontraron aquí». Rebase miente elegantemente. No rebases una rama que otra gente ya trae: reescribirás historia bajo sus pies. Tu propia rama de estudio antes de un PR: puedes. Si tienes miedo: `merge`. La estación no te suspenderá por faltar zen. `git rebase -i` en la semana uno es una manera de romper la guardia y aprender `reflog` antes de lo que querías.

### 14.81 conflict

Dos cambios en **un** sitio. Git no sabe qué línea es sagrada.

Marcadores `<<<<<<<`, `=======`, `>>>>>>>` no son un archivo arruinado, son un formulario. Quita el formulario, conserva el sentido, `git add`. Un conflicto no es «Git se rompió». Un conflicto son dos mecánicos girando una válvula. Curado leyendo **ambos** pedazos, no el botón «toma todo izquierda». Después: construye y corre tests. Si no, fusionarás una estación que no compila, pero la historia está «limpia».

### 14.82 8080

El puerto servidor web de enseñanza. No 80: eso a menudo está tomado y quiere derechos admin. No 443: eso es https en prod.

`localhost:8080`: el navegador toca en **esta** máquina, **esta** puerta. «Connection refused»: sin proceso tras la puerta. «Already in use»: hay un proceso, un segundo no cabe. Mata el viejo o cambia el puerto. 8081 en guía ajena no es un número sagrado, es otra puerta cuando 8080 está tomado. localhost: ver arriba: la cocina, no órbita.

### 14.83 CORS

Cross-Origin Resource Sharing. El navegador no dejará que un sitio desde una dirección traiga una API desde otra hasta que el servidor diga «puedes».

Esto es protección del **usuario en el navegador**, no un cifrado ni «el backend se rompió». `curl` no obedece CORS: curl no es un navegador. Así «200 en curl, rojo en el frente» a menudo es CORS. Hasta que haya un frente aparte en otro puerto, no tienes que arreglarlo. Cuando lo haya: una cabecera en el **servidor**. Una extensión «apaga seguridad del navegador» no es una profesión, es cinta adhesiva en la sirena.

### 14.84 lazy

«No lo toques aún». En JPA una asociación se carga cuando tocas el campo, no en el primer `SELECT`.

Cómodo mientras la sesión de base de datos vive. Sesión cerrada, tocaste `task.getProject()`: `LazyInitializationException`. Clásico de estación. Curado no por «pon EAGER en todo» (hola, N+1 y un JOIN de media pantalla de ancho). Curado: trae lo que necesitas mientras el repositorio aún está en una transacción; o un DTO; o una traída explícita. Pereza no es un programador perezoso. Es **cuándo** ir a la base de datos.

### 14.85 eager

«Tráelo ahora». La asociación se carga con la entidad.

En una tarea con un proyecto: bien. En una lista de cien tareas, cada una con comentarios, comentarios con autores: un árbol de SQL. Eager como cinta adhesiva en cada tubería: sostiene hasta que no puedes respirar. Para muchos `@ManyToOne` el por defecto es eager, y ya pagas sin ver la cuenta. Mira el log SQL. Una ametralladora: el fenómeno tiene nombres: N+1, lazy, eager. Clave primaria y clave foránea no tienen nada que ver: la asociación **existe**. El argumento es solo **cuándo** traerla.

### 14.86 NULL

En SQL: «no hay valor». No cero. No una cadena vacía. Una bestia aparte.

`WHERE energy = NULL` **no** encontrará filas con energía vacía. Necesitas `IS NULL`. Comparación con NULL da UNKNOWN, no true: así `AND`/`OR` flotan distinto que en Java. En Java `null` es «no hay referencia». Letras parecidas, ritual distinto. `Integer energy` puede ser `null` (la caja está vacía). `int energy` no puede ser `null`. Un campo `int` o elemento de arreglo por defecto cero. Un `int` local debe asignarse antes de uso, o el compilador se queja. Tratar un cero por defecto como «el sensor mostró cero» ya puede ser una mentira. JDBC: `wasNull()`, o cero y NULL se pegan en una papilla. Apaga el reactor con un cero, pensando que lo apagaste con una ausencia: eso es una trama Щ.

### 14.87 schema

Un plano de tablas: columnas, tipos, clave primaria, clave foránea, restricciones.

Datos: filas. Esquema: las reglas de los estantes. Una migración cambia el esquema. `SELECT` sin esquema es arqueología. En Postgres la palabra también es un espacio de nombres dentro de la base de datos (`public`). En el mes uno: «cómo se construyen las tablas», no tres sentidos de los docs. Dibuja las tablas en papel. El papel miente menos que «hay una entidad ahí».

### 14.88 environment variable

Una variable de entorno. Una etiqueta en la puerta del **proceso**: `DATABASE_URL`, `JAVA_HOME`.

No un campo de clase. No una global con estrellas. El SO (o Docker, o CI) pone una cadena, el programa la lee. Contraseñas en `application.properties` en git: un mal chiste. Contraseñas en env: adulto ordinario. `echo $PATH`: ya miraste env. «Funciona en el vecino»: compara env, no solo código. El código es el mismo. Las puertas son distintas.

### 14.89 working directory

La carpeta **desde la cual** se cuentan rutas relativas. `station.txt` sin ruta: «donde el proceso se levantó».

No la carpeta fuente. No la raíz del repo, salvo que la elegiste. `pwd` en la terminal. Working directory en IDEA. WSL contra Windows Explorer. Tres «aquí» distintos. Un guardado «desapareció»: casi siempre esto. Imprime la ruta absoluta una vez. Luego discute con configuración, no con fantasmas.

### 14.90 branch

Una rama. Una línea paralela de commits. `main`: la compartida. `week4-save`: tu caja de arena.

`git switch` no copia la carpeta por magia: reordena archivos bajo esa línea. Cosas sin commit pueden viajar contigo o estorbar. Una rama es barata. Temerla es como temer una segunda taza. Temer papilla sin commit en dos ramas a la vez: sano. `origin` es el casillero de otro (a menudo GitHub), no un sinónimo sagrado de una rama.

### 14.91 0.0.0.0

«Escucha en todas las interfaces de esta máquina», no solo en localhost.

Un servidor en `127.0.0.1` es visible a sí mismo. En `0.0.0.0:8080`: también desde un teléfono en el mismo Wi‑Fi, si el cortafuegos lo deja. Un principiante abre «en todo» y piensa que eso es internet. Eso es una cocina con ventana a la escalera, no órbita. Para estudiar, localhost basta. `0.0.0.0`: cuando de verdad lo necesitas desde otra caja.

### 14.92 override

`@Override`: «estoy reemplazando el método de un ancestro», no un método nuevo con nombre parecido.

Sin la anotación un error en el nombre da un método **nuevo**, y el que pensaste que sobrescribías se queda viejo. El compilador calla. La anotación se queja. Pégala siempre. Eso es una sirena en un error en `equals` / `hashCode` / `toString`, no burocracia. Overload es el vecino: mismo nombre, argumentos **distintos**. Mezclar overload y override en una entrevista es un clásico, como `==` en cadenas.

### 14.93 interface

Un contrato: «puedes hacer estos métodos», sin historia de **cómo**.

`List` es una interfaz. `ArrayList` es una implementación, `LinkedList` otra. En el tipo de la variable escribe `List` salvo que tengas razón para pegarte. A Spring le encantan interfaces de repositorio: el contenedor deslizará un cuerpo. En el mes uno una interfaz es un enchufe, no «arquitectura hexagonal». Entendido el enchufe: el hexágono puede esperar.

### 14.94 401 / 403

401: no te presentaste (o el boleto no fue aceptado). 403: te presentaste, no puedes ir aquí.

Mezclarlos con 404 es vergonzoso de otra manera: 404 sin puerta, 403 hay una puerta, seguridad está contra ti. Tu API: no embarres todo 500. 400: el cliente lo escribió torcido. 500: tú. El cliente debería entender de **quién** es el problema, sin leer tu alma.

### 14.95 volume

Un volumen Docker: una carpeta que sobrevive a la muerte del contenedor.

Parar o reiniciar el mismo contenedor no borra su capa escribible. Pero quitarlo y reemplazarlo puede perder datos guardados solo ahí. Un volumen es una despensa **al lado**, no dentro de una papilla desechable. Para estudiar: un volumen nombrado para la base de datos. `compose down -v` tomará el volumen con el contenedor: la bandera `-v` aquí no es «verbose», es «quita la despensa». Lee dos veces, luego aprieta.

### 14.96 healthcheck

La puerta «¿estoy vivo?» A menudo `GET /health` o `/actuator/health`.

El orquestador toca aquí, no en la página principal. Health verde, respuestas 500: comprobaste lo equivocado. Si health va a la base de datos, una caída Postgres se vuelve «todo el servicio está muerto» en ojos del robot. A veces eso es honesto. Para el tablero de estación, health es un comando `status` con energía. Mismo instinto, solo sin orquestador.

### 14.97 timeout

Cuánto esperar antes de decir «la puerta calla». Red, base de datos, `HttpClient`.

Sin un timeout la petición cuelga hasta que el SO se aburre. Demasiado corto: una base de datos viva se ve muerta en hora pico. Para estudiar diez segundos en httpbin está bien. En prod el número viene de medición, no de «mil, para estar seguro». Reintento sin timeout: una manera de pegar a alguien ya caído, otra vez.

### 14.98 idempotent

La misma petición dos veces da el mismo **sentido**, no necesariamente el mismo byte en el log.

GET normalmente es idempotente: «muestra tarea 3» diez veces. POST «crea una tarea» dos veces: dos tareas, si no vigilas. Kafka al menos una vez + un manejador no idempotente: duplicados en la base de datos. En la estación: `tape-leak` una segunda vez no debe gastar un segundo rollo de cinta adhesiva que ya no tienes. Esa es la palabra.

### 14.99 prepared statement

SQL con agujeros para valores que el driver pondrá **como datos**, no como texto de consulta.

`WHERE name = ?` más un parámetro: un nombre con comilla no se volverá una segunda consulta. Pegar `'... ' + userInput` es inyección SQL, un clásico, la estación abriendo la esclusa a un extraño. En JPA `save` esto está escondido. JDBC artesanal: no escondido. Incluso un `SELECT` de enseñanza es mejor con `?` que con concatenación «es mi propio número aunque».

### 14.100 record

Una clase corta «solo datos»: campos, constructor, `equals`, `hashCode`, `toString`: Java los escribe él mismo.

Útil para un DTO. No una entidad: a JPA le gusta un constructor vacío y setters, un record discute con eso. No un reemplazo para todo. Si te atrapas en una clase de ocho líneas con tres campos y un `equals` escrito a mano: record. Si te atrapas en «añadiré algún comportamiento»: una clase ordinaria, no seas héroe.

### 14.101 CLOS

El sistema de objetos de Common Lisp: clases con ranuras, verbos fuera (`defgeneric` / `defmethod`), varios padres a la vez. Java aún te da un `extends`. No «Java en paréntesis». Un centro distinto: primero la acción, luego el pasaporte del aparato.

### 14.102 macro

Código que escribe código. Obtiene formas, devuelve una forma. `macroexpand-1` es una radiografía. Una función que «simplemente te da pereza nombrar» no es una macro. Si un argumento con efecto lateral se sustituyó dos veces: escribiste `twice-wrong`.

### 14.103 live image

Un proceso Lisp donde puedes redefinir un método sin matar los datos. Así parchearon Remote Agent en Deep Space 1. Gradle no puede eso, y no es culpa de Gradle: nadie lo invitó a la sonda.

Si una palabra no está en este glosario: no hay daño. A menudo es o el nombre de la biblioteca de otro (googlea «qué bestia es esta») o marketing de oferta. Primero pregunta: **¿qué sensor en la estación arregla esto?** Si ninguno: no tienes que aprenderlo esta semana.

## 15 Diario de estación MODULE

Esto no es un horario. El horario está en meses 1–6. Esto es cuarenta minutos extra para cuando la misión de la semana ya está verde y tus dedos aún quieren paréntesis.

La estación MODULE en el curso principal siempre se repara. En el diario también **se juega**. Su propia trama: no orcos, no mazmorras del libro de otro. Órbita, cinta adhesiva, notas del mecánico anterior. Su nombre era… el diario de guardia está manchado. Una letra sobrevivió: Щ. Y una mancha de café.

Ley de la estación

Estas misiones no son en vez de Java. No en vez de una lección. Si el servidor está caído: levanta el servidor. El diario es para domingo y para paréntesis que pican.

Hablamos a SBCL. Pon archivos en `lisp-experiments/station-log/`. Haz commit cuando no avergüence **o** especialmente cuando sí.

### 15.1 Guardia 1. Energía que huye

El mecánico anterior dejó un papelito en la mesa:

El reactor miente. El panel dice 100. El pasillo está frío. No confíes en el panel. Confía en la función.

No haremos un juego con dibujos. Haremos un mundo de paréntesis. Un mundo más honesto que el panel.

Arranca el REPL, `sbcl`, la estrella. Primero una global: sí, estrellas, sí, gritamos:

``` text
(defparameter *energy* 100)
(defparameter *leak* 7)
```

`*leak*`: cuánta energía come cada tick solo porque sí. Una grieta en el casco. O una tetera que alguien olvidó. Para el modelo no importa.

``` text
(defun clamp-energy (n)
  (cond
    ((< n 0) 0)
    ((> n 100) 100)
    (t n)))

(defun tick ()
  (setf *energy* (clamp-energy (- *energy* *leak*)))
  *energy*)
```

Qué acaba de pasar

`tick` cambia una global y **devuelve** el valor nuevo. En el REPL verás un número. Esto no es «un procedimiento que callado destroza el mundo»: obtuviste una respuesta también. Útil para mirar, sin envolver en `print`.

``` text
(tick)  ; 93
(tick)  ; 86
```

Dos ticks: y ya no es cien. El panel mentiría si lo dibujáramos una vez y olvidáramos llamar `tick`.

Recarga desde el panel solar mientras la estación está en el lado soleado:

``` text
(defun recharge (delta)
  (setf *energy* (clamp-energy (+ *energy* delta)))
  *energy*)

(recharge 20)  ; depends how much has already leaked
```

Gasto de emergencia: abre la antena, parpadea a la Tierra:

``` text
(defun pulse-antenna ()
  (if (< *energy* 15)
      'too-dark
      (progn
        (setf *energy* (clamp-energy (- *energy* 15)))
        'ping)))
```

Despacio

`progn`: «haz varias formas, devuelve la última». Sin él `if` tiene solo un «then». Quieres restar **y** devolver un símbolo: empácalos. Si no, obtienes el número de `setf`, y `'ping` ni viaja.

Juega en el REPL: cinco ticks, un `pulse-antenna`, otro tick. Mira cuándo aparece `'too-dark`. Eso no es un bug. Es trama.

Misión S.L1 · Lisp

`ticks`: un número n, repite `tick` n veces, devuelve la energía final. Sin bucle también puedes: recursión. Con bucle: `(loop repeat n do (tick))`. No vayas bajo cero: `clamp-energy` ya está de guardia, no lo rodees.

### 15.2 Guardia 2. Compartimentos son un grafo, no un pasillo del folleto

En el mapa a la entrada hay rectángulos y flechas. Rectángulos: salas. Flechas: escotillas. Eso es un **grafo**: nodos y bordes. Palabra adulta. La cosa es una lista de vecinos.

Cinco compartimentos del diario. Recuérdalos, servirán en la aventura:

- `airlock`: la esclusa. Huele a metal y guantes ajenos.
- `corridor`: el pasillo. Una bombilla parpadea Morse, pero es solo un balasto malo.
- `galley`: la cocina. Una taza con la letra Щ. El café se acabó el trimestre pasado.
- `reactor`: el reactor. Cálido. Zumba. Mentir al panel aquí es indecente.
- `cupola`: la cúpula. Tierra en la ventana. Para la trama: un receptor fuerte vive aquí.

Vecinos: una alist. Clave: sala, valor: una lista de adónde va una escotilla.

``` text
(defparameter *doors*
  '((airlock  . (corridor))
    (corridor . (airlock galley reactor))
    (galley   . (corridor cupola))
    (reactor  . (corridor))
    (cupola   . (galley))))
```

Desde la esclusa solo al pasillo. Desde el pasillo: casi a todas partes. Desde el reactor de vuelta al pasillo, sin tubería secreta. Podríamos añadir una tubería. Entonces el grafo se vuelve más alegre y más peligroso. Sin tubería por ahora: si no, el primer juego tratará de cómo te atascaste en los conductos, no de paréntesis.

``` text
(defun neighbors (room)
  (cdr (assoc room *doors*)))

(neighbors 'corridor)
; (AIRLOCK GALLEY REACTOR)
```

¿Puedes pisar?

``` text
(defun connected-p (from to)
  (member to (neighbors from)))
```

`member` devuelve la cola desde el hallazgo, o `nil`. Para `if` eso basta: no-`nil`: sí.

Qué acaba de pasar

`(connected-p 'airlock 'reactor)` → `nil`. Sin escotilla. No «casi uno junto a otro en el papel». Uno junto a otro en el papel es geometría. En un grafo solo hay bordes. La estación no está obligada a ser un plano de oficina honesto.

Donde estás parado:

``` text
(defparameter *here* 'airlock)

(defun look ()
  (format t "you're in ~a~%" *here*)
  (format t "hatches: ~a~%" (neighbors *here*))
  *here*)
```

``` text
(defun walk (to)
  (if (connected-p *here* to)
      (progn
        (setf *here* to)
        (look))
      (format t "no hatch to ~a~%" to)))
```

En el REPL:

``` text
(look)
(walk 'corridor)
(walk 'cupola)   ; no hatch, it complains
(walk 'galley)
(walk 'cupola)
```

Acabas de escribir un motor de aventura. Sin dibujo. Un dibujo habría sido una mentira: como si el mundo fuera más grande que cinco símbolos. El mundo es cinco símbolos y escotillas. Honesto.

Misión S.L2 · Lisp

`connected-p`: de sala A a B **en un paso** ya existe. Haz `exits-report`: para **cada** sala imprime el nombre y los vecinos. Toma los datos de `*doors*`, no copies cinco `format` a mano. `dolist` sobre `*doors*`.

![Puedo ver la sala. No puedo ver una puerta. Estar cerca en un dibujo no es un borde. Una ruta debe usar las conexiones reales.](assets/10-graph.jpg)

Puedo ver la sala. No puedo ver una puerta.
Estar cerca en un dibujo no es un borde. Una ruta debe usar las conexiones reales.

### 15.3 Guardia 3. Notas de Щ y una taza

Ahora ítems. No un inventario de cuarenta ranuras. Un bolsillo: una lista de símbolos.

``` text
(defparameter *pocket* nil)

(defparameter *at*
  (copy-tree
   '((airlock  . nil)
     (corridor . (tape))
     (galley   . (mug note))
     (reactor  . (wrench))
     (cupola   . (photo)))))
```

`copy-tree` da al inventario celdas cons frescas. `take` y `drop` cambian esas celdas, así que no deben cambiar la plantilla citada. Usa una copia fresca en `reset-world` también.

`tape`: cinta adhesiva. Parchearás la fuga con ella, si no para qué es la trama. `mug`: la taza de Щ. `note`: una nota. `wrench`: una llave de diecisiete milímetros, la única. `photo`: Tierra, disparada en película, porque el módulo digital está «actualizando» otra vez.

``` text
(defun stuff-here ()
  (cdr (assoc *here* *at*)))

(defun take (item)
  (let ((here-stuff (stuff-here)))
    (if (member item here-stuff)
        (progn
          (setf *pocket* (cons item *pocket*))
          (setf (cdr (assoc *here* *at*))
                (remove item here-stuff))
          (format t "took ~a~%" item))
        (format t "no ~a here~%" item))))
```

Despacio

`setf` en `(cdr (assoc …))` cambia una celda en **el mismo** cons que vive en `*at*`. Por eso el mundo cambia. Si construyéramos una lista nueva «fuera» y olvidáramos asignarla: la sala guardaría la taza para siempre. Esto no es magia. Es un puntero a un par.

``` text
(defun read-note ()
  (if (member 'note *pocket*)
      (format t "Щ.: leak in the reactor. duct tape in the corridor. don't drink from the mug.~%")
      (format t "no note in the pocket. maybe it's still in the galley.~%")))
```

Juégalo como ensayo:

``` text
(defparameter *here* 'airlock)
(walk 'corridor)
(take 'tape)
(walk 'galley)
(take 'note)
(read-note)
(take 'mug)
```

Puedes tomar la taza. No beberemos: el mecánico anterior nos advirtió, y un manual no es seguro.

Misión S.L3 · Lisp

`drop`: pon un ítem del bolsillo en la sala actual. Si el ítem no está: dilo honestamente. `remove` de `*pocket*`, `cons` sobre la lista de la sala. Comprueba: tomaste la llave en el reactor, fuiste al pasillo, la dejaste, volviste: sin llave en el reactor. Si no, cambiaste la lista equivocada.

### 15.4 Guardia 4. Cinco salas, una fuga

Todo el juego. Un tick de energía en cada `walk`. Puedes parchear el reactor solo si estás **en** `reactor` y `tape` está en el bolsillo.

Ponlo en un archivo `module-adventure.lisp` (en el REPL después `(load "module-adventure.lisp")` desde esa carpeta, recuerda `pwd`).

El mundo se reinicia por una función, no «cierra SBCL y reza»:

``` text
(defparameter *fixed* nil)

(defun reset-world ()
  (setf *energy* 100)
  (setf *leak* 7)
  (setf *here* 'airlock)
  (setf *pocket* nil)
  (setf *at*
        (copy-tree
         '((airlock  . nil)
           (corridor . (tape))
           (galley   . (mug note))
           (reactor  . (wrench))
           (cupola   . (photo)))))
  (setf *doors*
        '((airlock  . (corridor))
          (corridor . (airlock galley reactor))
          (galley   . (corridor cupola))
          (reactor  . (corridor))
          (cupola   . (galley))))
  (setf *fixed* nil)
  'ready)
```

`*fixed*`: si la grieta está parcheada. Mientras `nil`, cada movimiento come `*leak*`.

Un movimiento no es un botón aparte. Un movimiento es cuando caminaste:

``` text
(defun walk (to)
  (cond
    ((not (connected-p *here* to))
     (format t "no hatch to ~a~%" to))
    ((<= *energy* 0)
     (format t "dark. energy 0. the station is not in the mood.~%"))
    (t
     (setf *here* to)
     (unless *fixed*
       (tick))
     (look)
     (when (stuff-here)
       (format t "on the floor: ~a~%" (stuff-here))))))
```

El parche:

``` text
(defun tape-leak ()
  (cond
    ((not (eq *here* 'reactor))
     (format t "the leak isn't here. the panel lies, but the pipes are in the reactor.~%"))
    ((not (member 'tape *pocket*))
     (format t "no duct tape. Щ. wrote: corridor.~%"))
    (t
     (setf *fixed* t)
     (setf *leak* 0)
     (setf *pocket* (remove 'tape *pocket*))
     (format t "taped it. the hum got duller. that's a compliment.~%"))))
```

Victoria no es una pantalla aparte. Pregúntate:

``` text
(defun status ()
  (format t "energy ~a, crack ~a, pocket ~a~%"
          *energy*
          (if *fixed* 'taped 'hissing)
          *pocket*))
```

Qué acaba de pasar

Una ronda: `(reset-world)`, `(walk 'corridor)`, `(take 'tape)`, `(walk 'reactor)`, `(tape-leak)`, `(status)`. Energía se filtró un poco en el camino. Ticks siguientes no comen. Puedes ir a mirar Tierra desde la cúpula, como una persona cuyo turno de pronto se volvió aburrido.

Perder: vaga sin cinta adhesiva hasta que `*energy*` pegue 0. Entonces `walk` se niega. La estación no explota en arte ASCII. Simplemente no abre la escotilla. Eso es más malo.

El texto «aventura» vive en `look` y en la nota. Puedes añadir descripciones de sala: una alist de cadenas.

``` text
(defparameter *flavor*
  '((airlock  . "cold floor. someone else's gloves, not your size.")
    (corridor . "the bulb lies in Morse. it's just the ballast.")
    (galley   . "Щ's mug and the smell of what used to be coffee.")
    (reactor  . "warm. if it hisses — not poetry, a crack.")
    (cupola   . "earth is big. you are small. duct tape beats lyrics.")))

(defun look ()
  (format t "~a~%" (cdr (assoc *here* *flavor*)))
  (format t "compartment ~a | hatches: ~a~%" *here* (neighbors *here*))
  *here*)
```

No conviertas esto en una novela. Dos líneas por sala. Un juego REPL vive de movimientos, no párrafos.

Misión S.L4 · Lisp

Ítem `wrench` en el reactor. Comando `whack`: si la llave está en el bolsillo y estás en `galley`: «arreglaste» la bombilla del pasillo, fija `*lamp*` a `'ok`. Si no hay llave: `'need-wrench`. Decide tú si la lámpara afecta el juego. Incluso una línea en `look`. Sin efecto: un accesorio, eso también cuenta, pero escribe honestamente en un comentario que es un accesorio.

### 15.5 Guardia 5. Guarda el mundo, o el sueño comerá la papilla

RAM es el mostrador. Sales de SBCL: la papilla se borra. Un frasco en disco: `with-open-file`.

Guardaremos no «un formato bonito para humanos», sino lo que Lisp puede leer de vuelta: `print` / `read`.

``` text
(defun world-plist ()
  (list :energy *energy*
        :leak *leak*
        :here *here*
        :pocket *pocket*
        :at *at*
        :doors *doors*
        :fixed *fixed*))

(defun save-world (path)
  (with-open-file (out path :direction :output :if-exists :supersede)
    (print (world-plist) out))
  path)
```

Despacio

`print` escribe para que `read` entienda. `format` escribe para que tú entiendas. Para un guardado necesitas `print`. Para «on the floor: mug»: `format`. No mezcles las estufas.

``` text
(defun apply-world (plist)
  (setf *energy* (getf plist :energy)
        *leak*   (getf plist :leak)
        *here*   (getf plist :here)
        *pocket* (getf plist :pocket)
        *at*     (getf plist :at)
        *doors*  (getf plist :doors)
        *fixed*  (getf plist :fixed))
  'loaded)

(defun load-world (path)
  (with-open-file (in path :direction :input)
    (apply-world (read in))))
```

Una ronda:

``` text
(reset-world)
(walk 'corridor)
(take 'tape)
(save-world "module-save.lisp-data")
```

Sal de SBCL. Ábrelo otra vez. Carga el archivo con las definiciones, luego:

``` text
(load-world "module-save.lisp-data")
(status)
(look)
```

El bolsillo debería recordar la cinta adhesiva. Si no: o guardaste en el `pwd` equivocado, o cargaste las definiciones **después** del guardado y `reset-world` lo sobrescribió. Orden: código del juego primero, luego `load-world`.

Mala idea

`read` come lisp-data. No lo alimentes con un archivo de internet «es solo texto». Esto no es un analizador JSON a dieta. Es el lenguaje con la boca abierta. Un guardado de enseñanza es tuyo, desde el disco junto a ti.

Misión S.L5 · Lisp

Comando `save` sin argumento escribe `module-save.lisp-data` en la carpeta actual. El comando de texto `load` lee; usa una función llamada `load-game` para él, porque `load` ya es el cargador de archivos de Common Lisp. Si no hay archivo: `'no-save`, no un choque. Comprueba: parcheaste la grieta, guardaste, `reset-world`, cargaste: la grieta está encintada otra vez. Si no, olvidaste `*fixed*` en la plist.

### 15.6 Guardia 6. Un mapa en una servilleta y un movimiento «inteligente» pequeño

El grafo ya está. Puedes preguntar: hay un camino **más largo** que una escotilla.

Una caminata en profundidad de enseñanza, sin colas de un manual de algoritmos: recursión con un bolsillo de «ya estuve».

``` text
(defun reachable (from)
  (labels ((walk-rooms (room seen)
             (if (member room seen)
                 seen
                 (let ((seen2 (cons room seen)))
                   (dolist (n (neighbors-from (from-table) room) seen2)
                     (setf seen2 (walk-rooms n seen2)))
                   seen2)))
           (neighbors-from (table room)
             (cdr (assoc room table)))
           (from-table () *doors*))
    (walk-rooms from nil)))
```

Para. Esto ya quiere simplificarse, porque el anidamiento se vuelve confuso. Más simple así:

``` text
(defun reachable (from)
  (let ((seen nil))
    (labels ((visit (room)
               (unless (member room seen)
                 (push room seen)
                 (dolist (n (neighbors room))
                   (visit n)))))
      (visit from)
      seen)))
```

Qué acaba de pasar

`(reachable 'airlock)` debería devolver los cinco compartimentos: el grafo está conectado. Corta la escotilla pasillo↔cocina en tu cabeza: entonces la cúpula se vuelve una isla si empiezas desde la esclusa. Prueba un `(setf *doors* …)` temporal sin `galley` en el pasillo: y mira `reachable`. Luego `(reset-world)`.

Esto no es un trabajo de curso sobre grafos. Es la respuesta a «por qué la sala está en el mapa, pero `walk` no me deja entrar»: porque un camino es una cadena de bordes, no vecindad en un dibujo.

Misión S.L6 · Lisp

`steps-to`: desde `*here*` a sala `to`, devuelve el número de escotillas en **un** camino conocido (no tiene que ser más corto, pero no infinito). Sin camino: `nil`. Puedes hacerlo a mano para cinco salas como tabla, o por una caminata. Una tabla en cinco nodos no es vergonzosa. Vergonzoso es devolver 1 para `airlock` → `cupola`.

### 15.7 Guardia 7. Un mini-bucle «el juego se pregunta»

Cansado de teclear `(walk 'x)`: haz un bucle. Aún espíritu REPL: no compilas un motor. Lees una línea.

``` text
(defun play ()
  (reset-world)
  (look)
  (loop
    (when (<= *energy* 0)
      (format t "energy gone. watch closed.~%")
      (return))
    (format t "> ")
    (finish-output)
    (let* ((line (string-downcase (read-line)))
           (parts (split-line line))
           (cmd (first parts))
           (arg (second parts)))
      (cond
        ((string= cmd "quit") (return))
        ((string= cmd "look") (look))
        ((string= cmd "status") (status))
        ((string= cmd "take") (take (intern (string-upcase arg))))
        ((string= cmd "walk") (walk (intern (string-upcase arg))))
        ((string= cmd "tape") (tape-leak))
        ((string= cmd "save") (save-world "module-save.lisp-data"))
        ((string= cmd "load")
         (if (probe-file "module-save.lisp-data")
             (load-world "module-save.lisp-data")
             (format t "no save~%")))
        (t (format t "commands: look walk take tape status save load quit~%"))))))
```

Escribe `split-line` tú: corta en un espacio. Enseñanza:

``` text
(defun split-line (s)
  (let ((p (position #\Space s)))
    (if p
        (list (subseq s 0 p) (subseq s (1+ p)))
        (list s))))
```

Dos palabras bastan: `walk corridor`. Una tercera palabra la estación la tragará con la segunda. Vive con eso o escribe un split real después.

`intern` + `string-upcase`: un puente desde «texto humano» a un símbolo Lisp. Sin él `walk` compara un símbolo con una cadena y nunca camina. Un clásico. Щ. probablemente tropezó en esto, de ahí la taza.

Mala idea

`(play)` tomará el REPL dentro de sí. Salida es `quit`. No Ctrl+C enseguida, dale una oportunidad. Si aún aprietas Ctrl+C, SBCL normalmente abre el depurador. Elige el reinicio etiquetado ABORT para volver a `*`; el mundo puede quedar a medio movimiento. Luego `(reset-world)`.

### 15.8 Guardia 8. Una máquina de café que miente

Hay una máquina en la cocina. El botón dice «coffee». Dentro: una función. El mecánico anterior Щ. la conectó a la `*energy*` de la estación. Cada taza: 4 unidades. Si energía está baja, la máquina imprime vapor y no vierte nada.

``` text
(defun coffee ()
  (cond
    ((< *energy* 4)
     (format t "steam. the button lies. energy ~a~%" *energy*)
     'steam)
    (t
     (setf *energy* (- *energy* 4))
     (format t "sludge. not coffee. but it's hot. energy ~a~%" *energy*)
     'sludge)))
```

Qué acaba de pasar

Esto no es un juego nuevo. Es **el mismo mundo**. `coffee` cambia la misma global que `tick`. Café aún gasta energía tras parchear la grieta; eventualmente queda demasiado poco para otra taza. Trama honesta: cinta adhesiva no es un reactor infinito.

Añade un comando `coffee` sin argumentos a `play`. Nada nuevo en `world-plist`: energía ya está ahí. El guardado mismo recuerda cuánto «bebiste».

Misión S.L7 · Lisp

La máquina vierte solo si estás en `galley`. Si no, `'wrong-room`. Si la `mug` está en el bolsillo: texto distinto: «al menos en la taza de Щ, no en el suelo». Sin la taza: en el suelo, energía aún se cobra. La estación no es una niñera.

El mapa servilleta no cambia tras la máquina. Lo que cambia es el sentido de la cocina: ahora no es un decorado con una nota, es una sala con efecto lateral. Así los grafos cobran vida. No con un dibujo. Con un verbo.

### 15.9 Guardia 9. Antena y carga: el grafo crece sin dibujo

Cinco círculos en la servilleta. La estación miente: hay dos escotillas más que Щ. no terminó de dibujar, porque el lápiz se rompió. Las terminaremos con paréntesis.

- `cargo`: la bodega. Huele a polvo y cajas que dicen «this side up» en tres idiomas, todos mintiendo.
- `antenna`: la bahía de antena. Fría. Una ventana pequeña. Desde aquí parpadearon a la Tierra hasta que el conector se congeló.

Escotillas. Carga desde la esclusa: tiene sentido, no acarrearás carga por la cocina. Antena desde la cúpula: también tiene sentido, el cable ya va ahí. En un grafo, lógica es un borde, no «bueno, está cerca».

``` text
(defparameter *doors*
  '((airlock  . (corridor cargo))
    (corridor . (airlock galley reactor))
    (galley   . (corridor cupola))
    (reactor  . (corridor))
    (cupola   . (galley antenna))
    (cargo    . (airlock))
    (antenna  . (cupola))))
```

Despacio

Un borde se escribe **dos veces** si la escotilla es de dos sentidos. Añadiste `(airlock . (corridor cargo))` y olvidaste `(cargo . (airlock))`: no puedes salir de la bodega. Eso no es un bug Lisp. Eres tú dibujando una puerta de un sentido y sorprendiéndote. Comprueba `(neighbors 'cargo)` enseguida, no tras un arco de trama.

Una sala sin línea en `*flavor*`: `assoc` devuelve `nil`, `cdr` de `nil` en `look` da `nil`, `format` imprime `NIL`. Honesto y feo. Añade una descripción en el mismo momento que el borde. `*at*` necesita una entrada también, incluso `(cargo . nil)`. Sin ella `stuff-here` devuelve `nil`, pero `drop` no puede cambiar el `cdr` del par ausente.

``` text
(setf *flavor*
      (append *flavor*
              '((cargo   . "dust. a box that says this side up. they already tumbled it.")
                (antenna . "cold. the connector is frosted. earth is far and in no hurry."))))

(setf *at*
      (append *at*
              (copy-tree
               '((cargo   . (solder))
                 (antenna . (frost-note))))))
```

`solder`: soldadura. Útil cuando escarcha en la antena no tomará cinta adhesiva. `frost-note`: una nota de Щ.: «don't blow a hair dryer. energy. patience».

`append` en una global no cambia la lista vieja en el sitio: **construye una nueva**. Por eso `setf`. Si escribes un `append` pelado y no asignas, el mundo se queda cinco salas, y gritarás al REPL. Un clásico.

Actualiza `reset-world` también. Si no, tras un reinicio los compartimentos nuevos desaparecen, como si el lápiz de Щ se rompiera otra vez. Reinicio es un contrato contigo: **todo** el mundo en un sitio.

En el REPL tras arreglar las puertas:

``` text
(neighbors 'airlock)  ; (CORRIDOR CARGO)
(walk 'cargo)
(take 'solder)
(walk 'airlock)
(walk 'corridor)
; ... to the cupola, then:
(walk 'antenna)
```

Si `walk` se queja «no hatch», o estás en la sala equivocada, o el borde es de un sentido, o `*here*` no es lo que crees. `(look)` antes del pánico. El panel miente menos que la memoria.

Misión S.L8 · Lisp

**Autocomprobación: sin respuesta aparte en el capítulo Respuestas.** Pon `cargo` y `antenna` en `*doors*`, `*at*`, `*flavor*`, y en `reset-world`. Comando `read-frost-note`: si `frost-note` está en el bolsillo: imprime la advertencia de Щ sobre el secador. No en el bolsillo: honestamente di dónde yace (antenna). Comprueba: esclusa a carga y vuelta; cúpula a antena; reactor a antena en un `walk`: no.

### 15.10 Guardia 10. Dos bugs que se ven como «Lisp se rompió»

No se rompió. Olvidaste una comilla. O construiste muñecas rusas sin última muñeca. Desarmaremos ambos, despacio, en este mismo mundo.

#### 15.10.1 Bug 1. Olvidaste el apóstrofo

Quieres ir al reactor. Tecleas como humano:

``` text
(walk reactor)
```

SBCL se queja algo como: variable `REACTOR` is unbound. Aquí `reactor` se evalúa como variable, no se llama como función. No caminaste.

Despacio

Lisp primero **evalúa** argumentos, luego llama la función. `walk` quiere un símbolo de sala. `'reactor`: «pon la etiqueta, no evalúes». Sin el apóstrofo `reactor` es «encuentra el valor de esta variable». Una función con ese nombre vive en un espacio de nombres distinto: `defun` no da a la variable un valor. Sin variable. Incendio.

Compara en el REPL, no en tu cabeza:

``` text
'reactor     ; REACTOR  — a tag
reactor      ; error, if the variable has no value
'corridor
(walk 'corridor)   ; a move
(walk corridor)    ; error again, unless you (defparameter corridor 'corridor) for a joke. don't.
```

El mismo hoyo con `take`:

``` text
(take tape)     ; looks for variable TAPE
(take 'tape)    ; takes the item
```

Y con el `defparameter` del mundo:

``` text
(defparameter *here* airlock)   ; evaluates airlock — no such thing
(defparameter *here* 'airlock)  ; standing in the airlock
```

Qué acaba de pasar

El apóstrofo no es decoración. Es una orden «no cocines, ponlo crudo». La cadena `"reactor"` es otro tipo. `eq` de un símbolo y una cadena no funcionará. `walk` compara símbolos. Por eso en `play` hicimos `intern` y `string-upcase`: un puente desde texto humano a una etiqueta.

Si el error dice `undefined variable` / `unbound` y la forma no tiene apóstrofo en un nombre de sala o ítem: pon `'` primero, no reescribas el motor.

#### 15.10.2 Bug 2. Recursión infinita

El grafo de estación es **cíclico**: esclusa ↔ pasillo. Una caminata sin bolsillo «ya estuve» va en círculo hasta que la pila se acaba.

Aquí está la función «obvia» «cada sala que puedo alcanzar»:

``` text
(defun reachable-broken (from)
  (cons from
        (mapcan (lambda (n) (reachable-broken n))
                (neighbors from))))
```

Llama `(reachable-broken 'airlock)`. No esperes una hora. En un momento: `Control stack exhausted` / desbordamiento de pila. Esto no es «la computadora es débil». Son muñecas rusas: esclusa → pasillo → esclusa → pasillo → …

Despacio

Recursión sin parada en **este mismo** nodo es infinito. Una parada de «sin vecinos» no salva aquí: siempre hay vecinos, simplemente son tuyos. Necesitas una lista `seen`. Guardia 6 ya la escribió. Rómpela a propósito, mira la sábana, **luego** devuelve `seen`. Si no, la palabra «pila» se queda un sonido.

Segundo clásico: una función se llama a sí misma **con el mismo argumento**:

``` text
(defun look ()
  (look)
  (format t "you're in ~a~%" *here*))
```

La primera línea del cuerpo es `look` otra vez. La cola nunca llega a `format`. La pila crece. Mismo error, causa aún más tonta: un error «llámame en vez de `look-at-doors`», o `walk` al final llama `look`, y `look` por amabilidad llama `walk` a la misma sala.

``` text
; ring walk → look → walk
(defun walk (to)
  (setf *here* to)
  (look))
(defun look ()
  (walk *here*))   ; "refresh," ha
```

Cura: dibuja flechas de **quién llama a quién**. Si es un anillo sin cambio de argumento: no caminaste el grafo, te sentaste en un ventilador.

Cómo leer el error: desde arriba (o abajo, lo que ayude) busca **tu** función, repetida muchas veces seguidas. `LOOK LOOK LOOK LOOK`: ahí está. No `SBCL internals` por dos pantallas.

El arreglo `reachable` es el ya ahí: `seen`, `unless (member room seen)`, `push`, luego vecinos. Comprueba: `(reachable 'airlock)` devuelve siete compartimentos, no muere. Corta la escotilla `cupola → antenna` y empieza desde la esclusa: `antenna` no está en la lista. Eso es un grafo, no un dibujo.

Misión S.L9 · Lisp

**Autocomprobación: sin respuesta aparte en el capítulo Respuestas.** Reproduce ambos bugs **a propósito**: (1) `(walk reactor)` sin el apóstrofo: escribe el texto exacto del error en el diario; (2) `reachable-broken`: ve el desbordamiento de pila, no lo dejes girando. Luego arregla (2) vía `seen`. Compara la longitud de lista con siete salas. Si menos salas: olvidaste un borde de un sentido.

### 15.11 Guardia 11. Escarcha en la antena: reparación como pelea

No orcos. Escarcha. Grosor en centímetros inventados. Pegás con calor, escarcha pega en la energía de la estación. Quién se acaba primero.

El mundo ya conoce `*energy*`. Añade un oponente:

``` text
(defparameter *frost* 12)
```

12: grosor. 0: conector seco, antena puede `ping`. Cada `blast` es destello de calor: −3 a escarcha, −5 a energía. Solo en `antenna`. Si energía está bajo 5: el destello no destellará, imprime `'too-dark`.

``` text
(defun blast ()
  (cond
    ((not (eq *here* 'antenna))
     (format t "the frost isn't here. drag your feet to antenna.~%")
     'wrong-room)
    ((< *energy* 5)
     (format t "dark. nothing to heat with. energy ~a~%" *energy*)
     'too-dark)
    ((<= *frost* 0)
     (format t "already dry. don't be a hero, the connector hates it.~%")
     'already-clear)
    (t
     (setf *energy* (clamp-energy (- *energy* 5)))
     (setf *frost* (max 0 (- *frost* 3)))
     (format t "hisses. frost ~a, energy ~a~%" *frost* *energy*)
     (if (<= *frost* 0) 'clear 'frosted))))
```

Qué acaba de pasar

`max 0`: para que escarcha no vaya negativa y se vuelva «aún más seca». Sin sentido, la trama se estropea. `clamp-energy` ya está en energía. Dos guardias, dos recursos. Eso es todo el «sistema de combate»: dos números y una regla para cuándo un movimiento es legal.

Soldadura de la bodega es un movimiento fuerte. Cuesta 8 energía, quita 8 escarcha. Sin soldadura en el bolsillo: `'need-solder`. Con soldadura: quita el ítem (una vez, no es un carrete infinito).

``` text
(defun solder-joint ()
  (cond
    ((not (eq *here* 'antenna)) 'wrong-room)
    ((not (member 'solder *pocket*)) 'need-solder)
    ((< *energy* 8) 'too-dark)
    (t
     (setf *energy* (clamp-energy (- *energy* 8)))
     (setf *frost* (max 0 (- *frost* 8)))
     (setf *pocket* (remove 'solder *pocket*))
     (format t "solder sat. frost ~a~%" *frost*)
     (if (<= *frost* 0) 'clear 'frosted))))
```

Escarcha no es un caballero. Si te quedas en la antena en vez de reparar, deja que `wait` haga crecer la escarcha. Caminar aún usa las reglas `walk` anteriores:

``` text
(defun wait ()
  (unless *fixed*
    (tick))
  (when (and (eq *here* 'antenna) (> *frost* 0))
    (setf *frost* (+ *frost* 1))
    (format t "frost grew. now ~a~%" *frost*))
  (status))
```

Perder: energía 0, escarcha aún \> 0. Ganar: escarcha 0, estás en la antena, y quedan al menos 15 energía para la señal:

``` text
(defun ping-earth ()
  (cond
    ((not (eq *here* 'antenna)) 'wrong-room)
    ((> *frost* 0) 'iced)
    ((< *energy* 15) 'too-dark)
    (t
     (setf *energy* (clamp-energy (- *energy* 15)))
     (format t "ping gone. earth doesn't have to answer. you did what you could.~%")
     'ping)))
```

Una ronda de ensayo, no una novela:

``` text
(reset-world)
(walk 'cargo)
(take 'solder)
; get to antenna via corridor galley cupola, energy drips
(solder-joint)
(blast)      ; frost 4 -> 1
(blast)      ; frost 1 -> 0
(ping-earth)
```

Añade `*frost*` a `reset-world` (12 otra vez) y a `world-plist` / `apply-world`. Si no, el guardado olvida la guerra con escarcha, y eso es insultante tras tres destellos.

En `play` los comandos: `blast`, `solder`, `wait`, `ping`. Sin argumentos. Una tercera palabra la estación aún la tragará. Vive.

Mala idea

No añadas un «crítico aleatorio» en la primera guardia. Primero la regla tiene que ser repetible: 12 escarcha, blast de 3, cuenta en papel cuántos destellos. Si papel y REPL no concuerdan: el código miente. Luego `(random 3)`, si pica.

Misión S.L10 · Lisp

**Autocomprobación: sin respuesta aparte en el capítulo Respuestas.** `blast` / `solder-joint` / `ping-earth` como arriba. Ganar: `'ping` tras conector seco. Perder: `walk` o `blast` a energía 0. En `status` imprime escarcha. El guardado recuerda `*frost*`. Comprueba: sin soldadura, límpialo con destellos; con soldadura: menos movimientos. Escribe en un comentario cuánta energía costó cada escenario.

### 15.12 Guardia 12. Qué hay en el guardado, sílaba por sílaba

El archivo `module-save.lisp-data` no es una novela y no JSON. Es lo que `print` escribió para que `read` lo masticara. Ábrelo **con tus ojos** tras `(save-world "module-save.lisp-data")`.

Papilla típica (tus números diferirán):

``` text
(:ENERGY 86 :LEAK 7 :HERE CORRIDOR :POCKET (TAPE) :AT ((AIRLOCK) (CORRIDOR) ...) :DOORS ((AIRLOCK CORRIDOR CARGO) ...) :FIXED NIL :FROST 12)
```

Vamos izquierda a derecha, como un almacenero.

**Una lista.** Los paréntesis exteriores: una forma. `read` la comerá entera. Pierde un cierre: `read` esperará hasta fin de archivo y se ofenderá. Añade uno extra: la siguiente forma, `load-world` no la espera, el mundo masticará solo la primera, ignorará la cola o se caerá. No «casi JSON». Los paréntesis cuentan.

**Claves con dos puntos.** `:ENERGY` es una keyword. Es su propio valor, sin comilla necesaria. `getf` busca exactamente eso. Escribe `ENERGY` sin los dos puntos: un objeto distinto, `getf` devuelve `nil`, energía se vuelve `nil`, `tick` explota en la resta. Los dos puntos no son decoración.

**Números.** `86` es un número. No `"86"`. Si tecleas comillas a mano, `*energy*` se vuelve cadena, `(- *energy* 7)` dirá error de tipo. Editar un guardado a mano está bien para estudiar, no cambies el tipo.

**Símbolos.** `CORRIDOR`, `TAPE`, `NIL`. No cadenas. `NIL` es tanto falso como lista vacía, ya lo comimos. `:FIXED NIL` significa «la grieta aún silba», no «la cadena nil».

**Paréntesis anidados.** Bolsillo `(TAPE)`: lista de un símbolo. Bolsillo vacío: `NIL` o `()`. `*at*` y `*doors*` son alists, listas de pares. `(AIRLOCK . (CORRIDOR CARGO))` y `(AIRLOCK CORRIDOR CARGO)` son dos ortografías de la misma lista: `cdr` devuelve `(CORRIDOR CARGO)` en ambas. `print` normalmente elige la ortografía corta. Pero `(AIRLOCK (CORRIDOR CARGO))` añade un nivel de anidamiento: ahora la cola es `((CORRIDOR CARGO))`. Ese par extra de paréntesis realmente confundirá `neighbors`.

Despacio

`print` escribe para `read`. `format` escribe para ti. Un guardado es `print`. Si «para que se vea bonito» metes comas como JSON, `read` se atragantará. Una coma en Lisp es otra sintaxis (no tu amiga aquí). Espacios bien. Comas: no.

Un sabotaje a mano útil:

``` text
(reset-world)
(save-world "module-save.lisp-data")
```

Abre el archivo en un editor. Cambia `:ENERGY 100` a `:ENERGY 3`. Guarda. En el REPL:

``` text
(load-world "module-save.lisp-data")
(status)
```

Energía debería ser 3. Si es 100: cargaste la ruta equivocada, o tras `load-world` llamaste `reset-world`. Orden: código del juego → `load-world` → **sin** reinicio.

Segundo sabotaje: borra un paréntesis de cierre. `load-world` debería caerse. Lee el error. Pon el paréntesis de vuelta. Esto no es «el archivo está místicamente roto». La forma no está cerrada.

Tercero: escribe `:ENERGY "lots"`. La carga puede pasar, el mundo se vuelve venenoso. El primer `tick` mostrará la verdad. No hay validación en `apply-world`: es un guardado de enseñanza, no un banco. Por eso `read` de **tu** disco está bien, de un disco en internet: no. Ya lo dijimos, lo decimos otra vez.

Misión S.L11 · Lisp

**Autocomprobación: sin respuesta aparte en el capítulo Respuestas.** Guarda el mundo, a mano pon `:FROST 1` y `:HERE ANTENNA`. Carga. Un `blast` debería hacer escarcha 0 (si energía basta). Segundo archivo: rompe un paréntesis, atrapa el error `read`, arréglalo. En el diario de guardia: una frase: cómo un guardado `print` difiere de `energy=80` en el dashboard Java.

### 15.13 Por qué esto estaba aquí

Hiciste: estado, un grafo, ítems, un efecto lateral, un guardado, un mini lenguaje de comandos, dos compartimentos nuevos, dos bugs desarmados, una guerra con escarcha. Eso es toda la profesión, solo sin salario y sin Jira.

En el curso principal las mismas ideas llegarán como `TaskStore`, HTTP, y una tabla. Aquí huelen a metal de esclusa. Puedes volver a la guardia 1 y añadir una segunda grieta. Puedes no volver. El diario no te califica.

Si te enganchaste y escribes una estación de texto por tercera noche: pon una alarma para Java. Estación MODULE en un CV no te alimenta. Paréntesis alimentan el cerebro. El cerebro luego alimenta Java.

Sabotaje del domingo

Dibuja siete círculos y las escotillas. Camina una ficha. Luego camina en el REPL. Si no concuerdan: o el papel miente, o `*doors*`. Normalmente `*doors*`.

## 16 Macros y CLOS: la estación aprende palabras nuevas

Esto no es un mes del horario. Es un hoyo de domingo para gente que no tiene suficientes paréntesis: primero macros: código que escribe código, luego CLOS: objetos al modo Lisp, no «como Java, solo en paréntesis».

Si task-manager está caído: levanta task-manager. Si Hibernate ha estado rojo tres días: lee `Caused by`, no este capítulo. Vienes aquí cuando el curso principal está verde, o cuando domingo pica y Java ya dijo «basta».

Ley de la estación

Una macro no es un «defun avanzado». Una función calcula valores. Una macro recibe **formas** y devuelve otra forma, que Lisp luego calcula. Mézclalas: obtienes o magia que no está, o papilla que te avergüenza leer en una semana.

CLOS es el Common Lisp Object System. No «clases como en Java». Ahí, métodos viven **dentro** de la clase. Aquí métodos viven fuera: una función genérica, y las clases solo dicen **qué** método elegir. En la estación es práctico: un `status` para el reactor, la antena, y la tetera, sin una jerarquía de diez pisos.

Archivos: `lisp-experiments/macros-clos/`. Commit. Incluso una macro torcida.

### 16.1 Por qué una macro, si hay una función

Una función ve valores. Una macro ve código **antes** de que se calculara.

``` text
(+ 1 2)
```

`+` recibe `1` y `2`. No le importa si escribiste `(+ 1 2)` o `(+ x y)`, donde `x` ya es 1.

Pero `if` no puede ser una función ordinaria en el sentido ingenuo: si ambos argumentos se calcularan por adelantado, la rama «else» siempre correría. En Common Lisp `if` es un **operador especial**. Macros son un modo de hacer tales cosas para ti, sin pedir al comité del lenguaje.

El ejemplo de enseñanza más honesto es «haz tu propio `when`». `when` ya existe. Escribiremos el nuestro para ver las tripas, luego lo olvidamos enseguida a favor del incorporado. Como desarmar un sensor que ya funciona.

Primero: que el código en Lisp es **ya datos**.

``` text
'(+ 1 2)
; (+ 1 2)

(first '(+ 1 2))
; +

(second '(+ 1 2))
; 1
```

Puedes construir la lista `(+ 1 2)` a mano:

``` text
(list '+ 1 2)
; (+ 1 2)
```

Y **correrla**:

``` text
(eval (list '+ 1 2))
; 3
```

`eval` en código ordinario huele a cinta adhesiva quemada. Una macro es exactamente para que **no** llames `eval` a mano: devuelves una forma, y el compilador/intérprete la inserta donde se llamó la macro.

Despacio

Función: números y valores de lista dentro, un valor fuera.  
Macro: pedazos de código dentro (aún no calculados), un pedazo de código fuera.  
Luego Lisp calcula ese pedazo **en el sitio de llamada**. Como si añadieras los paréntesis tú, solo la estación los añadió por ti.

#### 16.1.1 Backquote: una plantilla con hoyos

Escribir `(list 'if test (list 'progn ...))` a mano duele. Hay una plantilla: el backquote ` `` y la coma `,`.`  
 
lisp (let ((n 3)) `(+ 1 ,n))`  
`; (+ 1 3)`  

Todo bajo ` `` es como quote, *excepto* lo que sigue una coma: eso es sustituir el valor.`  
  
`Comma-at `,@` — splice los *elementos* de una lista, no la lista como un todo:`  
  
lisp (let ((body ‘(a b c))) `(progn ,@body))`  
`; (PROGN A B C)`  

Sin `,@` sería `(PROGN (A B C))`: un argumento que es en sí una lista. El perro desempaca. En la estación: cinta adhesiva **dentro** de la caja vs una caja de cinta adhesiva en otra caja.

Qué acaba de pasar

Un apóstrofo ordinario cita una forma. Un backquote hace una plantilla; una coma es un hoyo evaluado. Olvida la coma y la plantilla guarda el símbolo `n`, no el número 3. Cuando la forma resultante corre, Lisp busca la variable `n` en el sitio de llamada: puede estar sin ligar o tener el valor equivocado. Lee lo que la macro **devolvió** antes de culpar a SBCL.

#### 16.1.2 Primera macro: tu propio `when`

Incorporado `when`: si la condición, haz el cuerpo (pueden ser varias formas). Si no `nil`.

``` text
(defmacro module-when (test &body body)
  `(if ,test
       (progn ,@body)
       nil))
```

`&body` es lo mismo que `&rest`, solo cortés para macros: «aquí hay un cuerpo». Editores agradecen con indentación.

La comprobación no es «llámala y cree», es **expandir**:

``` text
(macroexpand-1 '(module-when (> *energy* 10)
                  (format t "still alive~%")
                  (tick)))
```

Algo así debería salir:

``` text
(IF (> *ENERGY* 10)
    (PROGN (FORMAT T "still alive~%") (TICK))
    NIL)
```

`macroexpand-1` expande la llamada macro exterior una vez. `macroexpand` repite hasta que la forma exterior ya no es llamada macro; no camina cada subforma anidada. En nuestro ejemplo ambas paran en `if`, dejando el `format` del cuerpo sin cambiar. Empieza con `-1` para ver cada paso exterior.

Despacio

1.  Teclea `defmacro` como arriba.  
2.  Llama `macroexpand-1` en una forma con dos líneas de cuerpo.  
3.  Asegúrate de que ambas líneas están dentro de `progn`.  
4.  Solo entonces llama `module-when` en vivo.  

Si vas «en vivo» primero: estás probando suerte, no una macro.

¿Por qué `progn`? `if` tiene una forma por rama. El cuerpo macro es varias. Pégalas en una: `progn`. Una función no hará eso: para cuando se llama la función, el cuerpo ya se habría calculado.

Mala idea

No escribas una macro si una función basta. Una macro se justifica cuando necesitas **no calcular** algún argumento, o introducir un nombre nuevo (`let` dentro), o para que la llamada parezca gramática nueva. «Para que sea cool» es una mala razón. Cool es leer tu `defun` en una semana.

#### 16.1.3 Una macro que guarda el reactor

Quieres escribir:

``` text
(with-energy 15
  (print 'warming-up)
  (print 'ready))
```

Sentido: si energía está bajo 15: no corras el cuerpo, devuelve `'too-low`. Si hay suficiente: córrelo, cobra la energía **una vez** al inicio. Incómodo como función: el cuerpo se calcularía antes de entrar otra vez. Una macro:

``` text
(defmacro with-energy (cost &body body)
  (let ((cost-name (gensym "COST")))
    `(let ((,cost-name ,cost))
       (if (< *energy* ,cost-name)
           'too-low
           (progn
             (decf *energy* ,cost-name)
             ,@body)))))
```

`gensym` es un nombre fresco que no ocurre en tu código. El peligro no es el inicializador en `(let ((cost ,cost)) ...)`: ese ve el `cost` exterior. Captura pasa en el cuerpo insertado. Con energía suficiente, `(let ((cost 99)) (with-energy 15 cost))` debería devolver 99; una macro insegura con variable interna llamada `cost` devolvería 15. Eso es **captura**. Ya espera en la cuarta línea. Hábito: nombres internos de macro van por `gensym`.

Qué acaba de pasar

`(gensym "COST")` devolverá algo como `#:COST1234`. Feo en el expand. Pero no chocará con tu `cost`. Feo es mejor que silenciosamente equivocado.

Comprueba:

``` text
(defparameter *energy* 10)
(macroexpand-1 '(with-energy 15 (print 'boom)))
(with-energy 15 (print 'boom))
; TOO-LOW
*energy*
; 10
```

Energía no se cobró: el cuerpo no vivió. Ahora `*energy*` = 20, `with-energy` 15 otra vez: el cuerpo vive, energía 5.

Misión M.L1 · Lisp

`module-when` y `macroexpand-1` en una forma con **dos** expresiones en el cuerpo. En un comentario: qué pasaría si olvidaras `progn`.

Misión M.L2 · Lisp

`with-energy`: energía insuficiente: `'too-low` y `*energy*` no cambia; suficiente: el cuerpo y el cobro. Comprueba ambos. El contador `cost` por `gensym`, no «eh mi nombre es raro».

#### 16.1.4 Cuando una macro falla: calculado dos veces

Un clásico:

``` text
(defmacro twice-wrong (x)
  `(+ ,x ,x))
```

Una llamada `(twice-wrong (tick))` sustituye `(tick)` **dos veces**: dos ticks, no uno. Si `tick` escribe a `*energy*`, la estación pierde doble. Expande: ves gemelos.

Correcto: primero un nombre en `let`, luego el nombre dos veces.

``` text
(defmacro twice-right (x)
  (let ((g (gensym "X")))
    `(let ((,g ,x))
       (+ ,g ,g))))
```

`(twice-right (tick))` → un `tick`, suma el valor a sí mismo. No dos ticks.

Despacio

Tras cada macro pregunta: **si el argumento es una forma con efecto lateral, ¿cuántas veces correrá?** Si no una vez: casi siempre necesitas `let` + `gensym`. Eso no es paranoia. Es un sensor de fuga.

![Dos copias de un comando. Dos trabajos. Expansión copia formas; ejecución luego las corre. Un ligado let puede reutilizar un valor calculado.](assets/11-macro.jpg)

Dos copias de un comando. Dos trabajos.
Expansión copia formas; ejecución luego las corre. Un ligado let puede reutilizar un valor calculado.

#### 16.1.5 Macros que ya comiste sin saberlo

`defun` es una macro (sobre algo más bajo). `loop` es una macro, un lenguaje entero. `with-open-file` es una macro: abre, haz el cuerpo, cierra incluso si se cayó. `setf` es una macro. Las has usado desde la semana 1.

Java no puede hacer esto. Tiene anotaciones, codegen, lombok, procesadores: galaxias vecinas. Por eso en Java escribes más letras, y en Lisp a veces escribes una palabra nueva del lenguaje. No arrastres macros a una cabeza Java como «necesito esto en el trabajo». En el trabajo tienes Spring. Una macro es para que el cerebro sepa que la gramática no es una vaca sagrada.

SICP · ábrelo solo si pica

«Código como datos» es el corazón de SICP y Lisp. Si pica por qué `eval` y quote: ve ahí, los pedazos sobre citación. No en vez de este capítulo: primero tu propio `module-when`, luego Abelson.

### 16.2 CLOS: objetos cuyos métodos viven fuera

En Java: clase `Task`, dentro de ella métodos `complete()`, `getTitle()`. El objeto lleva tanto datos como verbos.

En CLOS: la clase lleva **slots** (campos). Verbos viven en **funciones genéricas**. Una función `status`, varios métodos: para el reactor, para la antena, para «cualquier cosa». Cuando llamas `(status x)`, Lisp mira la clase de `x` y elige un método.

Esto no es «peor que Java» y no es «mejor». Es un centro distinto: el verbo importa más que el pasaporte del objeto. Práctico en la estación: llamas `status` todo el tiempo, y los aparatos son distintos.

#### 16.2.1 Una clase: un plano de slots

``` text
(defclass module ()
  ((name :initarg :name
         :accessor module-name)
   (energy :initarg :energy
           :initform 0
           :accessor module-energy)))
```

`defclass`: declara una clase. Nombre `module`. `()` : sin padres (aún). Luego slots:

- `:initarg :name` : en creación puedes decir `:name "reactor"`.
- `:accessor module-name` : Lisp escribirá un lector y un escritor. No un getter de tres líneas.
- `:initform 0` : si no dijiste energía, será 0.

Crea:

``` text
(defparameter *reactor*
  (make-instance 'module :name "reactor" :energy 80))

(module-name *reactor*)
; "reactor"

(module-energy *reactor*)
; 80

(setf (module-energy *reactor*) 75)
```

`make-instance`: como `new`, solo la palabra es más honesta: una instancia. `setf` con un accessor: como un setter, solo sin un `setEnergy` aparte.

Qué acaba de pasar

`*reactor*` ahora no es un número y no una alist. Es un objeto. `describe` en el REPL mostrará los slots, si olvidaste qué hay dentro:

``` text
(describe *reactor*)
```

Útil cuando hay cinco slots y la memoria ya falla.

Sin un accessor puedes `(slot-value obj 'energy)`: crudo, como abrir un panel con destornillador. Un accessor es una puerta normal. `slot-value`: cuando escribes infraestructura. En las misiones de este capítulo: accessor.

#### 16.2.2 Función genérica y método

``` text
(defgeneric module-status (m)
  (:documentation "A string for the panel. One verb, different gadgets."))

(defmethod module-status ((m module))
  (format nil "~a energy=~a"
          (module-name m)
          (module-energy m)))
```

`defgeneric`: «habrá una función `module-status` de un argumento». Puedes saltarla: el primer `defmethod` a veces empieza la genérica misma. Explícito es más honesto, como un README.

`((m module))`: parámetro `m`, y está **especializado** en clase `module`. No un tipo Java en el sentido del compilador. Elección de método en runtime: cualquier clase que llegó, ese método.

``` text
(module-status *reactor*)
; "reactor energy=75"
```

Ahora un hijo: una antena, que también tiene un nivel de señal:

``` text
(defclass antenna (module)
  ((signal :initarg :signal
           :initform 0
           :accessor antenna-signal)))

(defmethod module-status ((m antenna))
  (format nil "~a energy=~a signal=~a"
          (module-name m)
          (module-energy m)
          (antenna-signal m)))

(defparameter *dish*
  (make-instance 'antenna :name "dish" :energy 20 :signal 3))

(module-status *dish*)
; "dish energy=20 signal=3"

(module-status *reactor*)
; still the method for module
```

`antenna (module)`: una antena **es** un módulo. Hereda slots nombre y energía. El método para `antenna` es **más específico**, así que ese toman. Para un `module` pelado: el general.

Despacio

En Java escribirías `Antenna extends Module` y `@Override status()`. En CLOS override vive no en la clase sino en un `defmethod` aparte. Puedes dejar la clase sola y añadir métodos en otro archivo. Eso es raro si viniste de Java. Eso es normal si piensas en verbos: «un modo más de mostrar status».

#### 16.2.3 Varios argumentos: no solo «este objeto»

En Java un método pertenece a una clase. En CLOS puedes especializar **varios** argumentos. Un gesto de enseñanza, no una disertación:

``` text
(defgeneric dock (ship port))

(defmethod dock ((ship module) (port module))
  (format nil "~a -> ~a" (module-name ship) (module-name port)))
```

Luego añadirás un método `(dock (ship shuttle) (port airlock))`: texto distinto. Elección por un **par** de clases. En Java eso son bailes de visitor. Aquí: un segundo parámetro en `defmethod`. No requerido en la misión. Requerido verlo una vez, para que «el modelo de objetos» no parezca una copia de Java.

#### 16.2.4 `call-next-method`: no copies el padre a mano

``` text
(defmethod module-status :around ((m module))
  (let ((s (call-next-method)))
    (if (<= (module-energy m) 0)
        (concatenate 'string s " ALARM")
        s)))
```

`:around`: una envoltura alrededor de los otros métodos. `call-next-method`: «haz lo que habrían hecho de todos modos». Luego añadimos `ALARM` si energía es cero.

También hay `:before` y `:after`: antes y después del primario. Para estudiar, `:around` o un método simple en el hijo basta. No construyas un combinador de cinco pisos la primera noche. La estación se sostiene con cinta adhesiva, no con el MOP.

#### 16.2.5 Varios padres a la vez. Java aún no puede

En Java una clase tiene un `extends`. Luego tantos `implements` como quieras: pero esos son **interfaces**: promesas con (casi) sin estado. No hay dos papás reales con slots. Escribes `extends Module implements Powered, Radio` y luego a mano ordenas qué va dónde.

CLOS permite varios padres **como clases**:

``` text
(defclass powered ()
  ((watts :initarg :watts
          :initform 0
          :accessor watts)))

(defclass radio ()
  ((freq :initarg :freq
         :initform 0
         :accessor radio-freq)))

(defclass comm-antenna (module powered radio)
  ())
```

`comm-antenna` es un módulo, y energía, y radio. Slots `energy`, `watts`, `freq` todos presentes. No «fingir ser una interfaz». Los ancestros son reales.

``` text
(defparameter *comm*
  (make-instance 'comm-antenna
                 :name "comm"
                 :energy 40
                 :watts 12
                 :freq 437))

(list (module-name *comm*) (watts *comm*) (radio-freq *comm*))
; ("comm" 12 437)

(typep *comm* 'module)   ; T
(typep *comm* 'powered)  ; T
(typep *comm* 'radio)    ; T
```

El método `module-status` para `module` ya funciona: una antena **es** un módulo. Puedes añadir un método especialmente para `comm-antenna` o para `powered`: la genérica elegirá el más adecuado.

El orden de padres importa. Lisp construye una **class precedence list** (CPL): quién es más específico, cuyo slot `:initform` tomar, cuyo método está más cerca. Si dos abuelos comparten un nombre de slot: habrá una regla, no una lotería. Common Lisp especifica sus propias reglas de orden CPL. No tienes que memorizar el algoritmo. Sí tienes que: `(sb-mop:class-precedence-list (find-class 'comm-antenna))` en el REPL si de pronto no está claro **cuyo** método se eligió.

``` text
(sb-mop:finalize-inheritance (find-class 'comm-antenna))
(mapcar #'class-name
        (sb-mop:class-precedence-list (find-class 'comm-antenna)))
; (COMM-ANTENNA MODULE POWERED RADIO ... STANDARD-OBJECT ... T)
```

`sb-mop` es el paquete metaobject-protocol de SBCL; esta llamada no es una función ANSI Common Lisp. Otras implementaciones exponen su MOP distinto. `finalize-inheritance` hace disponible la información de herencia de la clase antes de la consulta.

`STANDARD-OBJECT` y `T` son ancestros de estas clases. No los escribiste. Los puntos arriba representan posibles clases internas de implementación; la lista completa exacta puede depender de la implementación Lisp. Si `POWERED` está antes de `RADIO` en la lista: así los pusiste en `defclass`. Intercámbialos: se intercambian. Eso no es un bug. Es una palanca.

Despacio

Java: un papá, muchas placas «puedo hacer esto».\\ CLOS: varios papás, slots y métodos de todos ellos.\\ Un diamante «ambos abuelos → un nieto» está prohibido para clases en Java precisamente porque da miedo. En CLOS no está prohibido: orden en `defclass` y el CPL resuelven la pelea. Esto no es «mejor para Spring». Esto **existe**, y en muchos lenguajes aún no. Python puede un poco. Java: no. C#: no. Recuérdalo como un sensor: «el modelo de objetos» no es igual a «como en Java».

Mala idea

No construyas un pedigrí de seis pisos «porque puedes» para estudiar. Herencia múltiple es fácil de convertir en una bodega donde nadie recuerda cuyo `status` es este. Dos ancestros con sentidos distintos (`powered` y `radio`): ok. Dos ancestros que ambos quieren ser «el módulo principal»: un olor. Como microservicios: posibilidad no es necesidad.

Misión C.L5 · Lisp

Una clase con **al menos dos clases padre directas**: por ejemplo `powered` + `radio`, o `module` + `powered`. Haz una instancia, comprueba `typep` en cada ancestro, lee slots de ambos lados. En un comentario una frase: qué Java no tiene para esto (no «una interfaz», sino exactamente **dos clases padre con slots**).

Misión C.L6 · Lisp

`(sb-mop:class-precedence-list (find-class 'comm-antenna))`: o tu clase. Escribe los nombres. Intercambia padres directos independientes en `defclass` y repite. Tras cada definición, llama `(sb-mop:finalize-inheritance (find-class 'comm-antenna))` antes de leer el CPL. Incluso padres independientes vacíos cambian orden. Si no cambió, comprueba que la definición nueva corrió y que consultaste la clase correcta en el mismo paquete.

Mala idea

No aprendas «todo CLOS» como tabla de multiplicar. `defclass`, `make-instance`, accessor, `defgeneric`/`defmethod`, un hijo: ya más de lo que necesitas para no quedarte en silencio en una entrevista Lisp (rara), y para que las clases Java parezcan **un** modo, no el único.

#### 16.2.6 Una estación de objetos, no de globales

En el diario MODULE el mundo vivía en `*energy*` y `*here*`. Eso está bien para un juego de tres pantallas. Cuando hay cinco entidades, globales empiezan a mentir: cuya energía, qué compartimento.

Un boceto, no todo el motor:

``` text
(defclass station ()
  ((modules :initarg :modules
            :initform nil
            :accessor station-modules)))

(defun station-report (st)
  (mapcar #'module-status (station-modules st)))

(defparameter *module*
  (make-instance 'station
                 :modules (list *reactor* *dish*)))

(station-report *module*)
```

Una lista de objetos. `mapcar` sobre el verbo `module-status`. Cada objeto sabe cómo responder, porque el método se eligió por clase. En Java eso es `for (Module m : list) m.status()`: el mismo gesto, una dirección distinta para el verbo.

Misión C.L1 · Lisp

Clase `module` con slots nombre y energía. `make-instance`, cambia energía por el accessor, `module-status` imprime ambos. Sin necesidad de poner `describe` en un comentario: vive en el REPL.

Misión C.L2 · Lisp

Clase `antenna` hija de `module`, slot `signal`. Su propio `module-status`. Dos objetos en una lista, `mapcar #'module-status`: dos cadenas distintas, un verbo.

Misión C.L3 · Lisp

Un método `:around` o una función aparte `alarm-p`: energía 0: el status tiene `ALARM`. Un reactor a 0 y una antena a 0 ambos se quejan. No copy-paste de dos `if`s en dos métodos, si ya conoces `call-next-method`. Si no: dos `if`s, pero escribe en un comentario cómo eso es peor.

### 16.3 Macro + CLOS: no los mezcles la noche uno

Puedes escribir una macro `define-module` que expande a `defclass` + un método. La segunda noche. La primera: **no**. Primero cada herramienta aparte. Si no un bug: no está claro si la macro, CLOS, o tú es culpable.

Un orden que no explota:

1.  Funciones y listas (ya tú).
2.  Una macro que expandiste y **leíste** el expand.
3.  Una clase, un método.
4.  Un hijo.
5.  Solo entonces «una macro escribe defclass».

Ley de la estación

Si no has corrido `macroexpand-1`: no tienes una macro, tienes esperanza. Si no has llamado `describe` en una instancia: no tienes una clase, tienes un `defparameter` con un objeto que temes abrir.

### 16.4 Cómo esto rima con Java, sin sermón

- Una clase Java ≈ una clase CLOS + métodos **clavados** a ella. Métodos CLOS puedes añadir en otro archivo.
- Una `interface` Java ≈ «un conjunto de genéricas», pero Java requiere que la clase **declare** que puede. CLOS no requiere una declaración: un método para una clase puede definirse al lado.
- Java ya tiene `try-with-resources` para abrir y cerrar confiablemente un recurso. Lisp usa `with-open-file`. Macros difieren en dejarte añadir otras construcciones de control tú; Java no carece de cierre automático de archivo.
- `record` en Java 21: slots sin ceremonia. Más cerca de `defclass` con un accessor que de un viejo JavaBean de cien líneas.
- Spring `@Service` no es una macro, aunque el **sentimiento** de «extendieron el lenguaje con una anotación» es similar. No mientas en una entrevista que una anotación = una macro. Galaxias vecinas.

No preguntarán esto en una entrevista Java. Se asentará en la cabeza: un objeto no es la única religión. Cuando en Java te arrastras a visitor o serialización «duck», recuerda `defgeneric`. Cuando copias el mismo try/catch por décima vez: recuerda que en Lisp esto habría sido una macro, y en Java: un método con una lambda. Y escribe el método con una lambda, no esperes macros de Oracle.

### 16.5 Rotura típica

**La macro no expande, se llama como función.** Olvidaste `defmacro`, escribiste `defun`. Entonces argumentos se calculan primero. `when` se vuelve una trampa. Mira `macro-function`:

``` text
(macro-function 'module-when)  ; a function or NIL
```

`NIL`: no es una macro.

**`comma not inside backquote`.** Una coma en código ordinario. El backquote se perdió.

**Keyword de inicialización equivocada.** `:initarg :name`, y creas con `:title`. Un initarg no reconocido normalmente señala un error; no pone silenciosamente `nil` en el slot. En nuestro `module`, omitir `:name` deja el slot nombre sin ligar, porque no tiene `:initform`. Leerlo entonces señala `unbound-slot`. Nombres son etiquetas, no «vamos, entendiste».

**`there is no applicable method`.** Llamaste una genérica en un número o en `nil`. Hay un método para `module`, llegó otra cosa. `(class-of x)` en el REPL.

**El hijo no ve el slot.** Un error de tecleo en el nombre del padre. En SBCL, `(defclass antenna (modlue) ...)` puede dejar `modlue` como superclase referenciada hacia adelante. Finalizar la clase o crear una instancia entonces falla hasta que esa superclase se define; el padre pretendido es `module`. Paréntesis alrededor del padre se requieren: `(module)`, no `module` solo en algunos diseños del cerebro. Escríbelo como el ejemplo.

Misión M.L3 · Lisp

Rompe `twice-wrong` vía `(twice-wrong (tick))` (o un contador `incf`). Muestra en un comentario: dos efectos laterales. Arregla vía `twice-right`. `macroexpand-1` de ambas.

Misión C.L4 · Lisp

Estación: clase `station`, un slot que es una lista de módulos, función `station-report`. Al menos dos módulos de clases distintas. Imprime el reporte. Esto no es todo el diario MODULE: es un panel de objetos.

Escóndelo en GitHub

Carpeta `macros-clos/`: `when.lisp`, `energy-mac.lisp`, `modules.lisp`. README: cómo cargar en SBCL (`(load ...)` en orden). Pega un `macroexpand-1` en el README como prueba que expandiste, no solo llamaste.

Sabotaje del domingo

Escribe una macro `dountil-energy` (mientras energía está sobre N, haz el cuerpo). Expande. No corras sin expand: fácil atrapar un bucle infinito si la condición está mal. `Ctrl+C` en SBCL es tu traje espacial.

### 16.6 Un programa que no pide un reinicio

En Java el bucle es: escribiste → `javac` o Maven → construiste un jar → paraste el servidor → subiste → empezaste → rezas que `main` sea el indicado. En un teléfono es peor: APK, instalar, flecha verde, la activity nace otra vez. Hot swap en el IDE a veces falla. «Reescribir un método en un objeto vivo» el lenguaje no lo promete como característica estándar del lenguaje.

Common Lisp hace esto parte del desarrollo interactivo normal. El REPL no es un juguete de semana uno. Es **el mismo** mundo en que el programa gira. `defun` y `defmethod` no «compilan el proyecto». Reemplazan una función **en una imagen ya viva**.

``` text
(defmethod module-status ((m module))
  (format nil "~a energy=~a"
          (module-name m)
          (module-energy m)))

(module-status *reactor*)
; "reactor energy=75"
```

No salgas de SBCL. No cargues el archivo «desde cero» si no quieres. Solo teclea un método **distinto**:

``` text
(defmethod module-status ((m module))
  (format nil "[~a] ~a%"
          (module-name m)
          (module-energy m)))

(module-status *reactor*)
; "[reactor] 75%"
```

El mismo objeto `*reactor*`. El mismo proceso. Un verbo nuevo. Sin `mvnw`, sin «espera, Gradle está descargando». La estación no se reinició. El sensor cambió firmware al vuelo.

Lo mismo con una función ordinaria: redefiniste `tick`: la siguiente llamada ya es nueva, las globales están en su sitio. Lo rompiste: redefine otra vez. La imagen recuerda datos. Tú cambias comportamiento.

Qué acaba de pasar

Esto es programación interactiva, no «una consola para pinchar pluses». No reconstruyes el mundo. Lo reparas mientras está encendido. Emacs ha vivido así décadas: redefines una función: el editor ya es distinto, la sesión es la misma. No un accidente que este libro se escribió dentro de Emacs. Recursión, sí. Otra vez.

Casi en ningún otro sitio es así ya. Smalltalk podía. Algunas imágenes Erlang/Elixir hot-swap un módulo, pero esa es otra religión. Python «rerun la celda del notebook» es un primo, más rastrillos con objetos ya creados. Java HotSwap en el depurador: a veces, si la firma del método no cambió, y para que no te relajes. Lisp no hace esto un truco del depurador. Esto es un modo de **escribir**.

Despacio

1.  Crea `*reactor*`, llama `module-status`. \\
2.  Sin `(quit)`. Teclea un `defmethod` nuevo. \\
3.  `module-status` otra vez en **el mismo** objeto. \\
4.  Si viste la cadena vieja, comprueba la imagen, paquete, especializador de método, y cualquier método más específico. Una redefinición ordinaria `defclass` actualiza instancias existentes; no las deja automáticamente varadas en una clase «vieja» aparte. Comprueba `(class-of *reactor*)`, luego el método otra vez.

Misión I.L1 · Lisp

Un objeto vivo, dos `defmethod`s seguidos sin salir de SBCL. En un comentario: qué se quedó igual (datos) y qué cambió (el verbo). Si solo cambió tras `make-instance` otra vez: hiciste el ejercicio equivocado, reiniciaste la estación.

### 16.7 Cien millones de millas y un REPL

A veces esta historia se cuenta como «un satélite salió de órbita, se conectaron, lo parchearon». Más cerca de la verdad: aún más raro.

1.  Sonda NASA **Deep Space 1**, lejos de la Tierra (decenas de millones de millas, retraso ida y vuelta: decenas de minutos, no «un ping de la sala de al lado»). A bordo, el experimento Remote Agent: un pedazo de autonomía, escrito mayormente en Common Lisp (Harlequin Lisp en VxWorks). No un REPL de enseñanza. Uno real. En hardware que vale más de cien millones de dólares.

El software debía correr la sonda varios días por sí solo. En tierra lo corrieron meses, un pedazo incluso lo «probaron» con un model checker. El segundo día un evento esperado no pasó. Una carrera que **nunca** había aparecido en tests: un deadlock. No puedes flashear firmware como una app de teléfono: correo no va a Marte, y la ceremonia «compila: pon en un jar: sube: reinicia `main`» aquí cuesta luz y el riesgo de perder la máquina.

Había un REPL a bordo. Desde la Tierra, por antenas Deep Space Network, pidieron un backtrace: quién espera a quién. Encontraron el cuelgue. No «reconstruyeron el proyecto». Pincharon manualmente el evento que el código esperaba: y el agente siguió. Ron Garret, quien cuenta esto, lo dice directo: sin un bucle «lee: calcula: imprime» en la nave, no habrían parcheado esta cosa.

Ley de la estación

Por eso en el capítulo uno la ventana negra no era un juguete. El mismo gesto que `(+ 2 3)`: un lenguaje vivo junto a datos vivos. En DS1 los datos eran una estación con precio de pueblo pequeño. Los tuyos son `*reactor*`. Mismo ritual. Escala distinta.

En el relato personal de Ron Garret, decisiones de gestión habían reducido Remote Agent a un experimento corto antes de que volara. Su éxito técnico no restauró la posición de Lisp en JPL. Esta es la evaluación de un participante, no la posición oficial de NASA. Esto no es una moral de «Lisp ganó». Es una moral de «un lenguaje donde un programa no es un binario sagrado sino una conversación a veces salva hardware que no puedes alcanzar con las manos». Estación MODULE es inventada. DS1 no. Fuente del cuento: texto de Garret **Lisping at JPL** y su charla sobre depurar desde sesenta millones de millas.

No mientas en una entrevista que «parcheé un satélite». Miente menos: «en Lisp puedes redefinir un método sin matar el proceso; así una vez depuraron una sonda». Eso basta para que la persona al otro lado de la mesa o sonría o pregunte sobre `HotSwap`. Ambos resultados son buenos.

### 16.8 Lisp e inteligencia artificial, la original

John McCarthy inventó Lisp en 1958 no para alimentar juniors Java. Para hablar a una máquina sobre **símbolos**: no solo números, sino listas, reglas, «si esto: entonces eso». Por veinte o treinta años Lisp fue el lenguaje nativo de la inteligencia artificial. MIT, Stanford, sistemas expertos, «máquinas Lisp» Symbolics: computadoras aparte, porque las ordinarias jadeaban entonces.

La idea era hermosa: inteligencia como manipulación de símbolos. Código = datos, una macro extiende el lenguaje para la tarea, un REPL te deja afilar un pensamiento sin reconstruir el mundo. En papel y en el laboratorio funcionó. En práctica enfrentaron límites tanto en el hardware como en los métodos mismos. Poca memoria, un recolector de basura en máquinas de ese día: un lujo, búsqueda simbólica explota combinatoriamente más rápido de lo que puedes comprar otro kilobyte. Promesas a menudo corrían adelante de lo que se podía entregar. Otro kilobyte no resolvió cada problema.

Luego llegó el invierno: el dinero se fue, máquinas Lisp quebraron, industria estaba sobrealimentada de promesas. No porque paréntesis sean estúpidos. Límites técnicos, expectativas infladas, costos de entrega, y apoyo encogiente todos jugaron un papel. Esto es un boceto histórico corto, no una explicación de causa única.

Sobre la caja aparte, porque esto no es una metáfora. Una máquina Lisp Symbolics: una computadora aparte, para que el recolector de basura y las listas no se avergonzaran de hardware doméstico. Costaba tanto como un coche decente. Una PC de oficina ordinaria del mismo año comía Lisp despacio y con resentimiento. Cuando prometieron «inteligencia artificial para el lunes», el lunes resultó que no había suficiente memoria para reglas sobre todo el mundo, y combinatoria if-then crece más rápido que la factura. Podías comprar otra máquina Lisp. No podías comprar otro mundo en kilobytes. Pero los problemas de la industria no fueron solo escasez de memoria: expectativas de mercado y el costo de despliegues útiles también importaron. Paréntesis no firmaron las facturas.

Ahora «AI» está en carteles otra vez, solo la caja es distinta: tarjetas de video, tensores, estadística, no un sistema experto basado en reglas.

Hardware se volvió mucho más capaz. El enfoque no es el mismo: y eso está bien. Lisp de esto no tiene que volverse un lenguaje de ofertas de trabajo otra vez. Ya hizo lo principal: mostró que un programa puede ser **plástico**. Una macro, CLOS con varios padres, un método que cambias mientras el objeto está vivo, una sonda que no reinicias por una carrera: ramas de un árbol. McCarthy plantó el árbol, laboratorios AI lo regaron por booms e inviernos.

Despacio

Si preguntan «Lisp está muerto, ¿cierto?»: no defiendas ofertas de trabajo. Di: investigación AI temprana creció en él, entusiasmo comercial luego se enfrió por varias razones, y las ideas (REPL, código como datos, una imagen viva) se arrastraron a otros lenguajes en pedazos. Java tomó objetos y un recolector de basura, no tomó macros, no tomó varios padres, no tomó hot-swapping de un método. Pedazos, no el árbol. Por eso cuarenta minutos de paréntesis en este libro no son nostalgia para un CV. Es mirar el árbol, no solo muebles IKEA.

Este libro se escribió en Emacs. Mucha funcionalidad del editor está escrita en Emacs Lisp; puedes añadir un comando sin reiniciar el editor. Un libro sobre un lenguaje vivo, escrito en un editor con un lenguaje vivo. La estación ama esos bucles.

### 16.9 Por qué Lisp entonces. Un cierre, no un sermón

Ponlo en un panel antes de que se esparza por capítulos:

- **Código es datos.** Puedes construir una lista, desarmarla, alimentarla a una macro. El lenguaje no está cerrado por un comité. Extiendes la gramática cuando un gesto se repite. En Java para eso tienes anotaciones, codegen, lombok: galaxias vecinas, más una ceremonia de build.
- **Una macro calcula formas, no valores.** Por eso `when` y `with-open-file` existen. Por eso `(twice-wrong (tick))` es peligroso. Por eso `macroexpand-1` es un sensor, no erudición.
- **CLOS: el verbo fuera.** Un método no está clavado a una clase para siempre. Varios padres con slots: sí, en 2026 Java aún no. Varios argumentos en una genérica: sí. `call-next-method`: no copy-paste de papá.
- **Imagen viva.** Redefiniste `defmethod`: la estación ya es distinta, los objetos son los mismos. Programación interactiva, no «una consola para Hello». Casi en ningún otro sitio aún te cucharea esto.
- **AI.** Lisp fue un lenguaje mayor de AI temprana. Los inviernos tuvieron causas técnicas y económicas, no un paréntesis culpable. Paréntesis sobreviven inviernos mejor que subvenciones.
- **DS1.** Un REPL en una sonda. Una carrera. Un backtrace a retraso de luz. Un parche sin «sube el APK». No un cuento de hadas sobre un satélite cayendo: un relato de un participante del proyecto.

¿Por qué un junior Java necesita esto? No para escribir Spring en CLOS. Para ver el **borde** de un lenguaje: qué es una elección en Java, y qué es hábito de industria. Cuando un patrón de control de flujo personalizado se repite más allá de las construcciones incorporadas del lenguaje, recuerda una macro. Cuando el `extends` de un papá no basta: recuerda que eso es un límite Java, no física. Cuando Gradle pasa cinco minutos construyendo para cambiar una cadena de status: recuerda `defmethod` en el mismo REPL. Cuando dicen en una entrevista «un lenguaje real es Java»: puedes asentir: te alimenta. Y tener en tu bolsillo cuarenta minutos que alimentan curiosidad.

Un lenguaje puede ser raro **y** útil para una cabeza. Mostramos eso con una estación con fugas y la sonda de otro.

Escóndelo en GitHub

En el README de carpeta `macros-clos/` tres pruebas, no eslóganes: salida `macroexpand-1`; `typep` en un objeto con dos padres; dos `module-status`es distintos en la misma instancia sin `(quit)`.

### 16.10 Qué no llevar al trabajo mañana

No reescribas Spring en CLOS. No macroes cada estornudo en Lisp de enseñanza. Haz:

- poder leer `macroexpand-1`;
- distinguir «no calcules el argumento» de «calcula y pasa»;
- crear una clase con slots y dos métodos de un verbo;
- saber que varios padres en CLOS son normales, en Java no;
- una vez redefinir un método **sin** matar el proceso;
- no mentir que una clase Java y una clase CLOS son la misma palabra;
- si AI surge: no mezcles 1958-con-paréntesis y 2026-con-tarjetas-de-video, pero recuerda cuyo primer taller fue este.

Eso basta para que macros no parezcan espacio exterior, y objetos Java no parezcan una religión. Estación MODULE tras esto aún tiene fugas. Las fugas solo obtuvieron **tipos de aparato**, y el lenguaje obtuvo **palabras nuevas**. La cinta adhesiva no se fue a ningún sitio. La sonda, por si acaso, también una vez se sostuvo en más que cinta adhesiva. También en un REPL.

### 16.11 Si preguntan en la cena por qué necesitas paréntesis

Una respuesta corta, sin clase y sin vergüenza sobre Java.

Lisp es un lenguaje donde un programa no está clavado a un archivo en disco. Una macro extiende la gramática. CLOS permite varios padres, lo que Java aún no hace con clases. Puedes cambiar un método mientras el objeto está vivo. Investigación AI temprana creció en esto también, por booms e inviernos. Una sonda una vez lo corrió también, mientras gente en la Tierra leía su backtrace.

No necesitas esto para pasar Spring. Necesitas esto para no tomar Spring por física. Física: una computadora obedece instrucciones exactas. Spring es un modo de empacar esas instrucciones. Paréntesis son otro. Ambos honestos. Uno te alimenta. El segundo no te deja aburrirte. El libro lo prometió desde la portada.

Si tras este capítulo quieres tirar Java: no. Los huskies aún te despertarán a las siete, y la oferta de trabajo aún será Java. Si tras este capítulo quieres tirar Lisp: tampoco. Los cuarenta minutos no se fueron a ningún sitio. Solo ahora sabes **a dónde** van: al árbol, no a una anotación más.

## 17 Laboratorio: más Java a mano

Spring no entra en este capítulo. Cualquiera que entró: escoltalo fuera. Aquí: una consola, archivos, texto fingiendo ser datos, y una carta a la red sin framework.

El laboratorio no reemplaza meses 1–2. Es para una noche cuando `TaskStore` ya está verde y quieres tocar la estufa con manos desnudas otra vez. Carpeta: `java-basics/lab/`. Comandos: como en el libro: Mac o Ubuntu en WSL. `javac`, `java`, JDK 21.

Ley de la estación

Rompe cada programa tú primero. Luego arréglalo desde el texto del error. Un laboratorio donde todo funcionó en el primer copy-paste es un tour, no un laboratorio.

### 17.1 Laboratorio 1. Dashboard de estación, con errores como la gente tiene

Queremos una consola:

``` text
MODULE dashboard. energy=80 oxygen=40
> status
energy 80
oxygen 40
> set energy 55
ok
> save
wrote station.txt
> quit
```

Tras un lanzamiento nuevo: `load` trae los números desde disco. Hasta ahora suena como lección 3. Ahora llegaremos ahí **por los pozos**.

#### 17.1.1 Pozo 0. Un main vacío, para que haya algo que correr

`StationDash.java`:

``` text
public class StationDash {
    public static void main(String[] args) {
        System.out.println("MODULE dashboard");
    }
}
```

``` text
javac StationDash.java
java StationDash
```

Si `javac` «is not recognized as a command»: ventana equivocada o PATH. Eso es el capítulo computadora, el compartimento PATH. No este laboratorio. Primero la estufa.

#### 17.1.2 Pozo 1. Scanner y «se comió la línea»

Añadimos entrada. El primer pecado típico:

``` text
import java.util.Scanner;

public class StationDash {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        System.out.print("energy: ");
        int energy = in.nextInt();
        System.out.print("command: ");
        String cmd = in.nextLine();
        System.out.println("you said [" + cmd + "]");
        System.out.println("energy=" + energy);
    }
}
```

Córrelo. Teclea `80`, Enter. El cursor **no** espera un comando. Imprime `you said []`. ¿Magia? No.

Despacio

`nextInt` comió el número y **dejó** el fin de la línea en stdin. `nextLine` vio ese fin y se deleitó: un comando vacío. Eso no es un bug Java «en mi máquina». Son dos modos de comer un stream: por tokens y por líneas. Mézclalos: obtén vacío.

El arreglo, uno de enseñanza, sin religión:

``` text
int energy = Integer.parseInt(in.nextLine().trim());
```

Todo por cadenas. Luego parsea. Entonces Enter te pertenece a ti, no a un fantasma.

Segundo arreglo: tras `nextInt` llama un `nextLine()` extra para tirar la cola. Funciona. Fácil de olvidar. Para el dashboard, toma `nextLine` siempre.

Misión J.L1 · Java

Reproduce el pozo: `nextInt` + `nextLine`, ve los corchetes vacíos. Luego reescribe a `parseInt(nextLine())`. En un comentario sobre `parseInt`, una línea: **por qué**. No «así se hace». Por qué.

#### 17.1.3 Pozo 2. Un bucle que conoce quit

``` text
int energy = 80;
int oxygen = 40;
Scanner in = new Scanner(System.in);

System.out.println("MODULE dashboard. energy=" + energy + " oxygen=" + oxygen);

while (true) {
    System.out.print("> ");
    String line = in.nextLine().trim();
    if (line.isEmpty()) {
        continue;
    }
    if (line.equals("quit")) {
        break;
    }
    if (line.equals("status")) {
        System.out.println("energy " + energy);
        System.out.println("oxygen " + oxygen);
        continue;
    }
    System.out.println("unknown: " + line);
}
```

Una línea vacía no es un error. Una persona golpea Enter por aburrimiento. `continue`. `quit` es `break`, no `System.exit(0)` como un cañón a una gaviota.

Compara cadenas con `equals`, no `==`. Si no en algunas corridas «funciona» (el pool de cadenas), en otras no, y escribirás en chat «Java se rompió». Java no se rompió. Comparaste direcciones de cuenco.

#### 17.1.4 Pozo 3. set energy 55: partir la línea

Queremos `set energy 55`. Tres pedazos.

``` text
String[] parts = line.split(" ");
```

Pozo: dos espacios seguidos. `set`` ``energy 55` dará un pedazo vacío en el arreglo. Pozo: `set energy`. Sin número. Pozo: `set energy lots`.

Escríbelo honestamente:

``` text
if (parts.length == 3 && parts[0].equals("set")) {
    String what = parts[1];
    int value;
    try {
        value = Integer.parseInt(parts[2]);
    } catch (NumberFormatException e) {
        System.out.println("not a number: " + parts[2]);
        continue;
    }
    if (value < 0 || value > 100) {
        System.out.println("range 0..100");
        continue;
    }
    if (what.equals("energy")) {
        energy = value;
        System.out.println("ok");
    } else if (what.equals("oxygen")) {
        oxygen = value;
        System.out.println("ok");
    } else {
        System.out.println("unknown sensor: " + what);
    }
    continue;
}
```

Qué acaba de pasar

Esto no es un REPL Lisp, pero el gesto es el mismo: lee una línea, decide, responde, `>` otra vez. El dashboard es un REPL para pobres. Somos pobres hoy.

No tragues `NumberFormatException` en silencio. Imprime el pedazo que no es un número. Tú futuro dirá gracias cuando pegues un espacio no rompible desde un mensajero.

Misión J.L2 · Java

Un comando `set` para `energy` y `oxygen`, límites 0..100, números malos no matan el proceso. Añade un sensor `temp` (temperatura del pasillo, que sea −20..40). Tres comprobaciones a mano: ok, no un número, fuera de rango.

#### 17.1.5 Pozo 4. Un archivo. El disco dice no

``` text
import java.nio.file.Files;
import java.nio.file.Path;
import java.io.IOException;
import java.util.List;
```

Guarda en dos líneas: humano, no JSON aún:

``` text
energy=80
oxygen=40
```

``` text
static void save(int energy, int oxygen, Path path) throws IOException {
    String text = "energy=" + energy + "\n" + "oxygen=" + oxygen + "\n";
    Files.writeString(path, text);
}
```

`throws IOException`: honesto. El disco a veces está ocupado, la ruta a veces es fantasía.

Carga:

``` text
static int[] load(Path path) throws IOException {
    int energy = 80;
    int oxygen = 40;
    if (!Files.exists(path)) {
        return new int[] {energy, oxygen};
    }
    List<String> lines = Files.readAllLines(path);
    for (String raw : lines) {
        String s = raw.trim();
        if (s.startsWith("energy=")) {
            energy = Integer.parseInt(s.substring("energy=".length()));
        } else if (s.startsWith("oxygen=")) {
            oxygen = Integer.parseInt(s.substring("oxygen=".length()));
        }
    }
    return new int[] {energy, oxygen};
}
```

Pozo: sin archivo: **no te choques**. Valores por defecto. Pozo: el archivo está ahí, dentro `energy=abc`: moriremos en `parseInt`. Atrápalo:

``` text
try {
    energy = Integer.parseInt(...);
} catch (NumberFormatException e) {
    System.err.println("bad line: " + s);
}
```

En `main`, comandos `save` / `load`, ruta `Path.of("station.txt")`. Esa es la carpeta **actual** del proceso. No «junto a la fuente en tu cabeza». `pwd` antes de `java StationDash`. Si el archivo apareció «no ahí»: estabas parado no ahí.

Mala idea

Java puede trabajar con rutas que contienen espacios o caracteres cirílicos. Para este primer guardado, usa `station.txt` en el directorio de trabajo. Deja rutas arbitrarias para después. Basta.

Un fallo típico: guardaste, abriste el archivo en un editor, ves todo, el programa carga valores por defecto. Causa: lanzaste desde IDEA con el directorio de trabajo en otro sitio. O imprime `Path.of("station.txt").toAbsolutePath()` en guardado: y deja de adivinar.

Misión J.L3 · Java

`save` / `load` para tres sensores (con temperatura, si la hiciste). Sin archivo: valores por defecto vivos, el mensaje `no station.txt, using defaults`. Un número roto: una línea en stderr, los otros sensores viven. No «toda la carga en un catch Exception».

#### 17.1.6 Pozo 5. Corta main mientras aún no es vergonzoso

Cuando `main` es más largo que la pantalla, saca:

- campos de estado: una clase pequeña `Station` con `energy`, `oxygen`, métodos `statusText()`, `set(String, int)`;
- el archivo: `StationFile.save(Station, Path)`;
- el bucle de comandos: `main` o `run()`.

Esto no es Spring. Es «para que no te pierdas». El mismo instinto que servicio y repositorio, solo sin anotaciones y sin un CV.

Rompe `set` a propósito: olvida el límite superior. Teclea 10000. Mira el dashboard fallar. Pon el límite de vuelta. Eso es trabajo de laboratorio. El reporte es un git diff, no un ensayo.

### 17.2 Laboratorio 2. JSON a mano y una mención de Jackson

El servidor en el curso principal escupirá JSON. Antes de Spring es útil **construir una cadena tú** una vez y **asustarte** una vez.

Dado: energía 80, oxígeno 40. Queremos:

``` text
{"energy":80,"oxygen":40}
```

``` text
static String toJson(int energy, int oxygen) {
    return "{\"energy\":" + energy + ",\"oxygen\":" + oxygen + "}";
}
```

En Java una comilla dentro de una cadena es `\"`. No será bonito. Pero puedes ver: JSON es texto.

Pozo: un nombre de compartimento.

``` text
static String roomJson(String room, int energy) {
    return "{\"room\":\"" + room + "\",\"energy\":" + energy + "}";
}
```

Mete sala `corridor`. Bien. Mete sala `cor"idor` con una comilla. JSON se rompe: la cadena termina temprano, el comedor al otro lado se atraganta. Mete una barra invertida. Lo mismo.

Despacio

Puedes hacer JSON a mano mientras los datos son números y palabras sin comillas. En el momento en que una cadena entra desde la calle: escribes escape o tomas una biblioteca. Si no, no es JSON, es un disfraz de Halloween.

Un mini-analizador para **nuestro propio** formato, sin pretensiones. Solo un objeto plano con dos ints que **nosotros** acabamos de escribir:

``` text
static int[] fromJsonEnergyOxygen(String json) {
    int e = grabInt(json, "energy");
    int o = grabInt(json, "oxygen");
    return new int[] {e, o};
}

static int grabInt(String json, String key) {
    String needle = "\"" + key + "\":";
    int i = json.indexOf(needle);
    if (i < 0) {
        throw new IllegalArgumentException("no key " + key);
    }
    int start = i + needle.length();
    int end = start;
    while (end < json.length() && Character.isDigit(json.charAt(end))) {
        end++;
    }
    return Integer.parseInt(json.substring(start, end));
}
```

Esto es un cuchillo de enseñanza. Morirá en un espacio tras `:`, en un número negativo, en anidamiento. **Déjalo morir**. Verás el borde del cuchillo.

Mala idea

No arrastres este `grabInt` a task-manager. Ahí es Jackson / Gson / lo que Spring dé. Aquí es un cuchillo, para que entiendas **por qué** existen.

Jackson es una biblioteca: objeto ↔ JSON, escape, listas, fechas. En Maven eso es una dependencia. En el laboratorio basta **saber el nombre** y la razón: comillas, unicode, anidamiento, no inventes. Cuando llegues a Spring, `@RestController` a menudo esconde Jackson bajo una manta enteramente. La manta no cancela que bajo ella hay texto.

Prueba a mano en el dashboard un comando `json`: imprime `toJson`. Un comando `json` tras `load`: los mismos números, un disfraz distinto. Eso no es una base de datos. Es un sobre.

Misión J.L4 · Java

`toJson` para tres sensores. Comprueba con tus ojos: pega la salida en <https://jsonlint.com> o cualquier validador. Luego rómpelo: añade una comilla al **nombre** de un campo sala inventado sin escape: el validador debería ofenderse. Escribe una frase en el README sobre por qué Jackson existe.

### 17.3 Laboratorio 3. HTTP sin Spring: HttpClient y la cocina de otro

La red es cartas. Puedes enviar una carta **desde** Java, no solo desde un navegador.

El paquete `java.net.http` está en JDK 11+ mismo. No Maven. No Spring. La estufa ya puede.

El servicio httpbin.org (o `https://httpbin.org/get`) responde GET con JSON: qué URL llegó, qué encabezados, desde dónde tocaron. Una pared eco de enseñanza. Si httpbin está caído (pasa): cualquier GET simple a `https://example.com`: eso es HTML, no JSON, pero una carta aún es una carta.

``` text
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.io.IOException;

public class StationPing {
    public static void main(String[] args) throws IOException, InterruptedException {
        HttpClient client = HttpClient.newHttpClient();
        HttpRequest req = HttpRequest.newBuilder()
                .uri(URI.create("https://httpbin.org/get"))
                .GET()
                .build();
        HttpResponse<String> res = client.send(req, HttpResponse.BodyHandlers.ofString());
        System.out.println("status " + res.statusCode());
        System.out.println(res.body());
    }
}
```

Despacio

`send` es sincrónico: estamos en la puerta, esperamos el sobre. El hilo Java está ocupado ese tiempo. Para un dashboard, bien. Para mil cartas por segundo: ya otra guardia.

`InterruptedException` es «nos pincharon mientras esperábamos». `IOException` es sobres, DNS, Wi‑Fi cayendo. No los atrapes con un catch vacío. Imprime `e.getMessage()`.

Pozo: sin red. Habrá una excepción, no JSON. Ese es comportamiento correcto. Atrápala, imprime «network didn’t pick up», no te choques sin texto.

Pozo: un error de tecleo en la URL. `httpbin.org/gеt` con una «е» cirílica: una obra maestra. Copia latín.

Pozo: http vs https. httpbin a menudo quiere https. `301` / una redirección. HttpClient puede seguir una redirección, pero tienes que mirar el status. Si 301 y un cuerpo vacío: no «no obtuviste JSON», obtuviste un puntero «mira por ahí».

Un mini parseo, sin analizador JSON completo: encuentra `"url"` en el cuerpo con tus ojos. Luego `indexOf`. Luego entiende que a mano es vergonzoso, y para. El laboratorio es sobre una **carta**, no un segundo Jackson.

Añade un comando `ping` al dashboard: golpea httpbin, imprime solo `statusCode`. Si no es 200: imprime el código de todos modos. El 503 de la cocina de otro no es tu bug. 404: puerta equivocada. No obtendrás 0: un status siempre llegó **si** `send` no lanzó. Lanzó: la petición no se completó: inspecciona el tipo y mensaje de excepción. La red puede aún estar funcionando.

Mac, Windows, WSL

**Mac / WSL.** Normalmente solo funciona.

**Proxy corporativo.** Puedes obtener un rechazo de conexión, un error TLS, o una espera hasta un timeout configurado. No rodees restricciones de acceso: comprueba los ajustes de red permitidos o haz el laboratorio en una red casera.

**Sin conexión.** Un resultado normal es una IOException atrapada. Cuenta si el mensaje es humano.

Misión J.L5 · Java

Una clase `StationPing` o un comando `ping` en el dashboard. Imprime el status y los **primeros 200 caracteres** del cuerpo, no una novela. Segunda petición: `https://httpbin.org/status/404`: ve 404 y no lo llames «se rompió en mi máquina». Tercera: un host malo `https://no-such-module-xxxx.example`: atrapa la excepción, imprime el tipo (nombre de clase) y el mensaje.

### 17.4 Laboratorio 4. Pégalo: el dashboard puede guardar y enviar una carta

No requerido. Si te queda energía: un comando `report` construye JSON a mano y… no lo POSTea a ningún sitio, si no quieres registrarte para APIs de otra gente. Imprime el JSON. Junto a él, un comando `ping`. Dos mundos: disco y red. Ninguno es magia.

Si quieres POST (no requerido para cerrar el diario):

``` text
HttpRequest req = HttpRequest.newBuilder()
        .uri(URI.create("https://httpbin.org/post"))
        .header("Content-Type", "application/json")
        .POST(HttpRequest.BodyPublishers.ofString(toJson(energy, oxygen)))
        .build();
```

httpbin devolverá tu JSON dentro de su JSON. Un espejo. Verás **qué** voló, incluyendo las comillas. Si voló torcido: `toJson` es culpable, no «HTTP».

Mala idea

No POSTees tu dashboard a URLs aleatorias de otra gente «para comprobar». httpbin es para eso. El prod de otro no. Estación MODULE ya está con cinta adhesiva; saltemos incidentes.

### 17.5 Ensamblar el dashboard entero, sin heroísmos

Abajo hay un esqueleto que puedes teclear **tras** los pozos, no en vez de ellos. Si lo copias enseguida: los pozos no pasarán, los dedos no obtendrán nada.

`Station.java`:

``` text
public class Station {
    int energy = 80;
    int oxygen = 40;
    int temp = 21;

    String statusText() {
        return "energy " + energy + "\n"
             + "oxygen " + oxygen + "\n"
             + "temp " + temp;
    }

    String set(String what, int value) {
        if (what.equals("energy") || what.equals("oxygen")) {
            if (value < 0 || value > 100) {
                return "range 0..100";
            }
        } else if (what.equals("temp")) {
            if (value < -20 || value > 40) {
                return "range -20..40";
            }
        } else {
            return "unknown sensor: " + what;
        }
        if (what.equals("energy")) energy = value;
        else if (what.equals("oxygen")) oxygen = value;
        else temp = value;
        return "ok";
    }

    String toJson() {
        return "{\"energy\":" + energy
             + ",\"oxygen\":" + oxygen
             + ",\"temp\":" + temp + "}";
    }
}
```

`StationFile.java`: `save`/`load` como en pozo 4, solo tres claves. Nombres de campo coinciden con el archivo: menos fantasía, menos bugs.

`StationDash.java`: un bucle `while (true)`, `split`, `quit` / `status` / `set` / `save` / `load` / `json` / `ping`.

Compilar dos o tres archivos en una carpeta:

``` text
javac Station.java StationFile.java StationDash.java
java StationDash
```

IDEA hace esto con un botón. La terminal lo hace explícitamente. Explícito es más útil por una noche.

Error `cannot find symbol Station`: estás compilando desde la carpeta equivocada u olvidaste un archivo en la lista. `pwd`. `ls *.java`.

Despacio

Clase `Station` es estado en el mostrador. `StationFile` es la despensa. `HttpClient` en `ping` es cartas. Si en un mes alguien dice «controller, service, repository», ya lo oliste. Solo sin anotaciones y sin un sueldo.

#### 17.5.1 Un pozo más: carpeta de trabajo de IDEA

Run → Edit Configurations → Working directory. Si eso es la raíz del proyecto y pensaste «junto al archivo java», `station.txt` nacerá en la raíz. Git verá un archivo extra. No lo verás en `ls` de la carpeta de estudio. Ambos tienen razón. Las rutas son distintas.

Imprime la ruta absoluta en el primer `save`. Una vez. Luego o vive con ello, o arregla la configuración. No arregles esto copiando el archivo a mano «bueno ahí está».

#### 17.5.2 Un pozo más: separadores de línea

`Files.writeString` escribe los caracteres de fin de línea ya presentes en la cadena suministrada: nuestro `\n` se queda LF en Windows también. El método no lo convierte a `\r\n` por sí solo. `readAllLines` reconoce LF, CRLF, y CR. Si necesitas el separador de plataforma, elígelo explícitamente con `System.lineSeparator()`.

#### 17.5.3 HttpClient un poco más cuidadosamente

Un timeout, para que no cuelgues para siempre:

``` text
HttpRequest req = HttpRequest.newBuilder()
        .uri(URI.create("https://httpbin.org/get"))
        .timeout(java.time.Duration.ofSeconds(10))
        .GET()
        .build();
```

Un encabezado `User-Agent` a veces lo piden servidores corteses. httpbin no se preocupa. El prod de otro se preocupa. Para el laboratorio no necesitas fingir ser un navegador.

El cuerpo puede ser enorme. `substring(0, Math.min(200, body.length()))`: los primeros 200. Sin `Math.min` atraparás `StringIndexOutOfBounds`, y eso será divertido exactamente una vez.

Misión J.L6 · Java

Saca estado a `Station`, el archivo a `StationFile`, deja el bucle en `StationDash`. Tres archivos compilan desde la terminal. README: los comandos compilar y correr y un diálogo de ejemplo de cinco líneas. Sin un README el laboratorio no está cerrado: como en semana 4, solo más corto.

### 17.6 Qué debería quedarse en los dedos

- Entrada: no mezcles `nextInt` y `nextLine`.
- Comandos: parte la línea, comprueba la longitud del arreglo.
- Archivo: sin archivo: un valor por defecto; una línea rota: un mensaje, no un choque silencioso.
- JSON: texto; comillas son peligrosas; una biblioteca existe no por esnobismo.
- HTTP: un cliente, una petición, un status, un cuerpo, una excepción en una caída.

Esa es la misma cocina que en el capítulo computadora: cocinar, mostrador, despensa, cartas. Solo ahora también escribes las recetas.

Sabotaje del domingo

Lanza el dashboard desde la terminal, no desde la flecha. Guarda. Encuentra `station.txt` vía `ls` en **la** carpeta donde está `pwd`. Si el archivo no está en Finder «junto a la fuente»: felicítate: acabas de sentir un proceso.

El laboratorio está cerrado cuando: (1) el pozo `Scanner` se reproduce con tus propias manos; (2) `station.txt` se encuentra vía `pwd`, no vía oración; (3) JSON se comprobó en un validador al menos una vez; (4) HTTP devolvió un no-200 al menos una vez y no entraste en pánico. Spring puede esperar. No va a ningún sitio, desafortunadamente.

## Copyright y licencia

Edición ilustrada · Octubre 2026. Texto: Evgeniy Tyurkin y Grok. Los dibujos a grafito y leyendas al margen son dispositivos de enseñanza creados para esta edición; no reproducen marcas de una copia real de biblioteca. Ilustraciones fueron generadas con asistencia AI.

Los ejemplos del curso usan las versiones y suposiciones de aprendizaje enunciadas en el texto. Revisión editorial y tests de ejemplo enfocados no reemplazan comprobar dependencias, ajustes de seguridad y comportamiento de despliegue en tu propio entorno.

MIT License

Copyright (c) 2026 Evgeniy Tyurkin

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
