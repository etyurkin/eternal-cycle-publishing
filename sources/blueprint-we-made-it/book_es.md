---
title: "Blueprint. ¡Lo logramos!"
subtitle: "San Petersburgo, Toronto y la gente en el medio"
author: "Evgeniy Tyurkin"
date: "18 de septiembre de 2026"
series: "Café de la Luna Research Series"
publisher: "«Eternal Cycle» Publishing"
publication_place: "Krasnoyarsk · 1979"
copyright: "© Evgeniy Tyurkin, 2026"
edition: "0–10 · edición del autor"
sale_status: "NOT FOR SALE"
language: "es"
---
# Blueprint. ¡Lo logramos!

*San Petersburgo, Toronto y la gente en el medio*

> Esta historia está reconstruida de memoria. Algunos diálogos se reproducen por el sentido más que como cita literal. Siempre que describo los motivos de otra persona, intento distinguir lo que sucedió de mi propia interpretación de por qué sucedió.

## El alma del proyecto

Cuando me incorporé a Blueprint Systems en San Petersburgo, la empresa ya estaba al borde de una gran transición tecnológica. Se había tomado la decisión de abandonar el antiguo cliente Java por una pila .NET, y más o menos al mismo tiempo se estaba formando un nuevo equipo en Toronto.

La oficina de San Petersburgo era pequeña, unas diez personas, en su mayoría desarrolladores Java y QA. Pero el número de empleados explica muy poco. Ese pequeño grupo cargaba con una parte enorme de la memoria del producto. No solo el conocimiento del código y la arquitectura, sino también las razones, los compromisos, los rincones extraños, las viejas decisiones y todas las conexiones invisibles entre ellos.

En aquel momento aún no llamaba a esto un *ecosistema*. Más tarde, una persona me enseñó a mirar los sistemas exactamente así.

Se llamaba Israel Ben-Ishai.

Vino varias veces a San Petersburgo con Mike Reidl. Hablamos largo y tendido de cómo veía yo la arquitectura de Blueprint. Habló con Sasha Utkin, con otros desarrolladores, con QA. Y creo que entendió algo importante muy rápido: San Petersburgo no contenía simplemente conocimiento que pudiera extraerse, documentarse y entregarse a un equipo nuevo.

Contenía el alma del proyecto.

Volvería a esa lección muchas veces después en mi carrera. La arquitectura de un sistema no termina en el código. Si subes un nivel, el sistema incluye a las personas, la confianza, el historial de decisiones, la cultura, los clientes, la dirección, la geografía e incluso las relaciones informales entre personas que toman una cerveza después del trabajo y siguen hablando del producto mucho después de que la agenda de la reunión haya terminado.

Israel miraba los sistemas así.

No puedo afirmar como un hecho que el paso a .NET pretendiera cerrar la oficina de San Petersburgo. Pero en aquel momento sospechaba que esa posibilidad formaba parte del cuadro: construir un equipo nuevo en Toronto, transferir el conocimiento y, con el tiempo, hacer reemplazable la oficina antigua. Como mínimo, la trayectoria organizativa lo hacía posible.

Israel se opuso. Convenció a la dirección de que simplemente cerrar San Petersburgo no funcionaría. Lo que se perdería no sería solo una base de conocimiento. Se perdería el núcleo.

Como resultado, a parte del equipo se le dio la oportunidad de mudarse a Canadá a costa de la empresa.

## El nuevo producto

Cuando me incorporé a Blueprint para modernizar el sistema, mi primera propuesta arquitectónica fue sencilla: cortar la cara del cliente pesado.

El antiguo cliente de escritorio era una gran aplicación Java. En lugar de reescribirlo todo desde cero, propuse mover la interfaz al mundo HTML5, que se desarrollaba rápidamente. WebKit incluso podía envolverse en un instalador, dándonos algo parecido a la magia para las actualizaciones: lanzar el cliente, cargar la última versión, sin despliegue tradicional de la aplicación.

La idea fue rechazada.

La principal preocupación era Citibank, nuestro cliente más grande, y su entorno de navegador muy antiguo. Los consultores de Microsoft recomendaron Silverlight. Su argumento era tranquilizador: un plugin se comportaría de forma coherente en todos los navegadores y Citibank no necesitaría cambiar su entorno.

Yo no estaba de acuerdo. Silverlight había llegado como competidor de Flash y Flex, y la trayectoria de Flash ya era visible. Mi argumento era más o menos: miren hacia dónde va la web. En pocos años HTML5 expulsará este modelo. Y reescribir todo el producto desde cero es extraño en sí mismo.

En ese momento Microsoft sonó más convincente que yo.

El director que creía que el producto podía reescribirse rápidamente prometió a la dirección una primera versión en aproximadamente un año. La primera versión genuinamente funcional, aunque todavía muy tosca, apareció más bien dos años después. Había pequeños errores por todas partes, problemas de rendimiento y una presión constante para obligar a la realidad a volver al calendario original. Al director lo despidieron después.

Luego una de las suposiciones detrás del plan Silverlight también se derrumbó. El antiguo entorno de navegador de Citibank resultó no soportar aquello en lo que el proyecto se apoyaba. Ya no recuerdo la versión mínima exacta de IE, así que no quiero inventarla.

Más tarde, el propio Microsoft se orientó hacia HTML5 y JavaScript, e introdujo TypeScript como forma de llevar al navegador un modelo de programación estructurada más familiar.

La ironía fue casi perfecta.

Mi última gran decisión arquitectónica en Blueprint fue el paso de Silverlight a HTML/TypeScript.

Para entonces ya teníamos un prototipo de editor funcional, la decisión había sido aprobada, las tareas estaban escritas y los desarrolladores habían empezado el trabajo.

Después de varios años, el sistema llegó a donde yo había propuesto empezar.

## La gente

El lado técnico de Blueprint importaba, pero sin la gente esta historia no tiene sentido.

Tony Higgins era, para mí, el cerebro de Blueprint en el lado de la dirección. Miraba lejos, hacia lo que el producto debía llegar a ser años después. Hablábamos mucho. Tony me mostraba el futuro y yo superponía ese futuro sobre el sistema real y le decía si la arquitectura estaba de acuerdo.

John Stetic veía el futuro de otra manera. Si Tony marcaba la dirección, John la convertía en una visión tangible del producto. ¿Qué exactamente debía ver el usuario? ¿Cómo debía evolucionar el producto? ¿Qué capacidades debían aparecer y cómo debían encajar? A veces hablábamos los tres juntos: Tony, John y yo.

Mike Reidl se convirtió en un amigo. Cuando visitaba nuestra oficina, Masha y yo lo llevábamos a un pub irlandés. Más tarde, en uno de esos momentos maravillosamente humanos, me preguntó si me importaría que él y Vera empezaran a salir.

Vera Rumyantseva probaba mi editor de diagramas. Solíamos salir juntos a las pausas para fumar. Era el tipo de ingeniera de QA que hacía más que encontrar errores. Ayudaba a un desarrollador a ver su propio sistema a través de los ojos de otra persona.

Adam White dirigía a los probadores. Joven, divertido, perfectamente capaz de poner los pies sobre una mesa durante una reunión mientras discutía algo en serio, y luego hacer una broma un minuto después. El equipo de QA lo adoraba. Más tarde Adam me invitaría a ViB. Seguimos en buenos términos.

Sasha Utkin era entonces programador. Hoy es arquitecto en Autodesk. Trabajamos mucho juntos y, en la práctica, le enseñé bastante. Sabía que Sasha normalmente solo necesitaba una dirección. Después empezaba a cavar como un topo y acababa llegando él mismo a la respuesta correcta.

Marko Vucic pasó a depender de mí casi inmediatamente después de que nos mudáramos a Toronto. Para entonces el editor base ya estaba construido y el resto de los editores se estaban creando sobre él. Nos sentábamos uno junto al otro y yo le explicaba la arquitectura de toda la aplicación: base de datos, API, lado del servidor, editores y las conexiones entre ellos. Años después Marko me dijo que entonces yo le había parecido aterrador. Serio, concentrado, meticuloso: «¿Qué has entendido? No, no del todo. Piensa otra vez. Ahí».

Nos hicimos amigos cercanos. Nuestro sentido del humor es muy parecido. Marko desde entonces ha vuelto a vivir en Serbia con su mujer y su hijo.

Andrew Datars era el arquitecto jefe. Su papel en esta historia se vuelve especialmente importante más adelante.

Vlad Tyuterev se unió al primer equipo de Toronto con una sólida experiencia en Silverlight y .NET. Su trayectoria es un buen ejemplo de lo deliberadamente que se estaba construyendo el nuevo equipo alrededor de la nueva elección tecnológica.

Y luego estaba Daniel Shevchenko.

Tomó la fotografía que, muchos años después, se convirtió en mi retrato de LinkedIn.

## Los viernes

Blueprint tenía una maravillosa tradición de los viernes anterior a Dan Shimmerman. Alrededor de las tres de la tarde, el trabajo en la práctica se detenía. Aparecían cerveza, bebidas y aperitivos. La gente se quedaba en la oficina, hablaba, reía, discutía del trabajo y de todo lo demás.

Luego Mike, Vera, Adam, Tony y yo a menudo nos trasladábamos al bar al otro lado de la calle, en Toronto Street. Marko y Sasha se unían más tarde. John también solía formar parte del círculo más amplio de los viernes.

Esto no era «cultura corporativa» de una presentación de RR. HH. Era el tejido humano real del equipo.

Y por eso acabé haciéndole a Dan Shimmerman una pregunta que probablemente me costó el empleo.

## La pregunta

Bajo la nueva dirección, algunas cosas que antes habían sido normales empezaron a desaparecer. En particular, pasó un año sin las primas habituales ni los ajustes salariales.

Para mí personalmente, el dinero no era crítico. Ya me pagaban bien.

Lo que me preocupaba era que veía cómo un equipo excepcionalmente bueno empezaba a deshacerse.

En una reunión general pregunté públicamente a Dan qué estaba pasando con las primas y las revisiones salariales.

Recuerdo claramente su mirada. Fría. Y una sonrisa que, para mí, se sintió depredadora. Dijo algo más o menos como: «Me acordaré de ti».

No afirmo que sea una cita exacta. La sensación del momento, sin embargo, se me quedó.

Desde mi perspectiva, había preguntado por la salud del sistema. Desde la suya, quizá sonó como un desafío público a la autoridad. Esa parte es mi interpretación.

Aproximadamente un mes después, el asunto efectivamente se «resolvió». Recibí un aumento y una prima sustancial por *trabajo excepcional*.

Usé esa prima para comprar una Fujifilm X100S.

La cámara acababa de salir. Antes de ella había estado la X100. La X100S me gustó de inmediato porque me recordaba a las viejas cámaras FED de mi infancia.

La llevé a la siguiente reunión del viernes para fotografiar a amigos y, hay que admitirlo, presumir de mi nuevo juguete.

Tony la miró y dijo:

«Yo tengo la misma».

No le creí.

«No puede ser. Literalmente acaba de salir».

Tony sacó su teléfono y me mostró una fotografía de su propia X100S.

Como resultó, fue un momento muy Blueprint: «No puede ser» a menudo significaba solo «muéstrame la prueba».

## Luchar contra la estupidez

Más o menos en el mismo período hubo otra conversación con Dan.

Quería que los documentos Word generados por el producto se mostraran directamente dentro de Blueprint en lugar de descargarse y abrirse en Word.

La reunión incluía a Dan, a mí y a alguien de Producto. No a Andrew, ni a Tony.

Yo ya había construido un prototipo. Técnicamente, podíamos mostrar el documento a través de un iframe superpuesto a Silverlight. Funcionaba, pero era inestable y arquitectónicamente frágil. El iframe no formaba parte de Silverlight, y la frontera entre ambos prometía una larga lista de problemas extraños.

Mi recomendación fue sencilla: la mejor solución era no hacer nada.

El usuario descarga el documento y lo abre en Word, la aplicación diseñada exactamente para ese propósito. Una respuesta muy Unix: que cada herramienta haga su propio trabajo.

Si un visor integrado era verdaderamente obligatorio, podía investigar componentes de Silverlight. Pero la estructura de un documento Word es compleja, y encontrar un componente que lo renderizara todo sin errores parecía improbable. Estaba dispuesto a investigarlo.

Dan insistió en el iframe.

Expliqué los riesgos otra vez.

Dijo que no era simplemente deseable. Era necesario.

Luego pidió una estimación.

Dije:

«Seis meses como mínimo para llegar a un resultado terminado».

«¿¿Seis meses?!»

«Sí. Siendo conservador».

Ese fue el fin de la conversación.

## La fotografía

Unas dos semanas después de la prima llegó la reunión del viernes en que Daniel me dijo que se iba a Google.

Me alegré sinceramente por él.

«Con tu cerebro, es exactamente donde debes estar».

Hablábamos en voz baja. Le dije lo que ya empezaba a ver: bajo la nueva dirección, Blueprint se hundía y la gente empezaría a irse. Yo no quería irme. El producto me parecía casi como mi hijo. Pero tampoco quería ver desaparecer al equipo.

Alguien transmitió la sustancia de esa conversación a Dan.

No sé quién, y no quiero especular.

Esa misma noche Daniel cogió mi nueva Fuji X100S y me hizo el retrato.

Unas dos semanas antes había recibido una prima por *trabajo excepcional*.

Unas dos semanas después me despidieron.

Todo el intervalo, de la prima al despido, fue de aproximadamente un mes, y la fotografía está casi exactamente en el medio.

Años después, esa fotografía se convirtió en mi retrato de LinkedIn. El banner detrás es otra fotografía hecha con la misma X100S, esta vez por mí: un caracol cruzando lentamente el suelo, con una larga sombra extendiéndose a su lado.

Entre esas dos fotografías ahora hay dos palabras:

**Systems Observer.**

El título no existía entonces.

La forma de mirar, sí.

## El día que me despidieron

Estaba enfermo ese día.

Aun así fui a la oficina porque había una reunión importante sobre el desarrollo futuro del producto.

Durante la reunión me llamaron fuera.

Todo ya estaba preparado: Dan, un abogado, documentos, un paquete de indemnización. Me dijeron la frase que aún recuerdo:

> «Ha llegado a mi conocimiento que tienes problemas de lealtad».

Para entonces, para Dan, la lealtad parecía haberse convertido en una conclusión más que en una pregunta.

La ironía, por mi lado, era casi lo contrario.

Discutía porque estaba demasiado apegado al producto y a la gente.

La lealtad al producto y al equipo se había leído como deslealtad al director.

Me quitaron el ordenador casi de inmediato.

Salí y me senté en las escaleras de la oficina, fumando un cigarrillo tras otro.

Luego llamó Andrew Datars.

Dijo algo más o menos como:

«Relájate. Está bien. Mejor que bien. Ya tengo un pie en Oracle. No desaparecerás».

Y de pronto quedó claro que una gran parte de ese mismo equipo núcleo ya estaba mirando hacia fuera.

Pero eso vino después.

Primero había sido la mudanza.

## Israel

El despido aún estaba a años de distancia cuando se tomó la decisión de reubicar a parte del equipo de San Petersburgo en Toronto.

Israel hizo más que impulsar la reubicación misma. Hizo todo lo que pudo para que la transición fuera lo más indolora posible.

La empresa pagó el trabajo legal y de inmigración. Pagó el primer mes de hotel. Cuando me di cuenta en Toronto de que no iba a encontrar una vivienda adecuada en ese mes, la empresa pagó otras dos semanas.

Lo más importante: Israel nos recibió él mismo en el aeropuerto.

No delegó eso en RR. HH.

Vino en persona.

Solo después entendí la lección.

Si estás moviendo parte de un sistema vivo, no puedes pensar solo en código y contratos. Tienes que reducir la fricción para las personas que llevan ese sistema dentro.

La arquitectura a veces incluye un aeropuerto, un hotel, una familia y una persona esperando en la salida de llegadas.

## Dos semanas antes de la partida

Dos semanas antes de la mudanza, se desarrolló una situación crítica dentro de la familia.

No quiero revelar los detalles aquí. Lo que importa para esta historia es que, para cuando nos fuimos, la presión emocional era enorme y la mudanza ya no se sentía como un plan familiar ordinario.

Sabía una cosa: Eva y yo nos íbamos.

Todo lo demás tenía que resolverse por separado.

Eva tenía ocho años.

Para ella, toda la experiencia debió parecer una película con subtítulos faltantes: embalaje, maletas, aeropuerto, avión, adultos preocupados por cosas que ella no podía entender del todo, y el mundo cambiando a su alrededor.

## San Petersburgo, Helsinki, coñac

La ruta era San Petersburgo, Helsinki, Toronto.

El vuelo a Helsinki era de unas dos horas. La conexión también era de unas dos horas.

En el duty free compré una buena botella de coñac. Un litro, cuarenta por ciento.

En el avión, Masha y Eva estaban sentadas separadas de mí. A mi lado había un hombre mayor, bajo, de Asia Oriental. No quiero afirmar ahora si era chino o japonés. Lo que queda en la memoria es una imagen, no un pasaporte.

No había vasos.

Tomé unos tragos directamente de la botella.

Tras dos semanas de tensión, el calor recorrió mi cuerpo y los músculos por fin empezaron a soltarse.

Miré a mi vecino.

Ofrecer a un desconocido mayor una botella de la que ya había bebido me pareció descortés.

Así que serví coñac en el tapón de la botella.

Pareció sorprendido, pero aceptó la invitación y bebió.

Bebí otra vez.

Luego le serví un segundo tapón.

Para entonces le explicaba con entusiasmo, en un inglés que aparentemente no entendía, que nosotros, los siberianos, y los pueblos de Oriente teníamos mucho en común y debíamos desarrollar la cooperación cultural.

El contenido del discurso no llegó.

La actitud, aparentemente, sí.

Aproximadamente una hora después, la botella estaba vacía.

Y las dos semanas anteriores por fin alcanzaron a mi cuerpo.

Me apagué.

## El Helsinki que no recuerdo

Mi propio recuerdo es muy sencillo.

Me dormí en el avión a Helsinki.

Desperté en un avión que descendía hacia Toronto.

Helsinki apenas existe en mi memoria.

Masha reconstruyó después esa parte para mí.

Tras el aterrizaje, yo no estaba en condiciones de funcionar con normalidad. Ella me guiaba del brazo, mientras yo movía el equipaje en piloto automático. Eva, de ocho años, no tenía idea de por qué su padre se había vuelto de pronto extraño.

En la puerta del vuelo a Toronto, el personal miró mi estado y empezó a pensar seriamente en la seguridad de los pasajeros.

Luego apareció otro problema.

De los tres, solo yo hablaba inglés con comodidad.

Masha podía arreglárselas con frases sencillas. Eva no hablaba inglés en absoluto.

Masha supuso que nadie en Helsinki hablaría ruso, así que intentó discutir con el personal de la puerta usando gestos e inglés rudimentario.

De algún modo evalué la situación.

Reuní las células cerebrales que aún quedaban disponibles y dije despacio:

«Hagámoslo más sencillo. Explica la situación con calma. En ruso».

Encontraron a una empleada que hablaba ruso.

En el momento en que Masha oyó su lengua materna, todo se volvió más fácil. Explicó con calma que nos mudábamos a Toronto en familia, que allí nos esperaba gente, que yo tenía que estar en la oficina en dos días, que las semanas anteriores habían sido extremadamente estresantes y que simplemente me había relajado demasiado.

Nos dejaron embarcar.

Después de eso, de nuevo no hay fotogramas en mi memoria.

El siguiente es el avión descendiendo sobre Toronto.

Desperté completamente sobrio.

Sin resaca.

## 29 de febrero

Era el 29 de febrero de 2012.

Por supuesto que lo era.

En inmigración canadiense teníamos tres estatus distintos. Yo tenía un permiso de trabajo cerrado, Masha uno abierto, y Eva, de ocho años, un permiso de estudiante.

El agente preguntó el propósito de nuestra llegada.

Le mostré los documentos y el contrato de trabajo.

Decidió verificar al empleador.

Yo tenía el número de la oficina como respaldo. Israel conocía la hora exacta de llegada y había prometido recibirnos.

Era alrededor de las nueve de la mañana.

Un miércoles.

El agente llamó a la oficina.

Nadie contestó.

Sugerí intentarlo de nuevo.

Esperó unos veinte minutos y llamó otra vez.

Nadie contestó.

Miércoles. Alrededor de las 9:30.

No lunes. No viernes. Una mañana ordinaria de mitad de semana.

Dije:

«Hay una opción de respaldo. La persona de más alto rango de la empresa nos recibe personalmente. Aquí está su número de teléfono».

El agente llamó a Israel.

Sin respuesta.

Expliqué con total confianza:

«Definitivamente está aquí. Estoy seguro al cien por cien. Vicepresidente sénior de Ingeniería. Por favor, inténtelo de nuevo».

El agente lo intentó de nuevo.

Israel no contestó.

Tras el milagro de atravesar Helsinki, solo quedaba un paso entre nosotros y la nueva vida, y ahora la empresa a la que habíamos cruzado un océano para unirnos no podía confirmar su propia existencia a través de ninguna interfaz disponible.

El agente nos miró con atención.

Marido.

Mujer.

Niña de ocho años.

Maletas.

Tres documentos coincidentes.

Contrato de trabajo.

Miró los papeles una vez más.

«Muy bien. Adelante».

Y adelante fuimos.

## ¿Qué demonios?

Israel en efecto nos esperaba al otro lado.

Nos abrazó como a familia y dijo que ya llevaba allí alrededor de una hora.

Mi primera pregunta tras los abrazos fue:

«¿¿Qué demonios?!»

Israel explicó con calma:

«Vi que alguien me llamó dos veces desde un número desconocido. No contesto números desconocidos».

Ese fue todo el misterio.

Habíamos pasado casi una hora probándole a un agente de inmigración que un hombre existía mientras ese mismo hombre estaba a solo unas decenas de metros e ignoraba deliberadamente un número desconocido.

La persona estaba plenamente presente.

La interfaz hacia su presencia no estaba disponible.

## Lo logramos

Israel nos metió en su coche y nos llevó del aeropuerto al hotel.

Al principio había espacios abiertos fuera de la ventanilla. Luego la ciudad poco a poco empezó a armarse: carreteras, edificios, tráfico. Nos acercábamos.

Y de pronto apareció fuera del coche el clásico perfil de Toronto.

Mañana.

Luz del sol.

Frío.

Después de todo lo que había pasado, parecía un milagro.

Habíamos llegado.

En el hotel, Israel ayudó con el equipaje, subió con nosotros al segundo piso y se ocupó de algo con el personal en el camino.

Se quedó en la habitación cinco minutos.

Miró alrededor.

Acogedor.

Todo estaba bien.

Luego se despidió. Nos abrazó de nuevo, a cada uno por turno, y me estrechó la mano.

«Hasta mañana. En la oficina».

Había mucho trabajo importante por delante.

La puerta se cerró.

Quedamos los tres en una habitación de hotel, en una ciudad desconocida, en un país nuevo.

Fuera había una mañana luminosa y helada.

**Lo logramos.**

---

Lo que vino después fue otra historia.

Tres años en un país nuevo. Estatus de residente permanente. Despido. Ciudadanía. Un examen de ciudadanía que se convirtió en su propia comedia.

Pero todo eso viene después.

Por ahora, basta una cosa:

**Lo logramos.**
