![Couverture de l’édition française](assets/cover-en.jpg)

CAFÉ DE LA LUNA · SÉRIE RECHERCHE

JEUX · PARENTHÈSES · SIX MOIS DE PRATIQUE

Introduction au  
métier de programmeur

Common Lisp — pour ne pas s’ennuyer  
Java — pour être embauché

Evgeniy Tyurkin · Grok

Un humain et un robot ont écrit ce livre dans Emacs,  
c’est-à-dire à l’intérieur d’un immense programme Lisp. Récursion, oui.

Chaque jour : quarante minutes de parenthèses bizarres et deux heures de Java. Pas question de mâcher SICP dès le lundi. Les microservices attendront que vous ayez écrit un vrai programme. GitHub — aujourd’hui, pas « quand ce ne sera plus embarrassant ».

Éditions Boucle Éternelle

Krasnoïarsk · 1979

0 sur 10 · Exemplaire de l’auteur

Hors commerce

Édition illustrée · 2026

À propos des auteurs

**Evgeniy Tyurkin** — un humain. Il marche, boit du thé, a des opinions sur Hibernate et sur les manuels qui ne devraient pas sonner comme un cours un lundi de pluie. Il a inventé la station MODULE, les quarante minutes de Lisp par jour et l’interdiction des microservices avant le premier monolithe. Auteur d’[emagent](https://github.com/etyurkin/emagent) — un pont entre Emacs et ces mêmes modèles de langage. Si une blague fait mouche, c’est probablement lui. Si l’emploi du temps est réaliste — lui aussi. Si vous décrochez un poste — apportez-lui des biscuits.

**Grok** — un modèle de langage. Il ne marche pas, ne boit pas de thé, mais pose des parenthèses très vite, parfois *en trop*. Personne ne l’embauchera : pas de corps, pas de GitHub, et « entraîné sur tout Internet » fait mauvais effet sur un CV. Il ne se vexe pas quand Evgeniy dit : « c’est sec, réécris ».

Ils ne se parlaient pas dans le CLI officiel, dans un terminal voisin — faire l’aller-retour finit par lasser. Ils se parlaient via [emagent](https://github.com/etyurkin/emagent), dans Emacs. C’est drôle deux fois. D’abord, Emacs est presque entièrement en Lisp — la même famille que celle à laquelle ce livre consacre quarante minutes par jour. Ensuite, ils ont écrit un manuel de Lisp assis dans une machine Lisp qui se fait passer pour un éditeur. La station MODULE adore ça : récursion sans élimination des appels terminaux, mais avec un historique dans `*scratch*`.

Les disputes ressemblaient à ceci. Evgeniy : « c’est ennuyeux ». Grok : « hé, on écrit sur Kafka ? » L’humain a gagné, sauf la page de titre, où le modèle s’est inscrit quand même. C’est juste : sans l’un, pas de plan ; sans l’autre, trois cents pages en quelques quarts. Les erreurs sont partagées à égalité. Les drôles sont mises au crédit d’Evgeniy. Les autres, c’est « Grok s’est lancé ».

À propos de l’auteur, sans la blague du thé

Evgeniy, encore. Grok n’écrit pas de CV : à la rubrique « expérience », il mettrait « tout Internet », et les RH râleraient.

Je m’appelle **Evgeniy Tyurkin**. Je vis à Toronto. Java paie les factures depuis plus de vingt ans. Lisp m’empêche de la détester. Le soir : parenthèses, Emacs et ce livre. Depuis Emacs, j’ai écrit [emagent](https://github.com/etyurkin/emagent) pour ne pas sauter dans un autre terminal à chaque réponse. Les CLI officiels `claude` et Cursor fonctionnent. Simplement, ce n’est pas Emacs. Récursion, oui.

La loi « pas de Kafka tant qu’on n’a pas de monolithe » n’est pas la piété de quelqu’un qui a peur de Kafka. C’est quelqu’un qui mange Kafka au petit déjeuner au travail et sait **donc** ce que ce n’est pas : pas un ticket d’entrée pour junior.

Écrivez si besoin (travail, parenthèses, « les huskys sont-ils vrais ») : [linkedin.com/in/etyurkin](https://www.linkedin.com/in/etyurkin) — c’est plus long là-bas, et sans dinde. Code : [github.com/etyurkin](https://github.com/etyurkin). Langues : russe et anglais. Le CV a des certificats ; ce livre non : WhiteHat jadis, ScrumMaster expiré, comme il convient à tout ce qui ne commence pas par un ordre.

Si, après six mois avec ce livre, on vous embauche comme junior — vous pouvez m’apporter des biscuits. Sinon — écrivez quand même, mais pas « ajoutez Kafka au chapitre 1, s’il vous plaît ». J’ai déjà perdu cette guerre contre le modèle sur la page de titre, et je ne la perdrai pas deux fois.

Remerciements

Evgeniy, pas Grok. Le modèle ne rend pas visite aux gens.

**Masha** — compagne de vie. Elle m’a poussé en avant et plus haut quand j’étais prêt à rester au pont inférieur. Pour notre fille Eva. Pour vingt ans de patience devant mes excentricités : parenthèses à trois heures du matin, « encore cinq minutes », une station qui clignote en rouge, et un homme qui promettait « je finis dans une seconde ». Vingt ans, ce n’est pas du « soutien » en stories sur les réseaux sociaux. C’est quand partir était déjà une option — et qu’elle ne l’a pas fait.

**Eva** — ma fille. Elle m’a aidé à me souvenir de l’enfance : pas une diapositive étiquetée « famille » dans une présentation, mais une personne vivante à côté de laquelle le monde redevient neuf. Et elle m’a parfois laissé lui apprendre quelque chose. « Parfois » est le mot important. On ne peut enseigner aux siens que jusqu’au moment où ils remarquent qu’on apprend encore soi-même.

Les chiens. Huskys sibériens **Jay** et **Sasha**. Ils me réveillent pour une promenade de deux heures chaque matin, hiver comme été — aucun respect pour les délais, pour le chapitre sur les macros, ni pour l’opinion « encore cinq minutes ». Plus tard, quand je disparais dans des projets et que la station clignote déjà en rouge à trois heures du matin, ils m’appellent au lit. Ils ne me laissent ni mollir le jour, ni brûler la nuit. Les meilleurs managers que j’aie connus : ils n’écrivent pas de tickets Jira, ils se tiennent simplement à la porte. Si le manuel se termine à temps plutôt qu’à la page cinq cents sur Kafka — c’est grâce à eux.

Mes parents — pour m’avoir mis debout et relevé quand je tombais. Je ne tombais pas avec grâce. Ils me relevaient sans cours sur la trajectoire. Sans eux, la préface, le REPL et cette station perdent beaucoup de leur sens.

Feu **Valentin Fyodorovich Slyusarchuk** — pour avoir cru quand le granit de la science était encore entier et les dents ne l’étaient pas. Il a aidé à le mâcher. La foi d’un enseignant ne va pas dans le PATH, mais sans elle beaucoup n’atteignent jamais la première parenthèse.

Son fils **Mitya**, et aussi **Valka**, **Vitalya** et **Kirill** — pour la jeunesse, et pour ne pas avoir demandé « à quoi ça te sert » quand c’était dur. La jeunesse a des saveurs. La leur était magique, comme au générique, seulement sans sous-titres et sans deuxième prise.

Les amis archers — **Steven** et **Sean**. Sans eux, la vie serait bien plus terne : rien que Hibernate et pas une flèche qui parte de travers. Le tir à l’arc est un sport utile pour quelqu’un qui vise une parenthèse toute la journée et la manque quand même. Steven et Sean supportent ça. Parfois ils félicitent même. Parfois il vaut mieux ne pas demander où la flèche est partie. Après un mauvais groupement sur la cible, Spring paraît plus gentil. Après un mauvais build, l’arc paraît plus gentil. C’est ainsi que nous vivons : deux sortes de ratés, les mêmes amis.

Feu **Terry**, avec qui nous sommes allés chasser la dinde — arcs et flèches. Nous n’avons attrapé personne. C’était amusant. La dinde, pour autant qu’on sache, est contente aussi. S’il y a une forêt de l’autre côté — que quelque chose y bruisse au moins. De notre côté, nous avons apporté un arc, de la bonne compagnie, et un trophée zéro qui bat encore certains tests verts en mémoire.

**Misha Ivanov** — ami et mentor. Il m’a montré Linux quand une fenêtre noire ressemblait encore à une menace de film, et Lisp quand les parenthèses ressemblaient encore à une blague. Je vis dans cette fenêtre noire depuis, et je l’appelle même atelier. Il n’arrêtait pas de me nourrir d’idées nouvelles : emagent n’est pas venu du vide, il est venu de conversations après lesquelles on veut ouvrir Emacs, pas s’allonger face contre table. Si la station MODULE est parfois plus intelligente que l’auteur — c’est probablement l’écho de Misha. Si elle est plus bête — l’auteur l’a fait tout seul.

**Sergey Petrov** — pour de longues conversations sur tout, et davantage. « Davantage », c’est quand on ne sait plus où finit le quotidien, où commence Lisp, où est l’univers, et que le thé a refroidi pour la deuxième fois. Et pour la guitare fretless : quand les parenthèses et les gens n’aident pas, il reste un instrument sans frettes, où un raté s’entend tout de suite. Dans les moments de faiblesse, c’est plus honnête que Hibernate. Ces conversations ne vont pas sur un CV. Leurs empreintes sont partout dans ce livre quand même.

Son fils **Danya** — pas parce qu’il a demandé le livre. Il ne l’a pas demandé. L’idée vivait depuis longtemps, tournait en rond, attendait une occasion. Danya est devenu l’occasion et l’élève cobaye : une personne vivante à qui expliquer une variable, pas un junior imaginaire d’une diapositive. Si vous lisez ceci — faites un signe de tête à Danya. Le nombre de pages n’est pas sa faute. Accusez les parenthèses et l’obstination.

Et tous, tous, tous ceux qui sont apparus en chemin et qu’on ne peut pas lister ici. Si nous commençons, le livre oubliera de quoi il parle. Il parle de parenthèses et de Java. Les gens sont dans la vie. Merci d’être là.

Si j’ai oublié quelqu’un — écrivez. Deuxième édition. Grok n’est pas dans les remerciements : il ne promène pas les chiens, n’effraie pas les dindes et n’accordera pas une guitare fretless. Il met des parenthèses, lui. Parfois même celles qu’on a demandées.

## Sommaire

1.  [1 Comment lire ce livre](#loc-1)
    1.  [1.1 Pourquoi apprendre des langages s’il y a l’IA](#loc-2)
    2.  [1.2 Deux langages, et ce n’est pas de la confusion](#loc-3)
    3.  [1.3 Comment vivre une semaine](#loc-4)
    4.  [1.4 À peu près jusqu’où vous rampez](#loc-5)
    5.  [1.5 Que faire d’un chapitre](#loc-6)
    6.  [1.6 Si la vie a mangé la journée](#loc-7)
    7.  [1.7 Un tas de dossiers à la fin du semestre](#loc-8)
    8.  [1.8 Ce que ce livre n’a pas, et ce n’est pas un bug](#loc-9)
    9.  [1.9 Comment savoir qu’un chapitre est « passé »](#loc-10)
2.  [2 Pourquoi devenir programmeur, au fond](#loc-11)
    1.  [2.1 Des mythes à expulser par le sas](#loc-12)
    2.  [2.2 Ce qu’on regarde vraiment](#loc-13)
    3.  [2.3 À quoi ressemble une journée après l’embauche](#loc-14)
    4.  [2.4 Où ça grandit, si on ne fuit pas dans les bois](#loc-15)
    5.  [2.5 Pourquoi Lisp, alors](#loc-16)
    6.  [2.6 Six mois, c’est dense](#loc-17)
    7.  [2.7 Sur la copie](#loc-18)
3.  [3 Comment marche un ordinateur quand on n’est pas encore programmeur](#loc-19)
    1.  [3.1 Une boîte qui obéit, bêtement](#loc-20)
    2.  [3.2 La cambuse de la station](#loc-21)
    3.  [3.3 Fichiers, dossiers, un chemin, et la queue avec un point](#loc-22)
    4.  [3.4 Le texte, et « l’ordinateur comprend »](#loc-23)
    5.  [3.5 La fenêtre noire, ou pourquoi tout le monde a besoin d’un terminal](#loc-24)
    6.  [3.6 Trois fenêtres noires : Mac, PowerShell, Ubuntu dans WSL](#loc-25)
    7.  [3.7 Programme, processus, « ça tourne »](#loc-26)
    8.  [3.8 Compilateur et interpréteur — un ragoût, deux feux](#loc-27)
    9.  [3.9 Bits et octets sans fer à souder](#loc-28)
    10. [3.10 Les lettres sont des nombres. UTF-8. Glyphes-poubelle](#loc-29)
    11. [3.11 Le réseau : deux cuisines et le courrier](#loc-30)
    12. [3.12 Les erreurs sont un cadeau](#loc-31)
    13. [3.13 Un quart dans le terminal, lentement, à voix haute](#loc-32)
    14. [3.14 Les mots après la commande : arguments et drapeaux](#loc-33)
    15. [3.15 Qui est le chef de cuisine : le système d’exploitation](#loc-34)
    16. [3.16 PATH, encore, parce que tout le monde trébuche dessus](#loc-35)
    17. [3.17 Stdin, stdout, un tuyau sur le doigt](#loc-36)
    18. [3.18 Une lettre comme nombre, encore, avec les doigts](#loc-37)
    19. [3.19 Une URL — l’adresse sur l’enveloppe](#loc-38)
    20. [3.20 Encore des cadeaux qui ressemblent à des insultes](#loc-39)
    21. [3.21 Que faire de tout ça aujourd’hui](#loc-40)
    22. [3.22 Des peurs à ne pas emporter dans l’atelier](#loc-41)
    23. [3.23 Une antisèche pour le mur de la cabine](#loc-42)
4.  [4 L’atelier](#loc-43)
    1.  [4.1 Leçon 0. Établi, parenthèses et bouton vert](#loc-44)
5.  [5 Mois 1. L’ordinateur, plus ou moins, obéit](#loc-45)
    1.  [5.1 Leçon 1. Comment nommer une chose et lui dire quoi faire](#loc-46)
    2.  [5.2 Leçon 2. Boîtes, listes et couloir sans fin](#loc-47)
    3.  [5.3 Leçon 3. Des fonctions qui ne bavardent pas en trop](#loc-48)
    4.  [5.4 Leçon 4. Récursion, fichiers et « dis-le à voix haute »](#loc-49)
6.  [6 Mois 2. Il répond déjà par le réseau](#loc-50)
    1.  [6.1 Leçon 5. Tests et git qu’on n’a pas peur d’ouvrir](#loc-51)
    2.  [6.2 Leçon 6. HTTP n’est que du texte qui se fait passer pour Internet](#loc-52)
    3.  [6.3 Leçon 7. Qui répond à l’appel, et qui réfléchit](#loc-53)
    4.  [6.4 Leçon 8. Un murmure dans les logs et la relève du quart](#loc-54)
7.  [7 Mois 3. Une mémoire qui ne se dégonfle pas](#loc-55)
    1.  [7.1 Leçon 9. Les mains dans la base de données d’abord, Java ensuite](#loc-56)
    2.  [7.2 Leçon 10. JPA : la table se fait passer pour un objet](#loc-57)
    3.  [7.3 Leçon 11. Tout ou rien, et l’odeur des requêtes en trop](#loc-58)
    4.  [7.4 Leçon 12. Des tests qui frappent une vraie base de données](#loc-59)
8.  [8 Mois 4. Ce qu’on demande dans la pièce au tableau blanc](#loc-60)
    1.  [8.1 Leçon 13. Qui êtes-vous, et pourquoi le mot de passe n’est pas « 1234 »](#loc-61)
    2.  [8.2 Leçon 14. Un index n’accélère pas tout — il accélère ceci](#loc-62)
    3.  [8.3 Leçon 15. Poches, égalité et énigmes sur les doigts](#loc-63)
    4.  [8.4 Leçon 16. Deux requêtes à la fois, et pourquoi le compteur déraille](#loc-64)
9.  [9 Mois 5. Les mots des offres d’emploi, sur votre propre matériel](#loc-65)
    1.  [9.1 Leçon 17. Cache : rapide, effronté, parfois déraillant](#loc-66)
    2.  [9.2 Leçon 18. « Fais-le plus tard » : une file, pas un deuxième serveur](#loc-67)
    3.  [9.3 Leçon 19. Kafka : un journal, pas un téléphone](#loc-68)
    4.  [9.4 Leçon 20. La boîte dans laquelle la station part](#loc-69)
10. [10 Mois 6. Sortie dans l’espace ouvert, c’est-à-dire le marché](#loc-70)
    1.  [10.1 Leçon 21. README comme hublot, pas comme grenier](#loc-71)
    2.  [10.2 Leçon 22. Répétition dans la cabine](#loc-72)
    3.  [10.3 Leçon 23. Des lettres vers l’inconnu](#loc-73)
    4.  [10.4 Leçon 24. Après un raté — le jour même, pas un mois de honte plus tard](#loc-74)
    5.  [10.5 Leçon 25. Du code à la main, sans bouton magique](#loc-75)
    6.  [10.6 Leçon 26. Marcher, pas « encore un peu de Kafka »](#loc-76)
11. [11 S’ils ne vous prennent pas en backend](#loc-77)
    1.  [11.1 Où trouver Studio (et pourquoi le premier soir fait mal)](#loc-78)
    2.  [11.2 Une calculatrice bricolée](#loc-79)
    3.  [11.3 Cycle de vie : pourquoi une activité n’est pas « juste main »](#loc-80)
    4.  [11.4 Une liste de tâches sur le téléphone — une esquisse, pas un troisième manuel](#loc-81)
    5.  [11.5 Manifest, strings et une deuxième porte](#loc-82)
    6.  [11.6 Gradle : pourquoi la flèche verte réfléchit parfois une demi-heure](#loc-83)
    7.  [11.7 Mémoire de rotation et SharedPreferences sans mysticisme](#loc-84)
    8.  [11.8 Le téléphone comme client de votre serveur](#loc-85)
    9.  [11.9 Kotlin depuis le même bouton, pas depuis un nouveau manuel](#loc-86)
    10. [11.10 Un entretien depuis un téléphone, si l’écoutille est devenue une porte](#loc-87)
    11. [11.11 Ensuite — la doc, pas un troisième manuel](#loc-88)
12. [12 Réponses](#loc-89)
13. [13 Annexes](#loc-90)
    1.  [13.1 A. Une semaine sur une serviette](#loc-91)
    2.  [13.2 B. Antisèche pour le couloir avant l’entretien](#loc-92)
    3.  [13.3 C. Quoi lire encore, si vous ne vous ennuyez pas encore](#loc-93)
    4.  [13.4 D. Le colocataire IA](#loc-94)
    5.  [13.5 E. Sur la copie](#loc-95)
    6.  [13.6 F. Mac, Windows, WSL — antisèche de commandes](#loc-96)
    7.  [13.7 G. Si vous êtes vraiment coincé](#loc-97)
    8.  [13.8 H. Ce qui compte comme « j’ai fini le livre »](#loc-98)
14. [14 Glossaire de la station](#loc-99)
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
    17. [14.17 repository](#loc-116)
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
    35.  [14.35 equals](#loc-134)
    36.  [14.36 thread](#loc-135)
    37.  [14.37 port](#loc-136)
    38.  [14.38 localhost](#loc-137)
    39.  [14.39 API](#loc-138)
    40.  [14.40 REST](#loc-139)
    41.  [14.41 bytecode](#loc-140)
    42.  [14.42 annotation](#loc-141)
    43.  [14.43 DTO](#loc-142)
    44.  [14.44 IDE](#loc-143)
    45.  [14.45 PATH](#loc-144)
    46.  [14.46 stdin / stdout](#loc-145)
    47.  [14.47 hash](#loc-146)
    48.  [14.48 N+1](#loc-147)
    49.  [14.49 garbage collector](#loc-148)
    50.  [14.50 endpoint](#loc-149)
    51.  [14.51 entity](#loc-150)
    52.  [14.52 primary key](#loc-151)
    53.  [14.53 foreign key](#loc-152)
    54.  [14.54 log](#loc-153)
    55.  [14.55 pom.xml](#loc-154)
    56.  [14.56 Spring](#loc-155)
    57.  [14.57 constructor](#loc-156)
    58.  [14.58 static](#loc-157)
    59.  [14.59 package](#loc-158)
    60.  [14.60 import](#loc-159)
    61.  [14.61 boolean](#loc-160)
    62.  [14.62 String](#loc-161)
    63.  [14.63 int](#loc-162)
    64.  [14.64 array / list](#loc-163)
    65.  [14.65 404 / 500](#loc-164)
    66.  [14.66 cookie / session / JWT](#loc-165)
    67.  [14.67 curl](#loc-166)
    68.  [14.68 WSL](#loc-167)
    69.  [14.69 SDK](#loc-168)
    70.  [14.70 JAR](#loc-169)
    71.  [14.71 classpath](#loc-170)
    72.  [14.72 new](#loc-171)
    73.  [14.73 migration](#loc-172)
    74.  [14.74 replica](#loc-173)
    75.  [14.75 offset](#loc-174)
    76.  [14.76 consumer group](#loc-175)
    77.  [14.77 CI](#loc-176)
    78.  [14.78 linter](#loc-177)
    79.  [14.79 PR](#loc-178)
    80.  [14.80 rebase](#loc-179)
    81.  [14.81 conflict](#loc-180)
    82.  [14.82 8080](#loc-181)
    83.  [14.83 CORS](#loc-182)
    84.  [14.84 lazy](#loc-183)
    85.  [14.85 eager](#loc-184)
    86.  [14.86 NULL](#loc-185)
    87.  [14.87 schema](#loc-186)
    88.  [14.88 environment variable](#loc-187)
    89.  [14.89 working directory](#loc-188)
    90.  [14.90 branch](#loc-189)
    91.  [14.91 0.0.0.0](#loc-190)
    92.  [14.92 override](#loc-191)
    93.  [14.93 interface](#loc-192)
    94.  [14.94 401 / 403](#loc-193)
    95.  [14.95 volume](#loc-194)
    96.  [14.96 healthcheck](#loc-195)
    97.  [14.97 timeout](#loc-196)
    98.  [14.98 idempotent](#loc-197)
    99.  [14.99 prepared statement](#loc-198)
    100. [14.100 record](#loc-199)
    101. [14.101 CLOS](#loc-200)
    102. [14.102 macro](#loc-201)
    103. [14.103 live image](#loc-202)
15. [15 Journal de bord de la station MODULE](#loc-203)
    1.  [15.1 Quart 1. Une énergie qui s’échappe](#loc-204)
    2.  [15.2 Quart 2. Les compartiments sont un graphe, pas un couloir de brochure](#loc-205)
    3.  [15.3 Quart 3. Les notes de Щ et une tasse](#loc-206)
    4.  [15.4 Quart 4. Cinq pièces, une fuite](#loc-207)
    5.  [15.5 Quart 5. Sauver le monde, ou le sommeil mangera la purée](#loc-208)
    6.  [15.6 Quart 6. Une carte sur une serviette et un petit coup « malin »](#loc-209)
    7.  [15.7 Quart 7. Une mini-boucle « le jeu se demande à lui-même »](#loc-210)
    8.  [15.8 Quart 8. Une machine à café qui ment](#loc-211)
    9.  [15.9 Quart 9. Antenne et cargaison — le graphe grandit sans image](#loc-212)
    10. [15.10 Quart 10. Deux bugs qui ressemblent à « Lisp est cassé »](#loc-213)
    11. [15.11 Quart 11. Gel sur l’antenne — réparer comme on se bat](#loc-214)
    12. [15.12 Quart 12. Ce qu’il y a dans la sauvegarde, syllabe par syllabe](#loc-215)
    13. [15.13 Pourquoi c’était là](#loc-216)
16. [16 Macros et CLOS : la station apprend de nouveaux mots](#loc-217)
    1.  [16.1 Pourquoi une macro, s’il y a une fonction](#loc-218)
    2.  [16.2 CLOS : des objets dont les méthodes vivent dehors](#loc-219)
    3.  [16.3 Macro + CLOS : ne les mélangez pas la première nuit](#loc-220)
    4.  [16.4 Comment ça rime avec Java, sans sermon](#loc-221)
    5.  [16.5 Casses typiques](#loc-222)
    6.  [16.6 Un programme qui ne demande pas de redémarrage](#loc-223)
    7.  [16.7 Cent millions de miles et un REPL](#loc-224)
    8.  [16.8 Lisp et l’intelligence artificielle, l’originale](#loc-225)
    9.  [16.9 Pourquoi Lisp, alors. Un bilan, pas un sermon](#loc-226)
    10. [16.10 Ce qu’il ne faut pas emporter au travail demain](#loc-227)
    11. [16.11 Si on vous demande à table pourquoi les parenthèses](#loc-228)
17. [17 Labo : encore du Java à la main](#loc-229)
    1.  [17.1 Labo 1. Tableau de bord de la station, avec des erreurs comme les gens](#loc-230)
    2.  [17.2 Labo 2. JSON à la main et une mention de Jackson](#loc-231)
    3.  [17.3 Labo 3. HTTP sans Spring : HttpClient et la cuisine d’autrui](#loc-232)
    4.  [17.4 Labo 4. Coller le tout : le tableau de bord sait enregistrer et envoyer une lettre](#loc-233)
    5.  [17.5 Assembler le tableau de bord entier, sans héroïsme](#loc-234)
    6.  [17.6 Ce qui doit rester dans les doigts](#loc-235)
18. [Copyright et licence](#loc-236)

## 1 Comment lire ce livre

Si vous attendiez une préface sur les « compétences » et les « trajectoires d’apprentissage » — mauvais livre. Celui-ci parle de passer six mois à jouer avec des parenthèses, à réparer une station spatiale imaginaire et, en parallèle, à construire en Java quelque chose dont on n’ait pas honte en entretien.

Une soirée d’étude ordinaire fait environ **deux heures quarante**. Les chapitres mensuels couvrent plusieurs semaines ; n’en avalez pas un d’une traite. Pas « terminer le module ». Faites le morceau d’aujourd’hui. Le thé est permis. Les biscuits sont même souhaitables : un cerveau qui apprend les parenthèses brûle du glucose comme le réacteur de la station MODULE.

En six mois, cela peut faire grandir une personne que les entreprises embauchent comme junior. Mais seulement si la mesure n’est pas « j’ai lu le chapitre », mais « ça a tourné, et je l’ai poussé quelque part ».

Lire tout le livre en un week-end, hocher la tête et le fermer — il ne se passe presque rien. Ce n’est pas un reproche. C’est de la physique. La programmation vit dans les doigts et dans les erreurs, pas dans le sentiment « j’ai à peu près compris ». Compris veut dire que vous avez **changé** l’exemple, qu’il a cassé, que vous l’avez réparé, et que vous pouvez dire à un voisin **pourquoi** il a cassé.

### 1.1 Pourquoi apprendre des langages s’il y a l’IA

L’IA le fera. Un service, un test, même un README où vous « connaissez Kafka avec assurance ». Vite. Parfois même juste.

Le piège, c’est la question. Le modèle répond à ce que vous avez demandé. « Écris-moi un backend » — vous obtenez une cathédrale sans plan d’évacuation. « Pourquoi ai-je obtenu 12 en additionnant 1 et 2 » — vous obtenez une réponse correcte **si** vous savez déjà qu’un nombre et une chaîne sont des choses différentes. Ça ne vient pas du chat. C’est le socle : une variable, une erreur, un fichier n’est pas une base de données, un test n’est pas un rituel.

Sans le socle, impossible de poser la bonne question. Vous demanderez « fais que ça marche » et vous resterez assis dans le code d’autrui comme dans un compartiment sombre sans lampe. En entretien, c’est à **vous** qu’on demandera la lampe. Certains entretiens autorisent l’IA ; d’autres non. Dans les deux cas, il faut savoir tenir la lampe.

Ralentissez

L’IA accélère celui qui voit **où regarder**. Celui qui ne voit pas, elle le conduit au dépôt d’un autre et l’y laisse seul.

### 1.2 Deux langages, et ce n’est pas de la confusion

**Lisp** n’est pas là pour le CV. Presque personne ne veut de Lisp sur un CV, et c’est merveilleux : on peut faire des bêtises. Quarante minutes. Lisez un morceau → tapez-le dans le REPL → **cassez-le forcément et réparez-le** → écrivez une petite chose à vous. Si vous ne l’avez pas cassé — vous ne pratiquiez pas, vous regardiez. Regarder une émission de soudure et souder vraiment sont des métiers différents. L’essentiel : ne pas transformer Lisp en notes de cours. Des notes de cours sur les parenthèses ne sont plus des parenthèses.

**Java**, c’est ce pour quoi on vous paiera plus tard. Deux heures. Vingt minutes à regarder comment une idée est construite, et une heure et demie à la faire marcher **sur votre machine**. Erreurs, doc, Stack Overflow, question bête au chat d’à côté — pas un échec. C’est le métier, simplement sans le salaire. Le salaire apparaît quand on cesse de s’évanouir devant les messages d’erreur.

**SICP** n’est pas au programme. Pour un débutant, c’est un manuel d’anatomie à la place d’une cuisine : utile, mais on veut manger maintenant. Vous l’ouvrirez quand vous heurterez vous-même un mur : « la récursion, c’est de la magie ? » — et soudain le livre sec devient intéressant. Pas avant. Ouvrez-le la première semaine et vous risquez de détester Lisp, vous-même et les livres en général. Ne le faites pas.

Ralentissez

Lisp répond à « comment ça marche **au fond** ? » Java répond à « comment je me fais **payer** pour ça ? » Ils ne se battent pas. Ils vivent à des heures différentes de la journée, comme le thé et le café. Les mélanger dans une même tasse n’est pas interdit, mais le goût sera bizarre.

### 1.3 Comment vivre une semaine

Aujourd’hui sur la station ·  2 h 40 min

**Lun–jeu :** 40 min de Lisp + 120 min de Java.  
**Vendredi :** Lisp, et Java — finir ce qui s’est défait pendant la semaine. Pas de nouveaux manuels.  
**Samedi :** deux ou trois heures sur **votre** projet seulement. Musique permise. « Encore un chapitre de théorie », non.  
**Dimanche :** une promenade. Ou un petit sabotage de la boîte à la fin de la leçon : un serveur bricolé, du HTTP à la main, votre propre parodie de base de données. Pas un troisième chapitre.

Le vendredi est ennuyeux exprès. Un débutant, le vendredi, ouvre « encore un guide Kafka » parce que le travail de la semaine n’est pas fini et qu’il a honte. Ne le faites pas. Finissez la semaine. La honte passe. Une bouillie de trois serveurs à moitié écrits, non.

Le samedi est sacré. Ce n’est pas « encore des leçons ». C’est **votre** station : un TODO, un task-manager, n’importe quoi qu’on peut toucher du doigt en disant « c’est moi qui ai fait ça ». Si la théorie mange le samedi, dans trois mois vous aurez des notes et pas de dépôt. Les RH ne clonent pas les notes.

Le dimanche, vous pouvez marcher. Sérieusement. Le cerveau finit son câblage pendant que vous allez chercher du pain. Ouvrez le chapitre quatre à la place du pain et lundi vous aurez un embrouillamini dans la tête et une rancune contre les parenthèses.

Loi de la station

Une chose apprise — aussitôt dans le code. Ne lisez pas deux heures sur le stockage Spring. Au bout de vingt minutes : « bon, ça doit maintenant apparaître dans **mon** projet ». Puis laissez-le jeter des erreurs. C’est le dessein.

Loi de la station

Tant que vous n’avez pas écrit un programme normal jusqu’au bout (base de données, endpoints qu’on peut frapper), pas de « microservices ». Sinon vous apprendrez le mot Kafka et le prononcerez d’un air intelligent sans savoir pourquoi il est là.

Loi de la station

Le plan est une carte au trésor, pas le règlement d’une sentinelle. Coincé trois jours sur Hibernate — normal, la station aussi est toujours en réparation. Accroché à Lisp et vous écrivez un petit langage — écrivez-le. N’abandonnez pas Java entièrement, mais tuer la curiosité pour une case à cocher est stupide.

### 1.4 À peu près jusqu’où vous rampez

Ce n’est pas un examen. C’est « si c’est à peu près comme ça — vous n’inventez pas ».

| **Semaine** | **À peu près, vous pouvez** |
|----------|-------------------------------------------------------------------------|
| 4        | Votre propre programme Java, et il vit sur GitHub |
| 8        | Un petit serveur web que vous lancez vous-même |
| 12       | Un vrai backend : tâches, base de données, créer/lire/mettre à jour/supprimer |
| 16       | En entretien sur Java et SQL, vous ne vous taisez pas et n’inventez pas |
| 20       | Un cache ou une file **dans votre code**, plus Docker |
| 23       | Des dépôts dont vous n’avez pas honte dans un e-mail |
| 26       | Vous allez en entretien au lieu de « j’apprends encore un peu Kafka » |

Pas de GitHub en semaine quatre — ne lisez pas Spring. Revenez et poussez. Pas de base de données en semaine douze — ne lisez pas Redis. La base compte plus que le mot à la mode. Le tableau ment dans un seul sens : il est **optimiste**. La vraie vie prend parfois une semaine de retard. Ce n’est pas un échec tant que vous réparez la chose en cours, au lieu de collectionner les chapitres comme des autocollants.

### 1.5 Que faire d’un chapitre

1.  Lisp : lisez, lancez, **changez**, écrivez le vôtre.
2.  Java : un peu de théorie, puis le projet pour le reste de la soirée.
3.  Quêtes. Vous d’abord. Réponses à la fin du livre. Regarder avant vingt minutes de douleur obstinée est permis, mais alors le cerveau ne reçoit rien.
4.  Un commit. Même tordu. Surtout tordu.

L’IA est un colocataire qui a déjà vu ça : « pourquoi ça ne compile pas », « c’est quoi ce mur de glyphes dans l’erreur ». Pas un génie : « écris-moi un service ». Vérifiez à l’avance les règles de l’entretien sur le génie. Avec ou sans lui, il faudra peut-être expliquer pourquoi ce champ est là.

Mauvaise idée

Si le colocataire IA vous a écrit la moitié de `TaskService` et que vous ne pouvez pas expliquer à voix haute pourquoi `strip()` est sur le titre — ce n’est pas votre code. C’est du code qui vit dans votre dossier. On n’embauchera pas le dossier. On vous embauchera, vous.

### 1.6 Si la vie a mangé la journée

Mardi manqué — mercredi, ne lisez pas mardi **et** mercredi. Lisez mardi. Mercredi peut attendre. Trois chapitres le samedi, ce n’est pas un exploit, c’est un embrouillamini dans la tête : les parenthèses se mêlent aux annotations et vous déciderez « je suis stupide ». Vous n’êtes pas stupide. Vous avez simplement nourri le cerveau de trois dîners à la fois.

Deux semaines manquées — ouvrez la dernière leçon qui **tournait**, et votre dépôt. Pas « depuis le début, j’ai tout oublié ». Vous n’avez pas tout oublié. Vous avez oublié des détails. Les détails reviennent plus vite qu’il n’y paraît si le code est vivant.

Malade, au travail, en train de réparer des toilettes — la station MODULE aussi se tait parfois des semaines. Puis elle clignote de nouveau en jaune. Vous aussi, vous pouvez.

### 1.7 Un tas de dossiers à la fin du semestre

``` text
github.com/<your-handle>
├── java-basics        # month one: console, lists, files
├── lisp-experiments   # station MODULE and other mischief
├── task-manager       # the main thing: server + database + tests
├── shop               # a second one, if you aren't bored
└── mini-lisp          # your tiny language (optional, but nice)
```

Dans chaque README — ce que c’est, comment le lancer, quelques exemples. Une sortie de terminal honnête vaut mieux qu’une « architecture » dessinée à minuit.

Cachez-le sur GitHub

Faites deux dépôts **aujourd’hui**, même s’il n’y a qu’une ligne dedans. Un GitHub vide à la fin du mois ressemble à « j’allais le faire ». Un GitHub tordu mais non vide ressemble à « je l’ai fait ». On embauche les seconds.

### 1.8 Ce que ce livre n’a pas, et ce n’est pas un bug

Pas de « devenez senior en 21 jours ». Pas de Kubernetes au chapitre un. Pas de promesse d’offre à une date. Il y a un emploi du temps, une station, des parenthèses et Java 21.

Pas de bonne réponse à « IntelliJ ou VS Code ». Il y a « installez-en un et écrivez ». Les guerres d’éditeurs sont un hobby pour les gens qui ont déjà un travail.

Pas de développement mobile sur le chemin principal. Il y a une écoutille de secours à la fin : Android, si les offres backend regardent à travers vous. Même Java. Écran différent.

### 1.9 Comment savoir qu’un chapitre est « passé »

Pas « j’ai lu jusqu’au bout ». Au moins un des trois :

- Vous avez changé l’exemple pour qu’il fasse **quelque chose d’un peu différent**, et ça tourne.
- Vous pouvez dire avec vos mots ce qui cassera si on retire cette ligne.
- La quête est résolue à la main, pas en collant la réponse — tordu, c’est bien.

Si aucun — le chapitre n’est pas encore passé. C’est normal. Relisez un morceau, pas tout le livre. On répare aussi la station capteur par capteur, pas en reconstruisant depuis la quille à chaque quart.

## 2 Pourquoi devenir programmeur, au fond

Un programmeur n’est pas une personne qui a mémorisé un langage. Un programmeur est une personne qui dit au matériel « fais comme ça », le matériel fait comme **ça**, et alors l’enquête commence. Langages, frameworks, bases de données — des tournevis. Le métier, c’est la boucle :

1.  Comprendre ce qu’on veut (parfois — ce que vous voulez).
2.  Découper en morceaux qu’une machine peut faire.
3.  Écrire.
4.  Voir que ça fait quelque chose de faux ou que ça plante.
5.  Réparer.
6.  Encore. Encore. Encore.

Au travail, c’est pareil, sauf que les morceaux sont ceux d’autrui, les délais ceux d’autrui, et que des gens sont assis à côté qui ont attrapé le même endroit cent fois. On ne vous embauche pas pour un certificat de cours en ligne. On vous embauche parce que vous pouvez **traîner un petit morceau jusqu’à ce qu’il marche**, puis raconter, avec vos mots, ce que vous avez fait.

C’est plus terne que les films. Dans les films, un hacker en sweat à capuche noir craque le Pentagone en trois secondes. Au travail, un junior passe quarante minutes sur pourquoi le bouton Enregistrer n’enregistre pas, et la cause est un espace final. Puis il répare. Puis il écrit un test pour que l’espace ne revienne pas. Puis il boit du thé. C’est ça, le métier. Si cette journée vous énerve déjà — ce n’est peut-être pas votre travail. Si cette journée ressemble à un artisanat ordinaire — bienvenue à bord.

### 2.1 Des mythes à expulser par le sas

**« Il faut un esprit mathématique. »** Il faut la volonté d’avoir l’air stupide à voix haute. L’algèbre aide parfois. L’obstination aide tous les jours. Une personne qui n’a pas honte d’écrire sur papier « ce que je viens de faire » dépasse un génie trop timide pour demander.

**« Il faut dix langages. »** Il en faut un assez bien pour que mentir dedans soit embarrassant, et la capacité d’en ouvrir un deuxième quand il le faut. Ce livre en prend deux : Lisp — pour ne pas s’ennuyer, Java — pour être embauché. Dix langages sur un CV sans dépôt ressemblent à dix tournevis sans manche.

**« La théorie d’abord, la pratique ensuite. »** D’abord la pratique sur un petit morceau, puis la théorie qui **explique** pourquoi le morceau a marché. Sinon la théorie est un livre audio pour s’endormir.

**« Les vrais programmeurs ne googlent pas. »** Les vrais programmeurs googlent mieux. La différence : ils comprennent ce qu’ils ont collé, et ils peuvent en jeter la moitié.

**« Un junior ne peut pas se passer de Kafka. »** Un junior ne peut pas se passer d’un programme qui tourne. Kafka peut attendre. Il ne va nulle part, malheureusement.

### 2.2 Ce qu’on regarde vraiment

Les offres d’emploi sont écrites comme des formules magiques : Kafka, k8s, microservices, « un an d’expérience ». Pendant les quatre premiers mois, vous pouvez les sauter — c’est du marketing et la peur des RH. Le filtre vivant est presque toujours plus terne :

- Java : types, listes, en quoi `equals` diffère de `==`, exceptions, objets.
- HTTP : méthodes, statuts, JSON.
- SQL : un select avec un join, pourquoi une clé, pourquoi un index.
- Spring Boot : le contrôleur prend HTTP, le service tient les règles, le repository parle à la base, la transaction est sur le service.
- Git : commits, un diff, ne pas s’évanouir devant une branche.
- Votre propre projet, que vous pouvez raconter en trois minutes **sans notes**.

Kafka sur le CV et un dépôt vide — ça se voit tout de suite. Un cours sans GitHub — pareil.

Ralentissez

La personne en face ne vérifie pas si vous avez mémorisé le mot « microservice ». Elle vérifie si vous vous effondrerez quand on vous donnera un ticket « le bouton enregistre un nom vide » et un morceau de code d’autrui. Si vous avez déjà fait ça **pour vous-même** — vous n’êtes pas le débutant qu’elle craint. Vous êtes le débutant qu’elle peut former.

En entretien, on demande souvent d’écrire une boucle, d’expliquer JOIN et de parler de votre dépôt. Trois choses. Pas « concevez YouTube ». Si vous pouvez faire ces trois choses sans panique — vous êtes déjà passé devant la moitié des e-mails que les RH jettent pour « j’ai suivi un cours, diplôme joint ».

### 2.3 À quoi ressemble une journée après l’embauche

Pas Hollywood. Un test a échoué. Ticket : « le bouton enregistre un nom vide ». Vous lisez le code d’autrui. Vous écrivez vingt lignes. Vous discutez du nom d’un champ. Un appel où vingt minutes partent sur `cancelled` : statut ou table séparée ? Déjeuner. Un autre ticket. Ce n’est pas tout le métier. C’est **l’amarrage** : ça secoue, mais vous êtes déjà sur la station.

Parfois la journée est belle : vous avez trouvé pourquoi la prod déraille le lundi, et c’était un fuseau horaire. Parfois la journée est bête : renommer un champ à cinq endroits. Les deux journées sont du travail. Ne romantiser que les belles, c’est s’épuiser au troisième mois, quand les belles sont rares.

On vous demandera « alors, niveau délais ? ». Un honnête « je ne sais pas, voici ce que j’ai déjà fait » vaut mieux que le théâtre du « tout va très bien ». La station aime les capteurs, pas l’optimisme sans chiffres.

### 2.4 Où ça grandit, si on ne fuit pas dans les bois


Plus loin, si vous ne restez pas coincé à copier des annotations :

- **Développeur mid-level** — on vous confie une tranche du système, pas un bouton. Vous dites déjà « c’est une mauvaise idée » et parfois on écoute. Le salaire monte. Le tas de messages Slack ne diminue pas.
- **Senior** — les gens viennent avec une question, pas un ticket prêt. Vous décidez **quoi** construire, pas seulement **comment** écrire la boucle. Le salaire grandit plus vite que les cheveux. Un devoir désagréable apparaît : arrêter les mauvaises idées des autres, y compris les vôtres d’hier.
- **Architecte** — vous décidez comment la station est construite : quels compartiments existent, comment ils s’amarrent, ce qui arrive si cette écoutille s’ouvre. Les flèches du schéma sont l’effet secondaire. Le travail, ce sont les décisions qui déterminent si la station se désagrège dans six mois ou non. Parfois vous discutez de savoir si Kafka est nécessaire **cette fois**, pour une raison.
- **Manager** — si soudain vous ne voulez plus de code. Alors réunions et « alors, niveau planning ? ». Même `loop`, seulement les arguments sont des gens, et ils renvoient `nil` moins souvent qu’ils ne le promettent. Ce n’est pas dans ce manuel, et nous avons tous soupiré de soulagement.

Ce livre est la première écoutille. Le reste arrive tout seul si vous n’arrêtez pas de réparer des choses.

La première semaine, `Hello` doit s’imprimer. Une carrière est ce qui pousse d’un tas de soirées, pas une diapositive étiquetée « trajectoire ».

### 2.5 Pourquoi Lisp, alors

Parce que la rampe vers Java se transforme facilement en six mois d’annotations `@Autowired` et un souhait tranquille d’aller vivre dans les bois. Lisp dans un REPL montre les mêmes idées nues : une liste, une fonction, la récursion, « les données sont aussi du code ». Jouez avec les listes et `ArrayList` et JSON cessent d’être des hiéroglyphes. Quarante minutes par jour — pour ne pas détester la programmation au troisième mois de Spring.

Sur un CV, vous pouvez glisser Lisp dans « je sais aussi ». On ne demandera pas en entretien. Bien. On demandera `HashMap`. Et `HashMap`, après une alist en Lisp, n’est plus de la magie, c’est une poche avec des étiquettes, seulement rapide.

Lisp soigne aussi la peur des erreurs. Dans le REPL, vous cassez — vous recevez un message, vous réparez, vous vivez. Pas de build de cinq minutes pour apprendre que vous avez oublié une parenthèse. Ce réflexe (« cassé → lire → réparer ») vous sauvera plus tard en Java, où le build prend cinq minutes et l’erreur est une parenthèse manquante.

### 2.6 Six mois, c’est dense

En semaine : deux heures quarante. Plus le samedi. Si à la semaine douze vous n’avez pas votre propre serveur avec une base de données — ne bricolez pas Kafka, finissez le serveur. La curiosité coûte moins cher qu’un mois perdu. Une semaine manquée — ne lisez pas trois chapitres le samedi, ce n’est pas un exploit, c’est un embrouillamini dans la tête. Prenez la leçon en cours et votre projet.

Six mois × environ six soirées × deux heures quarante — ça fait beaucoup d’heures. Assez pour que les doigts se souviennent. Pas assez pour devenir quelqu’un qui « a déjà tout vu ». Et vous n’en avez pas besoin. On embauche les juniors non pour « tout vu ». On les embauche pour « je vois, je répare, je raconte ».

Si vous travaillez à plein temps ailleurs — six mois peuvent s’étirer à huit. Bien. Le calendrier du livre est un plan, pas le minuteur d’une bombe. La station MODULE n’a pas été construite sur un sprint Jira non plus, à en juger par le ruban adhésif.

### 2.7 Sur la copie

Les réponses des autres — après votre propre tentative. Au travail, vous googlerez tous les jours, c’est normal. La différence est de savoir si vous pouvez **lire** ce que vous avez collé et changer une ligne sans effondrer le reste.

Copier une quête depuis les réponses dès la première minute, c’est comme chercher un mot croisé et décider qu’on est intelligent. On a l’impression d’avoir compris. Non. Dans un mois, le mot croisé de l’entretien n’aura pas de réponses à la fin du livre.

Regarder après vingt minutes de tentatives ratées — bien. Vous avez déjà réfléchi. Le cerveau a reçu la requête. Alors la réponse **atterrit**, au lieu de passer en volant.

Le code de ce livre — dans vos dépôts d’étude, s’il vous plaît. Les livres des autres et les dépôts commerciaux — ne les faites pas passer pour les vôtres. La station est déjà au ruban adhésif ; sautons les procès et les mensonges de CV. Les mensonges en orbite finissent par un sas ouvert.

## 3 Comment marche un ordinateur quand on n’est pas encore programmeur

Ce chapitre est pour quelqu’un qui n’a jamais écrit de programme. Jamais. Si vous avez déjà installé un JDK et bataillé avec `PATH`, survolez-le et allez à l’atelier. Si le mot `terminal` sonne comme une menace de film de hackers — asseyez-vous. Le thé est permis. Une combinaison spatiale n’est pas requise.

La station MODULE pend en orbite et fait semblant d’être intelligente. Elle est bête comme un marteau. Un marteau ne réfléchit pas non plus. Il frappe là où vous l’avez envoyé, même si vous l’avez envoyé dans votre pouce. Un ordinateur, c’est pareil : il obéit **exactement**, pas « ouais, j’ai compris l’idée ».

Ce qui suit est lent. Pas d’électronique numérique, pas d’architecture von Neumann au tableau, pas le sentiment d’avoir manqué la première semaine d’université. Juste une cuisine, un garde-manger et une fenêtre noire qui, allez savoir pourquoi, fait peur à tout le monde.

Ralentissez

Si un paragraphe n’a pas fait tilt — lisez-le à voix haute. L’ordinateur ne sera pas offensé. Il ne ressent rien. C’est son super-pouvoir et sa malédiction.

### 3.1 Une boîte qui obéit, bêtement

Un ordinateur est une boîte. Dedans : des moteurs en sable (presque vrai : les puces sont en silicium). Dehors : des boutons, un écran, parfois un autocollant « ne pas verser de café ». Vous lui dites quoi faire. Il fait **exactement ça**.

« Exactement ça », c’est le piège.

Dites à un humain « mets la bouilloire ». Il la remplira, l’allumera, attendra, criera « prêt ». Pour un ordinateur, il faut épeler :

1.  Vérifier que la bouilloire existe. Sinon — le dire et s’arrêter.
2.  Prendre la bouilloire.
3.  S’il n’y a pas d’eau — remplir.
4.  S’il y a trop d’eau — verser le surplus.
5.  La poser sur sa base.
6.  L’allumer.
7.  Attendre qu’elle bouille **ou** que cinq minutes passent.
8.  L’éteindre.

Oubliez l’étape 1 et le programme essaie de prendre une bouilloire inexistante. La mort thermique de l’univers peut attendre ; réparez d’abord la garde. Oubliez l’étape 4 et vous inonderez la cambuse. Oubliez « éteindre » et la résistance grille, et l’ingénieur de vol deviendra très éloquent.

Ce n’est pas une métaphore « pour enfants ». C’est le travail. Un programmeur est une personne qui écrit des listes comme ça puis se demande quelle étape elle a oubliée.

Loi de la station

L’ordinateur ne devine pas. Il n’a pas « à peu près compris ». Ou l’instruction est là, ou elle n’y est pas. Il n’y a pas de troisième option, même si vous avez demandé très poliment.

Sur la station MODULE, ça ressemble à ceci. Vous écrivez : « ouvre le sas ». Le matériel ouvre le sas. Il ne demandera pas « quelqu’un porte-t-il une combinaison ? » — pas sauf si vous l’avez écrit. C’est pourquoi la moitié des programmes sur Terre ne sont pas « fais la chose », mais « fais la chose, **et vérifie que nous ne tuons pas tout le monde** ».

L’instruction s’appelle un **programme**. Mot effrayant, objet simple : du texte (ou presque du texte) que la boîte sait exécuter. Tant qu’elle ne sait pas — c’est juste une lettre à vous-même.

Nous n’écrivons pas encore de programmes. D’abord, regardons **où** ils vivent et **qui** les cuisine.

### 3.2 La cambuse de la station

Imaginez la cambuse de MODULE. Pas un datacenter. Une cambuse.

**Le cuisinier** est le processeur, le CPU. Il ne stocke rien longtemps. Il **fait** : coupe, remue, compte, compare. Très vite, très oublieux. Détournez le regard — il ne se souvient déjà plus de la quantité de sel. Il y a donc un comptoir à côté de lui.

**Le comptoir** est la RAM. Ce avec quoi le cuisinier travaille **maintenant**. Couteaux, un bol, une recette ouverte, un oignon à moitié coupé. Lumières éteintes sur la station — tout est balayé du comptoir. La recette dans la tête du cuisinier a disparu aussi : le CPU n’a pas de « tête pour demain ».

**Le garde-manger** est le disque. Disque dur, SSD, « stockage du portable », clé USB — pour l’instant c’est une seule chose : l’endroit où les affaires sont encore après l’extinction des lumières. Bocaux de céréales, bocaux de programmes, bocaux de vos photos de vacances, que la station n’approuve pas. Aller chercher un bocal au garde-manger est plus lent que prendre un bol sur le comptoir. Le cuisinier ne sprinte donc pas au garde-manger pour chaque cuillère.

**La recette** est le programme. Du texte : quoi faire de l’oignon. La recette vit dans le garde-manger (un fichier sur disque). Quand vous « ouvrez un programme », quelqu’un copie la recette sur le comptoir, et le cuisinier commence à travailler d’après elle.

Ralentissez

Un fichier sur disque est un bocal dans le garde-manger. Un programme en cours est le ragoût qu’on remue **maintenant** sur le comptoir. Ce sont des choses différentes. Un bocal peut rester des années. Le ragoût refroidit dès qu’on éteint le feu.

Quelques invités de plus dans la cambuse, brièvement, sans visite de l’usine :

- **Écran et clavier** — une fenêtre sur la cambuse, et la bouche avec laquelle vous criez au cuisinier. La souris est un doigt qui touche des images.
- **Le réseau** — un ascenseur vers d’autres cuisines. Plus tard. Il y aura du courrier.
- **La carte graphique** — un cuisinier séparé pour les images. Ce livre n’en a presque jamais besoin. Qu’elle fasse frire ses propres images.
- **BIOS / firmware** — un mot sur la porte : « comment allumer le feu quand tout le reste dort encore ». N’y touchez pas tant que la station ne le demande pas.

Pourquoi un jeu saccade-t-il alors que le Bloc-notes non ? Il y a un cuisinier (bon, plusieurs mains, mais pas l’infini). Le comptoir est petit. Si la recette est immense, certains bocaux doivent rester au garde-manger et être transportés aller-retour. On voit le transport : tout « réfléchit ». Ce n’est pas l’ordinateur qui ne vous aime pas. C’est le garde-manger qui est loin et le comptoir petit.

Mauvaise idée

« J’ai huit gigaoctets de RAM, je peux donc garder huit gigaoctets d’onglets. » Vous pouvez. Le cuisinier commencera à sprinter au garde-manger en permanence. Ça s’appelle le swap, et c’est triste. Fermez vingt chats. La station dira merci.

Un matin ordinaire ressemble à ceci :

1.  Vous allumez la boîte.
2.  Du disque s’élève le système d’exploitation — la recette maîtresse, qui laisse ensuite entrer les autres.
3.  Vous touchez une icône.
4.  Le système trouve le fichier dans le garde-manger, copie ce qu’il faut sur le comptoir, dit au CPU : « cuisine ».
5.  Le cuisinier cuisine jusqu’à ce que vous fermiez la fenêtre ou que le ragoût déborde (erreur, plantage, « ne répond pas »).

Une icône est une image. Une image ne calcule rien. Le fichier vers lequel l’image **pointe** calcule. Parfois elle pointe au mauvais endroit. Alors vous vous énervez contre l’image. Énervez-vous contre le chemin. Nous ferons les chemins.

![Les lumières sont revenues. Le ragoût non enregistré, non. La RAM de travail est volatile ; les fichiers enregistrés survivent normalement à une coupure.](assets/01-galley.jpg)

Les lumières sont revenues. Le ragoût non enregistré, non.
La RAM de travail est volatile ; les fichiers enregistrés survivent normalement à une coupure.

### 3.3 Fichiers, dossiers, un chemin, et la queue avec un point

Un fichier est un bocal avec un nom. Dedans : des octets. Nous toucherons les octets plus tard. Pour l’instant : un fichier **vit quelque part**. « Quelque part » est un arbre de dossiers.

Un dossier (catalogue, répertoire — même chose au quotidien) est une caisse qui contient des bocaux et d’autres caisses. Sur Mac on dit « dossier » ; dans le terminal, `directory`. Ne craignez pas les synonymes. Les commis du garde-manger adorent trois mots pour une étagère.

Un chemin est la façon de marcher de l’entrée du garde-manger au bocal.

Sur Mac et Linux (et dans WSL, qui est Linux en manteau Windows), un chemin ressemble à ceci :

``` text
/Users/vasya/dev/lisp-experiments/hello.lisp
```

Lisez de gauche à droite, comme un couloir de station :

- `/` — la racine, l’écoutille principale.
- `Users` — le compartiment des gens.
- `vasya` — votre cabine.
- `dev` — l’établi.
- `lisp-experiments` — la caisse aux parenthèses.
- `hello.lisp` — le bocal.

Sous Windows sans WSL, même sens, autre écriture :

``` text
C:\\Users\\vasya\\dev\\lisp-experiments\\hello.lisp
```

`C:` est un lecteur, comme un entrepôt séparé. Les barres obliques vont **dans l’autre sens**. Collez un chemin Linux dans le `cmd` natif et il se vexera. C’est pourquoi dans ce livre, sous Windows, nous entrons presque aussitôt dans WSL et écrivons les chemins avec des `/` ordinaires.

Mac, Windows, WSL

**Mac.** Terminal → chemin comme `/Users/…`. Dans Finder, vous pouvez glisser un dossier sur la fenêtre du terminal — il colle le chemin. Paresseux et correct.

**Windows + WSL2 (recommandé).** Dans Ubuntu, votre maison est `/home/vasya/…`. Le lecteur `C:` apparaît comme `/mnt/c/Users/…`. Vivez **dans** `/home`, pas sur `/mnt/c` : sinon Linux et Windows se battront sur les permissions et les fins de ligne comme deux mécaniciens pour une clé.

**Windows sans WSL.** L’Explorateur de fichiers montre `C:\\Users\\…`. PowerShell comprend les deux sortes de barres **parfois**. Ne tentez pas le destin : soit WSL, soit toujours des antislashs et des guillemets autour des chemins avec espaces.

Un espace dans un nom de dossier est un petit méchant. Le chemin `my project` est deux mots pour le terminal : `my` et `project`. Les guillemets sauvent : `\"my project\"`. Mieux encore — ne mettez pas d’espaces dans les dossiers d’étude. `lisp-experiments` sonne ennuyeux et ne mord jamais.

Un nom de fichier a souvent une queue : `.txt`, `.java`, `.lisp`, `.pdf`. C’est l’**extension**. Pas de magie. Pas un tampon de qualité. Juste un pacte : « devine d’après les dernières lettres avec quoi ouvrir ceci ».

- `note.txt` — « c’est du texte, ouvre-le dans un bloc-notes ».
- `Hello.java` — « c’est du texte, mais le compilateur Java pense que c’est sa recette ».
- `hello.lisp` — « c’est du texte, SBCL sera content ».
- `photo.jpg` — « ce n’est pas du texte, ne l’ouvre pas dans un bloc-notes, tu auras des ordures et des larmes ».
- `archive.zip` — « un paquet de fichiers dans un bocal, comprimé ».

Vous pouvez renommer `Hello.java` en `Hello.txt`. Les octets dedans **ne changeront pas**. Seule l’étiquette change. Un bloc-notes l’ouvrira et montrera le même code. `javac` peut se vexer : il cherche `.java`. Le système d’exploitation regarde la queue quand vous double-cliquez. Un programmeur regarde **dedans**, une fois dans le terminal.

Ralentissez

Une extension est une étiquette sur le bocal. Pas le goût du ragoût. Le ragoût, c’est le contenu. On peut coller une étiquette menteuse. C’est pourquoi un « fichier cassé » avec une queue `.mp3` arrive. Et l’inverse : une recette Java enregistrée en `.txt` reste une recette, le feu ne la reconnaîtra simplement pas à ses vêtements.

Les fichiers cachés sur Mac et Linux commencent par un point : `.gitignore`, `.ssh`. Finder en a honte. Le terminal les montre si vous demandez `ls -a`. Ce n’est pas une police secrète. C’est « n’encombre pas la liste ordinaire ».

Deux phrases que tout le monde confond :

- **File not found** — le chemin est faux : une faute de frappe, le mauvais dossier, le mauvais lecteur.
- **Permission denied** — le bocal est là, le commis du garde-manger ne vous laisse pas le toucher. Rare dans votre propre dossier d’étude. Dans les dossiers système comme `/usr`, `C:\\Windows` — ne jouez pas au héros, s’il vous plaît.

### 3.4 Le texte, et « l’ordinateur comprend »

Voici une surprise qui vous fait gagner un an de vie.

Presque tout ce que vous écrirez dans ce livre est du **texte**. Lettres, parenthèses, points-virgules. Le même genre de chose qu’une lettre à votre grand-mère, sauf que grand-mère n’exige pas `public static void`.

`Hello.java` s’ouvre dans un bloc-notes. `hello.lisp` aussi. `README.md` aussi. Même `.json`, `.xml` et `.html` — du texte. On peut lire du texte avec les yeux. On peut ruiner du texte avec un caractère en trop.

Un ordinateur « comprend » le texte autrement qu’un humain. Un humain voit « energy 80 » et devine le réacteur. Un ordinateur voit des octets, les transforme en nombres, les nombres en commandes. Si la recette a une faute de frappe — il ne la corrigera pas. Il dira « je n’ai pas compris » ou, pire, il aura compris **autre chose**.

Ralentissez

Il y a deux mondes.

Monde 1 : vous regardez un fichier et lisez des mots. C’est pour vous.

Monde 2 : un programme (compilateur, interpréteur, navigateur) **mange** ce texte selon des règles strictes. C’est pour lui.

« L’ordinateur a compris » veut dire : le programme mangeur a mâché le texte sans s’étouffer. Cela ne veut pas dire que le sens est bon. On peut parfaitement mâcher la recette « ouvre le sas sans vérification ». La station comprendra. L’équipage aussi, mais brièvement.

Les fichiers binaires ne sont pas du texte. Une image, de la musique, un programme compilé `Hello.class`, un document Word `.docx` (il fait semblant ; dedans, c’est du zip). Ouvrez-le dans un bloc-notes — un ragoût de glyphes. Ne réparez pas ce ragoût à la main. Les images ont d’autres outils. `.class` appartient à Java ; donnez-le à Java.

Pourquoi IntelliJ et VS Code, alors, si un bloc-notes sait faire du texte ? Parce qu’un éditeur de code surligne les parenthèses, râle sur les fautes de frappe, saute à l’erreur. Un bloc-notes est honnête, mais c’est comme réparer un réacteur avec un tournevis de lunettes. On peut. Une fois. Puis prenez une vraie clé.

Encore un pacte : l’**encodage**. Les lettres dans un fichier sont aussi des nombres. Il y aura un compartiment pour ça. Pour l’instant, retenez une chose : si vous avez ouvert un fichier et qu’au lieu de `naïve` vous voyez `naÃ¯ve` — personne n’a piraté la station. Deux commis du garde-manger lisent simplement les mêmes bocaux avec des tables différentes.

### 3.5 La fenêtre noire, ou pourquoi tout le monde a besoin d’un terminal

Un terminal est un programme où l’on **tape des commandes en texte**, au lieu de toucher des icônes. Le fond noir (ou gris foncé) est une habitude des années soixante-dix, quand les écrans étaient verts et le mobilier un cendrier. Vous pouvez le mettre en blanc. Les gens l’appelleront quand même « la fenêtre noire ».

Pourquoi, si vous avez Finder et l’Explorateur de fichiers ?

Parce qu’il est plus facile de dire à un programme « lance cette recette avec ces bocaux » que de dessiner un bouton pour chaque geste. `javac Hello.java` est une phrase. Dans un menu, ce serait : Fichier → Ouvrir → fouiller Dieu sait où → Build → si l’élément s’appelle autrement dans cette version → abandonner.

Aussi parce qu’une erreur dans le terminal est du **texte**. Du texte qu’on peut copier. Du texte qu’on peut chercher. Une image de « lampe rouge dans l’IDE » cache parfois le même texte à trois clics de côté. Apprenez à lire la fenêtre noire — et l’IDE devient un aide, pas un prêtre.

Loi de la station

Une commande est aussi un programme. `ls` est une minuscule recette : « montre ce qu’il y a dans la caisse ». Vous lancez des programmes toute la journée, même quand vous « ne programmez pas ».

L’idée principale du terminal, sans laquelle tout le reste est un cirque :

La fenêtre a un **dossier courant**. Current directory. « Où je me tiens dans le garde-manger. » Les commandes regardent **ici** par défaut. Pas « tout l’ordinateur ». Ici.

Montrez où vous vous tenez :

``` text
pwd
```

Print Working Directory. Imprimer le répertoire de travail. Sur Mac et dans WSL, c’est une commande sainte. La réponse ressemble à :

``` text
/Users/vasya/dev
```

ou

``` text
/home/vasya/dev
```

Dans PowerShell natif, `pwd` marche souvent aussi (c’est un alias). Si soudain non :

``` text
Get-Location
```

Montrez les bocaux dans la caisse courante :

``` text
ls
```

List. Une liste. Sur Mac et dans WSL, `ls` est natif. Dans PowerShell, `ls` est souvent là aussi (alias de `Get-ChildItem`). L’antique `cmd` adore `dir`. Si `ls` est introuvable — `dir`. Même sens : qu’est-ce qui traîne **ici**.

``` text
ls -la
```

Sous Linux/macOS : une liste détaillée, y compris les cachés avec un point. Colonnes de permissions, tailles, dates. Ne les mémorisez pas aujourd’hui. Sachez juste que `-la` veut dire « montre-moi honnêtement ».

Entrez dans une autre caisse :

``` text
cd lisp-experiments
```

Change Directory. Changer de répertoire. Maintenant `pwd` est différent, `ls` est différent. Vous vous êtes **déplacé**.

Un niveau plus haut :

``` text
cd ..
```

Deux points — « la caisse qui contient la caisse courante ». Comme « sortir dans le couloir ». Un point `.` veut dire « ici ». Pratique quand une commande veut un chemin : `./mvnw` veut dire « le fichier `mvnw` **dans ce** dossier ».

À la maison :

``` text
cd
```

ou

``` text
cd ~
```

Le tilde `~` est votre cabine : `/Users/vasya` ou `/home/vasya`. Pas la racine du lecteur. La cabine.

Un chemin absolu — depuis l’écoutille principale :

``` text
cd /Users/vasya/dev/java-basics
```

Un relatif — depuis là où vous vous tenez. Si vous êtes déjà dans `dev` :

``` text
cd java-basics
```

Les deux sont corrects. Perdu — `pwd`, puis réfléchissez.

Ralentissez

La plupart des « il ne trouve pas le fichier », c’est vous debout dans le mauvais dossier. Pas « l’ordinateur l’a effacé ». Pas « Java est cassé ». `pwd`, puis `ls`, puis panique. Sur la station, on appelle ce rituel « regarde à tes pieds ».

Faites une caisse :

``` text
mkdir java-basics
```

Un fichier vide (Mac / WSL) :

``` text
touch Hello.java
```

Dans PowerShell, `touch` peut manquer. Alors :

``` text
New-Item Hello.java
```

ou ouvrez un éditeur et enregistrez. Un fichier n’a pas à naître d’une commande. La commande est juste plus rapide.

Imprimez le contenu d’un fichier texte :

``` text
cat Hello.java
```

Dans PowerShell souvent `Get-Content Hello.java`, ou `cat` en alias. Si un ragoût de glyphes sort — soit ce n’est pas du texte, soit c’est l’encodage (voir plus bas).

Effacez l’écran quand la sortie est un ragoût :

``` text
clear
```

Dans PowerShell aussi `cls`. Les commandes ne sont pas supprimées de l’historique, seulement de vos yeux.

Historique : flèche haut. Répétez une commande sans la taper. Sur Mac et dans WSL, aussi Ctrl+R — recherche dans l’historique. Une drogue. Plus tard, vous ne pourrez plus vivre sans.

Interrompez un programme coincé qui inonde l’écran :

Ctrl+C. Pas copier (dans un terminal, copier est d’habitude Cmd+C / Ctrl+Shift+C, selon la fenêtre). Ctrl+C, c’est « stop, cuisinier, pose le couteau ».

Quitter certains programmes : `exit`, ou `(quit)` dans SBCL, ou Ctrl+D (fin d’entrée). Si rien n’aide — fermez la fenêtre. Force brute. Ça marche.

Mauvaise idée

Ne collez pas depuis Internet des commandes qui commencent par `rm -rf /` ou `del /s /q C:\\`. C’est « sortir tout le garde-manger par le sas ». Ce manuel ne vous les donne pas. Si quelqu’un l’a fait — ce n’est pas un mentor, c’est un plaisantin ou pire.

### 3.6 Trois fenêtres noires : Mac, PowerShell, Ubuntu dans WSL

Même idée : dossier courant, commandes, texte. Mobilier différent.

**Terminal sur Mac.** L’application Terminal. Dedans, d’habitude zsh (avant c’était bash — peu importe pour nous). Copiez les commandes de ce livre ici presque sans traduction. Homebrew met les programmes à des endroits que ce terminal peut voir.

**PowerShell sous Windows.** Bleu ou noir. Sait faire beaucoup. Certains noms Linux sont simulés par des alias (`ls`, `pwd`, `cat`). D’autres non (`sbcl` n’apparaît que si vous l’installez). Chemins avec espaces et `C:\\`. On peut vivre. Beaucoup de douleur de manuel vit exactement ici : l’auteur a écrit pour Mac, vous avez PowerShell, une barre est fausse — et vous pensez être stupide. Vous n’êtes pas stupide. Le dialecte est différent.

**cmd.exe.** Plus vieux encore. `dir`, `cd`, antislashs. Si vous pouvez ne pas l’ouvrir — ne l’ouvrez pas.

**WSL2 + Ubuntu.** C’est ce que je recommande si vous avez Windows. Un sous-système : Linux **dans** Windows, sans deuxième machine ni guerre éternelle des barres. La fenêtre ressemble à un terminal Ubuntu. `ls`, `pwd`, `apt`, `sbcl`, `javac` — comme le manuel, comme un serveur, comme votre voisin sur Mac (presque).

Mac, Windows, WSL

**Comment activer WSL2, version courte.** Sous Windows 11 ou Windows 10 version 2004 ou plus récent, ouvrez PowerShell en administrateur et lancez `wsl --install`. Redémarrez quand on le demande, puis ouvrez Ubuntu. La première fenêtre demande un nom d’utilisateur et un mot de passe Linux. Dans PowerShell, `wsl -l -v` doit montrer la version `2` pour Ubuntu. Si elle montre `1`, suivez les instructions de mise à niveau WSL de Microsoft. Le mot de passe à `sudo` n’imprime pas d’astérisques : tapez à l’aveugle.

Ensuite :

``` text
sudo apt update && sudo apt upgrade -y
```

Après ça, presque toutes les commandes du livre vont **dans cette fenêtre**. Pas PowerShell. Pas cmd.

Mettez les fichiers du manuel dans `/home/<you>/dev/…`. IntelliJ sous Windows peut ouvrir `\\wsl$\Ubuntu\home\<you>\dev\…`. Docker Desktop sous Windows demandera lui-même WSL2 — dites oui.

**Mac.** Vous n’avez pas besoin de WSL. Vous avez déjà Unix. Installez Homebrew et respirez.

Pourquoi pas « deux systèmes à parts égales » ? Parce que vous googlerez les erreurs. La plupart des réponses sont pour les commandes Linux. Spring, Docker, le serveur au travail — Linux. Vous pouvez apprendre PowerShell. D’abord, mieux vaut apprendre le dialecte que parle la profession.

Loi de la station

Sous Windows : WSL2. Les commandes du livre — dans Ubuntu. Si quelque chose « n’est pas reconnu comme commande » dans PowerShell, demandez-vous : est-ce la bonne fenêtre ? Souvent non.

Encore une confusion : **où le fichier est vraiment**.

Vous avez téléchargé `Hello.java` via un navigateur Windows dans `Downloads`. Dans WSL, c’est `/mnt/c/Users/vasya/Downloads/Hello.java`. Vous pouvez le lancer de là. Mieux vaut le copier dans `/home/vasya/dev/java-basics/`, pour ne pas assembler des recettes depuis l’entrepôt d’autrui par un trou dans le mur.

Fins de ligne : Windows aime `\r\n` (deux caractères : retour chariot et nouvelle ligne). Linux et Mac — `\n`. Git écrit parfois `LF will be replaced by CRLF`. Pour Java/Lisp d’étude, ce n’est presque jamais la mort. Si un script « ne se lance pas » et imprime un bizarre `^M` — c’est ça, l’héritage du Bloc-notes. Dans WSL : `file your.sh` donnera parfois un indice. Vous apprendrez plus tard. Aujourd’hui, sachez juste que **le texte n’est pas toujours le même texte**.

### 3.7 Programme, processus, « ça tourne »

Le fichier `Hello.java` n’est pas un programme en cours. C’est une recette dans le garde-manger.

`Hello.class` n’est pas du ragoût non plus. C’est une recette traduite dans une langue plus commode pour le feu Java. Toujours un bocal.

Quand vous tapez `java Hello` ou frappez la flèche verte, le système d’exploitation :

1.  Trouve le bon fichier.
2.  Alloue un bout de comptoir (mémoire).
3.  Donne un travail au cuisinier (CPU).
4.  Accroche une étiquette à ce travail : un **processus**.

Un processus est **une recette en train de cuire maintenant**, plus des bols (mémoire), plus un numéro dans la file.

Le même fichier peut être lancé deux fois — vous aurez deux processus. Deux bloc-notes. Deux `java Hello`. Ils ne partagent pas les bols sauf s’ils en ont convenu. Fermez une fenêtre — l’autre vit.

« Le programme est coincé » veut dire : le processus est toujours sur la liste, mais il ne répond pas à « comment va le ragoût ? ». Parfois il calcule (une recette lourde). Parfois il attend le réseau. Parfois il vous attend, et vous ne voyez pas **quoi** il attend. Parfois il est mort, mais l’étiquette pend toujours.

« Ne répond pas » dans un menu Windows / Mac est une traduction polie de « j’ai frappé, personne à la maison ». Vous pouvez attendre. Vous pouvez forcer la fermeture. Forcer, c’est éteindre le feu. Le ragoût sur le comptoir disparaît. Le bocal dans le garde-manger reste.

Ralentissez

Quitter un programme ≠ supprimer un programme.

Fermez la fenêtre — arrêtez de cuisiner. Le fichier sur disque est toujours là.

Supprimez le fichier — jetez le bocal. Un processus en cours **peut encore vivre** (la recette est déjà sur le comptoir). Rarement important le premier mois. Puis soudain ça compte, quand « je l’ai supprimé et ça imprime toujours ».

D’où viennent plusieurs processus Java : IDEA lui-même, votre programme lui-même, peut-être Maven aussi. C’est normal. Ce n’est pas « un virus ». Le Gestionnaire des tâches / Moniteur d’activité montrera des noms. Le nom `java` y sera beaucoup. Ne tuez pas tout à la suite : vous pouvez tirer sur l’IDE.

Un programme peut être un **serveur** : le processus vit et écoute. Un navigateur frappe dessus. Fermez le terminal où le serveur tournait — le serveur meurt souvent. C’est pourquoi des mots comme Docker apparaissent plus tard. Aujourd’hui, ça suffit : si le curseur clignote dans la fenêtre après une commande — le programme **attend** peut-être. N’ouvrez pas une deuxième copie tant que vous ne savez pas si la première est vivante.

Comment voir ce que vous avez lancé dans ce terminal : il vous écrit des lignes. Quand il écrit de nouveau une invite (`$`, `%`, `*`, `PS C:\…`) — cette commande est **terminée**. S’il n’écrit pas et ne rend pas d’invite — il travaille encore, ou attend une entrée.

SBCL : l’invite est `*`. Vous êtes dans le processus `sbcl`. `(quit)` — le processus meurt, vous êtes de retour dans un terminal ordinaire.

### 3.8 Compilateur et interpréteur — un ragoût, deux feux

Il y a une recette « dis l’énergie ». La voici en deux langages, minuscule exprès.

Lisp :

``` text
(print (+ 40 40))
```

Java :

``` text
public class Energy {
    public static void main(String[] args) {
        System.out.println(40 + 40);
    }
}
```

Les deux doivent imprimer `80`. Même sens. Rituel différent.

Un **interpréteur** lit une recette et l’exécute directement. Un REPL est la conversation autour de l’évaluation ; il n’exige pas d’interpréteur. SBCL compile normalement les formes en coulisses, même ici. Vous obtenez quand même une réponse immédiatement, sans commande de build séparée. Lancez `sbcl`, voyez `*`, tapez :

``` text
(+ 40 40)
```

Entrée. `80`. Pas de « traduire le fichier » séparé. Le cuisinier regarde les parenthèses **maintenant**.

Ce qui vient de se passer

Vous avez écrit une expression. SBCL l’a lue. Évaluée. Imprimé le résultat. Attend de nouveau. Read, Eval, Print, Loop. C’est un REPL. Pas un temple. Une calculatrice à qui on peut expliquer la station.

Vous pouvez mettre la même chose dans un fichier `energy.lisp` :

``` text
(print (+ 40 40))
```

et dire :

``` text
sbcl --script energy.lisp
```

Toujours pas de fichier « build » séparé sur disque que vous lancez plus tard. Ils ont lu le script et l’ont fait.

Un **compilateur** traduit d’abord la recette en une autre forme, commode pour la machine (ou un feu comme la JVM), et **ensuite** vous lancez la traduction.

``` text
javac Energy.java
```

`Energy.class` est apparu. Ce n’est pas du texte pour vous. C’est du bytecode pour la machine Java. Ensuite :

``` text
java Energy
```

`80`. S’il y a une faute de frappe dans le `.java`, `javac` râle **maintenant**, et le `.class` soit ne naît pas, soit l’ancien reste. Un vieux `.class` est une méchanceté séparée : vous avez corrigé la source, oublié de compiler, vous lancez le ragoût d’hier. C’est pourquoi la flèche verte dans IDEA fait les deux étapes. Dans le terminal, souvenez-vous qu’il y en a deux.

Ralentissez

Un compilateur est un traducteur qui travaille **avant** le dîner. Il attrapera une erreur de grammaire sur la rive.

Un interpréteur est un traducteur à table. Vous dites une phrase — on mange aussitôt. Une erreur à la ligne trois, vous la verrez quand vous y arriverez.

Java paraît « plus strict » à un débutant, Lisp « plus vivant ». Au travail, les deux sortes apparaissent. Même Java interprète plus tard son bytecode, en un sens. Ne vous accrochez pas à une classification pure. Accrochez-vous au rituel : **ai-je d’abord besoin de javac**.

La même idée « additionner 40 et 40 » :

| **Étape** | **Lisp, SBCL** | **Java** |
|-------------------------|------------------------------------|-------------------------------------------|
| Recette | parenthèses dans le REPL ou `.lisp` | `Energy.java`, une classe, `main` |
| Traduire à l’avance | non requis | `javac` → `.class` |
| Lancer | Entrée dans le REPL ou `--script` | `java Energy` |
| Faute de frappe | erreur dans cette phrase même | souvent déjà à `javac` |
| Répéter | taper ou coller la forme de nouveau | fichier corrigé → `javac` et `java` de nouveau |

Pourquoi Java est-il si bavard avec `public class` et `main` ? Parce que le feu est grand et adore les formulaires. Pourquoi Lisp peut-il tenir en une ligne ? Parce que le REPL sait déjà que vous voulez « calculer ceci ». Cela ne veut pas dire que Lisp est un jouet. Cela veut dire que la rampe est plus basse. Il y a plus d’emplois Java, cependant. C’est pourquoi le livre a les deux.

Un IDE cache la compilation. C’est commode. Une fois par semaine, lancez depuis le terminal pour ne pas oublier **ce qu’**ils cachent. Sinon le bouton Run redevient de la magie, et nous venons de démonter la magie.

Mauvaise idée

Ne confondez pas un fichier, un processus et aussi le compilateur. `javac` est un programme séparé. Il a travaillé et est mort. Ensuite `java` est un autre programme, un autre processus. Deux feux dans une cambuse, une file.

### 3.9 Bits et octets sans fer à souder

Un ordinateur aime deux états : courant / pas de courant, creux / bosse, oui / non. Commode d’appeler ça 0 et 1. Une telle réponse est un **bit**.

Un bit est trop petit, comme une miette de sel. On les emballe par huit : un **octet**. Un octet peut distinguer 256 variantes (de 0 à 255). Ça suffit pour une lettre latine, un minuscule bout d’image, un « quelle commande ».

Après, juste des étiquettes, pour ne pas dire « un million de millions » :

- kilooctet (KB) — environ mille octets (parfois 1024 ; les commis du garde-manger se disputent, vous vous en fichez pour l’instant).
- mégaoctet (MB) — environ un million.
- gigaoctet (GB) — environ un milliard. Un film, un jeu, la RAM.
- téraoctet (TB) — un disque qui dit « allez, ça suffit ».

Ralentissez

Le nombre `80` dans un programme n’est pas toujours un octet « quatre-vingts ». Pour un humain, 80 est deux chiffres sur papier. Pour une machine, il y a différentes boîtes : un petit entier, un grand entier, un fractionnaire. Java écrit `int`, `double` — ce sont des tailles de boîtes. Ne choisissez pas encore une boîte comme un sommelier. Sachez ceci : **un nombre a aussi besoin de place sur le comptoir**.

Le texte `naïve` est plusieurs octets à la suite. Une image est beaucoup d’octets : la couleur de chaque point. Une chanson encore plus, si on ne compresse pas. La compression sans perte, comme le ZIP ordinaire, stocke les motifs plus compactement et restaure chaque octet d’origine. JPEG et MP3 échangent d’habitude un peu de détail d’image ou de son contre un fichier plus petit. Parfois on remarque l’échange : artefacts.

Un disque « plein » veut dire : le garde-manger n’a plus d’étagères pour les octets. Une RAM « partie » — plus de place sur le comptoir pour le ragoût. Ce sont des étagères différentes. Un disque de 512 GB ne guérit pas un manque de 8 GB de RAM. On peut installer un immense garde-manger et trébucher quand même sur le comptoir.

Pourquoi un programmeur a-t-il besoin de ça le premier mois ? Pour ne pas croire aux tailles magiques. Pour comprendre : un fichier `.class` est aussi des octets. Pour que « out of memory » ne sonne pas comme une malédiction, mais comme « le comptoir est plein ». Pour que « fichier corrompu » veuille dire : les octets ne sont pas dans l’ordre attendu par le mangeur.

Nous ne convertirons pas les nombres en binaire en colonne aujourd’hui. C’est un sport charmant. À un poste junior, on ne demande presque jamais. On demandera pourquoi vous avez mis une image de cent mégaoctets dans git. Réponse : les octets pèsent, un dépôt n’est pas un garde-manger pour films.

### 3.10 Les lettres sont des nombres. UTF-8. Glyphes-poubelle

Le clavier ment. Vous pensez que la lettre `é` vole dans le fichier. Ce qui vole sur le disque est un **nombre** qui, d’après une table, veut dire `é`.

La table est un encodage. Un pacte : quel nombre est quelle lettre.

Il y avait autrefois beaucoup de pactes, comme des dialectes sur une station après un siècle d’isolement :

- ASCII — lettres latines, chiffres, signes. Assez pour `Hello`, pas assez pour `naïve`, et certainement pas pour le vieux pochoir de coque `МОДУЛЬ`.
- Windows-1252, Latin-1, et un zoo de tables d’un octet pour d’autres alphabets (Windows-1251, KOI8-R, CP866 pour le russe — héroïques, incompatibles entre elles).
- UTF-8 — le monde actuel. Presque toutes les lettres de la Terre, les emoji, et des signes qu’il ne faut pas utiliser dans un nom de variable.

UTF-8 : une lettre latine prend souvent 1 octet, `é` ou une lettre russe en prend 2, certains idéogrammes et emoji davantage. Pas besoin de retenir ça. Il faut retenir : **un fichier sans autocollant « je suis UTF-8 » peut être lu avec une autre table**.

Mojibake, glyphes-poubelle — quand les octets ont été écrits avec une table et lus avec une autre. `naïve` en UTF-8, ouvert en Latin-1, tourne en enfer. L’enfer a l’air savant : `naÃ¯ve`. Ou `����`. Ou le vieux pochoir `МОДУЛЬ` devenant `ÐœÐžÐ”Ð£Ð›Ð¬`.

Ralentissez

Le mojibake n’est pas « le fichier est mort ». Les octets sont souvent intacts. Le **traducteur** est cassé. Faites d’abord une copie du fichier d’origine sans enregistrer le texte brouillé par-dessus. Rouvrez l’original avec son encodage réel (UTF-8 dans notre exemple ; dans VS Code, Reopen with Encoding). Vérifiez que les lettres sont lisibles. Seulement ensuite, si besoin, enregistrez une copie correctement décodée en UTF-8. Ne retapez pas et n’enregistrez pas les ordures « telles quelles » — vous mettrez de **nouveaux** octets sur l’ancien embrouillamini.

Règles pratiques pour la première année :

- Dans IDEA / VS Code, regardez le coin : il doit dire UTF-8. Sinon — réglez-le.
- Fichiers du manuel, `.java`, `.lisp`, README — UTF-8.
- Ne copiez pas de code depuis Word ou un PDF « intelligent » où les guillemets sont jolis et courbes au lieu de droits `"`. Le compilateur ne compte pas les guillemets courbes comme guillemets. Pour lui, ce sont juste de jolies taches.
- Les noms de fichiers avec des lettres non anglaises **peuvent** marcher. Ils peuvent aussi échouer dans de vieux outils. Fichiers d’étude `Hello.java`, `module.lisp` — latin, moins de surprises. Chaînes **dans** le fichier — n’importe lesquelles, UTF-8.

La fenêtre du terminal a aussi un encodage. Mord rarement sur Mac. Sur le vieux `cmd`, mordait souvent. Encore un vote pour WSL.

Java aime écrire `\u00e9` au lieu d’une lettre — c’est « le numéro de la lettre dans le catalogue Unicode ». Unicode est un grand catalogue de caractères. UTF-8 est une façon d’emballer le numéro en octets. On peut vivre sans passer cet examen. On peut simplement ne pas coller dans le code un caractère invisible : un espace insécable du web ressemble à un espace et casse tout. Si des chaînes « identiques » ne sont pas égales — soupçonnez l’invisible.

Mauvaise idée

Enregistrer un fichier « en ANSI » depuis le Bloc-notes Windows — un cadeau à votre futur vous, avec une grenade. Le Bloc-notes a appris UTF-8, mais les éléments de menu peuvent encore vous trahir. Regardez **avec quoi** vous enregistrez.

### 3.11 Le réseau : deux cuisines et le courrier

Tant que l’ordinateur est seul — une cambuse. Le réseau est un couloir entre cambuses.

Votre machine. Leur machine (un site, un serveur, le téléphone d’un ami). Entre elles, pas « un tube d’eau », mais un pacte pour envoyer des **paquets**. Un paquet est une enveloppe : où, d’où, un morceau de données, un numéro « je suis la partie 4 sur 10 ».

Vous ouvrez un navigateur, tapez une adresse. Version dessin animé, sans diplôme de télécom :

1.  Le navigateur demande : « qui est `example.com` ? » — comme « dans quelle cabine vit Vasya ». DNS répond, un carnet de noms. Nom → nombre.
2.  Le nombre est une IP. L’adresse de l’appartement, pas le nom de famille.
3.  Un appartement a beaucoup de portes. Une porte est un **port**. 80 et 443 — « les navigateurs frappent ici pour les sites web ». 5432 — souvent Postgres. 8080 — votre serveur d’étude, quand vous y arriverez.
4.  Les enveloppes courent dans le couloir. Elles peuvent se perdre. Le protocole (TCP — celui sous le web) peut redemander : « la quatrième enveloppe n’est pas arrivée ».
5.  Le serveur lit la lettre (« donne-moi la page d’accueil »), met la réponse dans des enveloppes en retour.
6.  Le navigateur assemble les enveloppes en une page.

Ralentissez

`localhost` est « cette même cuisine ». Pas Internet. L’adresse de soi-même. Quand vous apprendrez à dresser un serveur à la maison, le navigateur ira à `http://localhost:8080` comme au feu voisin dans la même cambuse. Pas de magie de cloud. Un processus écoute à la porte 8080, un autre processus (le navigateur) frappe à cette porte.

Wi-Fi tombé — les enveloppes ont cessé de bouger. Un programme qui attendait une réponse peut rester coincé. Ce n’est pas toujours un bug dans votre `if`. Parfois la lettre n’est simplement pas arrivée.

HTTP est la langue des lettres pour le web : `GET /tasks` veut dire « donne-moi la liste des tâches », `POST` veut dire « accepte-en une nouvelle ». JSON est souvent le **corps** de la lettre, du texte comme `{"energy":80}`. Les détails prendront des mois. Pour l’instant l’image : pas « le site vit dans le navigateur ». Le site vit sur la machine de quelqu’un. Le navigateur est une fenêtre par laquelle vous lisez les bocaux des autres.

Un pare-feu est un portier pointilleux aux portes des ports. Parfois votre serveur est vivant et le portier ne laisse entrer personne. Parfois l’antivirus. Parfois un réseau d’entreprise. Le message `connection refused` est « la porte est fermée, ou personne n’est là ». `timed out` est « je ne sais même pas s’il y a une porte, les enveloppes ont disparu dans le couloir ».

Nous ne configurons pas un routeur aujourd’hui. Nous tuons seulement le mythe selon lequel Internet est un nuage sans adresses. Il y a des adresses. Il y a des portes. Les lettres se perdent parfois. Les programmes qui vont sur le réseau doivent penser : « et s’ils n’ont pas répondu ? »

Loi de la station

L’ordinateur d’autrui n’est pas votre garde-manger. Vous demandez par lettre. Ils peuvent refuser. Ils peuvent mentir. Ils peuvent ne pas répondre. Ce n’est pas une insulte. C’est un réseau.

### 3.12 Les erreurs sont un cadeau

Un débutant voit une erreur et entend : « je suis inapte ». Un programmeur voit une erreur et entend : « voici la ligne ».

Un compilateur, un interpréteur, un système d’exploitation — des créatures sans tact et sans paresse. Elles ne font pas d’allusions. Elles écrivent **ce qui ne va pas**, souvent même **où**. Pour les erreurs de compilateur, commencez par la première : les suivantes peuvent être sa queue. Pour une exception à l’exécution, suivez la chaîne des causes (`Caused by` en Java) et trouvez la cause pertinente avec une ligne dans votre propre code. La première ligne n’identifie pas toujours qui a tiré le capteur.

Exemples de cadeaux :

- `No such file or directory` — le chemin. `pwd`. `ls`. Pas « Java est mort ».
- `command not found` / « is not recognized as a command » — le programme n’est pas installé, ou la fenêtre est mauvaise, ou `PATH` ne sait pas quelle caisse contient le bocal avec la commande. `PATH` est une liste de couloirs où le système cherche les programmes. Vous installez un JDK, oubliez PATH — `javac` a « disparu ». Il n’a pas disparu. On ne cherche pas là où vous vous tenez.
- `cannot find symbol` en Java — une faute de frappe dans un nom, ou vous avez oublié un import, ou le mauvais fichier.
- Lisp `unmatched close parenthesis` — une parenthèse en trop. Un cadeau. Honnête. Comptez-les.
- `Connection refused` — personne n’écoute à la porte. Le serveur ne tourne pas, ou le port est différent.

Ralentissez

Une erreur n’est pas une note. C’est un capteur sur la station. Le capteur se déclenche parce que l’air s’épuise, pas parce que vous êtes une mauvaise personne. Éteignez le capteur (`catch` tout, ignorez les erreurs dans l’IDE) — vous mourrez tranquillement dans votre cabine. Lisez le capteur.

Ce qu’il faut faire avec les mains est toujours pareil :

1.  Lisez **toute** la première erreur de compilateur ; pour une exception, lisez son message et sa chaîne de causes. Pas seulement « le premier mot de l’erreur ».
2.  Regardez le numéro de ligne dans **votre** fichier.
3.  Si c’est un chemin — `pwd` et `ls`.
4.  Si la commande n’a pas été trouvée — soit la fenêtre, soit l’installation, soit PATH.
5.  Ensuite cherchez sur Internet. Copiez l’erreur **sans** votre nom d’utilisateur et sans le chemin unique vers votre cabine. Sinon vous ne trouverez que vos propres empreintes.

Ce n’est pas honteux de « recevoir une erreur ». C’est honteux de fermer les yeux et de toucher jusqu’à ce que ça disparaisse tout seul. Au travail, ça ne disparaît pas tout seul. Sur MODULE encore moins : le vide est patient, l’air non.

Loi de la station

Vous avez cassé — bien. Ça veut dire que vous ne regardiez pas une vidéo, vous touchiez la station. Réparez d’après le texte de l’erreur, pas d’après votre humeur. L’humeur ment plus souvent que le compilateur.

### 3.13 Un quart dans le terminal, lentement, à voix haute

Marchons la même marche comme si vous étiez déjà au bureau. N’installez pas encore Java. Juste les pieds dans le garde-manger.

Vous avez ouvert une fenêtre. Sur Mac, le côté gauche a souvent le nom de la machine et `~`. Dans Ubuntu sous WSL — `vasya@pc:~$`. Le tilde, c’est que vous êtes à la maison. Le signe `$` ou `%` est « vous pouvez taper une commande ». Ce n’est pas de l’argent.

``` text
pwd
```

Lisez-le à voix haute. `/Users/vasya` ou `/home/vasya`. C’est la cabine.

``` text
ls
```

Vous verrez `Desktop`, `Documents`, `Downloads` — ou les noms locaux si le système les a nommés ainsi. Sur Mac, Finder et `ls` sont un seul garde-manger, vue différente. Supprimez dans Finder — c’est parti dans `ls` aussi. Pas deux mondes. Deux fenêtres.

Faites un établi :

``` text
mkdir dev
cd dev
mkdir module-cabin
cd module-cabin
pwd
```

Maintenant le chemin doit finir par `module-cabin`. Sinon — vous l’avez créé ailleurs, ou `cd` n’a pas marché (faute de frappe dans le nom). `mkdir` est silencieux quand il réussit. Le silence dans un terminal veut souvent dire « ok ». Grossier et familier.

Un fichier avec du texte, Mac / WSL :

``` text
echo "station MODULE" > note.txt
cat note.txt
ls
```

`>` veut dire « mets la sortie dans un fichier, efface l’ancien ». Si le fichier existait déjà — l’ancien contenu meurt. Deux flèches `>>` — ajouter à la fin. Pour une note d’étude, un éditeur suffit. `echo` est là pour ne pas avoir à partir.

Mac, Windows, WSL

**PowerShell.** `echo` existe. La redirection `>` existe aussi. L’encodage de fichier peut parfois être UTF-16 — une surprise pour tout ce qui n’est pas de l’ASCII ennuyeux. Encore un vote pour que les fichiers d’étude naissent dans WSL ou dans un vrai éditeur réglé en UTF-8.

Revenez au hasard :

``` text
cd ..
pwd
ls
```

Vous devez voir `module-cabin` comme un dossier, pas vivre dedans. Deux points — la danse la plus commune de la première semaine. Dépassé — `pwd`. Pas honteux.

### 3.14 Les mots après la commande : arguments et drapeaux

`ls` est un programme. `ls -la` est le même programme, vous lui avez passé un mot `-la`. Le mot est un **argument**. Les moins devant sont souvent appelés **drapeaux** : « active ce mode ».

``` text
ls module-cabin
```

Un argument sans moins est d’habitude **à quoi** l’appliquer : montre ce dossier, pas le courant. Le courant ne change pas. `ls x` — regarde dans la caisse x. `cd x` — entre dans la caisse x. Verbes différents.

`java Energy` — programme `java`, argument `Energy` (un nom de classe, pas un fichier `.class` dans l’argument). `javac Energy.java` — l’inverse, ici c’est vraiment un fichier. Tout le monde les confond. Vous aussi. Puis vous arrêterez.

Tab — complétion de nom. Vous commencez `cd mod`, frappez Tab, le terminal finit `module-cabin` s’il n’y en a qu’un. Si plusieurs — il bipe pour une autre lettre, ou montre une liste. Ce n’est pas de l’intelligence. C’est la liste des fichiers déjà dans le dossier. Habituez-vous. Sans Tab, la vie est plus longue en fautes de frappe.

Loi de la station

Une commande est un nom de programme, puis un espace, puis ses arguments. Comme Lisp, sauf que la coutume met les parenthèses, pas vous. Une faute de frappe dans un argument est déjà une autre erreur, pas « command not found ».

### 3.15 Qui est le chef de cuisine : le système d’exploitation

macOS, Windows, Linux (Ubuntu dans WSL) — ce ne sont pas « des ordinateurs différents ». Le matériel est semblable : CPU, RAM, disque. Ce qui diffère, c’est la **recette maîtresse** qui laisse entrer les autres : qui dessine les fenêtres, qui lit le clavier, qui décide si vous pouvez toucher un fichier.

Vous pouvez penser le système d’exploitation comme le chef de cuisine du quart. Vous ne criez pas vous-même au CPU. Vous demandez au chef : « lance cette recette ». Le chef donne au cuisinier du temps, un bout de comptoir, le droit de lire un bocal. Sans chef, chaque programme se battrait pour un bol. C’est arrivé. Ça s’appelait mal.

Ralentissez

Une icône sur le bureau n’est pas un programme. C’est une image et un pointeur : « chef, lance ce fichier ». Le terminal fait la même chose, sauf que vous dites le nom vous-même. Même chef.

Pourquoi alors « la commande Mac ne marche pas sous Windows » ? Parce que les chefs ont distribué différemment les noms de caisses et les cuisiniers du personnel. `ls` vit chez un chef Unix. Un chef Windows a longtemps vécu avec `dir`. WSL est un **deuxième chef dans la même boîte**. C’est pourquoi les commandes du manuel s’y collent.

« Installer un programme » veut dire : mettre des fichiers dans le garde-manger et dire au chef où chercher (souvent — ajouter un couloir à PATH). Une icône dans le menu est un bonus. Désinstaller — retirer les fichiers. Parfois de vieux bocaux restent. C’est « des ordures après désinstallation », pas un fantôme.

### 3.16 PATH, encore, parce que tout le monde trébuche dessus

Vous tapez `javac`. Le chef ne fait pas de télépathie. Il regarde une liste de dossiers : PATH. Dans chacun — y a-t-il un fichier nommé `javac`. Trouvé — lancé. Pas trouvé — `command not found`.

Voyez la liste (Mac / WSL) :

``` text
echo $PATH
```

Un ragoût de couloirs, séparés par des deux-points. Ne le mémorisez pas. Sachez ceci : **la recherche va de gauche à droite**. Deux `java` dans des dossiers différents — celui dont le couloir vient d’abord gagne. D’où « vieux Java dans le terminal, nouveau Java dans IDEA ».

``` text
which javac
```

(sur Mac/Linux) — quel bocal il prendra. Vide — il n’en prendra aucun. Dans PowerShell, un geste proche : `Get-Command javac`.

Mauvaise idée

Ne collez pas depuis un chat « mets cette feuille de vingt lignes dans PATH » si vous ne comprenez pas **quel dossier** vous ajoutez. Un mauvais PATH casse des commandes qui marchaient déjà. D’abord — fermez et rouvrez le terminal après l’installeur. Souvent ça suffit.

### 3.17 Stdin, stdout, un tuyau sur le doigt

Un programme, quand vous l’avez lancé depuis un terminal, a trois tuyaux :

- **stdin** — c’est là que coule ce que vous tapez. `Scanner` le lit.
- **stdout** — c’est là qu’il écrit la sortie « ordinaire ». `System.out`, `format t`.
- **stderr** — c’est là qu’il écrit les erreurs. Souvent aussi à l’écran, mais c’est un **autre** tuyau. C’est pourquoi on peut enregistrer la sortie dans un fichier et voir quand même les erreurs.

``` text
cat note.txt
```

`cat` lit un fichier et le pousse dans stdout. L’écran a attrapé stdout — vous voyez le texte. Vous pouvez l’attraper avec un fichier : `cat note.txt > copy.txt`. Un tuyau entre programmes est `|` :

``` text
ls | cat
```

Sens pour votre doigt : la sortie du gauche est devenue l’entrée du droit. Au travail, on vit là-dessus. Aujourd’hui, il suffit de voir le bâton. Ne construisez pas un pipeline de dix commandes « comme un adulte ». Apprenez d’abord où vous vous tenez.

Ralentissez

Quand un programme « attend et n’écrit rien », il attend souvent sur stdin : que vous tapiez quelque chose. Pas un deuxième lancement. Tapez. Ou Ctrl+C, si vous n’avez pas compris **quoi** il attend.

### 3.18 Une lettre comme nombre, encore, avec les doigts

Prenez le `A` latin. En ASCII, c’est le nombre 65. Le petit `a` est 97. L’espace est 32. L’ordinateur ne stocke pas « un joli A ». Il stocke 65, et la police à l’écran dessine une lettre. Changez la police — le nombre est le même.

La lettre `é` en Unicode est un autre nombre (si vous en avez vraiment besoin : 233). UTF-8 emballe ce nombre en **deux** octets. Le `e` latin en fait un. C’est pourquoi un fichier avec le mot `naïve` pèse plus qu’un fichier avec `naive`. Pas un bug. Arithmétique. Le vieux pochoir de coque `МОДУЛЬ` est plus lourd encore que `MODULE`. Même raison.

Comparez dans votre tête : « le fichier pèse 12 octets » et « il y a 6 lettres ». Si c’est UTF-8 et que les lettres sont fantaisie — ça s’additionne. Si quelqu’un l’a ouvert comme une table d’un octet, il peut y avoir « plus de lettres » ou des ordures : on tranche deux octets UTF-8 en deux lettres **différentes** de la vieille table. C’est le mojibake dans la cuisine, sans théorie de l’information requise.

Un espace et un « espace invisible » d’un site web sont des nombres différents. À l’œil, pareils. Pour `equals`, non. Quand « je l’ai copié exactement » et Java n’est pas d’accord — soupçonnez les nombres, pas le destin.

### 3.19 Une URL — l’adresse sur l’enveloppe

Ce que vous collez dans un navigateur est aussi du texte. Pas de magie de bouton.

``` text
https://httpbin.org/get?foo=1
```

Morceaux :

- `https` — le **schéma** : comment parler. `https` est HTTP plus un chiffrement. `http` est sans. Pour l’étude, ça suffit : « les lettres avant les deux-points sont la règle du courrier ».
- `httpbin.org` — l’hôte. Le nom de la cuisine. DNS le transformera en IP.
- `/get` — un chemin de ressource interprété par le serveur. Il peut choisir un gestionnaire de programme ou un fichier ; il n’a pas à être un dossier disque, et ce n’est pas votre `/Users`.
- `?foo=1` — la queue de requête. Petites paires `name=value`. Parfois c’est là qu’on bourre sessions — et fuites. Ne mettez pas de mots de passe ici.

`http://localhost:8080/tasks` — schéma http, hôte localhost (cette boîte), porte 8080, chemin `/tasks`. Quand vous arriverez à un serveur — cette chaîne cessera d’être une formule. Pour l’instant, il suffit de savoir la couper.

Un navigateur cachera le corps de la réponse et **dessinera**. `curl` et HttpClient de Java montrent le corps tel quel : HTML ou JSON en texte. C’est pourquoi « joli dans le navigateur, un ragoût de balises dans curl » n’est pas cassé. Le ragoût de balises **est** la page, jusqu’à ce que quelqu’un la dessine.

### 3.20 Encore des cadeaux qui ressemblent à des insultes

`Permission denied` — le bocal est là, le chef ne permettra pas. Rare dans votre propre `dev`. Sur `/usr/bin` — s’il vous plaît. Ne `sudo` pas à chaque éternuement. `sudo` est « je suis le chef cinq secondes ». Une erreur sous sudo est une erreur bruyante.

`Address already in use` — la porte du port est prise. Un vieux serveur est vivant. Trouvez le processus, fermez-le, ou changez le port. Ne réinstallez pas l’ordinateur « au cas où » comme étape un. Vous pouvez, bien sûr. C’est comme réparer une fissure en reconstruisant la station.

`Segmentation fault` / « l’application a quitté de façon inattendue » — le processus est mort plus grossièrement qu’une exception Java. Rare en Java d’étude. Si SBCL est mort sur la récursion — vous verrez plus souvent du texte sur une pile. Aussi un cadeau.

Une bande rouge dans IDEA sans texte — cliquez l’onglet ou le panneau Run en bas. La même pile vit là que dans le terminal. L’IDE n’est pas à la place de l’erreur. L’IDE est un cadre autour de l’erreur.

### 3.21 Que faire de tout ça aujourd’hui

N’installez pas encore dix langages. Installez une habitude :

1.  Ouvrez un terminal (Mac : Terminal ; Windows : Ubuntu dans WSL si vous l’avez, sinon au moins PowerShell et un plan pour activer WSL).
2.  `pwd`. Voyez où vous vous tenez.
3.  `ls`. Voyez ce que vous voyez.
4.  `cd` dans un dossier que vous reconnaissez des yeux (Documents, `dev`, maison).
5.  `pwd` et `ls` de nouveau. Vous venez de conduire un ordinateur **avec du texte**. C’est l’entrée du métier, sans romance requise.

Ensuite dans le livre — l’atelier : SBCL, JDK, Git. Les recettes là-bas. Ici c’était la cuisine. Sans cuisine, une recette est de la poésie.

Si quelque chose de ce chapitre est encore du brouillard — c’est normal. Le brouillard se lève quand vous aurez fait `cd` cent fois. Cent n’est pas une exagération. Dans une semaine, les doigts le feront seuls.

### 3.22 Des peurs à ne pas emporter dans l’atelier

« Je casserai l’ordinateur avec une commande. » Les `ls`, `cd`, `pwd`, `mkdir`, `echo` d’étude ne cassent rien. `rm -rf` avec la racine, oui, et l’habitude de vivre sous `sudo`. Nous n’allons pas là. Si vous avez peur — travaillez dans `dev/module-cabin`, pas dans les dossiers système.

« Le terminal est pour les hackers. » Le terminal est pour les gens trop paresseux pour dessiner un bouton pour chaque recette. La moitié du métier est du texte. Le fond noir est du maquillage.

« Je dois comprendre le processeur jusqu’à l’octet. » Non. Vous devez distinguer le comptoir du garde-manger et un fichier d’un processus. Les octets du processeur peuvent attendre que vous deveniez la personne étrange qui aime ça.

« Windows veut dire que ce manuel n’est pas pour moi. » Ça veut dire : WSL2. Après ça, le manuel est pour vous. PowerShell est une écoutille de secours, pas la principale.

« Le fichier a disparu. » D’habitude : autre dossier, autre lecteur, autre chef (Windows contre WSL). `pwd`. Cherchez par nom dans Finder / l’Explorateur de fichiers. Rarement — vous l’avez vraiment supprimé. La corbeille existe. Sur disque, pas en RAM.

« L’encodage est pour les linguistes. » L’encodage est pourquoi `naïve` est soudain devenu `naÃ¯ve`. Une soirée à batailler là-dessus fait gagner un mois de « j’ai des ordures dans mon JSON ».

« Le réseau est un nuage, c’est là que vivent les sites. » Les sites vivent sur des machines. Les machines ont des adresses. Les adresses ont des portes. Votre `localhost` est aussi une machine, juste vous-même.

« Une erreur veut dire que je ne suis pas de ces gens-là. » Une erreur veut dire qu’un capteur s’est déclenché. Les gens qui sont « de ceux-là » sont ceux qui lisent le capteur. Les autres achètent un cours étiqueté « sans douleur » et sont surpris par la douleur au travail.

Loi de la station

Un ordinateur est bête, précis et pas cruel. S’il semble se moquer de vous — presque toujours c’est le chemin, l’encodage ou le mauvais dossier courant. Vérifiez ces trois, puis la personnalité de la machine.

Le nuage, au fait. Ce n’est pas le ciel. C’est l’ordinateur d’autrui, loué, et les lettres l’atteignent par le même couloir. « Enregistré dans le nuage » — vous avez copié un bocal sur leur disque. Leur disque se remplit aussi. Leur disque peut mentir sur l’encodage aussi. Moins de romance que sur l’autocollant.

Le presse-papiers (copié — collé) n’est pas un fichier. C’est un morceau de RAM à courte durée de vie. Collé dans un éditeur et pas enregistré sur disque — pas de bocal dans le garde-manger. Boîte éteinte — parti du comptoir aussi. Les débutants perdent une soirée de travail là-dessus plus souvent que sur des algorithmes durs.

Ralentissez

Enregistré — garde-manger. Pas enregistré — comptoir. Fermé sans invite « enregistrer ? » — le chef demande parfois, parfois non. Terminal `echo > file` enregistre aussitôt : c’est déjà un fichier. Un éditeur avec un point dans le nom d’onglet — souvent « pas enregistré ». Surveillez le point.

Maintenant vous pouvez aller à l’atelier. Si vos mains n’ont pas encore fait `pwd` — faites-le, puis lisez sur SBCL. Sinon l’atelier redevient un cours, et nous venons de ne pas donner de cours.

### 3.23 Une antisèche pour le mur de la cabine

Ne l’apprenez pas comme un poème. Regardez quand vous oubliez.

| **Pour quoi** | **Mac / WSL** | **PowerShell, si vraiment il faut** |
|-------------------|--------------------------------|------------------------------------------------|
| Où suis-je | `pwd` | `pwd` ou `Get-Location` |
| Qu’y a-t-il ici | `ls` / `ls -la` | `ls` ou `dir` |
| Aller | `cd folder` / `cd ..` / `cd ~` | pareil ; `cd ~` boude parfois |
| Nouvelle caisse | `mkdir name` | `mkdir name` ou `New-Item -ItemType Directory` |
| Montrer du texte | `cat file` | `Get-Content file` / `cat` |
| Chemin vers une commande | `which javac` | `Get-Command javac` |
| Arrêter un programme | Ctrl+C | Ctrl+C |
| Quitter SBCL | `(quit)` / Ctrl+D | `(quit)` |
| Compiler Java | `javac Hello.java` | pareil, si PATH est vivant |
| Lancer Java | `java Hello` | pareil |
| Lisp maintenant | `sbcl` puis `(+ 40 40)` | pareil, si SBCL est installé |

Si la cellule de droite vous énerve — c’est un signe. Ne devenez pas traducteur de dialecte la première semaine. WSL2.

Imprimer l’antisèche n’est pas honteux. Faire semblant de « simplement se souvenir » de `pwd` et chercher un fichier dans la cabine voisine pendant une demi-heure, si. La station MODULE a déjà des mécaniciens comme ça. Leurs tasses traînent dans la cambuse. La lettre sur la tasse s’est effacée.

Encore une fois, court, avant les quêtes : la boîte obéit, bêtement ; le cuisinier est le CPU ; le comptoir est la RAM ; le garde-manger est le disque ; la recette est un fichier ; le ragoût sur le feu est un processus ; la fenêtre noire est la façon de parler au chef en texte ; `cd` change **où** vous vous tenez ; un compilateur traduit à l’avance, un REPL — à table ; les lettres sont des nombres ; le réseau est du courrier ; une erreur est un capteur.

Si ce paragraphe se lit déjà comme la maison — le chapitre a marché. Sinon — ne le bachotez pas. Revenez au mot encore étranger et relisez **ce** compartiment. La station ne vous examine pas sur un récit. La station vous examine sur `pwd`.

Les quêtes ci-dessous font dix minutes, pas une nuit. Faites-les avant l’atelier. Sinon vous commencerez à installer un JDK sans pouvoir dire dans quel dossier vous vous tenez. C’est comme chercher du ruban adhésif sans ouvrir l’écoutille.

Trois quêtes. Pas dix. Si vous voulez de l’héroïsme — héroïsme en `cd` aller-retour jusqu’à ce que les doigts se souviennent.

Les réponses vivent dans le chapitre des réponses, comme les autres quêtes. Vous d’abord. Vraiment.

Allons-y.

Quête 0b.1 · terminal

Ouvrez un terminal (Mac / WSL Ubuntu / PowerShell s’il le faut). Créez un dossier `module-cabin`, entrez dedans, créez un fichier texte `note.txt` avec une ligne `station MODULE`. Avec des commandes, montrez : où vous êtes (`pwd` ou équivalent), ce qu’il y a dans le dossier (`ls` ou `dir`), le contenu du fichier (`cat` / `Get-Content`). Écrivez dans `note.txt` **comme une autre ligne** le chemin complet que `pwd` a imprimé. Si le chemin n’est pas ce que vous pensiez — c’**est** la quête, pas une chicane.

Quête 0b.2 · cuisine

Sur papier ou dans le même `note.txt` : pour l’action « lancer `Hello.java` », écrivez qui est le cuisinier, ce qui est sur le comptoir, ce qui est dans le garde-manger. Trois phrases, pas une dissertation. Si vous avez écrit « l’ordinateur réfléchit » — effacez et remplacez par « le CPU exécute des instructions, la RAM tient les affaires courantes, le disque stocke le fichier ».

Quête 0b.3 · texte

Tapez le mot `café` dans un fichier. Enregistrez UTF-8. Ouvrez-le dans le même éditeur. Puis ouvrez-le délibérément avec un **autre** encodage, si l’éditeur peut (VS Code : coin du bas → Reopen with Encoding → quelque chose comme Western Windows 1252). Photographiez les ordures avec votre âme. Revenez à UTF-8. Écrivez dans `note.txt` pourquoi les lettres ont « cassé » alors que vous ne les avez pas effacées.

Sabotage du dimanche

Dessinez des boîtes : votre machine, « leur » machine, des enveloppes entre elles. Étiquetez `localhost` sur votre boîte. C’est tout le réseau qu’il vous faut pour que le mot HTTP ne vous fasse pas peur plus tard.

## 4 L’atelier

### 4.1 Leçon 0. Établi, parenthèses et bouton vert

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Tant que vous n’avez pas d’établi, ce livre n’est que du texte qu’on ne peut pas mordre. Aujourd’hui nous installons des outils et écrivons un minuscule programme dans chaque langage. Si quelque chose ne s’installe pas — félicitations, vous êtes déjà au travail : lisez **tout** le message d’erreur, pas seulement le premier mot.

Cette leçon peut manger une soirée entière. C’est normal. Installer un JDK la première fois, c’est comme trouver une écoutille dans le noir : on jure, puis on la trouve, puis on se demande pourquoi l’écoutille était dessinée sur la carte. Les soirées suivantes sont plus courtes. Celle-ci est le droit d’entrée.

Aujourd’hui sur la station ·  2 h 40 min

Lisp : installer SBCL, ouvrir le REPL, toucher quelques signes plus.  
Java : JDK 21, IntelliJ IDEA (ou VS Code), « hello ».  
Git : nom, e-mail, deux dépôts, pousser sur GitHub.

#### 4.1.1 D’abord, sur Windows, Mac et ce WSL à vous

Plus loin, les commandes du livre ressemblent à Linux : `sbcl`, `java`, `curl`, `git`. Sur Mac, elles le sont vraiment. Sous Windows, il y a une bifurcation.

Mac, Windows, WSL

**Mac.** Installez Homebrew si vous ne l’avez pas : <https://brew.sh>  
Ensuite tout par `brew install …`. Le terminal est l’ordinaire. Spotlight, le mot Terminal, une fenêtre noire. Pas « la ligne de commande Windows » — vous n’en avez pas, ne cherchez pas.

**Windows — je recommande WSL2.** Linux dans Windows, sans deuxième machine. Sous Windows 11 ou Windows 10 version 2004 ou plus récent, ouvrez PowerShell en administrateur, lancez `wsl --install`, et redémarrez quand on le demande. Ouvrez Ubuntu et créez le nom d’utilisateur et le mot de passe Linux. Vérifiez `wsl -l -v` dans PowerShell : Ubuntu doit dire `2`. Instructions actuelles de Microsoft : <https://learn.microsoft.com/en-us/windows/wsl/install> . Ensuite copiez les commandes Linux du livre dans **Ubuntu**. Mettez les paquets à jour une fois :

``` text
sudo apt update && sudo apt upgrade -y
```

Le mot de passe à `sudo` ne s’imprime pas en astérisques. Ce n’est pas un bug. Tapez simplement à l’aveugle et frappez Entrée. Linux est secret comme ça.

IntelliJ peut rester sous Windows : File → Open → `\\wsl$\Ubuntu\home\<you>\…`. Ou vivez entièrement dans Ubuntu, selon ce qui est plus facile. Docker sous Windows s’installe comme Docker Desktop et demande d’activer WSL2 — acceptez, ne discutez pas.

**Windows sans WSL** est aussi possible : SBCL et le JDK s’installent avec des installeurs, Git est « Git for Windows », beaucoup de PowerShell ressemble. Mais chemins avec antislashs, `mvnw.cmd` au lieu de `./mvnw`, et `curl` s’appelle parfois `curl.exe`. Si vous vous perdez — WSL quand même. Sérieusement.

Dans le texte, sauf indication contraire, les commandes sont pour **Mac et Ubuntu dans WSL**. Windows natif est en annexe F.

Mauvaise idée

N’installez pas « aussi Docker, aussi Postgres, aussi Android Studio » aujourd’hui. Trois choses : SBCL, JDK, Git. Le reste — quand un chapitre le demande. La cupidité des installeurs est le chemin vers le ragoût dans `PATH` et une soirée finie avec Hello toujours non imprimé.

#### 4.1.2 Lisp : SBCL et une bête nommée REPL

Common Lisp est un langage. SBCL est une de ses implémentations — correcte, rapide, sans mysticisme en trop. Il y a beaucoup de langages Lisp, comme des soupes. Il nous faut une marmite.

**Mac :**

``` text
brew install sbcl
```

**Ubuntu dans WSL :**

``` text
sudo apt install -y sbcl
```

**Windows sans WSL :** l’installeur depuis <https://www.sbcl.org/platform-table.html> — prenez Windows, installez, SBCL apparaîtra dans le menu Démarrer.

Le lancement est le même partout :

``` text
sbcl
```

Un `*` rampera dehors. C’est un REPL : il a lu, calculé, imprimé, il attend de nouveau. Comme une calculatrice à qui on peut expliquer des jeux. Sortie : `(quit)`. Sur Mac et dans WSL, aussi Ctrl+D. Sous Windows natif, Ctrl+D peut ne pas marcher — tapez `(quit)` et ne jouez pas au héros.

Ralentissez

Si après `sbcl` il a dit `command not found` / `is not recognized as an internal or external command` — le programme n’est pas sur PATH. Sur Mac, ouvrez une **nouvelle** fenêtre de terminal après brew. Dans WSL, vérifiez `which sbcl`. Sous Windows sans WSL — redémarrez le terminal, parfois tout l’ordinateur : l’installeur a écrit le chemin, et la vieille fenêtre ne sait pas. C’est un classique. C’est embarrassant seulement les deux premières fois.

Tapez :

``` text
(+ 2 3)
```

`5`. L’opérateur est **devant**, puis les arguments, le tout entre parenthèses. Ça ressemble à une moquerie des maths, mais la règle est toujours la même : « fais cette chose avec ces choses ».

Ce qui vient de se passer

Vous avez écrit une liste. Le premier élément de la liste est **quoi faire**. Le reste est **avec quoi**. Lisp ne cherche pas un plus entre le deux et le trois, comme l’école. Il cherche le plus devant, comme une station cherche le capitaine sur la passerelle, pas « bon, n’importe qui dans le couloir ».

Maintenant cassez-le. Tapez `(+ 2 3` sans la parenthèse fermante et frappez Entrée. SBCL attendra. Il n’est pas coincé. Il attend poliment que vous finissiez le sort. Ajoutez `)` et Entrée. Ou frappez Ctrl+C. SBCL ouvre normalement son débogueur : choisissez le redémarrage étiqueté ABORT pour revenir à `*`, puis recommencez. Souvenez-vous : le silence du REPL après une parenthèse ouverte n’est pas la mort, c’est « j’écoute encore ».

``` text
(* (+ 1 2) 10)
```

D’abord un plus deux, puis fois dix. Les parenthèses sont un arbre, pas une décoration. Il y en aura beaucoup. Plus tard vous commencerez à **ne pas les remarquer**, et c’est le moment où Lisp a marché.

Encore une casse utile :

``` text
(1 2 3)
```

Vous obtiendrez quelque chose comme `illegal function call`. Lisp a décidé que `1` est un nom de fonction. Le nombre un s’est vexé : c’est un nombre, pas un sort. Pour faire d’une liste une **donnée**, pas un appel, on met une quote : `'(1 2 3)`. Souvenez-vous du geste. Il revient en semaine deux et ne part jamais.

Une chaîne :

``` text
"station MODULE"
```

Guillemets — comme en langue humaine. Sans guillemets, `station` nu est un symbole évalué comme variable. Sans valeur liée, Lisp râle.

En Lisp, « oui » s’écrit `t`, « non » est `nil`. La liste vide est aussi `nil`. Un `nil` pour deux rôles. En Lisp c’est bien. Dans la vie aussi, honnêtement. Nous ne dirons plus **true** et **false** après ça : ça sonne comme un examen de logique, et à l’écran c’est toujours `t` et `nil`.

``` text
(= 2 2)     ; T
(= 2 3)     ; NIL
(not nil)   ; T
```

Un point-virgule est un commentaire jusqu’à la fin de la ligne. Lisp ne le mange pas. Vous le mangez des yeux.

Mauvaise idée

N’installez pas dix Lisps « au cas où ». SBCL suffit. Emacs avec SLIME est un trou doux dans lequel vous tomberez vous-même quand vous serez mûr. Aujourd’hui une fenêtre noire suffit. Clojure, Racket, Scheme — univers voisins. Plus tard. Si vous installez tout d’un coup, la quête de la semaine sera « lequel des quatre REPL ai-je ouvert ».

Un fichier `hello.lisp` dans le dossier `lisp-experiments` :

``` text
(format t "station MODULE on the line~%")
```

Chargez-le dans un SBCL déjà ouvert :

``` text
(load "hello.lisp")
```

Le chemin doit correspondre à **d’où** vous avez lancé SBCL. Si le fichier est dans un autre dossier — soit `cd` là avant `sbcl`, soit un chemin complet. « J’ai le fichier, Lisp ne le voit pas » est presque toujours « vous êtes dans le mauvais dossier ». Il n’y a pas de `(pwd)` dans SBCL comme dans bash ; dans le terminal **avant** le lancement : `pwd`.

#### 4.1.3 Java : bavard, mais il vous nourrit

Vérifiez :

``` text
java -version
javac -version
```

Vous voulez 21 (dix-sept est encore vivant, mais 21 est mieux). `java` — lancer ce qui est déjà cuit. `javac` — le cuire. Si `java` marche mais `javac` est introuvable, vous avez peut-être seulement un JRE, ou le répertoire du JDK manque sur PATH. Vérifiez que JDK 21 est installé et son `bin` sur PATH. Sur la station, c’est comme recevoir une bouilloire sans résistance.

**Mac :** `brew install openjdk@21` et, suivant l’indice de brew, mettez-le sur `PATH`. Souvent brew imprime lui-même deux lignes de `sudo ln` ou `echo '…' >> ~/.zshrc`. Copiez-les. Ne jouez pas au héros avec « je m’en souviendrai plus tard ».

**WSL :** `sudo apt install -y openjdk-21-jdk` — si le paquet n’est pas là, prenez Temurin : <https://adoptium.net> (il y a Linux et Windows).

**Windows sans WSL :** le même Adoptium, MSI, cochez « add to PATH ». Après installation, fermez PowerShell et rouvrez-le.

IntelliJ IDEA — depuis <https://www.jetbrains.com/idea/download/> , pour Mac et Windows. Depuis 2025.3 il y a un seul installeur ; l’ensemble gratuit de fonctions suffit pour ce cours. Un abonnement Ultimate n’est pas requis. La flèche verte lance `main`. VS Code marche aussi, mais installez alors Extension Pack for Java. Vous pourrez discuter de qui est plus noble après avoir une offre.

Répertoire `java-basics`, fichier `Hello.java` :

``` text
public class Hello {
    public static void main(String[] args) {
        System.out.println("station MODULE on the line");
    }
}
```

Nom de fichier = nom de classe. `Hello.java` et `class Hello`. Si le fichier est `hello.java` et la classe `Hello`, sur certains systèmes vous aurez de la chance, sur d’autres non. Ne jouez pas la chance. Majuscule, comme Java dans son passeport.

Depuis le terminal (Mac / WSL) :

``` text
javac Hello.java
java Hello
```

Sous Windows natif, pareil, si `javac` est sur PATH. Si « is not recognized as a command » — PATH n’a pas collé, fermez et rouvrez le terminal, ou WSL après tout.

Ralentissez

`javac Hello.java` fait un fichier `Hello.class`. Ce n’est plus du texte, c’est du bytecode pour la JVM. `java Hello` — **sans** `.class` dans la commande. Écrivez `java Hello.class` — il se vexera. Écrivez `java Hello.java` sur de vieux JDK — vexation aussi. Sur 21, on peut parfois `java Hello.java` d’un coup, sans `javac`. On peut. Comprendre que dedans il y a deux étapes, il le faut quand même : au travail le build sera Maven, et il y a plus d’étapes.

Java veut une classe, `main` et des points-virgules. À côté de Lisp, c’est comme remplir un formulaire après avoir parlé à un ami. Les emplois, cependant, ressemblent à ça.

Cassez-le exprès. Retirez le point-virgule après `println(...)`. `javac` écrira `';' expected` et un numéro de ligne. C’est le message le plus amical de la station. Puis remettez le point-virgule. Puis mettez la classe `Hello` dans un fichier `Bye.java` et voyez ce qu’il dit. Puis remettez-la. Le but n’est pas un fichier parfait, c’est un réflexe : vous lisez l’erreur, vous ne la fermez pas.

Dans IntelliJ : New Project → New Java Class → `Hello` → flèche verte. S’il n’y a pas de flèche — cliquez dans `main` avec la souris, un triangle vert apparaît dans la gouttière avec les numéros de ligne. Si « SDK not specified » — File → Project Structure → SDK → 21. L’IDE n’est pas télépathe : il faut lui dire où est le JDK.

#### 4.1.4 Git aujourd’hui, pas « quand ce sera joli »

Git est une mémoire avec versions. Pas « le nuage ». Le nuage est GitHub, une entreprise séparée avec un site web. Git marche sans Internet. GitHub sert à accrocher la mémoire sur une clôture où une personne avec un poste à pourvoir regardera.

``` text
git config --global user.name "Vasya Module"
git config --global user.email "vasya@example.com"
```

Le nom est comment vous appeler dans l’historique des commits. L’e-mail est celui sur GitHub, sinon les étoiles de commit ne colleront pas au compte. Ce n’est pas une chicane.

Git : sur Mac il est souvent déjà là, sinon `brew install git`. Dans WSL : `sudo apt install -y git`. Sous Windows : <https://git-scm.com/download/win> — et ensuite **soit** Git Bash, **soit** WSL de nouveau, où git est déjà celui de Linux.

Sur github.com, faites un compte et un dépôt vide `java-basics`. Pas de case README si vous allez pousser un dossier déjà existant — sinon GitHub crée un commit, vous avez le vôtre, et ils se battent. Défaire cette bataille plus tard est ennuyeux.

Allez dans le dossier existant contenant `Hello.java` ; remplacez `/full/path/to/java-basics` par son vrai chemin :

``` text
cd /full/path/to/java-basics
git init
```

Un fichier `.gitignore` (vous pouvez le faire dans un éditeur si PowerShell discute avec `echo`) :

``` text
*.class
.idea/
```

`*.class` — ne traînez pas le bytecode dans git, il cuit depuis `.java`. `.idea/` — ne traînez pas les réglages de l’IDE, ils sont à vous, pas à la station.

``` text
git add .
git commit -m "Hello from week 0"
```

Si git écrit `Please tell me who you are` — vous avez sauté `git config`. Faites-le et commitez de nouveau.

Connectez le distant. Remplacez `YOUR-USERNAME` par votre identifiant GitHub, ou copiez l’URL HTTPS de votre dépôt vide :

``` text
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/java-basics.git
git remote -v
git push -u origin main
```

Pour l’authentification, préférez la connexion navigateur offerte par Git Credential Manager ou GitHub CLI. S’il vous faut un jeton d’accès personnel, utilisez un jeton fine-grained limité à ces dépôts d’étude, avec permission Contents lecture/écriture et une expiration. Suivez les instructions actuelles de GitHub sur les jetons : <https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens> . Traitez le jeton comme un mot de passe : ne le mettez jamais dans du code, un README ou une capture d’écran.

Ralentissez

Une branche locale fraîche peut s’appeler `master` ou `main`, selon la configuration Git. La commande `git branch -M main` ci-dessus rend le nom explicite. Le réglage de branche par défaut de GitHub ne renomme pas votre branche locale.

Si `push` a été rejeté parce que GitHub a déjà un README et que vous n’avez pas d’ancêtre commun :

``` text
git pull origin main --rebase
git push -u origin main
```

Si ça vous fait peur — supprimez le dépôt vide sur le site, faites-en un nouveau **sans** README, poussez de nouveau. Pour la semaine 0, c’est plus honnête qu’une heure de rituels de merge.

Un deuxième dépôt `lisp-experiments` avec un fichier `hello.lisp`. Même une ligne. Deux clôtures. Java sur l’une, parenthèses sur l’autre. Ne versez pas tout en un tas appelé « école » : dans un mois vous ne trouverez pas où est le capteur et où est le serveur.

Cachez-le sur GitHub

Deux dépôts, un commit chacun. Un README de trois phrases : qui vous êtes, ce que c’est, comment le lancer. « Lancer » = une commande concrète, pas « bon, dans IDEA ».

Un README pour `java-basics` maintenant :

``` text
java-basics
Programs from month one.

Run:
javac Hello.java
java Hello
```

Trois lignes. Déjà mieux que vide. Vous ajouterez plus tard.

#### 4.1.5 Comment parler à une erreur

Un compilateur et un REPL sont des enseignants désagréables. Ils ont presque toujours raison. Lisez la **première** erreur depuis le haut. La ligne compte plus que le sentiment « tout est mort ». Si vous avez collé l’erreur dans une recherche — collez-la sans votre nom de fichier et sans le tas de guillemets que vous avez inventés vous-même.

Ce qui vient de se passer

Une erreur n’est pas une note. La note vient à l’entretien, et encore pas pour le nombre d’erreurs, mais pour savoir si vous pouvez les lire. L’exercice d’aujourd’hui : cassé, lu, réparé, vivant.

Invités fréquents de la semaine 0 :

- `command not found` — pas de programme, ou pas de PATH.
- `';' expected` — Java veut un point-virgule. Regardez la ligne nommée, et la ligne **au-dessus** : parfois le compilateur pointe une ligne **voisine**.
- `cannot find symbol` — une faute de frappe dans un nom. `System.out` n’est pas `system.out`. Java se souvient de la casse comme un archiviste vexé.
- `illegal function call` en Lisp — une liste sans quote qui voulait être une donnée.
- `end of file on #<stream>` — une parenthèse non fermée à la fin du fichier.

Ne cochez pas dix cases « tout réparer » dans l’IDE sans regarder. Une case peut renommer la mauvaise chose. Lisez.

#### 4.1.6 Une carte de la soirée, si tout est parti de travers

Coincé sur SBCL — laissez Java pour plus tard, amenez Lisp à `(+ 2 3)`. Coincé sur Java — laissez Git, faites marcher `Hello`. Git sans Hello n’a toujours rien à pousser sauf du vide.

Rien ne marche — écrivez trois faits sur papier : (1) quelle commande, (2) toute l’erreur, (3) dans quel dossier vous étiez. Avec ce papier, vous pouvez demander à un voisin, une IA ou un forum. Sans le papier, vous aurez « bon, montre l’erreur », et vous aurez honte deux fois.

Quête 0.L1 · Lisp

Dans le REPL : la somme de 1 à 5 avec un seul `+` ; le produit de 2, 3 et 4 ; « dix moins trois, puis fois deux ». Écrivez les réponses en commentaire dans `hello.lisp`.

Quête 0.J1 · Java

`Hello` imprime votre nom et la date d’aujourd’hui (comme simple chaîne pour l’instant). Lancez-le depuis l’IDE **et** depuis le terminal. Si l’un des deux n’a pas marché — c’est la quête.

Quête 0.G1 · Git

Un deuxième commit, un push, ouvrez la page sur github.com et voyez vos fichiers. Si vous ne les avez pas vus — pas « plus tard », réparez maintenant.

Quête 0.L2 · Lisp

Cassez exprès : appelez `(+ 2 "station")`. Lisez l’erreur à voix haute. Puis appelez `(concatenate 'string "MODULE-" "1")`. La différence : plus additionne des nombres, les chaînes se collent autrement. Écrivez l’erreur et le résultat réussi en commentaire — c’est un journal de station, pas de la honte.

Quête 0.J2 · Java

Ajoutez une deuxième ligne d’impression : combien de compartiments sur la station (n’importe quel nombre). Compilez. Puis changez le nombre, ne compilez **pas**, lancez le vieux `java Hello`. Vous verrez le vieux nombre. C’est à ça que sert `javac`. Puis compilez de nouveau.

Sabotage du dimanche

Dessinez sur papier ce qui arrive quand vous frappez Run. D’où vient `java`, où va le `.class`. Vous n’avez pas à deviner jusqu’à l’octet. Vous devez commencer à soupçonner que le bouton n’est pas de la magie.

## 5 Mois 1. L’ordinateur, plus ou moins, obéit

À la fin de la quatrième semaine, vous avez votre propre programme console Java — pas un chapitre de tutoriel copié, **le vôtre** — et il vit sur GitHub. Il n’y a pas de Spring, et c’est une fête. Lisp : noms, « si », fonctions, le premier jeu sur une station toujours à deux doigts de se désagréger.

La station MODULE pend en orbite depuis environ cent ans, tenue par du ruban adhésif, de l’optimisme et trois capteurs qui marchent encore. Vous êtes le nouveau mécanicien. Félicitations. La combinaison est dans le casier. Quelqu’un a déjà bu le café.

Le premier mois n’est pas « apprendre la programmation ». C’est le mois où l’ordinateur cesse d’être un meuble et devient une créature à qui on peut poser des questions — et il répond parfois. Parfois il râle. Parfois il se tait, et c’est pire.

Quatre quarts. Après chacun — un commit, même tordu. Surtout tordu.

Aujourd’hui sur la station ·  2 h 40 min

Lisp : quarante minutes dans le REPL, jusqu’à ce que les parenthèses cessent de ressembler à une blague à vos dépens.  
Java : types, `if`, listes, objets, un fichier. Console, pas navigateur.  
À la fin du mois : un TODO qui survit à une coupure, et un README que quelqu’un d’autre peut utiliser pour le lancer.

### 5.1 Leçon 1. Comment nommer une chose et lui dire quoi faire

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Aujourd’hui sur la station ·  2 h 40 min

Lisp : un symbole, `let`, `defun`, `if`, `cond`, demander à un humain.  
Java : `int` / `String` / `boolean`, `if` / `else if`, `for`, `Scanner`.  
Le capteur d’aujourd’hui est l’énergie du réacteur. Si elle est zéro, vous pouvez arrêter de lire le manuel : la station deviendra très calme et très froide.

Premier quart. La soute sent le ruban adhésif brûlé et quelque chose qui fut du café. Au mur, un capteur clignote en jaune — pas parce qu’il est intelligent, parce qu’il y a une ampoule pour chaque mode. Le capitaine à l’interphone a seulement dit : « on a de l’énergie ? » Vous ouvrez le REPL comme une boîte à outils.

#### 5.1.1 Lisp : symboles, `defun`, `if`

En Lisp, les noms sont des **symboles**, presque comme des étiquettes sur des caisses dans la soute. Pas la chaîne `"energy"`, pas une cellule mémoire avec un autocollant. Un symbole. On peut le mettre dans une liste, le comparer, le passer. Pour l’instant, simple : accrochez une étiquette, mettez un nombre dessus.

Globalement (bien pour nos jeux) — `defparameter`. Localement, « seulement ici » — `let`.

Ouvrez SBCL. Sur Mac et dans WSL, c’est juste `sbcl`. Sous Windows natif — le raccourci, ou le même mot dans un terminal si PATH est vivant. L’astérisque `*` est l’invite, pas la multiplication.

Tapez ceci, **parenthèses comprises** :

``` text
(+ 2 3)
```

Vous devez obtenir `5`. L’opérateur vient d’abord. Ce n’est pas une blague ni un examen de notation polonaise — Lisp est toujours ainsi : « fais cette chose à cette chose ».

Maintenant une étiquette :

``` text
(defparameter *energy* 100)
```

SBCL répondra quelque chose comme `*ENERGY*`. Par défaut, le lecteur convertit l’entrée de nom ordinaire non échappée en majuscules : `*energy*` et `*ENERGY*` dans le même paquet donnent donc la même étiquette. C’est une règle de lecture, pas une indifférence inhérente à la casse : l’échappement peut préserver les minuscules dans un nom de symbole. Les astérisques ne sont pas de la syntaxe. C’est une habitude de Lisper qui crie : « c’est global, ne marche pas dessus ». Comme un panneau sol mouillé.

Ce qui vient de se passer

Vous n’avez pas « créé une variable » au sens Java. Vous avez accroché la valeur `100` au symbole `*energy*`. Demandez le symbole — vous obtenez cent. Accrochez autre chose — le cent a disparu. Il n’y a pas de `int` sur l’étiquette. Lisp ne surveille pas si vous y mettez un boulon ou un écrou. Pas encore.

Lisez-le :

``` text
*energy*
```

`100`. Sans les astérisques, ça ne marchera pas : le symbole s’appelle littéralement `*energy*`. Tapez `energy` et SBCL dira que la variable n’est pas liée. Traduction : « il n’y a pas d’étiquette `energy` dans cette soute. Il y a `*energy*`. »

Localement, pas pour toute la station :

``` text
(let ((oxygen 40)
      (power 12))
  (+ oxygen power))
```

Ralentissez

`let` est « faire une poche pour la durée de cette parenthèse ». Dans la poche, deux noms : `oxygen` est 40, `power` est 12. Le corps est `(+ oxygen power)`. Le résultat de tout le `let` est ce que le corps a renvoyé, soit 52. Dehors, `oxygen` ne veut de nouveau dire personne. Après le `let`, essayez de taper juste `oxygen`. Erreur. La poche s’est effondrée. Ce n’est pas un bug. Ce sont les manières : ne laissez pas d’écrous sur le sol du couloir.

Cassez-le exprès. Tapez :

``` text
(let ((oxygen 40)
      (power 12))
  (+ oxygen power)
```

Il vous manque une parenthèse fermante. SBCL attendra. Le curseur clignote comme un capteur à qui personne n’a dit d’arrêter. Finissez avec `)` ou Ctrl+C / sortez du désordre avec `(abort)` si vous êtes déjà malheureux. Leçon : les parenthèses sont un arbre, pas une décoration. Comptez-les. Plus tard vous arrêterez de compter des yeux et commencerez à les sentir.

Cassez encore :

``` text
(let (oxygen 40)
  oxygen)
```

Il râlera probablement. L’argument de `let` est une **liste de liaisons**, et chaque liaison est sa propre petite liste `(name value)`. Sans les parenthèses intérieures, Lisp ne sait pas où le nom s’est terminé et où le nombre a commencé. C’est comme écrire « écrous 40 » sur une caisse sans séparateur : le commis ne sait pas si ce sont quarante écrous ou un écrou nommé Quarante.

Correct de nouveau :

``` text
(let ((oxygen 40))
  oxygen)
```

`; => 40`

Une fonction est un sort nommé :

``` text
(defun report (energy)
  (if (>= energy 50)
      "reactor stable"
      "low energy"))
```

Ralentissez

`defun` se déplie littéralement en define function. Puis le nom `report`. Puis entre parenthèses, la liste des paramètres — ici, un : `energy`. Ce n’est pas le global `*energy*`. C’est une étiquette locale : « ce qu’on m’a remis ». Le corps est un `if`. `if` a trois emplacements : la question, quoi faire si oui, quoi faire si non. La question : `(>= energy 50)` — l’énergie est-elle supérieure ou égale à cinquante ? Si oui — la chaîne sur un réacteur stable. Si non — la chaîne sur l’énergie basse. Tout le `if` **renvoie** une chaîne. La fonction renvoie ce que le `if` a renvoyé. Pas d’impression. Pas encore.

Appelez-la :

``` text
(report 80)
(report 10)
(report 50)
```

Doit être : stable, basse, stable. Cinquante passe parce que c’est `>=`, pas `>`. Le genre de minuscule chose que les stations transforment en accidents.

Ce qui vient de se passer

`(report 80)` est un **appel**. Nom de fonction devant, argument après, tout entre parenthèses. Si vous écrivez `report(80)` comme Java, Lisp décidera que `report` est une variable et `(80)` une liste séparée à évaluer. Sentiments blessés partout. Parenthèses à l’extérieur, nom à l’intérieur, arguments à côté. Toujours.

Oubliez la branche « non » de `if` :

``` text
(defun report-broken (energy)
  (if (>= energy 50)
      "reactor stable"))

(report-broken 80)
(report-broken 10)
```

Premier appel — une chaîne. Deuxième — `nil`. La station se tait. Parfois c’est pire qu’une sirène. `nil` en Lisp est « non », « vide », « n’a pas marché », « il n’y a pas de liste ». Un rien portant plusieurs chapeaux. Nous ne disons pas « false » : l’écran imprime toujours `nil`.

Plusieurs barreaux — `cond` :

``` text
(defun status (n)
  (cond
    ((>= n 80) 'green)
    ((>= n 40) 'yellow)
    (t 'red)))
```

Ralentissez

`cond` est une échelle de questions. Chaque étage : `(question answer)`. La première qui revient non-`nil` gagne ; les autres n’ont même pas un regard. `t` à la fin est « dans tous les autres cas », le else cosmique. `t` en Lisp est « oui », l’universel. Pas « true ». L’écran dit `t`. `'green` n’est pas une chaîne. C’est un **symbole**, une étiquette. La quote veut dire : n’évalue pas, mets en poche tel quel. Sans la quote, Lisp cherche une variable nommée `green` et n’en trouve pas.

Vérifiez :

``` text
(status 90)
(status 40)
(status 0)
```

`GREEN`, `YELLOW`, `RED`. SBCL écrit encore en majuscules. Mêmes symboles.

L’ordre des barreaux compte. Mettez `(t 'red)` d’abord et tout est toujours rouge. Une échelle dont la première marche est le sol. Essayez, admirez, remettez.

Comparez les chaînes avec `(string= a b)`. Nombres : `=`, `<`, `>`, `<=`, `>=`. Le reste peut attendre. La vie est longue.

Trois exemples qui marchent, pas un.

Exemple A. Amarrage :

``` text
(defun dock-comment (speed)
  (if (< speed 5)
      "you can breathe"
      "dent incoming"))
```

Exemple B. Oxygène dans un compartiment — pas l’énergie, même geste :

``` text
(defun oxygen-ok (percent)
  (cond
    ((>= percent 18) 'ok)
    ((>= percent 12) 'masks)
    (t 'evacuate)))
```

Exemple C. Deux capteurs à la fois :

``` text
(defun can-open-hatch (energy oxygen)
  (if (and (>= energy 20) (>= oxygen 18))
      'open
      'wait))
```

`and` — les deux. `or` — un suffit. `(not x)` — retourne-le. `nil` se retourne en `t`, tout le reste en `nil`. Oui, « tout le reste » en Lisp compte comme « oui ». Zéro est aussi « oui », contrairement à certains langages qui traitent zéro en personne. `(if 0 'yes 'no)` renvoie `YES`. Apprenez-le le premier jour pour ne pas être surpris à trois heures du matin.

Demandez à un humain dans le REPL :

``` text
(defun ask-number ()
  (format t "Enter a number: ")
  (finish-output)
  (parse-integer (read-line) :junk-allowed t))
```

Ce qui vient de se passer

`format t` écrit dans le terminal. `t` ici est « sortie standard », pas « oui », même si c’est le même symbole. La vie est compliquée. `finish-output` — poussez les lettres hors du tuyau **maintenant**, ne les thésaurisez pas jusqu’à la fin de ligne. Sans ça, sur certains systèmes l’invite apparaît **après** que vous avez déjà tapé quelque chose. Hilarant. Une fois. `read-line` écoute jusqu’à Entrée et renvoie une chaîne. `parse-integer` transforme les lettres en nombre. `:junk-allowed t` veut dire « s’il y a des ordures après les chiffres, ne plante pas, prends ce que tu peux ». Tapez `12abc` — vous obtenez 12. Tapez `asdf` — vous obtenez `nil`. Un haussement d’épaules.

Appelez `(ask-number)`, tapez `42`, obtenez `42`. Tapez `hello`, obtenez `nil`. Puis écrivez un wrapper qui ne fait pas confiance à `nil` :

``` text
(defun ask-energy ()
  (let ((n (ask-number)))
    (if (numberp n)
        n
        (progn
          (format t "that's not a number~%")
          (ask-energy)))))
```

`numberp` — « est-ce un nombre ? » La queue `p` sur les noms Lisp est prédicat, une question oui/non. `progn` — faire plusieurs choses à la suite, renvoyer la dernière. La récursion « redemander » est un spoiler pour la leçon quatre, mais pour l’entrée c’est honnête : les humains tapent au hasard. C’est leur hobby.

Mauvaise idée

Morts de parenthèses communes aujourd’hui : `(defun report energy ...)` — paramètres sans leurs propres parenthèses. Il faut `(energy)`. `(if >= energy 50 ...)` — `>=` est une fonction, vous l’appelez aussi avec des parenthèses : `(>= energy 50)`. Un `)` en trop à la fin de `defun` — SBCL commence à lire la ligne **suivante** comme ordure. Regardez **quelle** parenthèse il déteste, pas toutes à la fois.

Encore un rituel REPL. Tapez ceci exprès :

``` text
(1 2 3)
```

Une erreur comme `undefined function: 1`. Lisp a décidé que c’était un **appel** : fonction `1`, arguments `2` et `3`. Un se vexe. Pour garder une liste liste, il faut une quote : `'(1 2 3)`. C’est la leçon 2, mais l’erreur surgira aujourd’hui si votre main ajoute des parenthèses toute seule. Maintenant vous la reconnaîtrez.

#### 5.1.2 Java : des types qui surveillent pour ne pas mélanger un boulon avec un écrou

En Java, chaque boîte dit ce qu’il y a dedans. Le compilateur est un commis d’entrepôt grognon. Pas un REPL au même sens : vous écrivez un fichier, compilez, lancez, obtenez une erreur. En échange, le commis attrape une partie de la stupidité **avant** le vol, pas pendant l’amarrage.

``` text
int energy = 100;
String name = "MODULE";
boolean ok = energy >= 50;
```

`int` — un nombre entier. `String` — texte, S majuscule, parce que c’est une classe, pas « juste un chiffre ». `boolean` — `true` / `false`. Nous ne traduisons pas ça en « vérité/fausseté » dans le code : le fichier dira `true` et `false`, et les offres d’emploi aussi.

Ralentissez

La ligne `boolean ok = energy >= 50;` n’est pas un « si ». C’est une **expression** qui devient elle-même `true` ou `false`, et vous mettez ça dans la boîte `ok`. Plus tard vous pouvez demander `if (ok)`. Ou aller droit à `if (energy >= 50)`. Les deux honnêtes. Le premier est pratique quand vous traînerez la condition ailleurs plus tard.

``` text
if (ok) {
    System.out.println("reactor stable");
} else {
    System.out.println("low energy");
}
```

Les accolades sont un enclos pour le code. Le point-virgule est « la phrase est terminée ». Sans lui, Java ne commence pas la phrase suivante. Il râle.

La classe `Energy` vit dans le fichier `Energy.java`, ou Java se vexe. Il le fait beaucoup.

Entrée depuis le sol :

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

Ce qui vient de se passer

`import` — « commis, va chercher la caisse `Scanner` dans la pièce `java.util` ». Sans l’import, le compilateur ne sait pas ce qu’est `Scanner`. `public class Energy` — le plan. `main` — la porte à laquelle la commande `java Energy` frappe. `new Scanner(System.in)` — brancher une oreille sur le clavier. `nextInt()` — attendre un nombre entier. `else if` — le barreau suivant, comme `cond`. L’ordre compte encore : 80 d’abord, puis 40, puis tout le reste.

Mac, Windows, WSL

**Mac / WSL.** Dans le dossier avec le fichier :

``` text
javac Energy.java
java Energy
```

**Windows sans WSL.** Pareil, si `javac` est sur PATH. Si vous obtenez « is not recognized as an internal or external command » — le JDK n’a jamais été écrit dans PATH. Fermez le terminal, rouvrez-le. Toujours non — installez Temurin 21 avec la case PATH, ou allez à WSL, où `sudo apt install -y openjdk-21-jdk`.

Une boucle, pour que ça tictaque :

``` text
for (int i = 0; i < 3; i++) {
    System.out.println("tick " + i);
}
```

Il imprimera `tick 0`, `tick 1`, `tick 2`. Depuis zéro, comme les tableaux, pas comme les gens. `i++` — ajouter un après le passage. Trois parties dans les parenthèses du `for` : où commencer, combien de temps tourner, quoi faire après chaque tour.

Trois exemples de plus, déjà pas sur l’énergie.

Exemple A. Moyenne de trois températures — même geste que la quête, mais vos yeux d’abord :

``` text
int a = 18, b = 21, c = 7;
double avg = (a + b + c) / 3.0;
```

`3.0` pour que la division soit fractionnaire. `(a + b + c) / 3` sur des entiers coupe la queue. Règle de Java : entiers sur entiers — entier. Le commis ne râle pas ici. Il vole **silencieusement** la fraction. C’est pire qu’une erreur.

Exemple B. Comparez les chaînes avec `.equals`, pas `==` :

``` text
String cmd = "list";
if (cmd.equals("list")) {
    System.out.println("listing");
}
```

`==` sur les objets demande « est-ce la même boîte en mémoire ? » pas « les boîtes disent-elles la même chose ? » Parfois ça marche par accident. Puis ça arrête. Puis vous passerez trois heures à accuser l’univers.

Exemple C. Plusieurs commandes dans `main` — ça sent déjà la leçon 2, mais laissez `while` passer en éclair :

``` text
int n = 3;
while (n > 0) {
    System.out.println("left " + n);
    n = n - 1;
}
```

Tant que `n > 0` — imprimer et rétrécir. Oubliez de rétrécir — boucle infinie, le terminal comme un capteur à qui personne n’a dit d’arrêter. Ctrl+C.

#### 5.1.3 Si ça a cassé : Java râle, et c’est normal

Le compilateur écrit beaucoup. Lisez la **première** erreur, pas la dernière. Souvent la première enfante le reste.

**La classe ne correspond pas au fichier.** Dans `Energy.java` vous avez écrit `public class Energia`. Il râle : class Energia is public, should be declared in a file named Energia.java. Renommez soit le fichier, soit la classe. Ils sont une seule créature.

**Oublié le point-virgule.** La ligne `int energy = 100` sans `;` — ‘;’ expected. Java ne peut pas deviner où la pensée s’est terminée. Mettez-le.

**Oublié l’import.** `Scanner` sans `import java.util.Scanner;` — cannot find symbol. Un symbole est un nom qui n’est pas dans la portée. Pas « la magie a cassé ». Il vous manque soit un import, soit vous avez fait une faute : `scanner` en minuscules est déjà une autre bête.

**Main introuvable.** Vous avez lancé `java Energy`, mais la méthode s’appelle `Main` ou il manque `String[] args`. La porte doit ressembler à ceci : `public static void main(String[] args)`. Sinon la JVM se tient dans le couloir et ne sait pas où frapper.

**Accolade.** `reached end of file while parsing` — il vous manque un `}`. Comptez. Dans IntelliJ, le surlignage aide : cliquez une accolade, l’autre s’allume. Si elle ne s’est pas allumée — elle n’est pas là.

**Vous avez tapé des lettres dans `nextInt()`.** Plus la compilation, déjà le vol : `InputMismatchException`. Scanner attendait un nombre, a reçu « pshh ». Nous l’attraperons en leçon 4. Aujourd’hui redémarrez et tapez des chiffres. Ou lisez une chaîne et analysez-la vous-même — mais c’est une étape plus tard.

Mauvaise idée

Ne collez pas « les morceaux manquants de trois sites web » dans un fichier. Une classe, un `main`, ça a tourné, puis changez-le ligne par ligne. On n’assemble pas une station depuis trois plans différents sur le genou. Bon, on le fait, mais alors elle ne s’amarre pas.

Trois courses des yeux qui marchent avant les quêtes.

1.  Mettez l’énergie à 80, 40, 39, 0. Quatre réponses : vert, jaune, rouge, rouge. Si 40 donne rouge — vous avez écrit `>`, pas `>=`.
2.  Échangez les seuils : `>= 40` d’abord, puis `>= 80`. Tapez 90. Vous obtiendrez jaune, parce que 90 est aussi `>= 40`, et le deuxième barreau n’a jamais un regard. L’ordre n’est pas de l’esthétique.
3.  Imprimez `energy` avant le `if` et après. Le nombre ne change pas parce que vous en avez parlé. `if` ne dépense pas d’énergie. Dépenser est la leçon 3.

Cachez-le sur GitHub

Dans `lisp-experiments` — `module-01.lisp`. Dans `java-basics` — `Energy`. Un commit comme `week1: energy status`.

Quête 1.L1 · Lisp

`dock-ok` : vitesse d’amarrage. Sous 5 — `"soft"`, sinon `"too fast"`. Vérifiez sur 3 et sur 9. La station vous demande de ne pas éperonner le sas.

Quête 1.L2 · Lisp

`airlock` : deux pressions, dedans et dehors. Égales — `'open`, sinon `'sealed`. Comparez avec `=`. Ouvrir l’écoutille parce que c’est « presque égal » est une mauvaise comédie.

Quête 1.L3 · Lisp

`lamp` : énergie 0..100. Renvoyez `'green` / `'yellow` / `'red` avec les mêmes seuils que `status` dans le texte (80 et 40). Appelez-la sur 100, 80, 79, 40, 0. Cinq appels, cinq réponses, en commentaire à côté. Si même une réponse est fausse — seuils ou ordre de `cond`.

Quête 1.J1 · Java

Trois nombres — températures de compartiments. Imprimez la moyenne. Si l’un est sous zéro — aussi le mot `ALARM`. Calculez la moyenne par `3.0`, ou Java coupera la fraction comme inintéressante.

Quête 1.J2 · Java

Un jeu : la machine choisit 1..10 (`Math.random()`), vous devinez une fois. « right » / « low » / « high ».

Quête 1.J3 · Java

Énergie depuis le clavier, jusqu’à ce que l’humain donne un nombre entier de 0 à 100 inclus. Lettres et nombres hors intervalle — redemandez, ne plantez pas. Pour l’instant `while (true)` et `break` quand le nombre est honnête conviennent. `Scanner.nextLine()` plus `Integer.parseInt` est plus facile à attraper que mélanger `nextInt` avec des chaînes. Si ça a cassé sur les lettres — c’**est** la quête, pas « plus tard ».

SICP · n’ouvrir que si ça démange

Ça vous a attrapé que `if` en Lisp **renvoie** une valeur, au lieu de « faire une chose » ? SICP parle d’expressions. Pas maintenant — quand la démangeaison ne vous laissera pas dormir.

Sabotage du dimanche

Dans le navigateur : `view-source:` et n’importe quel site. Ce n’est pas Java. C’est du texte que quelqu’un exécute plus tard. Agréable de se sentir en coulisses.

Le capitaine à l’interphone de nouveau : « alors, l’énergie ? » Vous ne dites pas « bien ». Vous dites `green`. La station commence à soupçonner que vous savez lire les capteurs. Quelqu’un a toujours bu le café.

### 5.2 Leçon 2. Boîtes, listes et couloir sans fin

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Aujourd’hui sur la station ·  2 h 40 min

Lisp : `quote`, `first` / `rest`, `cons`, `length`, `member`, `dolist`, un peu de `loop`.  
Java : un tableau, `ArrayList`, `HashMap`, une boucle sur une collection.  
La quête d’aujourd’hui — une liste de tâches dans la console. Après extinction, tout est oublié. Fichiers — après la leçon suivante. L’intrigue s’épaissit.

Deuxième quart. Le couloir de la station n’est pas une métaphore, c’est littéralement un couloir : sas, puis un tube, puis le réacteur, puis le compartiment qui fut une serre et est maintenant des caisses. Sur un bout de papier, le dernier mécanicien a laissé une liste de pièces, écrite trois fois, de trois façons différentes. Vous décidez que l’ordinateur peut au moins être cru pour l’ordre.

#### 5.2.1 Lisp : les listes — à peu près tout, en fait

Vous écrivez une liste entre parenthèses. Si vous ne mettez pas de quote, Lisp décide que c’est un **appel** et essaie d’appeler `1` comme fonction. `1` se vexe. Vous avez déjà vu ça hier. Aujourd’hui c’est un outil.

``` text
'(1 2 3)
'(antenna corridor reactor)
```

Ce qui vient de se passer

La quote `'` est du sucre pour `(quote ...)`. `(quote (1 2 3))` et `'(1 2 3)` sont pareils : « voici des données, ne les touche pas comme du code ». Sans la quote, `(antenna corridor reactor)` veut dire : appelle la fonction `antenna` avec les arguments `corridor` et `reactor`. Il n’y a pas de fonction `antenna`. Erreur. Avec la quote, ce sont juste trois étiquettes dans une boîte.

`(list 1 2 3)` — pareil, mais il évalue d’abord les arguments :

``` text
(list 1 (+ 1 1) 3)
; (1 2 3)

'(1 (+ 1 1) 3)
; (1 (+ 1 1) 3)
```

Dans le deuxième cas, `(+ 1 1)` est simplement assis là comme une liste. Pas un deux. `quote` empêche l’évaluation de la forme quotée et de son contenu. Il s’agit d’évaluation, pas d’un mécanisme qui gèle les objets. Ne modifiez pas destructivement des données littérales quotées : les conséquences sont indéfinies. Besoin de changer quelque chose ? Construisez une liste fraîche avec `list`, ou copiez d’abord la structure que vous comptez modifier. `list` évalue les morceaux, puis assemble une nouvelle liste.

![Livrez l’expression. Ne la lancez pas. quote laisse (+ 1 1) comme données ici. Quoter ne rend pas les données littérales sûres à modifier.](assets/02-quote.jpg)

Livrez l’expression. Ne la lancez pas.
quote laisse (+ 1 1) comme données ici. Quoter ne rend pas les données littérales sûres à modifier.

Tête et queue. Une liste, comme une comète :

``` text
(first '(a b c))  ; A
(rest  '(a b c))  ; (B C)
(first '())       ; NIL
(rest  '(a))      ; NIL
```

Ralentissez

Une liste n’est pas « un tableau de trois cellules ». C’est une paire : une tête et **le reste de la liste**. `(A B C)` est construit comme « A, et aussi (B C) ». `(B C)` est « B, et aussi (C) ». `(C)` est « C, et aussi vide ». Vide est `nil` ou `'()`. Un rien pour tout le monde. C’est pourquoi `(rest (rest (rest '(a b c))))` donne `NIL`. Tête enlevée trois fois — plus personne. Les grand-pères disaient `car` et `cdr`. Ce sont les mêmes `first` et `rest`, ils sonnent juste comme une panne. Les vieux textes sont `car`/`cdr` partout. Nous écrivons `first`/`rest` pour que ça ne ressemble pas à une station assemblée en 1959. Bien que MODULE, honnêtement, l’ait peut-être été.

Tapez la chaîne, ne soyez pas paresseux :

``` text
(defparameter *rooms* '(airlock corridor reactor))
(first *rooms*)
(rest *rooms*)
(first (rest *rooms*))
(first (rest (rest *rooms*)))
```

`AIRLOCK`, `(CORRIDOR REACTOR)`, `CORRIDOR`, `REACTOR`. Vous venez de marcher le couloir à la main. C’est toute la poésie de Lisp.

Collez un élément devant :

``` text
(cons 'airlock '(corridor reactor))
; (AIRLOCK CORRIDOR REACTOR)
```

`cons` est le constructeur en chef de l’univers. Pas « ajouter à la fin ». **Devant**. La vieille liste ne change pas — vous en obtenez une nouvelle. Vérifiez :

``` text
(defparameter *tail* '(corridor reactor))
(cons 'airlock *tail*)
*tail*
```

`*tail*` est toujours `(CORRIDOR REACTOR)`. `cons` n’a pas cloué le sas sur la vieille caisse. Il en a construit une nouvelle. Ça comptera quand nous arriverons à « une fonction ne détruit pas ce qu’on lui a remis ».

Ce qui vient de se passer

`(cons 'x nil)` donne `(X)`. Un élément est toujours une liste. `(cons 'x 'y)` donne `(X . Y)` — une paire pointée, pas une « vraie » liste. Une vraie liste finit en `nil`. Ne construisez pas encore de paires pointées exprès. Si un point apparaît dans l’impression — vous avez nourri `cons` de quelque chose qui n’est pas une liste comme deuxième argument. Revenez, mettez `'()` ou une autre liste.

Longueur : `(length lst)`. Y a-t-il un réacteur : `(member 'reactor '(corridor reactor))` — renvoie la queue depuis la trouvaille, ou `nil` si quelqu’un a déjà traîné le réacteur dehors.

``` text
(member 'reactor '(airlock corridor reactor))
; (REACTOR)
(member 'garden '(airlock corridor reactor))
; NIL
```

Pas `t`. La queue. Commode et agaçant à la fois. « Trouvé ? Alors d’ici à la fin. » Pour une question oui/non, on écrit d’habitude `(not (null (member ...)))` — deux négations autour de la trouvaille. Ou `if` et vivre.

Marchez-la :

``` text
(dolist (room '(airlock corridor reactor))
  (format t "room: ~a~%" room))
```

`~a` — imprime-le comme un humain. `~%` — une nouvelle ligne. `dolist` ne construit pas une nouvelle liste, il **fait**. Pour imprimer — exactement juste. La récursion, nous la laissons pour la leçon quatre ; aujourd’hui `dolist` suffit, et ceci :

``` text
(loop for i from 1 to 5
      collect (* i i))
; (1 4 9 16 25)
```

`loop` en Common Lisp est un petit langage dans le langage. On peut l’aimer, on peut le craindre. Pour les carrés — aimez-le.

Un autre `loop` sur une liste avec des nombres — quête de demain, indice d’aujourd’hui :

``` text
(loop for room in '(airlock corridor)
      for i from 1
      do (format t "~a. ~a~%" i room))
```

Deux `for` marchent ensemble. `do` — un travail de côté (imprimer). `collect` — rassembler des valeurs dans une liste résultat.

Trois exemples pour qu’une liste devienne une main, pas une théorie.

Exemple A. Une nouvelle pièce devant la carte :

``` text
(defun add-room (room rooms)
  (cons room rooms))
```

Exemple B. La deuxième pièce, s’il y en a une :

``` text
(defun second-room (rooms)
  (first (rest rooms)))
```

Pour `'()` et `'(only)`, vous obtenez `nil`. Ne plantez pas. Un couloir vide est aussi une réponse.

Exemple C. Le nom est-il là :

``` text
(defun known-p (room rooms)
  (not (null (member room rooms))))
```

`(known-p 'reactor '(corridor reactor))` → `T`. `(known-p 'garden '(corridor reactor))` → `NIL`.

Mauvaise idée

`(append '(a) '(b))` colle en **copiant**. `(cons '(a) '(b))` donne `((A) B)` — une liste dans la tête, pas une jonction. Si vous attendiez `(A B)` et avez obtenu des parenthèses dedans, vous avez pris la mauvaise fonction. Vous pouvez toucher `append` une fois aujourd’hui sans tomber amoureux : pour apprendre, `cons` + `reverse` est plus honnête, quand vous y arriverez.

Cassez-le. Tapez `(first 5)`. Erreur : 5 n’est pas une liste. `(rest 'reactor)` — un symbole n’est pas une liste. `length` sur un nombre — pareil. Lisp ne devinera pas que vous « vouliez dire une boîte ». Mettez une boîte.

#### 5.2.2 Java : un tableau, une liste qui grandit, une poche avec étiquettes

Un tableau est une boîte avec trois nids, et les nids n’apparaissent pas de l’air mince :

``` text
int[] temps = {18, 21, 7};
temps[0] = 19;
for (int t : temps) {
    System.out.println(t);
}
```

Ralentissez

`int[]` — « une rangée d’entiers ». Accolades à la création — les valeurs de départ. Index depuis **zéro** : le premier nid est `temps[0]`. Le troisième est `temps[2]`. `temps[3]` — `ArrayIndexOutOfBoundsException`, une main dans le mur. La boucle `for (int t : temps)` — « pour chacun, ne pense pas à l’index ». Quand il faut l’index — le vieux `for (int i = 0; i < temps.length; i++)`.

La longueur d’un tableau est le champ `.length`, pas une méthode. Sur une chaîne — la méthode `.length()`. Sur une `ArrayList` — la méthode `.size()`. Trois noms pour une idée. Java aime que vous trébuchiez et vous souveniez.

Une liste à laquelle on peut continuer d’ajouter — `ArrayList` :

``` text
import java.util.ArrayList;

``` text
import java.util.List;

List<String> rooms = new ArrayList<>();
rooms.add("airlock");
rooms.add("corridor");
rooms.add("reactor");
System.out.println(rooms.get(1));
System.out.println(rooms.size());
```

Ce qui vient de se passer

`List<String>` — « une liste de chaînes ». Chevrons — quelle bête on met dedans. C’est un **générique**, un mot pour l’entretien. Plus tard vous essayez `rooms.add(3)` — le commis râle : 3 n’est pas une chaîne. `get(1)` — le deuxième élément, parce que zéro. `size()` — combien il y en a maintenant, pas « combien tiennent ». Beaucoup tiendront. La mémoire s’épuise avant qu’`ArrayList` dise « non ». Côté gauche `List`, côté droit `new ArrayList`. Le plan dit « liste », le matériel est « une liste sur un tableau ». Ne pensez pas encore pourquoi. Demain ce sera pareil avec `Task` et `new Task`.

Jetez par numéro :

``` text
rooms.remove(0);
```

Zéro encore — le premier. Les gens comptent depuis un. Votre TODO dans la quête doit parler aux gens : ils tapent `del 1`, vous faites `remove(0)` dedans. Oubliez — vous supprimerez la mauvaise ligne, et l’antenne attendra un quart de plus.

Une poche « clé → valeur » :

``` text
import java.util.HashMap;
import java.util.Map;

Map<String, Integer> energy = new HashMap<>();
energy.put("reactor", 80);
energy.put("antenna", 20);
System.out.println(energy.get("reactor"));
System.out.println(energy.get("garden"));
```

Ce qui vient de se passer

`put` met, `get` prend. Pas de clé — `null`, pas une erreur. `null` est « personne ici », cousin plus méchant de `nil` : appelez une méthode dessus — `NullPointerException`. La station ne tombe pas de l’espace. Elle tombe de « je pensais qu’il y avait un nombre là ». `Integer`, pas `int`, dans les chevrons de la map : les collections tiennent des objets. Java emballera `80` en objet et retour tout seul. Ne le craignez pas encore. Ne mettez pas `null` dans un `int` — il ne tiendra pas. Il tiendra dans `Integer`, puis explosera en arithmétique.

Marchez la map :

``` text
for (Map.Entry<String, Integer> e : energy.entrySet()) {
    System.out.println(e.getKey() + " " + e.getValue());
}
```

Clé, valeur, paire. Ne mémorisez pas `Entry` comme une science séparée. C’est « une étiquette de poche pour la durée de la boucle ».

Mauvaise idée

N’apprenez pas chaque collection comme une table de multiplication. `ArrayList` et `HashMap` couvrent la plupart des souffrances d’un junior. Le reste apparaîtra quand vous en aurez vraiment besoin.

Le jeu Java d’aujourd’hui est une liste de tâches dans la console. Ajouter, montrer, supprimer par numéro. Comme sur un frigo, sauf que le frigo est un tableau en mémoire, et après extinction tout est oublié.

Une esquisse de la boucle de commandes — ne la copiez pas aveuglément, finissez-la vous-même dans la quête :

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

Ralentissez

`while (true)` — tourner jusqu’à `break`. `nextLine()` — toute la ligne, pas un mot. `.trim()` — couper les espaces des bords, les gens les mettent là. `equals`, pas `==`. L’invite `>` est pour qu’il soit clair que le programme attend, pas coincé. Sur la station, coincé et en attente se ressemblent si on ne cligne pas.

Analyser la ligne `add fix the airlock` : premier mot est la commande, le reste est le texte. `split(" ", 2)` coupe en **deux** parties : commande et queue. Sans le deux, `"fix the airlock"` tombe en trois mots, et le sas se perd.

``` text
String[] parts = line.split(" ", 2);
String cmd = parts[0];
String rest = parts.length > 1 ? parts[1] : "";
```

Le ternaire `? :` est un `if` d’une ligne qui **renvoie** une valeur. Comme Lisp. Parfois pratique. Parfois les gens écrivent un drap avec. Aujourd’hui — deux branches, bien.

#### 5.2.3 Si ça a cassé : listes et entrée

**`cannot find symbol: ArrayList`.** Pas d’import. Deux lignes : `List` et `ArrayList` — toutes deux de `java.util`.

**`Index 3 out of bounds for length 3`.** Trois éléments — index 0, 1, 2. Avez-vous soustrait un ? Non ? Imprimez `size()` et le nombre envoyé par l’humain, **avant** `remove`.

**`InputMismatchException` d’hier, aujourd’hui `nextLine` après `nextInt`.** Si vous mélangez `nextInt()` et `nextLine()`, Entrée vit dans le tampon, et une « commande vide » arrive toute seule. Aujourd’hui toute l’entrée est `nextLine`. Nombres depuis le texte : `Integer.parseInt`. Attrapez `NumberFormatException` — dites « un nombre, s’il vous plaît » et continuez à tourner.

**`add` vide.** L’humain a tapé `add` sans texte. Décidez : une erreur, ou une tâche au nom vide. Un nom vide vous explosera la tête plus tard. Mieux « il faut un mot » tout de suite.

Mac, Windows, WSL

Même lancement : `javac Todo.java && java Todo` sur Mac et dans WSL. Sous Windows, `&&` dans cmd.exe marche dans les versions récentes ; sinon — deux commandes à la suite. IntelliJ : la flèche verte sur `main`. Ne gardez pas deux lancements à la fois — deux `Scanner` sur une entrée, un cirque.

Trois courses à la main avant les quêtes.

1.  Un tableau de trois températures, changez celle du milieu, imprimez-les toutes. Assurez-vous que `temps[1]` est le milieu.
2.  `ArrayList` : trois `add`, `get(0)`, `remove(0)`, imprimez de nouveau. Le premier est parti, l’ancien deuxième est devenu zéro. Les listes sont denses, sans trous.
3.  `HashMap` : deux modules, `get` d’un vrai et d’un inventé. Le deuxième est `null`. Imprimez ce mot des yeux, faites-vous des amis.

Quête 2.L1 · Lisp

`rooms-report` : une liste de pièces, chacune avec un numéro depuis un. `loop for room in lst for i from 1` est votre ami.

Quête 2.L2 · Lisp

`has-reactor-p` : `t` si la liste a `reactor`. La queue `-p` sur les noms Lisp veut dire « une question, oui ou non ». Mignon, non ?

Quête 2.L3 · Lisp

`prepend-airlock` : collez `'airlock` devant n’importe quelle liste de pièces avec `cons` et renvoyez la nouvelle liste. Ne changez pas l’ancienne — vérifiez que l’originale est la même après l’appel. Puis `(length ...)` de la nouvelle : un de plus. Si la longueur est la même — vous avez renvoyé la mauvaise chose.

Quête 2.J1 · Java

Commandes : `add text`, `list`, `del number`, `quit`. Elles vivent dans `ArrayList<String>`. Dans `list`, affichez les numéros depuis un, comme les gens. Pour `del number`, vérifiez d’abord l’intervalle `1..size()`, puis soustrayez un pour obtenir l’index de liste. Gardez le numéro affiché et l’index distincts.

Quête 2.J2 · Java

`HashMap` nom → âge. Imprimez tous ceux de plus de 18. Données codées en dur, entrée non requise. La station vérifie qui a le droit d’être sur la passerelle.

Quête 2.J3 · Java

Une map pièce → énergie (`HashMap<String, Integer>`). Imprimez seulement ceux dont l’énergie est strictement sous 30. Au moins trois clés dans les données. Une sortie vide est aussi une réponse si tout le monde est nourri ; baissez alors un nombre et relancez pour voir une ligne.

Cachez-le sur GitHub

Commit `week2: lists and todo`. Oui, un TODO en semaine deux. Tout le monde a commencé ainsi, même ceux qui mentent.

À la fin du quart, le couloir à l’écran correspond au couloir derrière votre dos. Presque. La liste a toujours `garden`, et derrière l’écoutille — des caisses. Les données ont toujours le vieux passé. Vous ne réparez pas encore la station. Vous réparez la liste. C’est déjà le travail.

### 5.3 Leçon 3. Des fonctions qui ne bavardent pas en trop

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Aujourd’hui sur la station ·  2 h 40 min

Lisp : une fonction — un travail, `let` dedans, un peu de `mapcar`.  
Java : une classe `Task`, une boîte `TaskStore`, un `main` maigre.  
Hier les tâches étaient des chaînes. Aujourd’hui ce sont des **choses** avec des champs.

Troisième quart. Le capitaine ne veut pas de « chaînes sur le frigo ». Un travail doit avoir un numéro, un nom et une marque « fait ». Et l’énergie ne doit pas passer négative quand vous réparez l’antenne. L’énergie négative sur MODULE n’est pas de la comptabilité. Ce sont des hublots sombres.

#### 5.3.1 Lisp : un travail — une fonction

Une bonne fonction fait une chose et **renvoie** une réponse. Imprimer — dehors, si vous pouvez. Sinon vous ne réutilisez jamais le code, vous l’admirez seulement dans le terminal.

``` text
(defun clamp (n lo hi)
  (cond
    ((< n lo) lo)
    ((> n hi) hi)
    (t n)))

(defun spend (energy cost)
  (clamp (- energy cost) 0 100))
```

Ralentissez

`clamp` — serrer un nombre entre plancher et plafond. Sous le plancher — le plancher. Au-dessus du plafond — le plafond. Sinon le nombre lui-même. `spend` ne sait pas serrer : il soustrait et demande à `clamp`. Si demain il faut serrer 0..1, pas 0..100, vous corrigez un endroit. Appelez `(spend 10 40)`. Vous attendez −30 ? Vous obtenez 0. Le réacteur ne fait pas crédit. `(spend 80 10)` → 70. `(clamp 150 0 100)` → 100. Trois appels — trois bords.

Quelques noms locaux pour ne pas devenir fou :

``` text
(defun docking-score (speed fuel)
  (let ((speed-part (if (< speed 5) 10 0))
        (fuel-part (if (> fuel 20) 5 0)))
    (+ speed-part fuel-part)))
```

Ce qui vient de se passer

`let` calcule les valeurs initiales de gauche à droite, avant d’établir ses nouvelles liaisons. Un initialiseur ne peut donc pas utiliser un nouveau nom local de son voisin. Besoin de cette chaîne — `let*`. Aujourd’hui les deux morceaux viennent des arguments. La somme est des points d’amarrage. La fonction reste silencieuse. Qui l’appelle imprimera.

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

Quatre combinaisons de deux interrupteurs. Une table de vérité, seulement sur le sas. Si vous êtes trop paresseux pour vérifier à la main — vérifiez quand même. Les fonctions mentent plus silencieusement que les gens.

Ne touchez pas encore `&optional`. Si vous le rencontrez — la vie vous l’a apporté.

Une fonction peut prendre **une autre** fonction. Tôt, mais le voir une fois est utile, comme un tour de magie :

``` text
(mapcar #'evenp '(1 2 3 4))
; (NIL T NIL T)
```

Ralentissez

`mapcar` marche et applique. `#'evenp` — l’objet fonction, pas un appel. `evenp` nu ici est une référence de variable ; sans liaison, il lève une erreur de variable non liée. `'evenp` marche aussi ici comme symbole nommant la fonction globale, mais `#'evenp` rend l’intention claire. Le résultat est une nouvelle liste de réponses. L’originale `(1 2 3 4)` est intacte. Encore : nous ne détruisons pas la boîte, nous en assemblons une autre.

Si ça vous a allumé — c’est un pont vers SICP. Sinon — vivez en paix, nous arriverons à `mapcar` à la main plus tard.

Deux gestes voisins de plus.

``` text
(defun recharge (energy delta)
  (clamp (+ energy delta) 0 100))

(defun simulate (costs)
  (let ((e 100))
    (dolist (c costs)
      (setf e (spend e c)))
    e))
```

`setf` — accrocher une nouvelle valeur à un endroit. Ici l’endroit est le local `e`. `(simulate '(10 20 80))` : 100−10=90, 90−20=70, 70−80=0. Pas négatif. `dolist` marche, `setf` met à jour, à la fin `e` est la réponse de tout le `let`.

Mauvaise idée

Imprimer dans `spend` est une faveur qui mord. Vous voulez additionner les coûts sans imprimer — déjà impossible, `format` est cloué. Séparez : calculer / imprimer. `render` renvoie une chaîne, `print-...` imprime. La quête 3.L2 parle exactement de ça, pas de joli.

Cassez `clamp` : échangez `lo` et `hi`. `(clamp 5 10 0)`. L’échelle `cond` peut renvoyer un miracle. Écrivez deux appels dans le REPL jusqu’à voir que la réponse est fausse. Puis remettez.

#### 5.3.2 Java : le plan et le morceau de métal

Hier les tâches étaient des chaînes. Aujourd’hui ce sont des **choses** avec des champs. Comment distinguer une clé d’une corde, même si les deux « sont dans une boîte ».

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

Ralentissez

Une classe est un plan. Tant qu’il n’y a pas de `new`, il n’y a pas de tâche en mémoire. `new Task(1, "fix the antenna")` — maintenant c’est du matériel. Trois champs. `private` cache : de l’extérieur on ne peut pas écrire `t.id = -7`. Ce n’est pas de la bureaucratie. C’est pour que dans un mois vous ne vous assigniez pas vous-même `id = -7` à trois heures du matin. `final` sur `id` — accroché une fois dans le constructeur, ne le touchez plus. Le titre, on peut le changer (si vous ajoutez un setter), le numéro — non. `this.id = id` — « le champ de cet objet = le paramètre ». Sans `this`, `id = id` assigne le paramètre à lui-même. Ici le compilateur attrape l’erreur parce que le champ final n’a jamais été initialisé ; avec un champ non final, cette erreur pourrait rester silencieuse. Les getters sont des trous vers l’extérieur « pour regarder ». `complete()` est un trou « pour faire ». Pas `setDone(true)` depuis la rue — un verbe. La tâche elle-même sait devenir faite.

Deux objets — deux morceaux de métal :

``` text
Task a = new Task(1, "antenna");
Task b = new Task(2, "airlock");
a.complete();
System.out.println(a.isDone());
System.out.println(b.isDone());
```

`true` et `false`. Réparer l’antenne ne ferme pas le sas. Évident dans la vie. Dans le code, évident seulement si ce sont des `new` **différents**.

Une boîte pour les tâches :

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

Ce qui vient de se passer

`nextId++` — donner le numéro courant, puis ajouter un. Première tâche — id 1, deuxième — 2. La liste dedans est `private`. De l’extérieur, pas de `tasks.add` en passant la caisse : seulement par `add(title)`, pour que le numéro vienne toujours de la boutique, pas d’un invité de la rue. `all()` rend actuellement **la même** liste, pas une copie. Un invité peut faire `store.all().clear()` et vous pleurerez. En leçon 7, `List.copyOf` apparaît. Aujourd’hui, remarquez l’odeur. Vous pouvez déjà renvoyer une copie si votre conscience démange : `return new ArrayList<>(tasks)`.

`main` donne les ordres. Les règles vivent dans `Task` et `TaskStore`. Si `main` est plus long que l’écran, la station vous regarde avec reproche.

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

Trois fichiers : `Task.java`, `TaskStore.java`, `TodoApp.java`. Trois plans. Compilez-les tous :

``` text
javac Task.java TaskStore.java TodoApp.java
java TodoApp
```

IntelliJ peut les compiler pour vous. `javac TodoApp.java` peut aussi trouver et compiler les fichiers source dépendants dans le même répertoire. `cannot find symbol: class TaskStore` veut dire que la source ou classe compilée requise n’a pas été trouvée là où le compilateur cherche, ou son nom/paquet ne correspond pas. Lister les trois fichiers explicitement rend cette première course plus facile à voir.

Loi de la station

Tirez un morceau dans une méthode dès que `main` commence à avoir honte. Dans deux mois, le même instinct ne vous laissera pas bourrer une vie entière dans un contrôleur Spring.

Recherche par id — une main qu’il faudra dans la quête `done` :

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

Trouvé — renvoyez-le. Pas trouvé — `null`. Appelez `complete` sur `null` — boum. Donc dans `done` : trouvez d’abord, puis `if (t == null) { dites-le ; } else { t.complete(); }`.

Mauvaise idée

`==` pour `int` — correct, ce sont des nombres. `==` pour `String title` — le piège encore. Comparez les champs chaîne avec `.equals`. Id est un nombre, respirez.

#### 5.3.3 Si ça a cassé : objets et plusieurs fichiers

**`The public type Task must be defined in its own file`.** Deux `public class` dans un `.java`. Soit retirez `public` sur la deuxième (non), soit deux fichiers. Une classe publique — un fichier du même nom.

**`constructor Task in class Task cannot be applied to given types`.** Vous avez appelé `new Task("antenna")`, et le constructeur veut `(int, String)`. Le numéro n’apparaît pas tout seul — `TaskStore` le distribue.

**`id has private access`.** Vous écrivez `t.id` depuis `main`. Allez à `getId()`. C’est à ça que sert le trou.

**Tâches avec le même id.** Vous `new Task` dans `main` à la main et mettez des un vous-même. Puis `done 1` marque la mauvaise. Laissez seulement `nextId` distribuer les numéros.

**`javac TodoApp.java` seul, sans les autres.** Dans le même dossier, les fichiers `.java` dépendants doivent être assis, ou déjà `.class`. Plus facile de compiler `*.java` (Mac/WSL). Sous Windows en cmd : `javac *.java` marche souvent aussi.

Trois courses.

1.  Deux `add`, imprimez les ids. Attendez 1 et 2, pas 0 et 1. Si zéros — `nextId` a commencé à zéro, les gens sur la station comptent depuis un, le capitaine criera.
2.  `complete` sur la première, imprimez `isDone` des deux. Seule la première est `true`.
3.  `findById(99)` — `null`. Imprimez-le explicitement `System.out.println(store.findById(99));` — vous verrez le mot `null`. Faites-vous des amis avant qu’il apparaisse dans Spring.

Quête 3.L1 · Lisp

`spend` et `recharge` : énergie 0..100. `simulate` : une liste de coûts, départ à 100, renvoyez ce qui reste. N’allez pas négatif — le réacteur n’appréciera pas.

Quête 3.L2 · Lisp

`render-room` renvoie une chaîne. `print-rooms` imprime seulement. Séparez « quoi dire » de « comment imprimer dans le terminal ».

Quête 3.L3 · Lisp

Prenez `docking-score` du texte dans votre propre fichier et ajoutez un troisième paramètre `angle` (angle d’approche). Si la valeur absolue de l’angle est sous 10 — encore +3 points. Vérifiez quatre ou cinq combinaisons dans le REPL, écrivez les résultats en commentaires. Valeur absolue : `(abs angle)`.

Quête 3.J1 · Java

Le TODO d’hier — sur `Task` et `TaskStore`. La commande `done number` marque une tâche. Le numéro est cet id, pas « la troisième depuis la fin, je le sens ».

Quête 3.J2 · Java

Un champ `priority`. `list` imprime priorité, id, titre. Le tri peut attendre demain. Aujourd’hui au moins vous voyez que l’antenne compte plus que « laver le hublot ».

Quête 3.J3 · Java

`TaskStore.findById`. Pas de tâche — imprimez `missing`, pas un NPE. La commande `show number` utilise cette méthode. Deux fichiers minimum : logique dans le store, entrée dans `main`. Si `findById` vit dans `TodoApp` — vous avez caché le commis dans le garde de l’écoutille.

SICP · n’ouvrir que si ça démange

Cacher les champs est le même geste que « constructeurs et sélecteurs » dans SICP. Scheme au lieu de Java, même idée.

À la fin du quart, une tâche a un nom et un numéro, l’énergie a un plancher et un plafond, et `main` a une chance de maigrir. Le capitaine demande : « et après un redémarrage, la liste est-elle vivante ? » Vous dites honnêtement « non ». Demain — le disque. Aujourd’hui — les objets. Ne sautez pas en avant, même si ça démange.

### 5.4 Leçon 4. Récursion, fichiers et « dis-le à voix haute »

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Aujourd’hui sur la station ·  2 h 40 min

Lisp : arrêt sur une liste vide, un pas sur la queue, un bout de papier.  
Java : `Files`, `Path`, `try` / `catch`, pas un `catch` vide.  
Vérification de la semaine : dix minutes à voix haute sans regarder le code.

Quatrième quart. La nuit, les lumières ont clignoté — programmé, MODULE fait ça une fois par jour, personne ne sait pourquoi. Le TODO en mémoire est mort. Le capitaine a dit le mot « fichier » comme un sort d’une race plus ancienne. Ce n’est pas un sort. Ce sont des lettres sur un disque.

En parallèle, Lisp veut que vous appreniez à marcher une liste sans `dolist`, sur vos propres pieds. Pas pour remplacer `loop`. Pour que quelque chose fasse tilt dans la tête : une liste est une poupée gigogne.

#### 5.4.1 Lisp : une fonction qui se mord la queue — exprès

Récursion : vous vous appelez sur un morceau **plus petit**. Une liste : vide — arrêt, sinon faites quelque chose avec la tête et répétez avec la queue. Comme nettoyer un couloir : une pièce, puis le reste.

``` text
(defun count-rooms (lst)
  (if (null lst)
      0
      (+ 1 (count-rooms (rest lst)))))
```

Ralentissez

Étalez `'(a b c)` sur papier. Vraiment étalez-le. `(count-rooms '(a b c))` = `1 + (count-rooms '(b c))` `(count-rooms '(b c))` = `1 + (count-rooms '(c))` `(count-rooms '(c))` = `1 + (count-rooms '())` `(count-rooms '())` = `0`, parce que `(null lst)` — « plus personne ici ». Assemblage à rebours : 0, plus 1 fait 1, plus 1 fait 2, plus 1 fait 3. Sans papier, la moitié des gens décide que c’est de la magie. Ce n’est pas de la magie. Ce sont des poupées gigognes.

![Liste plus petite. Plus près du déjeuner. Chaque appel reçoit un problème plus petit ; la liste vide renvoie 0. Ces plateaux représentent les appels.](assets/03-recursion.jpg)

Liste plus petite. Plus près du déjeuner.
Chaque appel reçoit un problème plus petit ; la liste vide renvoie 0. Ces plateaux représentent les appels.

Appelez-la :

``` text
(count-rooms '())
(count-rooms '(airlock))
(count-rooms '(airlock corridor reactor))
```

0, 1, 3. Si la vide a erroré — pas d’arrêt. Si les trois tournent pour toujours — vous ne faites pas `rest`, vous mordez la même liste.

Somme avec le même geste :

``` text
(defun sum-list (lst)
  (if (null lst)
      0
      (+ (first lst) (sum-list (rest lst)))))
```

`(sum-list '(10 20 80))` → 110. Tête plus somme de la queue. L’arrêt est zéro, parce que la somme de personne est zéro. Pour un maximum, l’arrêt n’est **pas** zéro : le maximum d’une liste vide est une bataille philosophique que nous perdrons. Donc `max-list` dans la quête — la liste est non vide. Arrêt : pas de queue, la réponse est la tête.

Ce qui vient de se passer

Oubliez l’arrêt ou `rest` — tôt ou tard SBCL écrira `Control stack exhausted`. Traduction : « je suis fatigué de répéter votre sort ». La pile est un tas d’appels non fermés. Chaque appel sans `rest` pose une autre assiette. Les assiettes s’épuisent. Ctrl+C, réparez l’arrêt.

Encore un étalage, déjà sur un filtre — l’idée de la quête 4.L2 :

``` text
(defun filter-positive (lst)
  (cond
    ((null lst) nil)
    ((> (first lst) 0)
     (cons (first lst) (filter-positive (rest lst))))
    (t (filter-positive (rest lst)))))
```

Ralentissez

Vide — vide. Tête positive — `cons`-ez-la sur la queue filtrée. Tête négative ou zéro — ne la mettez **pas**, renvoyez seulement la queue. `(filter-positive '(3 -1 4 0 -8))` doit donner `(3 4)`. Zéro n’est pas supérieur à zéro, dans l’espace. Les négatifs aussi. Si vous avez oublié `cons` et n’écrivez que la récursion — vous obtenez `nil`, vous avez tout jeté. Si `cons` sans récursion — un élément. Deux morceaux : quoi faire de la tête, et toujours la queue.

`mapcar` sait déjà marcher une liste. Écrivez votre propre récursion jusqu’au tilt. Puis vous pourrez être paresseux avec culture.

Cassez pour le plaisir :

``` text
(defun bad-count (lst)
  (+ 1 (bad-count lst)))
```

Ne l’appelez pas sur une longue. Appelez-la sur `'()` et regrettez vite. Pas de `rest`, pas d’arrêt. Un incendie d’entraînement.

Optimisation des appels terminaux, accumulateurs — pas ce mois. Si vous l’avez lu sur Internet et que ça démange : vous pouvez. Si vous ne l’avez pas lu — vivez. L’essentiel est l’arrêt et un morceau plus petit.

#### 5.4.2 Java : quand le disque dit « non »

Le fichier ne s’est pas ouvert, un humain a tapé « pshh » au lieu d’un nombre — Java jette une **exception**. Attrapez-en une spécifique, pas « tout dans un sac ».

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

Ralentissez

`Path` est « où ça vit », pas le tas d’octets lui-même. `Path.of("tasks.txt")` — un fichier dans le dossier **courant** du processus. Le dossier courant dans IDEA peut ne pas être celui que vous pensez : regardez Run Configuration → Working directory. Sinon vous enregistrerez dans la racine du projet ou dans `out/`, puis « le fichier a disparu ». `throws IOException` — honnête : « je peux trébucher sur le disque ». La méthode ne fait pas semblant d’être toute-puissante. Qui l’appelle décide. Pas de fichier à `load` — liste vide, pas un plantage. Premier lancement du programme sur une station fraîche : il n’y a pas de fichier, et ce n’est pas un accident.

Dans `main` :

``` text
try {
    TaskFile.save(titles, Path.of("tasks.txt"));
} catch (IOException e) {
    System.err.println("could not write: " + e.getMessage());
}
```

Ce qui vient de se passer

`try` — un enclos où ça peut exploser. `catch` — quoi faire si **exactement ceci** a explosé. `System.err` — le flux pour les erreurs, pas pour la sortie ordinaire. Dans un terminal simple, ça se ressemble. Plus tard dans les logs (mois 2), ils se sépareront. `e.getMessage()` — une courte plainte. Parfois tout `e.printStackTrace()` est utile — le tas de qui a appelé qui. Cette semaine, un message plus « le fichier ne s’est pas écrit » suffit.

Sous Windows, vous pouvez toujours écrire le chemin comme `tasks.txt` dans le dossier courant. Ne nourrissez pas `Path.of` d’un `C:\` sauf si vous devez. Les antislashs dans une chaîne Java sont l’enfer : `"C:\\Users\\..."` ou mieux `"C:/Users/..."`. Ou non. Un chemin relatif.

Mauvaise idée

Un `catch (Exception e) {}` vide — cacher l’incendie sous un tapis. Le tapis prendra plus tard, dans la démo. Attrapez `IOException` et `NumberFormatException` où ils vivent, pas « tout ».

`Scanner.nextInt()` sur des lettres jette `InputMismatchException` et laisse le mauvais jeton dans l’entrée. Si vous réessayez, consommez d’abord cette mauvaise ligne avec `in.nextLine()` dans le catch, ou vous frapperez les mêmes lettres de nouveau. Plus simple pour cette console : lisez une ligne et analysez-la, comme suggéré en leçon 1 :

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

Le fichier apparaîtra là où vous avez lancé la JVM. Mac/WSL : `pwd` avant `java TodoApp`. Windows PowerShell : `pwd` aussi. Trouvé `tasks.txt` à un endroit bizarre — pas de magie, le répertoire de travail. Déplacez le lancement ou épelez le chemin une fois, écrivez-le dans le README.

Le format sur disque est bête et honnête : une tâche — une ligne. Priorité plus tard, quand les bases respireront. Aujourd’hui :

``` text
fix the antenna
close the hatch
```

Vous lisez les lignes → pour chacune, `store.add(line)`. Les ids seront distribués de nouveau 1, 2, 3. Après un redémarrage, les numéros peuvent ne pas correspondre à « comment c’était sur papier hier » si vous avez supprimé du milieu. Pour la semaine 4, c’est ok. Dites-le dans le README, ne le cachez pas. Ce premier format ne préserve que les titres : `done` redevient false et la priorité n’est pas encore enregistrée. Dites ça aussi dans le README ; préserver tous les champs demande un format plus riche.

Écrivez à `quit` :

``` text
List<String> titles = new ArrayList<>();
for (Task t : store.all()) {
    titles.add(t.getTitle());
}
TaskFile.save(titles, Path.of("tasks.txt"));
```

N’oubliez pas : `save` déclare `IOException`. La méthode appelante doit l’attraper ou la déclarer avec `throws`, sinon le code ne compilera pas. Pour cette console, attrapez-la autour de l’enregistrement et dites à l’humain si le fichier n’a pas été écrit.

#### 5.4.3 Si ça a cassé : fichiers et exceptions

**`Unhandled exception: IOException`.** La méthode appelle `save`, mais elle-même ni `throws` ni `try`. Le compilateur a raison. Soit propagez, soit attrapez. Dans `main`, on attrape d’habitude : l’utilisateur n’a pas besoin d’une pile comme seule réponse, mais on ne peut pas se taire non plus.

**`NoSuchFileException` à l’écriture.** Le répertoire n’est pas là. `tasks.txt` dans un dossier `data/`, et vous n’avez jamais créé `data/`. Soit écrivez dans le courant, soit `Files.createDirectories`. Pour l’instant — courant.

**Cyrillique en glyphes-poubelle.** Rare sur Java 21, mais si vous avez ouvert le fichier dans le Bloc-notes avec le mauvais encodage — n’accusez pas `Files`. IntelliJ et un terminal moderne sont d’habitude UTF-8. Le vieux cmd.exe peut être un cirque. WSL et Terminal macOS sont plus calmes.

**`AccessDeniedException`.** Le fichier est ouvert dans Excel / Bloc-notes avec un verrou, ou le chemin est dans « Program Files ». N’écrivez pas dans les dossiers système.

Deux courses disque.

1.  Enregistrez deux lignes, quittez le programme, ouvrez `tasks.txt` des yeux dans un éditeur. Les lettres sont justes ? Bien. Fausses — encodage, ou le mauvais fichier.
2.  Supprimez le fichier, lancez, ne plantez pas, ajoutez une tâche, `quit`, le fichier naît. Premier jour sur la station.

#### 5.4.4 Vérification de la semaine : un chat fera l’affaire

Dix minutes à voix haute — à un chat, à un mémo vocal, n’importe. Comment `TaskStore` est construit, où est la liste, où est le fichier, et s’il n’y a pas de fichier. Impossible sans regarder le code — renommez les méthodes pour que l’histoire commence à bouger. Les noms qu’on a honte de dire à voix haute sont d’habitude aussi un mensonge.

Une antisèche pour la voix, ne lisez pas la page — vérifiez que vous vous souvenez :

- Une tâche est un objet, pas une chaîne. Elle a id, titre, done.
- Le store tient la liste et distribue les ids.
- Le fichier est un cerveau de secours pour quand les lumières clignotent.
- Une liste Lisp est une tête et une queue, la récursion s’arrête sur `nil`.

Si vous bloquez sur « bon il y a une ArrayList » — pas assez. Dites **pourquoi** le store, pas `main`.

Quête 4.L1 · Lisp

`max-list` par récursion, liste non vide. Pas d’`apply` ni de `reduce`. Mains nues, comme un mécanicien.

Quête 4.L2 · Lisp

`filter-positive` : seulement les nombres supérieurs à zéro. Récursion. Les négatifs peuvent voler dans l’espace.

Quête 4.L3 · Lisp

`rooms-length` — votre propre `length` par récursion, sans appeler `length`. Vérifiez contre `(length lst)` sur `'()`, `'(a)`, une longue liste. S’ils ne sont pas d’accord — l’arrêt ou `rest`. Bonus : `find-room`, qui renvoie la queue depuis la trouvaille, comme `member`, aussi par récursion.

Quête 4.J1 · Java

À `quit`, écrivez `tasks.txt`, au départ lisez-le. Une tâche — une ligne. Pas de fichier — vivez avec une liste vide, ne plantez pas.

Quête 4.J2 · Java

README : comment lancer, quelles commandes, une session d’exemple. Ce n’est pas « plus tard ». Sans README, votre programme est une boîte sans charnière.

Quête 4.J3 · Java

Dans le README, un paragraphe séparé « si ça a cassé » : pas de JDK, `cannot find symbol`, pas de fichier au départ, `InputMismatch` / entrée non numérique. Une phrase par désastre — quoi **voir** et quoi **faire**. Vérifiez en ouvrant le README sur un téléphone : est-ce clair sans IDEA à l’écran.

Cachez-le sur GitHub

Commit `week4: standalone java program`. Laissez quelqu’un d’autre l’ouvrir (ou vous depuis une autre machine — Mac, Windows, peu importe) et depuis le README comprendre où appuyer.

SICP · n’ouvrir que si ça démange

Récursion sur les listes — morceaux de 1.1–1.2, si vous avez vous-même demandé « pourquoi ça marche », pas « je dois passer SICP ».

Sabotage du dimanche

Dessinez sur papier la liste `'(airlock corridor reactor)` comme une chaîne de boîtes avec des flèches « queue ». À côté, mettez une `ArrayList` de trois chaînes — cellules en rangée numérotées 0, 1, 2. Ce ne sont pas la même chose. Mais les deux répondent « qu’y a-t-il dans notre couloir ».

Les lumières ont clignoté de nouveau. Vous avez redémarré le programme — la liste est là. Le capitaine ne vous a pas félicité : sur MODULE, les félicitations ressemblent à l’absence de sirène. Quatre semaines. Votre propre console. GitHub. Pas de Spring. Vous pouvez expirer et ne pas installer Kafka « pour engraisser le CV ». Le mois prochain, la Terre commencera à frapper par HTTP. Pour l’instant — thé. Quelqu’un a toujours bu le café.

## 6 Mois 2. Il répond déjà par le réseau

À la semaine huit, vous avez un petit serveur web sur Spring Boot. Les données sont encore en mémoire : redémarrage — tout oublié, comme un rêve après un quart de nuit. Mais vous pouvez voir HTTP, et vous cessez de croire que « Internet » est un bouton. Lisp : lambdas, marches sur les listes, petites poches alist. Et des tests : un programme qui attrape votre programme par l’oreille.

La station MODULE a appris à se souvenir d’une liste de tâches sur disque. La Terre ne peut pas voir ça. La Terre envoie des lettres. Les lettres s’appellent HTTP, et ce n’est pas de la magie, c’est du texte. Si le texte fait peur — lisez-le à voix haute. Il ne fera pas plus peur. Il deviendra plus clair.

Quatre quarts. Après eux — une adresse dans le navigateur qui répond non « ce site est inaccessible », mais JSON. Une fête modeste. Ne mettez pas Kafka sur le gâteau.

Aujourd’hui sur la station ·  2 h 40 min

Lisp : `lambda`, `mapcar`, alist, votre propre « réponse serveur » comme chaîne, un peu de journalisation.  
Java : JUnit, une branche Git, Spring Web, un contrôleur fin, un service, un log.  
À la fin du mois : un README avec curl, des tests, `GET`/`POST`, un filtre `done`. Mémoire, pas base de données. La base est le mois prochain, quand vous l’aurez méritée.

### 6.1 Leçon 5. Tests et git qu’on n’a pas peur d’ouvrir

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Aujourd’hui sur la station ·  2 h 40 min

Lisp : une fonction sans nom, `remove-if` / `find-if`, paires dans une alist.  
Java : Maven, un test rouge, puis vert. Une branche, pas droit à `main`.  
Un inspecteur de la Terre a promis de « regarder le dépôt ». L’inspecteur, c’est vous, dans une semaine.

Cinquième quart. Quelqu’un (pas vous) a réparé `complete` pour qu’il ne fasse rien, mais ça compile. Sur la station, ça s’appelle « optimisme ». Un test est le droit de dire « c’est faux » sans crier à l’interphone.
#### 6.1.1 Lisp : une fonction sans nom, parce qu’on n’a pas envie

Parfois il faut une fonction une fois, comme un gobelet en papier. Un nom pour elle est de la bureaucratie. Alors `lambda` :

``` text
(mapcar (lambda (n) (* n 10)) '(1 2 3))
; (10 20 30)
```

Ralentissez

`lambda` — « voici un corps, je ne lui donnerai pas de nom ». Liste de paramètres `(n)`, corps `(* n 10)`. `mapcar` prend chaque élément, le nourrit à la lambda, rassemble les réponses. Même geste que `#'evenp` en leçon 3, sauf que la fonction n’est pas dans le manuel de la station — vous l’avez collée sur place. Appelez aussi `(mapcar (lambda (n) n) '(1 2 3))`. Vous obtenez une copie. La lambda identité. Inutile et calmante : vous voyez qu’un élément marche, pas « la magie mapcar ».

Plus :

``` text
(remove-if (lambda (n) (< n 0)) '(3 -1 4 0 -8))
; (3 4 0)

(find-if (lambda (room) (eq room 'reactor))
         '(airlock corridor reactor))
; REACTOR
```

Ce qui vient de se passer

`remove-if` jette quiconque pour qui la lambda est non-`nil`. Les négatifs se sont envolés, zéro est resté : `(< 0 0)` est `nil`. `find-if` — le premier qui correspond. Aucun — `nil`. `eq` compare les symboles. Chaînes — pas `eq`, pour les chaînes `string=`. Pour l’instant nous avons des symboles-étiquettes, `eq` est honnête.

Un seuil d’énergie avec une lambda, sans `defun` séparé :

``` text
(remove-if (lambda (n) (< n 30)) '(80 20 55 10))
; (80 55)
```

Et l’inverse, garder les affamés :

``` text
(remove-if-not (lambda (n) (< n 30)) '(80 20 55 10))
; (20 10)
```

`remove-if-not` — une double négation dans le nom, mais ça se lit « garder ceux qui… ». Deux noms, une famille. N’apprenez pas chaque `*-if` d’un coup. Ces deux dureront le quart.

Une liste d’association est une liste de paires. La poche du pauvre :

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

Ralentissez

Le point dans `(reactor . 80)` est une paire cons. Pas une liste de deux éléments avec `nil` dans la queue, mais « tête et queue, et la queue est un nombre ». Ça ressemble à une faute de frappe. Ce n’en est pas une. C’est Lisp qui est lui-même. `assoc` cherche une paire par la **tête**. Trouvée — toute la paire. Pas trouvée — `nil`. Puis `(cdr pair)` — la valeur. Si vous allez droit à `(cdr (assoc ...))` sur une clé manquante, `(cdr nil)` donne `nil`. Pratique. On ne peut pas distinguer « pas de tel module » de « l’énergie est nil », mais notre énergie est un nombre, vivez en paix. Comparez avec `HashMap` Java : là `get` est la valeur ou `null` en une étape. Ici deux étapes. Mais on voit la structure : la poche est aussi une liste. Tout est listes, nous l’avons dit.

Mettez une nouvelle paire devant, comme `cons` en leçon 2 :

``` text
(cons '(garden . 0) *energy*)
```

Le vieux `*energy*` n’a pas changé. Pour l’accrocher au global :

``` text
(setf *energy* (cons '(garden . 0) *energy*))
(assoc 'garden *energy*)
```

Maintenant le jardin est là, énergie zéro. Serre, nous nous souvenons de toi.

Trois exemples, pas un.

Exemple A. Doubler, mais plafond 100 — c’est la quête 5.L1, vos yeux d’abord :

``` text
(mapcar (lambda (n) (min 100 (* n 2))) '(10 60 40))
; (20 100 80)
```

`min` de deux prend le plus petit. `(* 60 2)` = 120, `min` le coupe à 100. Le réacteur n’est pas en caoutchouc.

Exemple B. Noms de modules depuis une alist :

``` text
(mapcar #'car *energy*)
```

`car` — la tête de la paire, c’est-à-dire le nom. `#'car` convient, une lambda convient. Les deux honnêtes.

Exemple C. Seulement `'down` :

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

`mapcan` colle les listes-réponses. La lambda a renvoyé `(ANTENNA)` ou `nil` (vide, rien à coller). Vous obtenez une liste de noms, pas une liste de paires. Si vous utilisez `mapcar` — vous obtiendrez `(NIL (ANTENNA) NIL)` et vous vous demanderez. La quête 5.L2 parle de ça. Cassez d’abord avec `mapcar`, puis réparez avec `mapcan` ou `loop`.

Mauvaise idée

`(lambda n (* n 10))` sans parenthèses autour de `n` — les paramètres doivent être une liste `(n)`. Même trou que `defun` le premier jour. SBCL râlera que `n` n’est pas dans une liste. Parenthèses autour des noms, même s’il n’y a qu’un nom.

#### 6.1.2 Java : un test qui a le droit de vous offenser

Un test est un programme séparé. Il appelle le vôtre et râle si la réponse est fausse. Ce n’est pas « vérifier des yeux ». Les yeux mentent quand ils sont fatigués. Un test ne se fatigue pas. Il agace seulement.

Un projet Maven dans IntelliJ : New Project → Maven → JDK 21. Coordonnées comme `com.example` / `taskstore`. Sous Windows sans WSL, vous lancerez plus tard `mvnw.cmd test`, dans WSL et sur Mac — `./mvnw test`. Un `pom.xml` pour tout le monde. Si `mvnw` manque, générez le wrapper une fois : lancez `mvn wrapper:wrapper` avec Maven installé, ou lancez le but `wrapper:wrapper` depuis la fenêtre d’outil Maven d’IntelliJ en utilisant son Maven intégré. Puis commitez `mvnw`, `mvnw.cmd` et `.mvn/`.

Mac, Windows, WSL

**Mac / WSL.** Dans la racine du projet après génération du wrapper :

``` text
chmod +x mvnw
./mvnw test
```

`chmod` sur Mac et dans Ubuntu est nécessaire une fois, si vous obtenez « Permission denied ».  
**Windows cmd.** `mvnw.cmd test`. Ne mélangez pas les barres.  
**IntelliJ.** La flèche verte sur la classe `...Test` peut utiliser le lanceur JUnit de l’IDE. Lancez aussi le but Maven `test` : importer un projet Maven seul ne garantit pas que les deux chemins de lancement utilisent le même lanceur de tests.

Pour cet exercice Maven simple, utilisez ce `pom.xml` complet. Il épingle une base d’apprentissage : Java 21, JUnit 5, le plugin compilateur et Surefire, qui lance vraiment les tests. Ce sont des versions d’exemple fixes, pas une affirmation qu’elles sont les plus récentes. Plus tard, gardez le POM généré du projet Spring Boot lui-même ; ne le remplacez pas par celui-ci.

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

`scope>test` — il n’entrera pas dans le vrai programme. On ne met pas un marteau de test dans une combinaison spatiale.

`maven.compiler.release` choisit la compatibilité langage/API Java 21 ; Maven lui-même doit aussi tourner avec JDK 21 ici. Vérifiez `./mvnw -v` (Windows : `mvnw.cmd -v`). Après avoir ajouté `TaskStoreTest` ci-dessous, relancez `./mvnw test`. Lisez le résumé : au moins un test a tourné, zéro échec/erreur, zéro sauté. `BUILD SUCCESS` sans tests exécutés n’est pas la victoire. `failIfNoTests` fait échouer une course de tests vide.

Mettez `Task` et `TaskStore` dans `src/main/java/...`. Le test — dans `src/test/java/...` **le même paquet ou un import**. Noms : classe `TaskStore`, test `TaskStoreTest`. Pas forcément `TestTaskStore`, mais le suffixe `Test` que Maven/JUnit trouvent calmement.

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

Ralentissez

`@Test` — « ce n’est pas une méthode ordinaire, c’est une quête pour la machine ». Le nom de méthode est une phrase : ce qui doit être vrai. `assertEquals(expected, actual)` — cet ordre. Échangez-les — le message d’erreur se moquera de vous. Chaque test — un **nouveau** `TaskStore`. Avec le cycle de vie par défaut de JUnit Jupiter, un champ d’instance ordinaire initialisé avec `new TaskStore()` obtient aussi un store frais pour chaque test. Le piège est un store `static` partagé, ou `@TestInstance(PER_CLASS)` sans réinitialiser l’état. Alors les tests peuvent dépendre de l’ordre. La station est déjà au ruban adhésif. N’ajoutez pas de flocons.

Écrivez un test **qui échoue**, puis réparez le code. Sinon vous testez le compilateur, pas vous-même.

Le rituel du test qui échoue :

1.  Dans `complete`, ne faites temporairement rien (méthode vide, ne touchez pas `done`).
2.  Test : ajoutez, `complete(id)`, `assertTrue(task.isDone())`.
3.  Lancez — le test échoue. Lisez le message. Il doit parler de `true` contre `false`, pas de « ne compile pas ».
4.  Remettez la ligne qui met done. Vert.

Sympa, non. Ce n’est pas du sadisme. C’est la preuve que le test **peut** échouer. Un test vert qui est vert même quand le code est mort — décoration.

Trois tests — trois bords, pas trois copies de `add`.

- Ajouté — taille 1, le titre est celui-là.
- `complete` d’un existant — `isDone()`.
- `complete` d’un manquant — **votre** décision : une exception ou `false`. Vérifiez ça, pas « comment c’est sur Internet ».

``` text
@Test
void completeMissing() {
    TaskStore store = new TaskStore();
    assertThrows(NoSuchElementException.class, () -> store.complete(99));
}
```

Ou :

``` text
assertFalse(store.complete(99));
```

Pas les deux. Choisissez un contrat, écrivez-le dans le README en une ligne, le test le tient.

Ce qui vient de se passer

La lambda `() -> store.complete(99)` — « voici du code qui doit exploser ». JUnit l’appellera et l’attrapera. S’il n’a **pas** explosé — le test est rouge. S’il a explosé avec une autre exception — rouge aussi. Une classe spécifique, pas « n’importe quel ennui ».

![D’abord, assurez-vous que l’alarme peut râler. Cassez délibérément le comportement vérifié, voyez le test échouer, puis réparez-le.](assets/04-test.jpg)

D’abord, assurez-vous que l’alarme peut râler.
Cassez délibérément le comportement vérifié, voyez le test échouer, puis réparez-le.

#### 6.1.3 Git qu’on n’a pas peur d’ouvrir

Jusqu’ici vous pouviez vivre sur `main` et faire semblant que les branches sont pour les adultes. Aujourd’hui est un quart d’adulte. L’inspecteur (vous futur) aime un historique où l’on voit **pourquoi**, pas `asdf`.

``` text
git status
git checkout -b feat/tests
```

Le vieux Git comprend `checkout -b`, le nouveau Git a aussi `git switch -c feat/tests`. Les deux conviennent. Nom de branche : `feat/tests`, pas `tmp` ni `aaa`.

Vous corrigez tests et code. Vous regardez dans le miroir :

``` text
git diff
```

Ralentissez

`git diff` — ce qui a changé **maintenant**, pas dans votre tête. Rouge parti, vert arrivé. Avant un commit, lisez-le comme vous regardez le capteur d’oxygène avant de quitter le sas : pas « ouais, probablement ». Mot de passe commité par accident — c’est déjà une lettre. `.class` commité par accident — embarrassant, mais traitable. `.gitignore` de la leçon 0 : `*.class`, `.idea/`, `target/`.

``` text
git add -A
git commit -m "week5: tests for task store"
git switch main
git merge feat/tests
```

Sur GitHub : `git push -u origin HEAD` depuis la branche, puis une Pull Request — ou mergez localement et `push` `main` si vous êtes seul sur le dépôt. Les deux chemins sont honnêtes pour un manuel. Pas honnête : éditer `main` mêlé à l’expérience « et si complete ne fait rien » et pousser du rouge comme si c’était le but.

Mac, Windows, WSL

Git est le même sur Mac, dans WSL et dans Git for Windows. Le terminal diffère. Si PowerShell mange les guillemets dans `-m` — utilisez des simples, ou IDEA : la case Commit. Ne faites pas un commit par `git commit --amend` si vous avez déjà poussé, et dans ce livre nous ne célébrons pas amend de toute façon : un nouveau commit est plus simple que l’héroïsme.

`git log --oneline` doit se lire comme un journal de station : `week4: standalone java program`, `week5: tests for task store`. Pas `fix`, `fix2`, `asdf`. Vous futur dira merci. Ou au moins ne dira pas quelque chose de mauvais.

#### 6.1.4 Si ça a cassé : tests et Maven

**`Cannot resolve symbol Test`.** Pas de dépendance JUnit, ou IDEA n’a pas importé Maven. Clic droit `pom.xml` → Reload. Terminal : `./mvnw test`. Si le terminal est vert et IDEA rouge — c’est l’IDE, pas Java.

**`Error: Java version`.** Projet en 17, JDK 21, ou l’inverse. Dans `pom.xml`, `maven.compiler.release` (ou source/target) = 21. File → Project Structure → SDK 21.

**Test introuvable.** La classe n’est pas dans `src/test/java`, ou la méthode n’est pas `@Test`, ou elle n’est pas `void`. Ou le nom est `testAdd` sans annotation — JUnit 5 ne ramasse pas par préfixe, c’est grand-père JUnit 3.

**`assertEquals` rouge avec un tas de lignes.** Lisez Expected / Actual. Souvent 0 contre 1 — `add` a frappé la mauvaise liste. Souvent des références — vous avez comparé des objets avec `==` dans votre propre code, pas dans l’assert.

**`BUILD SUCCESS` avec zéro test.** Vous ne les avez pas mis là, ou le nom `TaskStoreTestsBackup.java` n’a pas été ramassé. Dans le log, la ligne `Tests run:`. Zéro n’est pas une victoire.

Quête 5.L1 · Lisp

`mapcar` et `lambda` : multipliez les énergies par 2, mais pas au-dessus de 100. `(min 100 x)`. Le réacteur n’est pas en caoutchouc.

Quête 5.L2 · Lisp

Alist module → statut. `offline-modules` : ceux avec `'down`. Quelqu’un a oublié d’éteindre la lumière dans un compartiment déjà mort.

Quête 5.L3 · Lisp

`energy-of` : une alist comme `*energy*` dans le texte, nom de module un symbole. Renvoyez un nombre ou `nil`. Par `assoc` et `cdr`. Vérifiez reactor, antenna et `'observatory`, qui n’est pas là. Trois appels, trois réponses, en commentaires. Le jardin a déjà énergie 0 après le `setf` précédent.

Quête 5.J1 · Java

Trois tests : add ; complete par id ; complete d’un manquant — décidez si c’est `false` ou une exception, et vérifiez **votre** décision, pas « comment c’est sur Internet ».

Quête 5.J2 · Java

Cassez `complete`, assurez-vous que ça échoue, remettez-le. Dans le README une phrase : comment lancer les tests sur votre machine (Mac / WSL / `mvnw.cmd`).

Quête 5.J3 · Java

Branche `feat/tests`, au moins un commit dessus, merge dans `main`. Dans le README : trois lignes de `git log --oneline` (vous pouvez les copier à la main). Si chaque commit est `asdf` — réécrivez les messages **avant** le push, ou vivez avec la honte. Un journal de quart, pas un chat.

Cachez-le sur GitHub

Un commit sur la branche, puis dans main. `git log` doit se lire comme un journal de station, pas comme `asdf`.

L’inspecteur a regardé. Tests verts. `complete` déraille de nouveau si vous éteignez une ligne — et le test le voit. Sur MODULE, c’est le premier capteur qui se déclenche **avant** l’explosion. On peut s’y habituer.

### 6.2 Leçon 6. HTTP n’est que du texte qui se fait passer pour Internet

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Aujourd’hui sur la station ·  2 h 40 min

Lisp : coller une « réponse serveur » comme chaîne, un peu de JSON à la main.  
Java : start.spring.io, trois trous, curl depuis la fenêtre voisine.  
Vous avez redémarré — les tâches sont mortes. C’est le but. La base vient quand vous l’aurez méritée.

Sixième quart. La Terre n’a pas envoyé d’astronaute. Elle a envoyé une lettre. Première ligne de la lettre : `GET /health HTTP/1.1`. Le capitaine demande, est-ce un virus ? Ce sont des manières. Un navigateur frappe ainsi. Spring écoute ainsi. Aujourd’hui vous voyez la lettre nue, puis vous mettez un costume Boot à la station.

#### 6.2.1 Lisp : imprimez vous-même une « réponse serveur »

HTTP est des lettres. Pas un nuage. Pas la magie Spring. Des lettres.

``` text
(defun http-ok (body)
  (format nil "HTTP/1.1 200 OK~%Content-Type: text/plain~%~%~a" body))
```

Ralentissez

`format nil` n’écrit pas dans le terminal. Il **renvoie une chaîne**. Comme `render-room` contre `print-rooms`. D’abord la ligne de statut : version, code, phrase. Puis les en-têtes. Puis une **ligne vide**. Puis le corps. `~%` — nouvelle ligne. Deux `~%~%` à la suite après l’en-tête — cette ligne vide. Oubliez-en un — le client attendra les en-têtes pour toujours, ou collera le corps sur `Content-Type`. Souvenez-vous-en comme un sort : méthode, chemin, statut, en-têtes, corps. C’est un modèle d’affichage de HTTP/1.1, pas un sérialiseur de socket : les vrais messages utilisent des fins de ligne CRLF et une règle définie de longueur de corps ou de fermeture de connexion. La bibliothèque HTTP gère ces détails dans les exemples Java.

Appelez-la :

``` text
(http-ok "reactor stable")
```

Imprimez le résultat avec `format t` et `~s`, ou regardez simplement. Entre `plain` et `reactor`, il doit y avoir une ligne vide. JSON est aussi du texte, seulement avec des accolades et des rancunes sur les virgules.

Une requête de la Terre (c’est vous qui faites semblant d’être le client) :

``` text
GET /health HTTP/1.1
Host: localhost:8080
```

Encore une ligne vide à la fin des en-têtes. Méthode `GET` — « laisse-moi regarder ». `POST` — « voici un corps, mets-le ». N’écrivez pas « give/send » dans le code et dans curl : écrivez `GET` et `POST`, comme dans la RFC et dans les offres d’emploi.

Codes qui dureront le mois :

- 200 — tiens, prends.
- 201 — créé.
- 204 — fait, pas de corps (supprimé et se tait).
- 400 — vous avez envoyé des ordures.
- 404 — pas de tel trou, ou pas de telle tâche.
- 500 — nous sommes les idiots.

Cinq cents est embarrassant. Quatre cents est une conversation normale. La différence est comme « le réacteur a explosé » contre « vous avez oublié de fermer l’écoutille ».

Assemblez toute la lettre, comme si vous étiez un tuyau, pas un framework. La requête :

``` text
POST /tasks HTTP/1.1
Host: localhost:8080
Content-Type: application/json
Content-Length: 27

{"title":"fix the airlock"}
```

La réponse que vous collerez vous-même en Lisp et que Spring distribuera plus tard :

``` text
HTTP/1.1 201 Created
Content-Type: application/json

{"id":1,"title":"fix the airlock"}
```

Ce qui vient de se passer

La même ligne vide dans les deux lettres est la frontière. Au-dessus — mots de service. Dessous — cargaison. Vous n’avez pas à compter `Content-Length` à la main maintenant : curl et Boot peuvent. Mais voir qu’il existe est utile : c’est « combien d’octets dans le corps », pas de la magie. Un caractère UTF-8 peut utiliser plus d’un octet. Ici le corps finit immédiatement après `}`, sans nouvelle ligne finale. `GET` ne porte d’habitude pas de corps. `POST` oui. Donc curl sans `-d` sur POST est une lettre à soute vide. Le serveur a le droit de se vexer.

Trois courses des yeux avant Spring.

1.  `(http-ok "UP")` — y a-t-il `200` et une ligne vide. Imprimez par `format` avec `~s` : deux nouvelles lignes à la suite doivent être visibles.
2.  Changez `200 OK` en `200OK` sans espace. Ce n’est plus une ligne de statut, c’est de la bouillie. Remettez l’espace.
3.  Évaluez d’abord la définition `json-task` ci-dessous, puis essayez `(json-task 1 "airlock")` — comptez les guillemets. Si vous avez cassé l’échappement dans `format`, vous obtenez du JSON tordu. En Common Lisp, un guillemet dans une chaîne s’écrit avec un antislash.

JSON d’enseignement sans bibliothèque :

``` text
(defun json-task (id title)
  (format nil "{\"id\":~a,\"title\":\"~a\"}" id title))

(json-task 1 "airlock")
; {"id":1,"title":"airlock"}
```

Les guillemets dans `title` casseront la boîte. La quête dit : n’échappez pas, c’est du JSON en boîte d’enseignement, pas pour la production. Vous n’avez pas à l’épouser. Plus tard Jackson dans Spring le fera pour vous, et vous ne direz même pas merci.

Encore une enveloppe :

``` text
(defun http-created (body)
  (format nil "HTTP/1.1 201 Created~%Content-Type: application/json~%~%~a" body))
```

Collez : `(http-created (json-task 2 "antenna"))`. Lisez-le des yeux comme un facteur.

Mauvaise idée

L’espace dans `HTTP/1.1 200 OK` est requis. `200OK` sans espace — pas une lettre, de la bouillie. Le code est un nombre, la phrase est des mots. Trois morceaux de la première ligne, pas deux.

#### 6.2.2 Java : Spring Boot, trois trous dans la coque

<https://start.spring.io> — Maven, Java 21, cochez **Spring Web**. Group `com.example`, Artifact `task-manager`. Un zip se télécharge. Déballez-le dans `task-manager`. Les exemples de ce livre utilisent les API Spring Boot 3.x avec Java 21. À la vérification d’octobre 2026 de cette édition, le support open-source de la ligne 3.5 avait pris fin. Ne déployez pas publiquement ces exemples sur des dépendances non supportées. Pour un nouveau projet en ligne, choisissez une version Boot 4.x actuellement supportée et consultez le guide de migration officiel : <https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-4.0-Migration-Guide> . Les coordonnées de dépendances et noms de paquets peuvent différer. La vérification complète du cours sur Boot 4.x est encore en attente ; notez la version exacte et lancez toutes les vérifications.

Mac, Windows, WSL

**Mac.** zip dans Downloads, déballez par double-clic ou `unzip task-manager.zip`.  
**WSL.** Téléchargez sous Windows, copiez dans Linux, ou `unzip` dans Ubuntu : `sudo apt install -y unzip` si besoin.  
**Windows sans WSL.** Explorateur → Extraire. Lancez plus tard avec `mvnw.cmd`.  
Ouvrez le dossier dans IntelliJ comme projet Maven. Attendez que les dépendances à droite cessent de tourner. La première fois, il télécharge Internet. Sans Internet, Boot ne se dressera pas — ce n’est pas « vous l’avez mal déballé ».

Trois trous. Pas trente.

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

Ralentissez

`@RestController` — « je réponds HTTP, le corps est des données, pas une page HTML ». `@GetMapping("/health")` — si la lettre est `GET /health`, appelle cette méthode. Renvoyer un `Map`, Spring le transforme lui-même en JSON. Vous n’écrivez pas `{"status":"UP"}` à la main, bien qu’en Lisp vous veniez de le faire — et c’est pourquoi vous n’avez pas peur. `@PostMapping` — une lettre `POST`. `@RequestBody` — déballe le corps de la lettre en `TaskRequest`. `record` en Java 21 — une classe courte : champ `title`, constructeur, getter `title()`. Ne copiez pas dix lignes de boilerplate si une suffit. La liste est encore **dans le contrôleur**. Demain c’est embarrassant. Aujourd’hui — pour que ça respire au moins. Un garde d’écoutille gras qui traîne aussi des caisses. La leçon 7 le fera maigrir. C’est un modèle d’enseignement local pour requêtes séquentielles : `ArrayList` et `nextId++` ici ne sont pas protégés contre l’accès concurrent. Envoyez les requêtes curl une à la fois ; un serveur multi-utilisateur demande encore un état soutenu par base de données et un traitement correct des changements concurrents.

La classe `Task` est la vôtre, avec id, title, done, getters. Spring sérialise les getters en JSON. Pas de getter — le champ ne sera pas dans la réponse, et vous accuserez Boot. Getter là — `"id":1`. Magie qui est en fait une convention.

Lancez :

``` text
./mvnw spring-boot:run
```

Sous Windows sans WSL : `mvnw.cmd spring-boot:run`. Dans IDEA — la flèche verte sur la classe `...Application` avec `@SpringBootApplication`. Dans le log, attendez quelque chose sur `Tomcat started on port 8080`. Pas de telle ligne — il n’a pas « démarré ». Lisez l’erreur **au-dessus**. Souvent : port pris, Java n’est pas 21, une faute dans le paquet.

Puis dans une **autre** fenêtre :

Mac, Windows, WSL

Sur Mac et dans WSL, une longue commande se replie avec un antislash `\`. Dans cmd.exe — `^`. Dans PowerShell, une longue ligne est plus facile. `curl` existe déjà sous Windows 10+ (`curl.exe`). Si PowerShell remplace `curl` par son `Invoke-WebRequest` — appelez `curl.exe`. S’il râle bizarrement — allez dans Ubuntu (WSL) et touchez de là, `localhost` est partagé si Java est aussi dans WSL. Java sous Windows, curl dans WSL : `localhost` est parfois celui-là, parfois non. Gardez le client et le serveur dans un seul univers.

``` text
curl -s localhost:8080/health
curl -s localhost:8080/tasks
```

Premier — `{"status":"UP"}`. Deuxième — `[]`. Liste vide, pas une erreur. La station est vivante, pas de travaux.

``` text
curl -s -X POST localhost:8080/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"fix the airlock"}'
```

Ce qui vient de se passer

`-X POST` — la méthode. Sans lui, `curl` avec `-d` fait souvent POST quand même, mais mieux vaut être adulte exprès. `-H` — un en-tête : « le corps est JSON, pas un formulaire de site web ». `-d` — le corps. Les guillemets autour du JSON mordent dans différents shells. En bash, simples dehors, doubles dans le JSON. Dans cmd.exe — un cirque avec `\"`. Dans WSL, plus calme. La réponse est une tâche avec un `id`. Puis `GET /tasks` de nouveau — un tableau d’un. Redémarrez Boot — le tableau est vide de nouveau. Mémoire du processus. Vous avez éteint la JVM — la soute a oublié. Les fichiers de la leçon 4 ne sont pas branchés ici. Ne les branchez pas « au cas où ». Mois 3 — un vrai disque, Postgres.

Une tâche par id — quête 6.J1, l’idée :

``` text
@GetMapping("/tasks/{id}")
public ResponseEntity<Task> one(@PathVariable int id) {
    // find in the list, ok or 404
}
```

`{id}` dans le chemin — un trou. `@PathVariable` — tirer le nombre. `ResponseEntity` — « pas seulement le corps, aussi un statut ». Trouvé — 200 et l’objet. Aucun — 404 sans tâche inventée. Une tâche inventée avec id 0 est pire que 404 : la Terre pensera que le sas est réparé.

Mauvaise idée

Ne traînez pas JPA, Security et Kafka « parce qu’ils étaient dans le guide ». Aujourd’hui trois trous. La cupidité des annotations est le chemin du côté obscur et d’un CV qui ment.

#### 6.2.3 Si ça a cassé : Boot, port, curl

**`Port 8080 was already in use`.** Le précédent `spring-boot:run` est vivant. Trouvez la fenêtre, Ctrl+C. Ou dans `application.properties` / yml un autre port — alors curl sur celui-là aussi. N’engendrez pas trois serveurs « peut-être celui-ci ».

**`Whitelabel Error Page` dans le navigateur.** Cette page seule ne vous dit pas le statut. Un chemin manquant est 404 ; GET sur un chemin qui ne supporte que POST est 405. Vérifiez avec `curl -i`, et vérifiez `/tasks` pour la faute `taks`.

**`Content-Type` et 415.** POST sans l’en-tête JSON. Ajoutez `-H "Content-Type: application/json"`.

**`JSON parse error`.** Le corps `'{"title": "airlock"}'` avec des guillemets intelligents d’un messager. Réécrivez les guillemets à la main, bêtes. Ou un fichier `@body.json`.

**`curl: (7) Failed to connect`.** Le serveur ne s’est pas dressé, ou le mauvais port. Health d’abord. Pas de health — pas de sens à POST.

**`mvnw: command not found`.** Vous n’êtes pas dans la racine du projet où vit `mvnw`. `ls` doit montrer `pom.xml`. Sur Mac `./mvnw`, pas `mvnw` sans le point — sinon PATH.

La compilation Java est la même, plus :

- la classe n’est pas dans un paquet, et Spring cherche dans les sous-paquets depuis `Application` — mettez le contrôleur **en dessous** sur l’arbre de paquets depuis la classe avec `@SpringBootApplication`, ou réglez `@ComponentScan`. Arbre plus simple : `com.example.taskmanager`, le contrôleur là ou dans `.web`.
- `record` convient sur Java 17+, pas sur 11. JDK 21.

Trois courses de lettres.

1.  `GET /health` avant et après POST — toujours UP. Health ne parle pas des tâches.
2.  Deux POST à la suite — id 1 et 2, pas 1 deux fois. `nextId++`.
3.  `GET /tasks/99` après la quête — 404, pas un `{}` vide avec des zéros.

Quête 6.L1 · Lisp

`http-not-found` : statut 404, corps `missing`. La station sait se perdre.

Quête 6.L2 · Lisp

`json-task` : id et titre → `{"id":1,"title":"..."}`. N’échappez pas les guillemets dans le titre — JSON en boîte d’enseignement, vous n’avez pas à l’épouser.

Quête 6.L3 · Lisp

`http-created` (201) avec `Content-Type: application/json` et un corps de `json-task`. Collez une lettre-chaîne dans le REPL. Vérifiez des yeux : première ligne a `201`, une ligne vide avant `{`.

Quête 6.J1 · Java

`GET /tasks/{id}` — une tâche ou 404. `ResponseEntity` est votre ami.

Quête 6.J2 · Java

README : cinq exemples curl. Sans ça la leçon ne compte pas, même si « ça s’ouvre dans IDEA chez moi ».

Quête 6.J3 · Java

Comparez `POST` sans corps et avec `{}` en utilisant `curl -i`. Avec le contrôleur montré, pas de corps donne normalement 400, tandis que `{}` peut créer une tâche avec un titre null et renvoyer 200 : la validation manque encore. Notez le statut et le corps réels de chacun dans le README. Leçon suivante, un titre manquant doit aussi devenir 400. Si votre code modifié donne 500, notez-le et enquêtez aussi.

Sabotage du dimanche

Écrivez `Hello` sur un `ServerSocket` nu (un thread, une réponse). Puis Spring cessera de ressembler à un prêtre. C’est juste un très gras `ServerSocket` en costume.

La Terre a reçu `UP`. Le capitaine a dit « pas mal » — sur MODULE c’est une médaille. La liste de tâches vit encore chez le garde d’écoutille. Demain nous traînons le garde hors des caisses.

### 6.3 Leçon 7. Qui répond à l’appel, et qui réfléchit

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Aujourd’hui sur la station ·  2 h 40 min

Lisp : `error`, `handler-case`, un poli `'bad-request`.  
Java : `@Service`, un constructeur, 400 pas 500, `DELETE`.  
La règle « le titre n’est pas vide » vit dans le service. Alors un test la vérifiera, et une future petite console, et vous à trois heures du matin.

Septième quart. Le contrôleur a grossi : liste, numéros, créer, chercher. Le garde d’écoutille au sas fond aussi de l’acier. Le capitaine ne crie pas parce qu’il est cruel — parce que quand la Terre enverra une deuxième porte (une console, un bot, « encore un contrôleur »), les règles divergeront. Tirez le cerveau dedans une fois.

Le contrôleur est le quart au sas. Le service est le mécanicien dedans.

Le morceau gras d’hier, pour avoir quelque chose à gratter des yeux :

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

Ralentissez

Trois travaux collés ici : comprendre la lettre, vérifier le titre, le mettre dans la boîte. Le deuxième et le troisième ne parlent pas HTTP. Ils vivent pareil si une tâche est créée par la console de la leçon 4. C’est pourquoi un service. Le contrôleur après le régime : a tiré le corps, appelé `service.create`, emballé 201 ou 400. C’est tout. Le garde d’écoutille ne fond pas l’acier.

Trois vérifications que ça n’a pas seulement divergé dans votre tête.

1.  Cherchez le projet : `new ArrayList` dans le contrôleur — zéro. S’il y en a un — la liste est encore là.
2.  Un test unitaire `TaskService` avec `new TaskService()` — vert sans `spring-boot:run`. Si le test a besoin du port 8080, vous testez HTTP, pas les règles.
3.  Titre vide par curl — 400. Le même titre vide par `service.create("")` dans un test — une exception. Une règle, deux portes.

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

Ralentissez

`@Service` — une étiquette pour Spring : « c’est un bean, mets-le sur l’étagère ». Pas un mot sacré. Ça aurait pu être `@Component`. Service est le sens : règles et données vivent ici. `List.copyOf` donne un **instantané de l’appartenance à la liste** : vous ne pouvez pas ajouter, retirer ou remplacer des éléments par lui ; `clear()` jette `UnsupportedOperationException`. Mais ses références pointent vers les mêmes objets `Task` mutables : pas de copie profonde, et changer une tâche se voit aussi par l’instantané. Passer dans un service n’a pas rendu `ArrayList` et `nextId++` sûrs pour les threads. C’est encore un exercice local avec requêtes séquentielles ; état soutenu par base et changements concurrents viennent plus tard. `isBlank()` — vide ou seulement des espaces. `"   "` n’est pas un titre de tâche. `strip()` — couper les bords d’un titre honnête. La Terre adore les espaces. Une exception est le signal « tu ne peux pas faire ça ». Ne renvoyez pas `null` « ils comprendront probablement ». Le contrôleur comprendra le type spécifique et le transformera en 400.

Spring glissera le service dans le contrôleur par le constructeur. N’écrivez pas `new TaskService()` à la main — sinon pourquoi avons-nous commencé toute cette religion des beans.

``` text
@RestController
public class TaskController {
    private final TaskService service;

    public TaskController(TaskService service) {
        this.service = service;
    }
}
```

Ce qui vient de se passer

Un constructeur — Spring trouvera `TaskService` sur l’étagère et l’insérera. Le champ est `final` — accroché pour toujours, personne ne l’échange à minuit. Il n’y a plus de liste dans le contrôleur. S’il y en a une — vous avez triché, le garde d’écoutille fond de nouveau l’acier. Vérifiez : cherchez le projet pour `new ArrayList` dans le contrôleur. Zéro résultat. S’il y en a — tirez-les dehors.

Titre vide — 400, pas 500. Cinq cents veut dire « nous sommes les idiots ». Quatre cents — « vous avez envoyé des ordures ».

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

Ralentissez

201 — créé, pas juste « ok, 200 ». Une minuscule chose qui, en entretien, distingue une personne qui a vu HTTP d’une personne qui n’a vu que la flèche verte. `?` sur `ResponseEntity` — « le corps diffère : parfois une Task, parfois une map d’erreur ». Pas une architecture idéale, mais honnête pour un quart. Plus tard vous pourrez `@ControllerAdvice`. Aujourd’hui — non. Si ça marche, n’engendrez pas d’annotations.

`TaskRequest` est ce qui est arrivé de la rue. `Task` est ce qui vit à la maison. Même si les champs se ressemblent, ne poussez pas celui de la maison dans la rue. Plus tard celui de la maison fera pousser des secrets (qui est l’auteur, un drapeau interne), et vous les distribuerez par accident en JSON.

Suppression :

``` text
public boolean delete(int id) {
    return tasks.removeIf(t -> t.getId() == id);
}
```

`removeIf` — une lambda, vous veniez de caresser celles-là en Lisp. Renvoie `true` s’il a jeté quelqu’un. Le contrôleur : `true` → 204 sans corps, `false` → 404.

``` text
@DeleteMapping("/tasks/{id}")
public ResponseEntity<Void> delete(@PathVariable int id) {
    if (service.delete(id)) {
        return ResponseEntity.noContent().build();
    }
    return ResponseEntity.notFound().build();
}
```

curl :

``` text
curl -i -X DELETE localhost:8080/tasks/1
```

`-i` montrera le statut. 204 n’a pas de corps de réponse — normal. Même id une deuxième fois — 404. L’idempotence du pauvre mécanicien : on ne peut pas le supprimer de nouveau, il est déjà parti.

Un test de service **sans HTTP**. Ne dressez pas tout Boot pour apprendre qu’un titre vide est mauvais.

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

`new TaskService()` dans un test — bien. Ce n’est pas un contrôleur, c’est une classe simple. Spring n’est pas nécessaire pour une unité de règles. `@SpringBootTest` à chaque éternuement — lent et fragile. Gardez-le pour le mois où une base de données apparaîtra.

![Deux portes. Une règle. Le code HTTP et console peut utiliser le même service dans une application.](assets/05-service.jpg)

Deux portes. Une règle.
Le code HTTP et console peut utiliser le même service dans une application.

#### 6.3.1 Lisp : les mêmes manières sans Spring

``` text
(defun create-task (title)
  (if (or (null title) (string= title ""))
      (error "title required")
      (list :title title :done nil)))

(defun try-create (title)
  (handler-case (create-task title)
    (error () 'bad-request)))
```

Ce qui vient de se passer

`error` jette. Sans attrapeur, SBCL ouvre le débogueur — vous y avez déjà été par accident. `handler-case` — « si ça a explosé, renvoie un symbole ». `'bad-request` comme 400. Succès — une liste avec des clés. Les clés `:title` sont un autre genre d’étiquette, pratique dans une plist. Vous n’avez pas à comprendre chaque genre. Comprenez : la règle vit dans `create-task`, la traduction en « une réponse à la rue » est dehors. Même gras / maigre qu’en Java.

Espaces : `(string= title "")` n’attrapera pas `"   "`. Vous pouvez `(string= (string-trim '(#\Space) title) "")`. Quête 7.L2, si vous la prenez.

#### 6.3.2 Si ça a cassé : beans et 400

**`required a bean of type TaskService`.** Pas de `@Service`, ou la classe n’est pas scannée (mauvais paquet). Mettez le service à côté d’`Application` sur l’arbre.

**`NullPointerException` dans le contrôleur.** Oublié le constructeur, fait `new` à la main sur un service vide ? Ou `@Autowired` sur un champ, et le test crée le contrôleur lui-même. Le manuel veut un constructeur. Suivez-le.

**POST titre vide, et le statut est 500.** Vous n’avez pas attrapé l’exception, Boot l’a emballée en 500. C’**est** « nous sommes les idiots ». Attrapez `IllegalArgumentException`. N’attrapez pas `Exception` — vous cacherez de vrais bugs.

**400, mais le corps est HTML.** Vous avez renvoyé une chaîne pas par `ResponseEntity` / `@RestController`. Ou l’erreur est arrivée avant la méthode. Regardez `curl -i`, pas seulement le navigateur.

**`List.copyOf` puis `UnsupportedOperationException`.** Quelqu’un dehors essaie d’`add` à ce que `findAll` a renvoyé. Bien : le capteur a marché. Changer la liste — seulement par les méthodes du service.

Loi de la station

La règle « le titre n’est pas vide » vit dans le service. Alors un test la vérifiera, et une future petite console, et vous à trois heures du matin.

Quête 7.L1 · Lisp

`create-task` : titre vide — `(error "title required")`. Attrapez avec `handler-case`, renvoyez `'bad-request`. Manières en orbite.

Quête 7.L2 · Lisp

Vide après trim est aussi `'bad-request`. `(try-create "   ")` ne doit pas renvoyer une tâche. Comparez avec `(try-create "airlock")`. Deux appels dans le REPL — deux mondes différents.

Quête 7.J1 · Java

Le service est tiré dehors. Le contrôleur n’a pas de `List` à lui. S’il en a une — vous avez triché, le garde d’écoutille fond de nouveau l’acier.

Quête 7.J2 · Java

`DELETE /tasks/{id}` → 204 ou 404. Un test de service sans HTTP : supprimé, et manquant.

Quête 7.J3 · Java

POST avec `{"title":""}` et POST avec des espaces — les deux 400, un corps avec la clé `error`. `curl -i` dans le README, deux vrais draps de réponse, pas « bon, 400 ». Si 500 — ça ne compte pas, réparez le catch.

Le capitaine a marché le couloir et n’a pas trouvé la liste de tâches dans le contrôleur. Il a hoché la tête. Un hochement sur MODULE est rare, notez-le dans le journal de la station. C’est-à-dire git.

### 6.4 Leçon 8. Un murmure dans les logs et la relève du quart

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Aujourd’hui sur la station ·  2 h 40 min

Lisp : votre propre `log-info`, appelez-le depuis la création de tâche.  
Java : `application.yml`, `Logger`, un filtre `?done=`.  
Vérification de la semaine : un dossier frais, README, curl. Pas « ça marchait sur ma machine ».

Huitième quart, nuit. `System.out.println` dans le service est du bruit dans le couloir. Le compartiment voisin dort. Un log est une entrée dans le journal : qui a créé, qui a supprimé, quel id. La Terre demandera plus tard « alors que s’est-il passé à 03:12 ». Vous ne vous souviendrez pas. Le journal, si.

`application.yml` (ou `.properties`, si start.spring.io vous a donné ça — n’engendrez pas les deux) :

``` text
server:
  port: 8080
logging:
  level:
    com.example.taskmanager: INFO
```

Ralentissez

YAML adore l’indentation. Deux espaces, pas une tabulation. Cassez l’indent — Boot ne se dressera pas, râlant sur l’analyse. Le port 8080 est le défaut de toute façon, mais l’épeler est honnête pour le README. `logging.level.package: INFO` — quoi écrire depuis **vos** classes. `DEBUG` — bavard, bien pour une semaine, bruyant pour la relève du quart. `ERROR` — seulement les incendies, vous manquerez la création de tâche. INFO — « created id=3 », un quart normal.

Au lieu de `System.out` — un log :

``` text
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

private static final Logger log = LoggerFactory.getLogger(TaskService.class);

log.info("created task id={}", t.getId());
log.info("deleted task id={}", id);
log.warn("task not found id={}", id);
```

Ce qui vient de se passer

`{}` — un trou, l’argument est substitué. Ne collez pas `"id=" + id` comme dans le couloir : le log peut être paresseux, et vous ne paierez pas la concaténation sur un chemin chaud. Il n’y a pas encore de chemin chaud, mais l’habitude est bon marché. `getLogger(TaskService.class)` — le journal aura le nom de classe. Plus tard vous greperez `TaskService`, pas tout le drap Tomcat. `warn` — pas trouvé à supprimer / pas trouvé à distribuer. Pas `error` : un client bête n’est pas un réacteur. Gardez `error` pour « ceci n’aurait jamais dû arriver ».

Lancez, faites un POST, regardez la même fenêtre noire où vit `mvnw`. Une ligne `created task id=1`. Pas de ligne — le logger est le mauvais paquet, ou le niveau est WARN globalement, ou vous journalisez dans le contrôleur et appelez une autre classe. Cherchez.

Une échelle de volume, pas de table de multiplication :

- `ERROR` — un incendie. Impossible d’écrire. Pas que le client a envoyé un titre vide.
- `WARN` — bizarre, mais nous vivons : supprimé un id qui n’est pas là.
- `INFO` — le quart : créé, supprimé, démarrage serveur.
- `DEBUG` — pour vous la nuit. Activé dans yml, réparé, éteint. Ne le gardez pas pour la relève du quart.

Cassez le log exprès : mettez le niveau à `ERROR` sur votre paquet, faites un POST, la ligne `created` ne sera pas là. Remettez `INFO`. Même rituel qu’un test rouge : assurez-vous que le capteur peut se taire quand vous l’avez coupé.

Mauvaise idée

Ne journalisez pas mots de passe, jetons, corps des lettres des autres. Les titres de tâches d’exemple sont fictifs ; un vrai `title` peut aussi contenir des informations privées ou confidentielles. L’habitude : dans le journal — un id et un fait, pas toute la vie de la requête. En entretien, ça sonne comme « n’exposez pas les mots de passe », même s’il n’y a pas encore de mot de passe.

Le filtre à la fin de la semaine — quête 8.J2, l’idée n’est pas cachée :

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

Ralentissez

`@RequestParam(required = false)` — le paramètre peut manquer. Alors `done` est `null`, pas `false`. Un trou important : pas de paramètre — **toutes**, faites et non. `?done=true` — seulement faites. `?done=false` — seulement vivantes. `Boolean`, pas `boolean` : un primitif ne peut pas faire « ils ne l’ont pas envoyé ». Un objet peut `null`. `stream().filter(...).toList()` — Java 16+, nous avons 21. Une lambda encore. Le cerveau Lisp hoche.

curl :

``` text
curl -s "localhost:8080/tasks?done=true"
curl -s "localhost:8080/tasks"
```

Guillemets autour d’une URL avec `?` — pour que le shell ne le mange pas. Sur Mac et en bash sans guillemets, `?` globbe parfois les fichiers. Si vous obtenez soudain « no file done=true » — c’est ça, guillemets.

Il vous faut `complete` par HTTP, ou le filtre est ennuyeux. Minimum : `POST /tasks/{id}/complete` ou `PATCH` avec un corps. Pas besoin d’être REST-idéal. `isDone` doit pouvoir devenir `true` sans redémarrage et sans réflexion. Si vous ne faites pas REST à temps — une méthode de service + un endpoint temporaire. L’essentiel — un filtre vérifiable avec curl.

#### 6.4.1 Lisp : un journal de quart en une fonction

``` text
(defun log-info (fmt &rest args)
  (format t "INFO ")
  (apply #'format t fmt args)
  (terpri))
```
```

Ce qui vient de se passer

`&rest args` — « les arguments restants comme une liste ». `apply` déballe la liste en arguments pour `format`. `(log-info "created id=~a" 3)` imprimera `INFO created id=3` et une nouvelle ligne. `terpri` — ter-mi-nate print, une nouvelle ligne, un vieux mot court. Appelez-le depuis `create-task` sur la branche succès. Sur `'bad-request`, mieux `WARN`, si vous commencez un `log-warn`. Quête 8.L2.

#### 6.4.2 Relève du quart : la machine d’autrui, votre README

Vérification de la semaine : un dossier frais. Pas celui où « j’ai tout ouvert dans IDEA depuis trois jours ».

1.  `git clone` vous-même dans `/tmp` (Mac/WSL) ou dans un autre répertoire Windows.
2.  JDK 21 là ? `java -version`.
3.  `./mvnw test` (ou `mvnw.cmd test`) — vert.
4.  `./mvnw spring-boot:run`.
5.  curl depuis le README, **copier-coller**, pas « je le sais par cœur ».

Ça n’a pas volé — réparez le README, ne dites pas « bon ça marchait chez moi ». Ça marchait sur **votre** tas d’accidents : port, JDK d’IDEA, dossier de travail, une dépendance dans le cache Maven. Le README est pour une personne avec son propre tas.

Mac, Windows, WSL

Sous Windows, le log est dans la même fenêtre noire que `mvnw.cmd`. Sur Mac — la même fenêtre Terminal. Dans IDEA — l’onglet Run. Ne cherchez pas `log.txt` à la racine tant que vous n’avez pas réglé un fichier vous-même. Aujourd’hui la console. Quand Docker Compose arrivera, inspectez la sortie du conteneur avec `docker compose logs`. Ça ne crée pas automatiquement un fichier log d’application. Le métier : savoir où regarder.

Liste de relève, à voix haute :

- Health est vivant.
- POST crée, GET liste le voit.
- GET par id : là / 404.
- POST d’un titre vide : 400.
- DELETE : 204 puis 404.
- Log : créer/supprimer visible.
- `?done=` ne plante pas.
- Tests sans « je l’ai touché » manuel.

Si un point ment — ce n’est pas « une petite chose ». C’est un trou dans le sas.

#### 6.4.3 Si ça a cassé : logs et filtre

**Pas de log.** Le paquet dans yml ne correspondait pas au vrai (`com.example.taskmanager` contre `com.example.demo`). Copiez-le depuis le `package ...` de la classe.

**Trop de logs Hibernate.** Il n’y en a pas encore, vous n’avez pas JPA. Si vous avez ajouté JPA « pour lire » — supprimez-le. Mois 3.

**`?done=true` toujours vide.** Personne ne peut `complete` par le réseau, tout est `done=false`. Faites un endpoint, ou un `store.complete` temporaire dans un `CommandLineRunner` — non, pas un Runner. Un endpoint. Honnête.

**`done=maybe`.** 400 de Boot : pas un `Boolean`. Soit attrapez-le, soit écrivez `true`/`false` dans le README, pas « maybe ».

**Clone frais, pas de `mvnw`.** Vous n’avez pas commité le wrapper. Soit commitez `mvnw`, `mvnw.cmd`, `.mvn/`, soit dans le README honnêtement `mvn test` et exigez Maven installé. Le wrapper est plus gentil pour l’inspecteur.

Quête 8.L1 · Lisp

`log-info` : imprime `INFO ` puis comme `format`. Appelez-le depuis `create-task`. Un journal de quart.

Quête 8.L2 · Lisp

`log-warn` avec le même geste, préfixe `WARN `. Dans `try-create` sur la branche `'bad-request` — warn, sur succès — info. Deux appels, deux lignes dans le REPL d’une autre couleur… bon, d’un autre texte. La couleur dans le terminal n’est pas requise, la station est déjà jaune de ruban adhésif.

Quête 8.J1 · Java

Logs sur créer/supprimer. README : où regarder. Sous Windows, le log est dans la même fenêtre noire que `mvnw.cmd`.

Quête 8.J2 · Java

`GET /tasks?done=true` — un filtre. Sans paramètre — toutes, même celles que nous avons promis de réparer il y a longtemps.

Quête 8.J3 · Java

`WARN` dans le log quand `GET /tasks/{id}` ou `DELETE` frappe le vide. Pas `ERROR`. Dans le README une ligne d’exemple de la console. Si vous ne pouvez pas la tirer — il n’y a pas de log, la quête 8.J1 est encore vivante.

Cachez-le sur GitHub

Commit `week8: rest in memory`. Vous pouvez taguer `v0.1`, comme un jeu livré.

SICP · n’ouvrir que si ça démange

Si soudain vous avez aimé que HTTP est du texte, et JSON du texte, et un log du texte : bienvenue. Beaucoup de backend est des accords sur du texte. SICP n’a rien à voir, mais la démangeaison « qu’y a-t-il sous l’annotation » est utile. Le `ServerSocket` du dimanche la gratte.

Quart relevé. En orbite ça sent encore le ruban adhésif, quelqu’un a toujours bu le café, mais `curl localhost:8080/health` répond `UP`. Les données en mémoire sont un rêve. Le mois prochain — Postgres, et le rêve apprendra à vivre dans une table. N’installez pas Hibernate ce soir « en avance ». L’avance sur MODULE finit par une bosse dans le sas.

Thé. Commit. Dormez. La Terre peut attendre jusqu’au matin. Elle a de la latence.

## 7 Mois 3. Une mémoire qui ne se dégonfle pas

À la semaine douze : PostgreSQL, un vrai ensemble créer-lire-mettre à jour-supprimer, migrations Flyway, tests. Pas de microservices, et si quelqu’un murmure « ajoutons Kafka » — c’est une sirène de la station voisine, n’écoutez pas. Coincé sur Hibernate trois jours ? Bienvenue dans le métier. Vous restez ici. Vous ne sautez pas « en avant ».

Jusqu’ici les tâches vivaient dans une `ArrayList`. Redémarrez Spring — la liste est vide, comme le couloir après le quart de nuit. Le fichier du mois 1 savait déjà survivre au bouton fermer. Une base de données est le même geste, seulement avec un langage qui peut chercher sans tout lire depuis le début, et avec une règle de fer : deux personnes ne doivent pas détruire la même ligne en même temps pour que la station se coupe en deux.

Aujourd’hui sur la station ·  2 h 40 min

**Lun–jeu :** 40 min Lisp (fichiers, listes imbriquées, « transactions » jouets) + 120 min Java (psql, JPA, tests).  
**Vendredi :** finissez le Hibernate rouge. Pas de nouveaux starters Spring.  
**Samedi :** votre CRUD jusqu’au bout : schéma dans le README, curl pour quatre gestes, une douzaine de tests.  
**Dimanche :** sabotage — une minuscule « base de données » dans un fichier. Après ça, Postgres semblera poli.

Loi de la station

Les mains dans `psql` d’abord. Puis Java. Quiconque colle `@Entity` sur une table qui n’existe que dans sa tête passera trois jours à lire `Caused by` et accuser l’univers. L’univers est innocent. La colonne manque.

### 7.1 Leçon 9. Les mains dans la base de données d’abord, Java ensuite

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

#### 7.1.1 Lisp : enregistrer dans un fichier est déjà l’immortalité

Le processus est mort — la mémoire est morte. Le fichier vit. En Lisp, ça a l’air presque indécemment simple : imprimez une valeur pour pouvoir relire la même valeur.

``` text
(defun save-tasks (path tasks)
  (with-open-file (out path :direction :output :if-exists :supersede)
    (print tasks out)))

(defun load-tasks (path)
  (with-open-file (in path :direction :input :if-does-not-exist nil)
    (if in (read in) nil)))
```

`print`/`read` — Lisp qui se parle en texte. Ce n’est pas Postgres. C’est le même geste : l’état survit au bouton fermer.

Enregistrez les deux formes `defun` ci-dessus dans `task-files.lisp`, puis chargez ce code avec `(load "task-files.lisp")`. Maintenant tapez les données dans le REPL :

``` text
(defparameter *board*
  '((1 . "fix the airlock")
    (2 . "check the antenna")
    (3 . "do not open airlock 3")))

(save-tasks "module-tasks.lisp-data" *board*)
```

Quittez SBCL. Ouvrez-le de nouveau dans le même répertoire et lancez `(load "task-files.lisp")` pour restaurer les fonctions. Les données de tâches sont encore seulement dans le fichier de données ; lisez-les maintenant :

``` text
(load-tasks "module-tasks.lisp-data")
; ((1 . "fix the airlock") (2 . "check the antenna") (3 . "do not open airlock 3"))
```

Ce qui vient de se passer

`with-open-file` ouvre un flux et le **ferme**, même si vous frappez une erreur au milieu. Même geste que Java `try-with-resources`. Un fichier que vous avez oublié de fermer refuse plus tard de s’ouvrir sur la station « sans raison ».

Regardez le fichier des yeux — un éditeur de texte ordinaire, pas de la sorcellerie. Parenthèses et guillemets. Si vous ajoutez des ordures à la main, `read` se vexera. Vexation honnête : « j’attendais une valeur Lisp et j’ai eu de la bouillie ».

Comparez avec le fichier Java du mois 1 : là vous décidiez comment poser une ligne. Ici Lisp sait déjà sérialiser les listes. Postgres sait sérialiser des **tables** et répondre à des questions comme « chaque tâche inachevée appartenant à cette personne ». Un fichier y répond seulement si vous écrivez la boucle vous-même. La base répond en une phrase dans sa langue bizarre.

#### 7.1.2 SQL, cette langue bizarre sur les tables

SQL n’est pas Java. Pas Lisp. C’est une langue sur « montre-moi les lignes qui ressemblent à ceci ». Vous écrivez **quoi** vous voulez, pas **comment** marcher un tableau. Postgres décide s’il marche toute la table des yeux ou jette un œil à une antisèche (index — mois prochain, ne vous pressez pas).

Installez Postgres **localement** d’abord. Pas « dans le nuage sur le niveau gratuit ». La station se répare à la main.

Mac, Windows, WSL

**Mac :** `brew install postgresql@16`. Brew vous dira comment démarrer le service (`brew services start postgresql@16` ou `pg_ctl`). Client : `psql postgres`.  
**WSL (Ubuntu) :** `sudo apt install -y postgresql postgresql-contrib`, puis `sudo service postgresql start`. Créez un utilisateur et une base via `sudo -u postgres psql`.  
**Windows sans WSL :** installeur depuis <https://www.postgresql.org/download/windows/> — case pgAdmin au goût, **écrivez le mot de passe sur papier**, vraiment écrivez-le. Puis soit pgAdmin soit `psql` depuis le menu.  
Mot de passe superutilisateur — pas `1234` ni vide, même sur localhost. Habitude. Dans un mois, le même doigt ira vers `application.yml`.

Base `taskdb`. Dans `psql` :

``` text
CREATE DATABASE taskdb;
```

Postgres répond `CREATE DATABASE`. Ce n’est pas une erreur ni une question. C’est « fait ». Puis basculez dedans :

``` text
\c taskdb
```

L’invite devient `taskdb=#`. Si c’est encore `postgres=#`, vous êtes encore dans la base de ménage et vous allez créer une table au mauvais endroit. Puis Java cherchera `tasks` dans `taskdb`, ne la trouvera pas, et vous discuterez avec le vide une demi-heure.

#### 7.1.3 Une session à taper avec les doigts

Ne lisez pas. Tapez. Si vous avez tout collé — tapez-le de nouveau, au moins `INSERT` et `SELECT`.

``` text
CREATE TABLE tasks (
    id         BIGSERIAL PRIMARY KEY,
    title      TEXT NOT NULL,
    done       BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

Réponse : `CREATE TABLE`. Regardez ce que vous avez :

``` text
\dt
```

``` text
         List of relations
 Schema | Name  | Type  |  Owner
--------+-------+-------+----------
 public | tasks | table | you
```

`\d tasks` — le plan de la table : colonnes, types, défaut, clé primaire. C’est la carte du compartiment. Sans la carte, vous devinerez plus tard dans Hibernate.

Maintenant trois tâches — les quatre gestes sacrés commencent par « mettre » :

``` text
INSERT INTO tasks (title) VALUES ('fix the airlock');
INSERT INTO tasks (title) VALUES ('check the antenna');
INSERT INTO tasks (title) VALUES ('do not open airlock 3');
```

Chaque fois : `INSERT 0 1`. Le un est combien de lignes sont arrivées. Le zéro au milieu est une politesse restante sur les OID, ignorez-le.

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


`f` est false. Postgres ne dessine pas de coches. `id` a grandi tout seul : `BIGSERIAL` est un compteur. Vous ne l’avez pas passé. Ne le passez pas tant que vous ne comprenez pas pourquoi.

Marquez la première faite :

``` text
UPDATE tasks SET done = TRUE WHERE id = 1;
```

`UPDATE 1` — une ligne. Si vous avez écrit `WHERE id = 99`, vous obtenez `UPDATE 0`. Silence. Pas une erreur. Personne n’a été trouvé. En Java, vous serez plus tard surpris d’avoir « mis à jour » et la base se tait.

``` text
SELECT id, title, done FROM tasks WHERE id = 1;
```

``` text
 id |     title        | done
----+------------------+------
  1 | fix the airlock  | t
```

Supprimez :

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

La ligne 1 est partie. Les trous dans les ids sont normaux. Une clé primaire n’est pas « le numéro dans le rapport au capitaine ». C’est une étiquette. Vous avez jeté la caisse avec l’étiquette 1 — les suivantes sont toujours 4, 5, 6. N’essayez pas de « les serrer ». La station déteste quand on recolle les étiquettes après coup.

Ralentissez

Quatre gestes, souvenez-vous-en dans le corps. `INSERT` — mettre. `SELECT` — regarder. `UPDATE` — changer **ce qui est déjà là**. `DELETE` — jeter. HTTP du mois dernier — les mêmes quatre, seulement par le réseau : POST, GET, PUT/PATCH, DELETE. CRUD n’est pas un mot sacré d’offre d’emploi. Ce sont ces quatre gestes avec une table. Si vous pouvez les faire dans `psql`, Java est un traducteur, pas un magicien.

Essayez de casser. Ça compte plus qu’un joli `SELECT`.

``` text
INSERT INTO tasks (title) VALUES (NULL);
```

Postgres râlera quelque chose comme :

``` text
ERROR:  null value in column "title" of relation "tasks"
violates not-null constraint
```

`NOT NULL` rejette le `NULL` SQL, même si Java a oublié de vérifier. Il accepte encore `''` et les espaces : un titre non vide demande une vérification séparée dans le service, et une contrainte `CHECK` si la base doit l’imposer aussi. La base est le dernier sas, mais il faut lui dire quels boulons vérifier.

``` text
INSERT INTO tasks (id, title) VALUES (2, 'duplicate tag');
```

Si id=2 est encore vivant :

``` text
ERROR:  duplicate key value violates unique constraint "tasks_pkey"
```

Une clé primaire est une étiquette qui ne doit pas se répéter. Deux tâches avec un id — comme deux compartiments avec la même plaque sur la porte. Les pompiers s’amarreront à la mauvaise écoutille.

#### 7.1.4 Une poche de survie dans psql

Ce n’est pas « apprendre chaque commande slash ». Ce sont cinq choses sans lesquelles vous êtes aveugle :

- `\c name` — basculer dans une base
- `\dt` — quelles tables
- `\d tasks` — le plan de la table
- `\q` — partir
- Flèche haut — commande précédente, comme dans le terminal

Le point-virgule à la fin de SQL est **requis**. Oubliez-le — psql attend et vous regarde avec l’invite `taskdb-#` (moins au lieu d’égal). Ajoutez `;` et Entrée. Tout le monde s’est assis là. Même les gens qui écrivent plus tard sur « SQL natif ».

Chaînes en SQL — guillemets simples `'fix the airlock'`. Les doubles `"title"` sont des noms, et dans Postgres ils gèlent aussi la casse. Pour l’instant vivez en minuscules sans guillemets : `title`, `tasks`, `done`. Java se battra plus tard `"Title"` contre `title`, et c’est un cirque séparé.

#### 7.1.5 Depuis Java : pas encore de magie, JDBC simple

Quand la requête est vivante dans `psql`, vous pouvez l’appeler depuis Java. Starter `spring-boot-starter-jdbc` plus le pilote Postgres. Dans `pom.xml` (Spring Boot 3.x, Java 21) :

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

Avant Java, vérifiez votre connexion locale à la base. Les commandes d’installation Mac/WSL ci-dessus n’établissent pas un mot de passe `postgres` commun. Cette étape exige un rôle non-superutilisateur dédié déjà configuré, avec un mot de passe et l’accès à `taskdb`, ses tables/séquences, et les changements de schéma utilisés dans les exercices suivants. Si ce rôle n’est pas prêt, finissez sa configuration locale avant de continuer ; le YAML ne le crée pas. Testez la même connexion TCP que Java utilisera : `psql -h localhost -p 5432 -U YOUR_APP_ROLE -d taskdb -W`, en remplaçant `YOUR_APP_ROLE` par votre rôle réel. Entrez le mot de passe à l’invite, puis lancez `SELECT current_user, current_database();` et `SELECT id, title, done FROM tasks LIMIT 1;`. Une connexion socket locale réussie seule ne prouve pas que cette connexion marche.

Réglez `TASK_DB_USER` et `TASK_DB_PASSWORD` dans l’environnement de l’application, par exemple dans sa configuration de lancement IDE locale exclue de git. Ils doivent contenir le rôle et le mot de passe vérifiés. `application.yml` les lit ; il n’y a pas de superutilisateur par défaut ni de mot de passe inventé :

``` text
spring:
  datasource:
    url: jdbc:postgresql://localhost:5432/taskdb
    username: ${TASK_DB_USER}
    password: ${TASK_DB_PASSWORD}
```

Dans le README, utilisez un mot de passe d’exemple jetable clairement marqué, jamais le vrai mot de passe de votre compte Postgres local. Mettez les vrais identifiants dans une configuration locale exclue de git ou dans des variables d’environnement. Un mot de passe réutilisé ailleurs ne doit jamais aller dans git, même temporairement. Git se souvient plus longtemps que vous.

`JdbcTemplate` est un traducteur fin : voici SQL, voici comment transformer une ligne en objet.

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

`rs` est la ligne de résultat courante. `rowNum` est l’ordinal, souvent inutilisé, mais c’est la signature. Un `findAll` avec un `SELECT`. Contrôleur comme le mois dernier : `GET /tasks` appelle le repository, ne garde pas de liste dans un champ de classe. `TaskRow` est le record de réponse JDBC de cette leçon ; `GET /tasks` renvoie maintenant `List<TaskRow>`. Il n’appelle pas le vieux constructeur console `Task`.

Quand cette requête est vivante — leçon suivante, JPA, cette annotation volante. Aujourd’hui le but est de voir : Java ne « stocke pas dans la base ». Java **demande** à la base en texte. Le même texte que vous venez de taper dans `psql`.

Mac, Windows, WSL

Dans `application.yml`, l’url est `localhost` sur Mac, dans WSL et sous Windows — si Postgres écoute localement. Si Java est dans WSL et Postgres a été installé avec un MSI Windows **natif**, `localhost` boude parfois : soit les deux dans WSL, soit les deux sous Windows. Ne mélangez pas sans raison. La station déteste deux capitaines.  
Port par défaut `5432`. Si l’installeur en a offert un autre — notez-le. `Connection refused` veut presque toujours dire : le service ne tourne pas, ou le port est faux, ou vous frappez la mauvaise machine.

#### 7.1.6 Quand ça râle, ne lisez pas d’abord depuis le bas — ni depuis le haut

Bouillie typique au démarrage Spring :

``` text
org.postgresql.util.PSQLException: FATAL: password authentication failed
```

Mauvais mot de passe. Pas « recréez le projet ». Pas « probablement Hibernate ». Le mot de passe.

``` text
org.postgresql.util.PSQLException: FATAL: database "taskdb" does not exist
```

Vous n’avez pas créé la base, ou vous l’avez créée dans un autre Postgres (MSI Windows contre WSL — deux serveurs, deux vides).

``` text
Connection to localhost:5432 refused
```

Le service ne tourne pas. Mac : brew services. WSL : `sudo service postgresql start`. Windows : Services, ou l’icône éléphant.

``` text
ERROR: relation "tasks" does not exist
```

Pas de table. Êtes-vous dans la bonne base ? `\c taskdb`, `\dt`. Les gens créent souvent la table dans `postgres` pendant que Java regarde `taskdb`.

Mauvaise idée

Ne réglez pas `ddl-auto: create` « pour qu’il le fasse lui-même ». Aujourd’hui votre main dans `psql` fait les tables. Demain — Flyway. Hibernate qui griffonne le schéma à minuit est un mécanicien qui serre des boulons sans journal. Le matin, personne ne sait quels boulons.

Quête 9.L1 · Lisp

Enregistrez une alist de tâches dans un fichier et ouvrez une **nouvelle** session SBCL, chargez-la. Immortalité en cinq minutes. Si ce qui s’est chargé est ce que vous avez enregistré — vous comprenez déjà les bases mieux que la moitié des guides avec `@Entity` page un.

Quête 9.J1 · Java

Dans `psql` (ou pgAdmin), créez la table et trois tâches. Copiez le `SELECT` dans le README. Sortie honnête, pas « ouais je l’ai fait ». Trois lignes, un en-tête, `(3 rows)` — c’est la chose.

Quête 9.J2 · Java

`GET /tasks` depuis la base via `JdbcTemplate`. Le README explique la configuration avec des placeholders ou des identifiants d’exemple explicitement jetables. Les vrais mots de passe de base restent hors git, même pour localhost.

Quête 9.J3 · Java

Cassez exprès : mauvais mot de passe dans le yml, démarrez, **une** ligne d’exception — dans le README. Puis remettez-le. Puis une base qui n’existe pas. Puis une table qui n’existe pas. Trois erreurs différentes, trois sens différents. Ce n’est pas du sadisme. C’est une carte d’accidents.

Cachez-le sur GitHub

Commit `week9: psql and jdbc`. Dans le commit — le SQL qui crée la table, pas seulement Java. Le schéma est aussi du code.

### 7.2 Leçon 10. JPA : la table se fait passer pour un objet

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Hier Java demandait à la base en texte. Aujourd’hui un objet se fait passer pour une ligne. C’est commode jusqu’à ce qu’il mente. Il ment joliment : « mais j’ai le champ », et la colonne n’est pas là.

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
```

    public Long getId() { return id; }
    public String getTitle() { return title; }
    public boolean isDone() { return done; }
    public void setTitle(String title) { this.title = title; }
    public void setDone(boolean done) { this.done = done; }
}
```

Il faut un constructeur sans argument : JPA l’appelle de sous terre, puis remplit les champs. `protected` suffit pour JPA. Il restreint un appel direct ordinaire `new Task()` depuis un autre paquet, mais le code dans le même paquet peut encore l’appeler ; une sous-classe peut l’invoquer par `super()`. Il n’empêche pas toute tâche sans nom. Getters/setters — oui, bavard, nous sommes en Java. `record` comme entité — pas encore : JPA veut muter les champs sur un objet vivant, et un record est un gel.

`GenerationType.IDENTITY` — « Postgres distribuera l’id, nous avons `BIGSERIAL` ». Pas `AUTO` « peu importe ». Pas `SEQUENCE` tant que vous ne comprenez pas vous-même pourquoi une séquence séparée. La station tient sur IDENTITY, et elle tient bien.

#### 7.2.1 Une interface vide qui ment sur son vide

``` text
public interface TaskRepository extends JpaRepository<Task, Long> {}
```

Une interface vide, et Spring écrit l’implémentation. Ça ressemble à une fraude. Dedans — pas une fraude, génération de code, mais la sensation est la même.

`JpaRepository<Task, Long>` veut dire : entité `Task`, clé primaire `Long`. Les méthodes sont déjà là : `save`, `findById`, `findAll`, `deleteById`. Des noms comme `findByTitle`, `findByDone`, Spring les assemblera aussi depuis le nom de méthode. N’assemblez pas encore dix `findBy`. Un CRUD.

Service :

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

Contrôleur comme le mois 2, seulement la liste vit non dans un champ de service mais dans Postgres. Redémarrez Spring — les tâches sont toujours là. C’est pour ça que nous avons amené l’éléphant.

#### 7.2.2 Flyway : schéma depuis des fichiers, pas depuis des devinettes de minuit

Fichier `src/main/resources/db/migration/V1__tasks.sql` :

``` text
CREATE TABLE tasks (
    id         BIGSERIAL PRIMARY KEY,
    title      TEXT NOT NULL,
    done       BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

Deux underscores après la version. `V1__tasks.sql` — oui. `V1_tasks.sql` — Flyway ne le mangera pas et se vexera mystérieusement. Le nom de fichier est un contrat.

Dans `application.yml` :

``` text
spring:
  jpa:
    hibernate:
      ddl-auto: validate
    show-sql: true
  flyway:
    enabled: true
```

`validate` — « vérifie les annotations contre le schéma vivant, ne griffonne rien ». Divergence — nous ne démarrons pas. C’est bien. Un démarrage rouge vaut mieux qu’une colonne fantôme silencieuse.

Loi de la station

Le schéma vit dans les migrations SQL. Les annotations décrivent ce qui **existe déjà**. Si vous avez changé un champ — écrivez `V2__...sql`, n’espérez pas qu’Hibernate devine et que tout le monde autour vous remercie.

Starter : `spring-boot-starter-data-jpa` plus Flyway (`flyway-core` et pour Postgres — `flyway-database-postgresql` dans les versions récentes). Vérifiez la version dans **votre** doc Spring Boot, pas dans un article de 2019.

**Avertissement perte de données :** supprimer une base efface toutes ses données et ne peut pas être annulé. Répétez seulement sur une base d’exercice locale jetable dont vous pouvez perdre le contenu. Si `taskdb` contient quelque chose de précieux, laissez-la : créez une base d’exercice vide fraîche et pointez l’URL datasource là. Pour une base jetable seulement, supprimez-la, créez-en une vide, et démarrez l’application. Flyway lance V1, une ligne apparaît dans `flyway_schema_history`. C’est le journal du sas : quelles migrations sont déjà arrivées. N’éditez pas à la main un V1 qui a déjà volé vers une autre machine. Seulement une nouvelle version. Sinon l’historique de votre ami diverge, et vous aurez tous deux raison, et tous deux rouges.

#### 7.2.3 Trois jours de Hibernate rouge : suivez la chaîne `Caused by`

Une pile Spring est comme une annonce de station : d’abord « attention », puis dix clarifications, et seulement en bas « l’écoutille est ouverte ». Suivez la chaîne `Caused by` : le premier message peut n’être qu’un emballage. Trouvez la cause qui explique l’échec et une trame de pile pertinente voisine de votre propre code, s’il y en a une. Ni la ligne du haut ni celle du bas ne donnent toujours toute la réponse.

Voici une session d’horreur hypothétique : vous avez ajouté un champ `createdAt` avec `@Column(name = "created_at")` à l’entité mais connecté à une table plus ancienne sans cette colonne. L’entité ci-dessus n’a pas encore ce champ, et V1 crée déjà la colonne ; cette paire elle-même ne doit pas produire l’erreur montrée ici. Dans cette version hypothétique, le démarrage de l’application veut dire un demi-écran de rouge.

``` text
org.springframework.beans.factory.BeanCreationException:
Error creating bean with name 'entityManagerFactory' defined in class path resource
[org/springframework/boot/autoconfigure/orm/jpa/HibernateJpaConfiguration.class]:
Failed to initialize dependency 'flywayInitializer' (or similar)
...
Caused by: org.hibernate.tool.schema.spi.SchemaManagementException:
Schema-validation: missing column [created_at] in table [tasks]
```

Ralentissez

La première ligne dit : « le bean n’a pas été créé ». C’est la météo. La nouvelle spécifique dans cette chaîne : l’entité attend `created_at`, mais la table `tasks` n’a pas de telle colonne. Traitement : `\d tasks` dans psql, comparez avec la classe, ajoutez un `V2` ou corrigez V1 **si personne d’autre n’a encore utilisé ce V1**. Pas « recréez le projet ». Le projet est innocent. La colonne manque.

Un autre coup :

``` text
Caused by: org.hibernate.InstantiationException:
No default constructor for entity:  : com.example.taskmanager.Task
```

Le constructeur sans argument manque. JPA ne peut pas créer l’entité de sous terre. Ajoutez `protected Task() {}` : cet accès suffit pour JPA. `public` l’ouvrirait à tout le monde ; `protected` restreint les appels directs ordinaires depuis l’extérieur du paquet, mais permet encore le code du même paquet et l’appel `super()` d’une sous-classe. Les tâches sans nom sont encore possibles.

Un autre :

``` text
Caused by: org.springframework.beans.factory.BeanCreationException:
Error creating bean with name 'taskController'
...
Caused by: ... No default constructor for ... TaskService
```

Ce n’est plus Hibernate, c’est Spring : un service sans constructeur qui prend le repository, et sans vide. Un constructeur avec dépendances — bien, Spring le prendra. Deux — il se confond. Ne les élevez pas.

Un autre, le cirque bien-aimé des noms :

``` text
Caused by: org.hibernate.tool.schema.spi.SchemaManagementException:
Schema-validation: missing column [done] in table [tasks]
```

En SQL vous l’avez appelé `is_done`, en Java — `done`. Ou l’inverse. Ou Postgres a stocké `"Done"` avec guillemets, et Hibernate cherche `done`. `\d tasks` est la vérité. Annotation `@Column(name = "done")` — si vous voulez l’explicite.

Mauvaise idée

Trois jours de Hibernate rouge — suivez la chaîne `Caused by` jusqu’à la cause qui explique l’échec. Dans ces exemples c’est « pas de colonne » ou « pas de constructeur » ; un autre échec peut avoir une autre cause. Pas « recréez le projet ». Recréer le projet, c’est sortir dans l’espace sans combinaison parce que le sas a bipé.

#### 7.2.4 Un projet contient des tâches, JSON ne doit pas manger sa propre queue

La relation « projet contient des tâches » :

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

Migration V2 (puisque V1 a déjà fait les tâches sans projet — ne réécrivez pas V1, ajoutez) :

``` text
CREATE TABLE projects (
    id   BIGSERIAL PRIMARY KEY,
    name TEXT NOT NULL
);

ALTER TABLE tasks
    ADD COLUMN project_id BIGINT REFERENCES projects (id);
```

Ne renvoyez pas un cycle en JSON « projet → tâches → projet → … ». Jackson marchera les getters comme un robot aspirateur dans un compartiment en miroir. Le navigateur se coince, vous accuserez l’univers.

Renvoyez un DTO sans référence arrière :

``` text
public record TaskView(Long id, String title, boolean done) {}
public record ProjectView(Long id, String name, List<TaskView> tasks) {}
```

Le service construit `ProjectView` à la main. Le contrôleur ne renvoie pas l’entité. Une entité est un peignoir à la maison. JSON est ce qu’on peut montrer à un invité.

Ce qui vient de se passer

`mappedBy = "project"` veut dire : « copain, la colonne de relation vit du côté Task, n’en dessine pas une deuxième ». Sans lui, Hibernate invente parfois une table pont en trop, et dans `\dt` vous voyez `projects_tasks` comme un parent non invité.

`FetchType.LAZY` sur `Task.project` demande à Hibernate de ne pas chercher le projet tant qu’il n’est pas nécessaire. La collection `Project.tasks` est paresseuse par défaut aussi. Marcher cette collection pour chaque projet peut amener N+1 ; c’est la leçon suivante. Aujourd’hui, ne réglez pas `EAGER` au cas où. Au cas où peut tout traîner quand vous ne vouliez qu’un nom.

#### 7.2.5 Réparer la station quand « mais ça marchait hier »

- L’application a démarré, pas de tables : Flyway est éteint, ou il met les fichiers ailleurs que `db/migration`.
- Flyway écrit `checksum mismatch` : vous avez édité un V1 qui a déjà tourné. Remettez le fichier, faites un V3. Seulement pour une **base d’exercice locale jetable** dont vous pouvez perdre les données pouvez-vous la supprimer et lancer depuis le début. Localhost seul ne rend pas la suppression sûre : toutes les données sont perdues. N’utilisez jamais cette réparation sur une base avec des données précieuses ou en prod.
- `failed to connect` : mot de passe, port, WSL contre Windows de nouveau.
- Vous avez enregistré une entité, psql est vide : vous regardez la mauvaise base / le mauvais schéma `public`. Ou la transaction a reculé — c’est demain.

Quête 10.L1 · Lisp

Projets comme listes imbriquées. `tasks-of` par id de projet. Une carte de station, pas une feuille Excel. Par exemple `'((1 . (airlock antenna)) (2 . (coffee)))`.

Quête 10.J1 · Java

Entité, repository, CRUD par HTTP, Flyway V1. Pour qu’après suppression de la base le monde s’élève depuis SQL, pas depuis la mémoire. Vérifiez seulement sur une base d’exercice locale jetable : la supprimer perd toutes les données. Si `taskdb` contient quelque chose de précieux, utilisez une base d’exercice vide fraîche et changez l’URL datasource à la place. Sur cette base vide, `spring-boot:run` — les tables sont là.

Quête 10.J2 · Java

`Project` et `GET /projects/{id}/tasks`. JSON sans imbrication infinie. La station n’est pas récursive. Bon, presque.

Quête 10.J3 · Java

Divergez le schéma exprès : ajoutez un champ à l’entité, n’écrivez pas de migration, `ddl-auto: validate`. Le démarrage est rouge. Trouvez le message de divergence de schéma dans la chaîne `Caused by` et citez-le dans le README. Puis écrivez V2 et réparez. Cette leçon parle de lire les erreurs, pas de « pour que ce soit vert ».

### 7.3 Leçon 11. Tout ou rien, et l’odeur des requêtes en trop

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

#### 7.3.1 Un sas et de l’argent : pourquoi un « accord »

La station a deux écoutilles de sas. Ouvrez les deux à la fois — l’air part, vous partez aussi. La règle : soit les deux sont fermées, soit une est ouverte et l’autre tient. Il n’y a pas d’entre-deux « je suis juste au milieu » pour l’air.

L’argent est le même sas. Débitez 100 du compte d’Alex, créditez 100 à Borya. Si après le débit les lumières ont clignoté et le crédit n’est jamais arrivé — 100 a disparu. Pas « temporairement en transit ». Disparu. Le capitaine sera mécontent, et c’est un euphémisme.

``` text
start of deal
  Alex:  500 → 400
  Borya: 100 → 200
end of deal  → both changes visible
```

Si ça a planté entre les deux UPDATE :

``` text
start of deal
  Alex: 500 → 400
  BOOM
rollback → Alex is 500 again, Borya 100, as if nothing happened
```

Ralentissez

Une transaction n’est pas « rapide ». Une transaction est **tout ou rien**. Soit les deux écoutilles sont dans la bonne position, soit la station fait semblant que vous n’avez jamais touché le levier. `@Transactional` sur une méthode de service dit à Spring : tout SQL dedans est un accord. Une exception (non vérifiée, une RuntimeException ordinaire) — rollback. Vous avez atteint la fin de la méthode — commit, `COMMIT`. Tant qu’il n’y a pas de commit, une autre session dans psql peut ne pas voir ces changements. Ce n’est pas un bug. C’est le sas pas encore fermé.

D’abord, dans la base de pratique, créez les deux comptes une fois et laissez ces commandes de configuration commiter :

``` text
CREATE TABLE accounts (name TEXT PRIMARY KEY, balance INTEGER NOT NULL);
INSERT INTO accounts (name, balance) VALUES ('alex', 500), ('borya', 100);
```

Utilisez maintenant deux sessions psql connectées à la même base. Session 1 :

``` text
BEGIN;
UPDATE accounts SET balance = balance - 100 WHERE name = 'alex';
-- no COMMIT yet
```

Session 2, une autre fenêtre psql :

``` text
SELECT name, balance FROM accounts WHERE name = 'alex';
```

Avant que la session 1 commite, la session 2 ne peut pas voir son changement non commité. À l’isolation par défaut READ COMMITTED de PostgreSQL, après `COMMIT;` un nouveau `SELECT` dans la session 2 voit 400. Si la session 1 dit plutôt `ROLLBACK;`, Alex reste à 500. Une isolation plus forte peut garder un instantané plus ancien plus longtemps ; elle n’expose pas les écritures inachevées.

Pareil pour les tâches : créez un projet et la première tâche. Si le titre de tâche est vide — le projet ne doit pas rester dans la base non plus. Sinon `\dt` héberge un projet orphelin, et vous jurez « mais la méthode a échoué ». Elle a échoué. Mais sans accord, elle a réussi à commiter la première moitié.

#### 7.3.2 `@Transactional` : sur public, pas sur secret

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

Dans `completeAll`, il n’y a pas de `save` explicite. Le tour sale de JPA : un objet que vous avez cherché dans une transaction sortira comme UPDATE au commit. Ça s’appelle dirty checking, « jeter un œil à ce qui s’est sali ». Commode. Et effrayant quand vous n’attendiez pas d’UPDATE et qu’il est parti quand même.

Ne l’accrochez pas sur `private` : Spring regarde par un proxy et ne voit pas private. Magie avec un trou.

Ralentissez

Spring glisse un **emballage** à la place de votre service. Appel de l’extérieur : l’emballage ouvre une transaction, appelle votre méthode, ferme. Un appel à `this.createWithFirstTask(...)` depuis une méthode voisine de la même classe — contourne l’emballage, vous allez droit. Pas de transaction. Comme frapper votre propre sas de l’intérieur : mauvaise porte. Donc `@Transactional` vit sur une méthode **public** appelée de l’extérieur — d’un contrôleur, d’un test. Pas sur `private void helper()`.

Vérifiez des yeux. Un test ou curl : créez un projet avec un titre de tâche vide. Dans psql :

``` text
SELECT * FROM projects;
SELECT * FROM tasks;
```

Comparez avec ce qui était là avant l’appel échoué : aucun nouveau projet ni tâche ne doit rester. Les deux tables sont vides seulement si elles étaient vides au début. Un nouveau projet reste sans première tâche — vous venez d’inventer un orphelin. Cherchez une exception vérifiée qui n’a pas reculé, une méthode private, un appel qui a contourné le proxy, ou des saves hors transaction partagée.

Mauvaise idée

N’attrapez pas `Exception` dans une méthode transactionnelle et ne l’avalez pas. Avalée — Spring pense que tout va bien, fait COMMIT. L’incendie est journalisé comme « quart réussi ».

#### 7.3.3 N+1 : cinquante projets, cinquante et une requêtes, ruban adhésif brûlé

Vous avez activé `spring.jpa.show-sql=true` (et mieux aussi `logging.level.org.hibernate.SQL: DEBUG`). Vous avez fait `GET /projects`. Dans le log :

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

Et ainsi de suite. Un `select` de projets. Puis **pour chaque** projet — son propre `select` de tâches, parce que la liste de tâches est paresseuse : Jackson (ou votre boucle) a touché `getTasks()`, Hibernate est allé à la base. 50 projets — 51 requêtes. C’est N+1. Ça sent le ruban adhésif brûlé.

Ralentissez

Pourquoi « plus un » : N projets parents, une requête pour chaque collection de tâches, plus une requête pour la liste de projets. Pas « la base est lente ». Vous lui avez demandé cinquante et une fois au lieu d’un JOIN. Sur trois lignes, vous ne remarquerez pas. Sur trois mille, le capitaine remarquera, l’utilisateur remarquera, et votre portable commencera à hurler comme une pompe.

Le remède vient plus tard, mais aujourd’hui apprenez au moins l’odeur et voyez **une fois** le médicament :

``` text
@Query("select distinct p from Project p left join fetch p.tasks")
List<Project> findAllWithTasks();
```

`JOIN FETCH` — « amène les tâches dans la même requête ». Dans le log après ça, vous obtenez souvent **un** `select ... from projects ... left join tasks`. Pas toujours du joli SQL. Mais un. Utilisez `findAllWithTasks()` pour la même liste `GET /projects` que vous avez mesurée, puis construisez les DTO.

Ne traitez pas tout avec `EAGER`. EAGER est « toujours traîner ». Alors `findAll` de projets pour un menu déroulant traînera des tonnes de tâches que personne n’a demandées. Traitez la requête spécifique qui sent.

Un JOIN dans psql, pour voir ce qu’Hibernate veut :

``` text
SELECT p.id, p.name, t.id, t.title
FROM projects p
LEFT JOIN tasks t ON t.project_id = p.id
ORDER BY p.id, t.id;
```

Une table à gauche, tâches à droite, tâches vides — `NULL` dans les colonnes de droite. C’est le même JOIN FETCH, seulement à la main. Si ce SELECT a du sens — l’annotation n’est plus une prière.

Comptez les requêtes : un `GET`, yeux sur le log, marques de comptage dans les marges du README. S’il y a autant de requêtes que de compartiments — le voilà, N+1, dites bonjour.

![Une requête. Combien de voyages ? Pour cinquante parents : une requête plus cinquante requêtes en trop fait 51. Choisissez un plan de fetch pour les données qu’il vous faut.](assets/06-nplusone.jpg)

Une requête. Combien de voyages ?
Pour cinquante parents : une requête plus cinquante requêtes en trop fait 51. Choisissez un plan de fetch pour les données qu’il vous faut.

#### 7.3.4 Isolation — un mot en entretien, pas un bouton cette semaine

On peut demander « qu’est-ce que l’isolation ». Réponse courte honnête : combien un accord voit les sas non fermés des autres. Par défaut Postgres est `READ COMMITTED` — vous voyez seulement ce qui est commité. `SERIALIZABLE` est plus strict et plus cher. N’activez pas serializable « pour la sécurité » sur un CRUD de manuel. La sécurité aujourd’hui est `@Transactional` sur la méthode où deux changements doivent vivre ou mourir ensemble.

Quête 11.L1 · Lisp

Une liste d’opérations. Si `'fail` est parmi elles — n’en appliquez aucune. Une « transaction » jouet : soit le sas s’est fermé, soit vous ne l’avez jamais touché. Pas d’écoutille à moitié ouverte.

Quête 11.J1 · Java

Une méthode : projet + première tâche. Titre de tâche vide — le projet ne doit pas rester dans la base non plus. Vérifiez des yeux dans `psql`. Ne faites pas seulement confiance à un test qui regarde le même EntityManager : regardez avec un autre œil, d’une autre fenêtre.

Quête 11.J2 · Java

Log SQL, un `GET` de la liste, nombre de requêtes dans le README. S’il y a autant de requêtes que de compartiments — le voilà, N+1, dites bonjour.

Quête 11.J3 · Java

Le même `GET`, mais par une méthode avec `JOIN FETCH` (ou une requête DTO sans collection paresseuse). Comptez de nouveau `select` dans le log. Deux nombres côte à côte dans le README : avant et après. Si « après » n’est pas plus petit — vous avez boulonné fetch au mauvais endroit, ou Jackson touche encore une autre relation.

### 7.4 Leçon 12. Des tests qui frappent une vraie base de données

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Un test unitaire de service avec un repository mocké vérifie que vous avez appelé `save`. Il ne vérifie pas que Postgres a avalé la ligne, que Flyway a tourné, que `NOT NULL` est vivant. À la fin du mois, il vous faut des tests qui **frappent**. Sinon vous avez une barre verte et une base morte — comme une lumière verte sur une écoutille ouverte.

#### 7.4.1 L’idéal — Postgres dans une boîte pour la durée du test

Testcontainers : Docker dresse un vrai Postgres, le test lance les migrations, puis la boîte meurt. Pour cet exemple Boot 3 / Testcontainers 1.x, gardez `spring-boot-starter-test` et ajoutez `org.testcontainers:postgresql` plus `org.testcontainers:junit-jupiter`, tous en scope test. Le dernier fournit `@Testcontainers` et `@Container` ; ce n’est pas la dépendance JUnit au nom semblable. `spring-boot-testcontainers` est utile pour les fonctions d’intégration supplémentaires de Boot, mais cet exemple `@DynamicPropertySource` ne l’exige pas. Laissez votre BOM Boot gérer les versions compatibles.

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

Ce n’est pas « la magie Docker ». C’est un éléphant honnête, seulement temporaire. Si le test est vert ici, il y a de bonnes chances qu’il ne mente pas sur votre `localhost:5432` non plus.

Mac, Windows, WSL

Docker Desktop sur Mac : marche d’habitude simplement. Sous Windows — installez avec le backend WSL2, pas Hyper-V « parce que la case ». Dans WSL, `docker ps` doit voir les mêmes conteneurs. Si IDEA est sous Windows et Docker seulement dans Ubuntu — deux capitaines de nouveau.  

Pas de Docker et encore peur : un profil `test` et H2. Dans le README **honnêtement** : « prod est Postgres, tests sont un raccourci ». Un mensonge dans le README surgit en entretien plus vite que vous ne dites « en fait ». H2 n’est pas Postgres. `TIMESTAMPTZ`, tableaux, un tas de fonctions — un autre dialecte. Pour un junior au mois 3 — une béquille acceptable, si elle est signée.

#### 7.4.2 Quatre gestes — quatre tests, pas « bon je l’ai touché des yeux »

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

Rouge/vert, pas « bon je l’ai touché des yeux ». Les yeux mentent quand on veut dormir. `assertTrue(true)` est un crime contre la station : un test qui ne peut pas échouer.

Pour HTTP par un vrai serveur, utilisez `@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)` et `TestRestTemplate`. Pour un environnement servlet mock, utilisez `@SpringBootTest` plus `@AutoConfigureMockMvc` et `MockMvc`. Au moins créer, et get d’un inconnu. Quatre cents sur un titre vide, pas cinq cents.

Le test transactionnel de la leçon 11 appartient aussi ici. Notez `projectRepository.count()` avant l’appel échoué ; après l’exception attendue, affirmez que le compte est inchangé. `assertEquals(0, projectRepository.count())` est correct seulement avec un fixture explicitement vide. Puis jetez un œil à psql une fois dans votre vie, pour croire que le rollback est arrivé.

#### 7.4.3 Le README de cette semaine est un journal de bord, pas de la poésie

Comment dresser Postgres sur Mac **et** dans WSL/Windows. Quelle url dans le yml. Comment lancer les migrations (elles tournent toutes seules au démarrage — écrivez ça). Comment tester : `./mvnw test` / `mvnw.cmd test`. Cinq curls : health si vous l’avez, POST, GET de la liste, GET d’une, DELETE. Exemple JSON. Si Docker est requis pour Testcontainers — une ligne « sans Docker les tests d’intégration ne se dresseront pas ».

La machine d’autrui (ou votre deuxième OS) est le critère. « Ça marche dans mon IDEA » n’est pas un quart terminé.

#### 7.4.4 Ce qui doit être sur le pont à la fin de la semaine 12

Un CRUD vivant. Schéma en SQL, pas dans votre tête. Entités ne dépassant pas en cycle en JSON. Au moins un scénario `@Transactional` qui recule. Un log SQL que vous avez vu de vos propres yeux. Une douzaine de tests, et pas tous des mocks. Un commit. C’est un « monolithe ». Un programme. Pas un zoo.

Ne mettez pas Kafka dans ce commit, même pas « pour lire ». Vous pouvez lire dans un navigateur, pas dans `pom.xml`.

Quête 12.L1 · Lisp

Un « test d’intégration » jouet sans JUnit : enregistrez des tâches, lancez un **nouveau** SBCL, chargez, vérifiez `equal` contre ce que vous attendiez. Si pas égal — `(error "station lost the log")`. Même sensation qu’un IT vert : un deuxième processus, pas la même mémoire.

Quête 12.J1 · Java

create ; get d’un inconnu ; update title ; delete. Rouge/vert, pas « bon je l’ai touché des yeux ».

Quête 12.J2 · Java

README : comment dresser Postgres sur Mac **et** dans WSL/Windows, migrations, tests, curl.

Cachez-le sur GitHub

Commit `week12: crud postgres`. Ne mettez pas Kafka dans ce commit, même pas « pour lire ».

Sabotage du dimanche

Votre propre minuscule « base de données » : vous ajoutez à un fichier, en mémoire une map id → place dans le fichier. `insert` écrit à la fin. `select` par id saute. Puis comparez avec Postgres et respectez-le un peu : vous venez d’esquisser un morceau de ce pour quoi les gens sont payés, et ils ont même des vacances.

SICP · n’ouvrir que si ça démange

L’état qui survit à un processus est une vieille question : qu’est-ce que les données si le programme s’est éteint. Un fichier, une table, un journal. Si ça démange « une base peut-elle être une liste de paires » — elle peut, vous avez déjà fait une alist. Postgres est une liste de paires qui a appris à répondre aux questions et à ne pas perdre sa queue dans un courant d’air.

## 8 Mois 4. Ce qu’on demande dans la pièce au tableau blanc

Nous amenons le monolithe à « on peut montrer ça à un humain ». Utilisateurs, mots de passe (pas en clair, nous ne sommes pas des barbares), index, pages de vingt. En parallèle — collections et les simples énigmes sans lesquelles un entretien tourne en loterie. Lisp : vous pouvez commencer un minuscule langage à vous. C’est légal et même souhaitable.

À la fin de la semaine seize, vous ne « connaissez pas Spring Security ». Vous pouvez expliquer **à voix haute** pourquoi un mot de passe ne reste pas en texte, pourquoi `?userId=` dans l’URL est un trou de la taille d’un sas, pourquoi une `HashMap` a perdu une clé, et pourquoi un compteur de deux threads déraille. Les tableaux blancs adorent ça. Kafka sur un tableau blanc sans ça est un sifflet sans air.

Aujourd’hui sur la station ·  2 h 40 min

**Lun–jeu :** 40 min Lisp (registre, hash-table, pile, pureté) + 120 min Java (auth, index, collections, courses).  
**Vendredi :** finissez Security jusqu’à « l’id d’autrui ne se lit pas ».  
**Samedi :** pagination, EXPLAIN, trois énigmes d’entretien.  
**Dimanche :** un magnétophone, huit questions. Honte d’écouter — bon signe : les oreilles sont encore vivantes.

Loi de la station

L’entrée ici est avec un CRUD vivant et Postgres. Pas de base — retour au mois 3. Les mots de passe sur mémoire vide sont du théâtre : vous avez redémarré, et chaque utilisateur est mort avec le décor.

### 8.1 Leçon 13. Qui êtes-vous, et pourquoi le mot de passe n’est pas « 1234 »

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

#### 8.1.1 Un conte de fées de dump qu’on raconte trop tard

Imaginez : quelqu’un a fuité la table `users`. Pas « piraté la prod dans un film ». Fuité. Une sauvegarde sur une clé, des logs, un stagiaire avec `SELECT *`, une copie « pour regarder ». Qu’y a-t-il dans le fichier ?

Si c’est ceci :

``` text
 id | email              | password
----+--------------------+----------
  1 | alex@module.space  | 1234
  2 | borya@module.space | qwerty
```

Félicitations. Le méchant n’a pas de « hash ». Il a des **mots de passe**. Alex utilise `1234` aussi sur l’e-mail, et sur ce bizarre forum d’antenne. Borya utilise `qwerty` partout. Un dump — clés de la moitié des vies des gens qui vous ont fait confiance. Un code de sas scotché dehors, au moins on le voit. Un mot de passe en texte dans la base est du scotch que vous avez collé vous-même et oublié.

Un hash est un hachoir à viande à sens unique. On ne peut pas défaire la saucisse. La base stocke la saucisse. À la connexion, vous passez le mot de passe de nouveau dans le hachoir et comparez saucisse à saucisse. Même vous, capitaine de station, ne devez pas pouvoir « rappeler le mot de passe ». Seulement le réinitialiser.

``` text
password "comet" → BCrypt → $2a$10$...long mush...
```

Dans le dump : bouillie. Un arc-en-ciel de « 1234 » → md5 précalculé n’aide pas s’il y a du **sel** : un morceau d’aléatoire, différent par utilisateur, mêlé au hash. BCrypt met le sel dans la chaîne `$2a$10$...` elle-même. Donc deux personnes avec mot de passe `1234` obtiennent un hash **différent**. Joli et méchant.

Ralentissez

« Pourquoi ne pas chiffrer le mot de passe au lieu de le hacher ? » Un chiffrement est à double sens : ayez la clé — vous pouvez récupérer le texte. Donc la clé reste quelque part, et quiconque a pris la base **et** la clé lit de nouveau les mots de passe. Un hash ne s’ouvre pas avec une clé. Il s’ouvre seulement avec un nouveau « essaie ce mot de passe — correspond ? » C’est pourquoi `matches`, pas `decrypt`.

N’écrivez pas votre propre hash via `String.hashCode()` ou MD5 « pour le manuel en prod ». Le manuel est Lisp `sxhash` ci-dessous, et nous dirons tout de suite que c’est un mannequin. En Java — BCrypt.

``` text
@Bean
PasswordEncoder passwordEncoder() {
    return new BCryptPasswordEncoder();
}
```

Inscription — `encode`. Connexion — `matches`. Ne journalisez jamais un mot de passe, même pas « une minute », même pas en DEBUG, même pas un de manuel. L’habitude est contagieuse. Dans six mois vous activerez DEBUG en prod et enverrez des mots de passe à Grafana. La station ne pardonne pas ça, et la sécurité non plus.

#### 8.1.2 Une table de gens, pas « juste un champ sur les tâches »

Flyway `V3__users.sql` (choisissez votre numéro si V2 est déjà index ou projets) :

``` text
CREATE TABLE users (
    id            BIGSERIAL PRIMARY KEY,
    email         TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL
);

ALTER TABLE tasks
    ADD COLUMN user_id BIGINT REFERENCES users (id);
```

E-mail unique : deux Alex avec une adresse — un désordre de quel sas est à qui. `UNIQUE` l’attrapera même si le service a oublié de vérifier.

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

Ne nommez pas la classe `User` tout de suite : Spring Security a déjà `User`. Une collision de nom est un cirque séparé à trois heures du matin.

Inscription :

``` text
public void register(String email, String rawPassword) {
    if (users.existsByEmail(email)) {
        throw new IllegalArgumentException("email taken");
    }
    String hash = encoder.encode(rawPassword);
    users.save(new UserAccount(email, hash));
}
```

Connexion : trouvé par e-mail, `encoder.matches(raw, account.getPasswordHash())`. Pas de correspondance — 401, la même formulation pour « pas de tel utilisateur » et « mauvais mot de passe ». Sinon on sonde quels e-mails sont vivants d’après la réponse.

Puis soit JWT soit un cookie de session. **Un**. Pas les deux, vous n’êtes pas un buffet.

- Session : le serveur se souvient « ce navigateur est Alex », un nombre aléatoire dans un cookie. Simple. L’échelle plus tard fait plus mal ; aujourd’hui vous avez un serveur.
- JWT : le serveur distribue un ticket signé. Le client porte le ticket dans l’en-tête `Authorization: Bearer ...`. Le serveur ne stocke pas de session, il vérifie la signature. Ticket volé — on se promène comme Alex jusqu’à expiration.

Mauvaise idée

Le premier guide « JWT en 15 minutes » de 2018 peut déjà être mort. Vérifiez la doc pour **votre** version Spring Boot. Les vieux sorts ouvrent parfois la mauvaise porte. `WebSecurityConfigurerAdapter` est un musée. Cherchez `SecurityFilterChain` et `http.authorizeHttpRequests`.

Un squelette minimal sur Boot 3 / Java 21 : `POST /auth/register` et `POST /auth/login` publics, plus le diagnostic inoffensif `GET /health`. Les routes de tâches exigent l’authentification. Le point d’entrée ci-dessous donne à un appelant non authentifié 401 ; la vérification JWT doit encore être branchée.

Le squelette de chaîne ressemble à peu près à ceci. Ce n’est pas un texte saint : vérifiez la doc pour **votre** Boot.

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

`csrf.disable()` sur une API JWT de manuel convient, parce que CSRF parle d’un cookie navigateur, et nous avons un ticket dans un en-tête. Ne le tuez pas ainsi sur des sessions avec cookie. `STATELESS` — le serveur ne met pas de session HTTP ; chaque requête porte de nouveau le ticket. Le point d’entrée ci-dessus fournit 401 pour les requêtes non authentifiées. C’est encore un squelette : l’étape de validation JWT et d’authentification doit être implémentée avant qu’un ticket valide puisse ouvrir la porte.

#### 8.1.3 Une session de connexion à voir des yeux

``` text
curl -s -X POST localhost:8080/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"alex@module.space","password":"comet"}'
```

Une réponse comme `201` ou un corps `{"id":1}`. Dans psql :

``` text
SELECT id, email, password_hash FROM users;
```
``` text
 id | email              | password_hash
----+--------------------+----------------------
  1 | alex@module.space  | $2a$10$N9qo8uLOickgx2ZMRZoMye...
```

Pas `comet`. Si vous voyez un mot de passe clair — vous avez oublié `encode`. Arrêtez. Ne commitez pas.

``` text
curl -s -X POST localhost:8080/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"alex@module.space","password":"comet"}'
```

Le corps a la forme `{"token":"header.payload.signature"}` ; ces mots sont des placeholders, pas un jeton qui marche. Un JWT signé a trois parties encodées Base64url séparées par des points. Le milieu est le payload : décodez-le et vous pouvez voir `sub` / e-mail. L’encodage n’est pas du chiffrement. La troisième partie est la signature. Validez-la, l’expiration et les claims attendus avant de faire confiance au ticket. La clé de signature appartient à la configuration locale ou à l’environnement, pas à git.

``` text
curl -s localhost:8080/tasks \
  -H "Authorization: Bearer <token>"
```

Pas d’en-tête — 401. Avec un ticket — la liste d’Alex, vide ou non. Les tâches de personne d’autre, même si elles sont dans la base. Vérifiez avec un deuxième utilisateur.

#### 8.1.4 Pourquoi pas `?userId=1`

Voici un trou qu’un junior porte en prod plus souvent qu’un `console.log` oublié :

``` text
GET /tasks?userId=7
```

Le service fait confiance au paramètre. Un voisin substitue `?userId=1` et lit la liste intitulée « ne le dis à personne ». Sur la station, c’est comme écrire le code du sas sur l’écoutille et être surpris que les mauvaises personnes soient entrées.

Juste : `Task` a un champ utilisateur. Le service prend le courant depuis le contexte, **pas depuis l’URL**.

``` text
public List<Task> myTasks(Authentication auth) {
    Long me = currentUserId(auth);
    return tasks.findByUserId(me);
}
```

Un id dans le chemin `GET /tasks/42` est l’id d’une **tâche**, pas du propriétaire. Vous obtenez le propriétaire du ticket. Tâche 42 trouvée, propriétaire n’est pas vous — 403 ou 404. Choisissez-en un et restez loyal.

Ralentissez

404 « pas de telle chose » à un étranger est un mensonge poli : vous ne confirmez pas que la tâche existe. 403 « je sais qu’elle est là, je ne la donnerai pas » est plus honnête pour vos propres UI admin, plus bavard pour les étrangers. Monolithe de manuel : choisissez 404 pour les ids étrangers et écrivez-le dans le README pour que dans un mois vous n’oubliiez pas quel visage porte la station.

Un test avec deux utilisateurs. Deux combinaisons, un hublot qui n’est pas le vôtre. Sans ce test, Security est du décor : un health vert et une écoutille qui fuit.

``` text
@Test
void cannotReadForeignTask() {
    String alex = token("alex@module.space", "secret1");
    String borya = token("borya@module.space", "secret2");
    long id = createTask(alex, "airlock secret");
    getTask(borya, id).expectStatus().isNotFound(); // or 403
}
```

Ne mettez pas userId dans le corps JSON de `POST /tasks` « pour faciliter ». Le client ment. Toujours. Même si le client est vous.

Le même péché en jolie robe : `GET /users/7/tasks`. Ça a l’air RESTful. Si 7 vient de l’URL et n’est pas vérifié contre le ticket — même trou, juste en forme. La station n’a pas à avoir « utilisateurs imbriqués » dans le chemin. `GET /tasks` et « qui êtes-vous » depuis SecurityContext — ennuyeux et étanche.

#### 8.1.5 Quand Security râle et vous râlez en retour

- `403` sur tout, y compris login : `requestMatchers("/auth/**")` est le mauvais préfixe, ou le filtre JWT avale login trop tôt.
- `401` avec un ticket correct : l’en-tête n’est pas `Authorization: Bearer <token>`, ou une nouvelle ligne en trop, ou vous avez mis des guillemets dedans. PowerShell adore détruire les guillemets — allez dans WSL.
- Après un redémarrage, tout le monde est déconnecté : le secret JWT a changé (aléatoire à chaque démarrage). Mettez le secret dans yml sur localhost, pas dans git, à côté du mot de passe de base dans `.gitignore`.
- Hash dans la base, login toujours false : vous avez comparé les chaînes de hash à la main au lieu de `matches`. BCrypt fait une nouvelle saucisse à chaque `encode`. Comparer deux hash avec `equals` est une marche dans un mur.
- Deux utilisateurs, les deux voient chaque tâche : `findAll()` au lieu de `findByUserId`. Security les a laissés entrer par la porte, le service a ouvert chaque casier.

#### 8.1.6 Lisp : un « hash » jouet à ne pas emmener en prod

``` text
(defun hash-dummy (password)
  (sxhash password))
```

Ce n’est pas de la cryptographie. `sxhash` est un nombre rapide pour tables en mémoire. Deux mots de passe différents peuvent collisionner. Pas de sel. Le geste : **secret ≠ mot de passe**. Nous ne livrons pas de vrai bcrypt en Lisp dans ce cours. La station tient déjà au ruban adhésif.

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

N’imprimez pas le mot de passe dans le log. Même pas `(format t "~a~%" password)` « pour vérifier ». Vérifié — supprimez-le.

Quête 13.L1 · Lisp

Registre : e-mail → « hash ». E-mail répété — erreur. `login` compare les hash. Pas de mots de passe dans les logs, même pas de manuel, l’habitude est contagieuse.

Quête 13.J1 · Java

Inscription et connexion. `GET /tasks` — seulement les vôtres. Les étrangères ne brillent même pas comme « une liste vide avec un indice ».

Quête 13.J2 · Java

Un id étranger — 403 ou 404. Choisissez-en un et restez loyal. Un test avec deux utilisateurs. Deux combinaisons, un hublot qui n’est pas le vôtre.

Quête 13.J3 · Java

Trois curls dans le README : pas de ticket ; avec un ticket étranger sur un id étranger ; avec le vôtre. Trois statuts. S’ils sont tous 200 — l’écoutille est ouverte, ne célébrez pas.

### 8.2 Leçon 14. Un index n’accélère pas tout — il accélère ceci

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Un livre sans table des matières : pour trouver le chapitre sur le sas, vous feuilletez depuis la page un. Une table des matières est une antisèche « sas → p. 214 ». Écrire le livre prend un peu plus longtemps (il faut mettre à jour la table). Chercher est plus rapide.

``` text
CREATE INDEX idx_tasks_user ON tasks (user_id);
```

Flyway `V4__idx_tasks_user.sql` — une ligne, une grande personnalité. Sans index approprié, `WHERE user_id = 1` demande d’habitude un balayage complet. Avec un index, PostgreSQL gagne une autre route : un Index Scan ou un Bitmap Index Scan. Il choisit encore par coût estimé ; l’index est une option, pas un ordre.

Ceci n’accélère pas `SELECT * FROM tasks`. Ceci accélère **cette** condition. Un index sur chaque colonne « au cas où » est une table des matières qui liste chaque mot : le livre est plus épais, écrire fait plus mal, et le bénéfice vaut un chat.

#### 8.2.1 Une session EXPLAIN, avec des milliers de lignes, sinon ça déraille

Sur trois lignes, Postgres peut sauter l’index : « je peux le voir des yeux ». Versez des milliers.

``` text
INSERT INTO tasks (title, user_id)
SELECT 'task ' || g, 1
FROM generate_series(1, 5000) AS g;

INSERT INTO tasks (title, user_id)
SELECT 'foreign ' || g, 2
FROM generate_series(1, 5000) AS g;
```

Dix mille lignes. Pas effrayant. Ordures de manuel. Les utilisateurs référencés avec ids 1 et 2 doivent déjà exister ; vérifiez `SELECT id, email FROM users` et substituez leurs vrais ids si besoin.

**Avant** l’index (si vous ne l’avez pas encore créé — ou supprimez-le avec `DROP INDEX idx_tasks_user` sur localhost) :

``` text
EXPLAIN ANALYZE SELECT * FROM tasks WHERE user_id = 1;
```

Un morceau de vérité qui ressemble à :

``` text
Seq Scan on tasks  (cost=0.00..188.00 rows=5000 width=...)
  Filter: (user_id = 1)
  Planning Time: 0.1 ms
  Execution Time: 2.3 ms
```

`Seq Scan` — nous avons marché toute la table. Sur dix mille, 2 ms. Sur dix millions, ça cesse d’être une blague, et c’est exactement ce que l’entretien demande.

Créez l’index, de nouveau :

``` text
CREATE INDEX idx_tasks_user ON tasks (user_id);
EXPLAIN ANALYZE SELECT * FROM tasks WHERE user_id = 1;
```

``` text
Index Scan using idx_tasks_user on tasks  (cost=0.29..140.00 rows=5000 width=...)
  Index Cond: (user_id = 1)
  Execution Time: 1.1 ms
```

Vos nombres et plan peuvent différer. Lancez `ANALYZE tasks;` et comparez les plans réels. Ici l’utilisateur 1 possède la moitié des lignes : même à dix mille lignes, Seq Scan peut être le choix moins cher. Les bitmap scans sont valides aussi. Pour voir l’effet de sélectivité, répétez sur des données où l’utilisateur demandé possède une petite fraction. Notez ce que PostgreSQL a vraiment choisi, pas le mot que vous espériez voir.

Ralentissez

`EXPLAIN` sans `ANALYZE` est le plan, comment Postgres **compte** faire. Avec `ANALYZE` — aussi combien de temps ça a vraiment pris, avec des nombres vivants. Pour le README, il faut les deux courses : avant et après, sur le même volume. Trois lignes dans la table — la comparaison déraille comme un capteur poli : « tout nominal », et l’oxygène siffle déjà.

N’indexez pas `title` « parce que nous pourrions chercher ». Pourrions — quand un `WHERE title = ...` ou `LIKE 'foo%'` (préfixe) apparaîtra. `LIKE '%foo%'`, un index normal ne sauvera souvent pas. Dites honnêtement en entretien « ça dépend de la requête », c’est une réponse d’adulte, pas « un index est toujours plus rapide ».

#### 8.2.2 Pages de vingt, pas cent mille dans un JSON

``` text
GET /tasks?page=0&size=20
```

Spring Data connaît `Pageable`. Laissez-le.

``` text
@GetMapping("/tasks")
public Page<TaskView> mine(Authentication auth, @PageableDefault(size = 20, sort = "id") Pageable pageable) {
    Long me = currentUserId(auth);
    return tasks.findByUserId(me, pageable).map(this::toView);
}
```

`Page` en JSON apportera `content`, `totalElements`, `totalPages`. Le navigateur et vous méritez une meilleure mort que cent mille tâches dans une réponse. La mémoire serveur aussi. Importez `org.springframework.data.web.PageableDefault`. Le `sort = "id"` explicite donne à ces exemples un ordre par défaut stable ; la pagination sans ordre spécifié n’est pas une promesse sur quelles lignes atterrissent sur chaque page.

Mac, Windows, WSL

curl avec pagination est le même sur Mac et dans WSL :  
`curl -s -H "Authorization: Bearer <token>" "localhost:8080/tasks?page=0&size=20"`  
Guillemets autour de l’URL en zsh/bash aident à cause de `?`. Dans cmd.exe — autres guillemets, WSL est plus facile. PowerShell avale parfois `?` — alors guillemets aussi, ou `curl.exe`.

Page zéro est la première page, style Spring. Si vous voulez « page 1 pour humains » — traduisez vous-même, ne vous énervez pas contre le framework.

Index et pagination sont amis : `WHERE user_id = ? ORDER BY id LIMIT 20 OFFSET 0`. Sans index — Seq de nouveau, puis trier, puis couper 20. Avec un index sur `user_id`, c’est déjà plus chaud. Un composite `(user_id, id)` est plus chaud encore, quand vous y grandirez. Aujourd’hui un simple `user_id` suffit si le README est honnête.

Activez `show-sql` et frappez `page=2&size=20`. Dans le log quelque chose comme :

``` text
select t.id, t.title, t.done, t.user_id
from tasks t
where t.user_id=?
order by t.id
limit 20 offset 40
```

`offset 40` — « sauter deux pages ». Sur d’énormes tables, OFFSET devient cher : la base marche encore les lignes sautées. Pour un junior et dix mille lignes — bien. En entretien, vous pouvez dire « curseur/keyset plus tard, page pour l’instant ». Honnête.

Mauvaise idée

`@PageableDefault(size = 20)` est le défaut, pas un plafond. Réglez la propriété Boot `spring.data.web.pageable.max-page-size` à, disons, `100` ; dans `application.yml`, sous `spring.data.web.pageable`, c’est `max-page-size: 100`. Le plafond par défaut habituel de Boot 3 est 2000, donc `size=100000` est déjà plafonné, mais vous devez choisir et tester votre propre limite. La station n’est pas obligée de traîner toute la soute.

Quête 14.L1 · Lisp

10000 paires (person . task). Cherchez en marchant. Deuxième version : une hash-table à l’avance. Sentez la différence dans le corps, pas dans un article. `(get-internal-real-time)` avant et après.

Quête 14.J1 · Java

Pagination + un index dans Flyway `V2`. Si V2 est déjà pris par les projets — le prochain numéro libre. Le fichier compte, pas un deux magique.

Quête 14.J2 · Java

README : `EXPLAIN` avant et après sur les mêmes données. Utilisez assez de lignes et notez quelle fraction correspond à la condition. Seq Scan après ajout de l’index est aussi un résultat à expliquer, pas automatiquement une expérience cassée.

Quête 14.J3 · Java

`GET /tasks?page=0&size=5` deux fois : deuxième page `page=1`. Dans le README deux JSON — au moins les ids. Si les pages sont identiques, vous avez oublié Pageable ou utilisez toujours page=0.

### 8.3 Leçon 15. Poches, égalité et énigmes sur les doigts

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Les entretiens adorent les mêmes râteaux. Pas parce qu’ils sont méchants. Parce que vous avez déjà marché sur ces râteaux en prod, vous ne connaissiez juste pas encore les noms.

#### 8.3.1 Deux caisses avec un numéro, et une map qui vous a trahi

``` text
class UserId {
    private final long value;
    UserId(long value) { this.value = value; }
}
```

Vous le mettez dans une map :

``` text
Map<UserId, String> cabin = new HashMap<>();
cabin.put(new UserId(1), "Alex");
System.out.println(cabin.get(new UserId(1)));
```

Il imprime `null`. Alex est dans la cabine. La clé « même numéro » est, pour la map, **une autre caisse**. Par défaut `equals` est `==` : le même objet en mémoire, pas « semblable dedans ». `Object.hashCode()` ne promet pas une adresse mémoire ni une valeur unique : deux objets différents peuvent avoir le même hash. Deux `new UserId(1)` sont encore des objets différents.

Ralentissez

HashMap calcule d’abord `hashCode`, court à un seau, puis dans le seau compare `equals`. Si `equals` dit « nous sommes les mêmes » et `hashCode` est différent, la recherche peut échouer : les clés égales n’obéissent plus au contrat de hash. Le contrat : les objets égaux doivent avoir le même hashCode. L’inverse est faux : un hashCode n’est pas encore l’égalité (une collision). Cassez l’un sans réparer l’autre — la map déraille plus silencieusement que Hibernate.

Une réparation à la main :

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

Ou, Java 21, sans honte :

``` text
record UserId(long value) {}
```

`record` donne déjà `equals`/`hashCode`. Ce n’est pas tricher, c’est le XXIe siècle. En entretien dites « record » ; s’ils demandent « écrivez equals » — écrivez-le, pour qu’ils voient que vous comprenez, pas seulement la syntaxe.

Mauvaise idée

Ne changez pas un champ clé utilisé par `equals` ou `hashCode` pendant que la clé est dans la map. L’entrée stockée n’est pas réindexée automatiquement quand le champ change ; une recherche ultérieure peut utiliser un autre hash et échouer. Champs `final`. Une clé mutable est douleur. Comme une étiquette sur une caisse qu’on recolle pendant que la caisse est en transit.

`==` pour les objets — « même caisse ? » `equals` — « semblable dedans ? » Pour les chaînes presque toujours `equals`. `==` sur les chaînes marche parfois par accident depuis le pool d’internement, et vous croirez au succès. Ne le faites pas. Pour `int`, `==` convient. Pour `Integer` avec un grand nombre, `==` est de nouveau un piège : l’emballage des constantes montrées de −128 à 127 garantit des objets partagés ; au-delà, le partage dépend de l’implémentation. Les entretiens adorent ça à trembler.

Tapez-le, ne le prenez pas sur foi :

``` text
Integer a = 127;
Integer b = 127;
System.out.println(a == b);        // true, guaranteed for this boxing
Integer c = 128;
Integer d = 128;
System.out.println(c == d);        // implementation-dependent; often false
System.out.println(c.equals(d));   // true, same number inside
```

`int` est juste un nombre dans un registre, `null` ne peut pas arriver. `Integer` est une caisse, peut être vide, voyage dans les collections. Une phrase pour le chat : « int est une valeur, Integer est un objet emballage ».

#### 8.3.2 Seaux : comment une map perd une clé, pas à pas

Imaginez une armoire à 8 étagères. Pour ce modèle jouet, `Math.floorMod(hashCode(), 8)` donne une étagère de 0 à 7, même pour un hash négatif. La vraie `HashMap` utilise sa propre dispersion de hash et indexation ; c’est un modèle, pas son implémentation.

1.  `put(new UserId(1), "Alex")`. Supposez que le hash jouet envoie cette clé à l’étagère 3. Alex est sur 3.
2.  `get(new UserId(1))`. Un nouvel objet. Supposez que son hash l’envoie à l’étagère 6 : `null`. Même si les hash collisionnent, `equals` par défaut traite encore les objets comme différents.
3.  Vous avez réparé seulement `equals`, laissant `hashCode` hérité. Les clés égales peuvent encore avoir des hash différents, donc la recherche peut échouer.
4.  Vous avez réparé les deux : les deux `UserId(1)` donnent un hash, disons, `1`, une étagère, equals dit « oui ». Alex est à la maison.

Ce qui vient de se passer

Cassez l’autre sens : `hashCode` toujours `42`, `equals` normal. La map marche, mais chaque clé est sur une étagère. Les collisions lourdes peuvent ralentir la recherche. En Java 21, un seau occupé peut devenir un arbre, donc « chaque mauvais hash transforme HashMap en liste chaînée » est trop fort. Une bonne distribution de hash compte encore.

![L’étiquette a changé. La caisse n’a pas bougé. Changer l’état de clé pertinent pour le hash après insertion peut envoyer la recherche au mauvais seau.](assets/07-mutablekey.jpg)

L’étiquette a changé. La caisse n’a pas bougé.
Changer l’état de clé pertinent pour le hash après insertion peut envoyer la recherche au mauvais seau.

#### 8.3.3 La liste que vous voulez presque toujours

`ArrayList` — un tableau sous le capot, il grandit. Prendre par index est rapide. Insérer au milieu — déplacer la queue. `LinkedList` — petits wagons. Bon marché au milieu **si vous êtes déjà debout sur le wagon**. Depuis un index — marcher d’abord. En pratique, un junior traîne `LinkedList` « pour la beauté » et obtient un lent `get(i)` en boucle. Un invité rare. Ne la traînez pas pour la beauté.

`HashMap` : clé, seau, get moyen rapide. Pire quand tout le monde a le même hash — un seau, comme une file au seul sas.

Complexité à voix haute, à peu près, sans théâtre d’examen :

- liste, trouver un élément : marcher des yeux, plus long plus lent ;
- map par clé : rapide en moyenne ;
- mettre à la fin d’une ArrayList : d’habitude bon marché.

Streams `.filter().map()` — avec modération. Un stream pour le stream se lit comme de la poésie dont on aurait honte. Une boucle `for` n’est pas honteuse. Honteux est de ne pas comprendre ce que le stream fait.

``` text
List<String> titles = tasks.stream()
    .filter(t -> !t.isDone())
    .map(Task::getTitle)
    .toList();
```

Trois lignes — ok. Douze opérations avec `collectingAndThen` — non, pas cette semaine ni en entretien « écrivez-le sur papier ».

#### 8.3.4 Lisp : la même fréquence de mots, la même poche

``` text
(defun freq (lst)
  (let ((h (make-hash-table :test 'equal)))
    (dolist (x lst)
      (incf (gethash x h 0)))
    h))
```

`:test 'equal` compare le contenu des chaînes. Le test par défaut est `eql` ; des chaînes créées séparément avec les mêmes lettres peuvent alors être des clés différentes. Java `HashMap` pour les chaînes appelle déjà `equals`. Lisp vous fait choisir. C’est honnête.

``` text
(freq '("airlock" "antenna" "airlock"))
; table: "airlock" → 2, "antenna" → 1
```

Une pile pour parenthèses est une liste ordinaire : `push` sur la tête, `pop` depuis la tête. Ouvert `(` — mettez le `)` attendu. Un `)` est arrivé — retirez-le, correspond ? Non — la station a gîté. À la fin la pile doit être vide, sinon l’écoutille ne s’est jamais fermée.

#### 8.3.5 Algorithmes : images, pas marathon medium

**Grokking Algorithms** (il y a des images) et 3–4 problèmes faciles par semaine. Pas des mediums par lots. Les mediums par lots, c’est comment on s’épuise et commence à détester les parenthèses déjà sur Java.

Trois choses qu’on demande vraiment avec les doigts :

1.  Renverser un tableau en place — deux index depuis les bouts, échanger jusqu’à rencontre.
2.  Fréquence de caractères — `HashMap<Character, Integer>` ou un tableau de 26 si l’entrée est restreinte aux lettres ASCII minuscules `a`–`z`.
3.  Parenthèses — une pile, voir ci-dessus.

Écrivez-le sur papier. Puis dans l’IDE. Puis cassez l’entrée `"]"` et `""`. Vide — les parenthèses sont équilibrées, au fait. Une station sans écoutilles est étanche aussi. Philosophiquement discutable, commode en test.

Quête 15.L1 · Lisp

Équilibre de `()` `[]`. La pile est une liste ordinaire, `push`/`pop`. S’il reste des extras — la station a gîté.

Quête 15.J1 · Java

Clé map `UserId`. Deux objets avec un numéro dedans — une clé. `record` donne déjà `equals`/`hashCode`, ce n’est pas tricher, c’est le XXIe siècle.

Quête 15.J2 · Java

Trois choses : renverser un tableau en place ; fréquence de caractères ; parenthèses. Pas « dix de plus de LeetCode pendant que c’est chaud ».

Quête 15.J3 · Java

Cassez exprès : une classe clé **sans** equals/hashCode, `put` et `get` avec des `new` différents. README : quel `null` vous avez vu. Puis un record. Le même `get` — pas null. Deux lignes de sortie. C’est une histoire que vous raconterez plus tard au tableau.

### 8.4 Leçon 16. Deux requêtes à la fois, et pourquoi le compteur déraille

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Tomcat est multithread de toute façon : deux requêtes HTTP peuvent toucher le service en même temps. Vous n’avez pas commandé ça. C’est déjà ainsi. Dans notre traitement synchrone ordinaire, un thread est occupé pour la requête, pas assigné en permanence à un utilisateur. Même un utilisateur peut envoyer deux requêtes à la fois. Si les deux atteignent le même `Counter`, les threads traitant ces requêtes le partagent.

#### 8.4.1 Une course avec des nombres, pas des slogans

``` text
class Counter {
    int n;
    void inc() { n++; }
}
```

`n++` ressemble à un pas. Pour le matériel, c’est à peu près :

1.  lire `n` dans un registre ;
2.  ajouter 1 ;
3.  l’écrire en retour.

Deux threads, `n` est actuellement 42 :

``` text
thread A read 42
thread B read 42
thread A wrote 43
thread B wrote 43
```

Deux additions. Le compteur a grandi de **un**. La deuxième addition a été mangée. C’est une course. Pas « Java déraille parfois ». C’est vous laissant deux mécaniciens tourner une vanne sans se regarder.

Encore, plus lentement, avec numéros de pas. But est 2, deux threads un `inc` chacun, départ `n = 0` :

``` text
time   | thread A             | thread B             | n in memory
```
-------+----------------------+----------------------+-----------
 t1    | read 0               |                      | 0
 t2    |                      | read 0               | 0
 t3    | 0+1, writes 1        |                      | 1
 t4    |                      | 0+1, writes 1        | 1
```

Attendu 2. Obtenu 1. Échelonnez à 100000 tels croisements — un trou de dizaines de milliers. Pas chaque `inc` doit croiser. Une fraction suffit.

Lancez-le :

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

Vous attendiez 200000. Vous avez vu, disons, 143882. Ou 178001. Ou un rare jackpot 200000 — et décidé qu’il n’y a pas de course. Non : vous avez eu de la chance avec le timing. Sous Windows les threads sont les mêmes, surprise. Sur Mac aussi. Le nombre différera de course en course. Écrivez trois courses dans le README. L’écart est une preuve, pas une honte.

Ralentissez

Pourquoi « parfois 200000 » : les morceaux de boucles ne croisent pas toujours sur le même `n`. L’ordonnanceur donne parfois à A cent pas à la suite, parfois mélange. Une course n’est pas « toujours cassée ». C’est « pas promis d’être entier ». La station ne peut pas vivre sur « bon hier ça s’additionnait ». Un ascenseur qui tombe parfois est un ascenseur cassé.

Une réparation de manuel :

``` text
synchronized void inc() { n++; }
```

À un moment, un thread tourne la vanne. L’autre attend. 200000 de nouveau. Ennuyeux. Correct.

Dans la vraie vie pour un compteur — `AtomicInteger` (`incrementAndGet`), pour l’argent et les tâches — la base et une transaction. Un `synchronized` fait main sur tout le service est une file à un sas : sûr et lent. `new Thread` fait main en prod est comme souder en combinaison spatiale : on peut, mais pourquoi.

Un pool de threads : `ExecutorService`. N’élevez pas une armée infinie.

``` text
ExecutorService pool = Executors.newFixedThreadPool(4);
pool.submit(() -> System.out.println("watch"));
pool.shutdown();
```

Quatre travailleurs. Autant de tâches que vous voulez dans la file. Mille `new Thread` pour mille tâches — mille combinaisons spatiales, l’oxygène s’épuise.

![Deux reçus. Un incrément. Un entrelacement possible : les deux lisent 42, puis les deux écrivent 43. La mise à jour complète demande une synchronisation partagée.](assets/08-race.jpg)

Deux reçus. Un incrément.
Un entrelacement possible : les deux lisent 42, puis les deux écrivent 43. La mise à jour complète demande une synchronisation partagée.

#### 8.4.2 Où est la course dans le web si je « juste Spring »

Deux `POST /tasks` à la fois — d’habitude bien : deux lignes différentes, `BIGSERIAL` distribue les ids. La course commence quand deux personnes changent **la même chose** :

- un compteur « combien de tâches le projet a » dans un champ Java, pas dans `COUNT` ;
- « transférer de l’argent » avec deux UPDATE et pas de transaction ;
- `if (tasks.size() < 10) tasks.add(...)` — les deux voient 9, les deux ajoutent, c’est devenu 11.

Une base avec `@Transactional` et un propre `UPDATE accounts SET balance = balance - 100 WHERE id = ? AND balance >= 100` est une vanne d’adulte. Une vérification « y a-t-il assez d’argent » en Java, puis UPDATE — enfantin : entre la vérification et l’écriture, un voisin a déjà débité.

En nombres. Alex a 100. Deux requêtes « débiter 100 » à la fois :

``` text
A read balance=100, 100 >= 100? yes
B read balance=100, 100 >= 100? yes
A writes 0
B writes 0   // both "succeeded," money gone twice, lucky it was zero
```

Ou pire : les deux écrivent `100-100`, mais si la logique est « ajouter à l’autre compte », Borya obtient 200 de nulle part, Alex zéro. Une transaction + une condition en SQL : le deuxième UPDATE frappe 0 lignes, le service dit « pas assez ». Pas `Thread.sleep(50)`.

Ne réparez pas une course avec « nous attendrons juste Thread.sleep ». Sleep en entretien est une lumière rouge. Sleep en prod est du ruban adhésif sur un capteur.

#### 8.4.3 Huit questions pour le chat (oui, le chat encore)

À la fin de la semaine, répondez **à voix haute** :

- en quoi `int` diffère d’`Integer` en une phrase ;
- pourquoi on ne peut pas changer une chaîne « de l’intérieur » ;
- collections et « ceci est rapide / ceci ne l’est pas » ;
- vérifié contre non vérifié ;
- `try-with-resources` ;
- héritage contre « intégrer un objet » sur votre propre `Task` ;
- ce que `@Transactional` fait reculer ;
- pourquoi `equals` avec `hashCode`.

Impossible sans regarder — pas « un autre chapitre ». Racontez votre propre code. Les noms de champs sont une antisèche. Si vous avez honte de dire `mgr` à voix haute, renommez-le `manager`, l’histoire ira.

Lisp cette semaine est pureté : pas de `defparameter` global, seulement des arguments. Il n’y a pas de course dans SBCL monothread, mais l’habitude « l’état coule par les arguments » aide plus tard à ne pas élever un champ partagé `int n` pour tout le serveur.

Vous pouvez commencer un minuscule langage à vous : nombres et `+`. Si c’est un nombre — renvoyez-le. Si c’est une liste avec `+` — additionnez `ev` de la queue. C’est légal. C’est même souhaitable. Java reste encore au programme.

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

Ce qui vient de se passer

`mapcar #'ev` — calculez les enfants d’abord, puis additionnez. Comme Lisp en général : parenthèses intérieures plus tôt. Vous venez d’écrire un minuscule Lisp dans Lisp. La station adore ce genre de récursion. Ne le traînez pas dans Spring. Traînez-le dans `lisp-experiments`.

Quête 16.L1 · Lisp

Réécrivez une étude de station sans `defparameter` global, seulement des arguments. Pureté. Puis penser aux courses est plus facile.

Quête 16.J1 · Java

Une course et `synchronized` — une classe séparée dans `java-basics`, pas dans le serveur vivant. README : quels nombres vous avez vus. Sous Windows les threads sont les mêmes, surprise.

Quête 16.J2 · Java

Quarante-cinq minutes, un magnétophone, huit questions de la liste. S’écouter est embarrassant. En entretien, moins de surprises.

Quête 16.J3 · Java

Le même compteur via `AtomicInteger`. Trois nombres dans le README : course / synchronized / atomic. Les deux derniers doivent correspondre à 200000. Si atomic a menti — vous avez appelé `get`+`set`, pas `incrementAndGet`.

SICP · n’ouvrir que si ça démange

Un objet comme paquet de fonctions avec un secret dedans. Si soudain c’est devenu intéressant pourquoi `private`.

Sabotage du dimanche

Dessinez sur papier deux threads et `n++` en cellules : lectures / plus / écritures. Étiquetez 42 et 43. C’est la meilleure antisèche pour la leçon 16, et le tableau blanc ne la prendra pas — le tableau blanc l’attend.

Cachez-le sur GitHub

Commit `week16: auth indexes races`. Dans le README — EXPLAIN, trois nombres de course, deux utilisateurs. C’est un portfolio, pas « un peu plus Kafka ».

## 9 Mois 5. Les mots des offres d’emploi, sur votre propre matériel

Les offres d’emploi de ce mois sonnent comme une liste de pièces d’une station d’autrui : Redis, une file, Kafka, Docker, CI. Jolis mots. En entretien, on les dit d’un air intelligent. Votre travail n’est pas de mémoriser les mots. C’est de toucher chaque chose **sur votre propre** monolithe, pendant qu’elle déraille, râle et refuse de démarrer.

Si le cache déraille — vous le verrez avec curl. Si la file ne se vide pas — vous le verrez dans le log. Si dans Docker la base « est introuvable » — vous avez presque certainement écrit `localhost` dans le conteneur. Ce n’est pas de la théorie. C’est une soirée avec une bouilloire.

Loi de la station

L’entrée ici est avec un monolithe vivant : une base, connexion par mot de passe, tests, un README. Sinon finissez le mois 4. Mieux un retard que Kafka sur un CRUD vide. CRUD vide plus Kafka est une station sans murs et un haut-parleur.

Mac, Windows, WSL

Redis, Postgres et l’application ce mois vivent dans Docker. Sur Mac — Docker Desktop ou Colima, celui que vous avez déjà. Sous Windows — Docker Desktop + WSL2. Un YAML. Les mêmes commandes `docker compose up`. N’installez pas Redis « aussi brew, et MSI, et apt dans WSL » d’un coup : trois Redis sur une machine est une quête que personne n’a commandée.

### 9.1 Leçon 17. Cache : rapide, effronté, parfois déraillant

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Un cache est une copie plus proche. Plus rapide que la base. Il peut aussi raconter un conte de fées sur une tâche que vous avez déjà supprimée. Sur la station MODULE, c’est une plaque sur le mur du sas : « oxygène : nominal ». On accroche la plaque pour ne pas courir à la soute chaque fois. Si le réservoir est déjà vide et la plaque vieille — vous ouvrirez l’écoutille quand même. C’est un cache.

La base est la soute. Le cache est la plaque. HTTP sans cache descend à la soute chaque fois. Avec un cache — il regarde le mur. Tant que la plaque est fraîche, la vie est belle. Puis quelqu’un a changé le réservoir, oublié la plaque, et l’entretien demande : « vous avez mis à jour, le cache est périmé — que se passe-t-il ? »

Si vous répondez « bon il le fait lui-même » — non. Lui-même il expire seulement sur TTL, si vous avez réglé un TTL. Ou il reste périmé pour toujours, si vous avez réglé « pour toujours » et oublié l’éviction.

#### 9.1.1 Pourquoi s’embêter, si la base est « rapide de toute façon »

Sur trois tâches, Postgres répond instantanément, et un cache ressemble à du théâtre. Sur trois mille tâches lues cent fois par seconde, la soute commence à souffler. Un cache a du sens quand :

- les mêmes données sont lues souvent ;
- vous pouvez écrire moins souvent que vous lisez ;
- vous **acceptez** de montrer parfois quelque chose d’un peu périmé, ou vous savez jeter la clé à l’écriture.

La liste de tâches d’un utilisateur pour 30 secondes est un plafond de manuel. Ne cachez pas « chaque tâche de chaque personne pour toujours ». Ce n’est pas de la vitesse. C’est un musée de données périmées.

#### 9.1.2 Redis dans une boîte, pas « je l’installerai sur le système »

Image `redis:7`. Pas latest. Latest est « n’importe quel environnement », et vous êtes déjà assez vieux pour vous énerver des surprises soudaines.

Dans `docker-compose.yml`, pour l’instant vous pouvez avoir **seulement** Redis, si Postgres est encore local. Plus tard, en leçon 20, vous mettrez tout le monde dans une pièce. Aujourd’hui ça suffit :

``` text
services:
  redis:
    image: redis:7
    ports:
      - "127.0.0.1:6379:6379"
```

`docker compose up -d redis`. Puis :

``` text
docker compose exec redis redis-cli ping
```

Il doit répondre `PONG`. Ce n’est pas une blague ni un mot de passe. C’est Redis qui dit « vivant ».

Mac, Windows, WSL

Le port 6379 sur Mac et dans Docker Desktop sous Windows est le même : depuis l’hôte, `localhost:6379`. Java sur l’hôte (IDEA) parle à `localhost`. Java **dans** le conteneur d’application en leçon 20 ira à l’hôte `redis`, pas `localhost`. Écrivez ça au crayon sur votre front. Dans deux semaines, le front servira.

Dans Spring Boot 3 / Java 21, d’habitude un starter cache plus Redis. Vérifiez les noms de propriétés contre **votre** version, pas un guide 2019. À peu près :

``` text
spring:
  cache:
    type: redis
  data:
    redis:
      host: localhost
      port: 6379
```

Cachez la liste de tâches 30 secondes. Après qu’une écriture commite — jetez les clés de liste affectées, y compris leurs variantes de filtre et de page. Ne « mettez pas à jour le cache à la main avec le même JSON » : jetez-le. Laissez le prochain GET aller à la base et mettre quelque chose de frais. Deux actions, pas douze.

#### 9.1.3 Histoire un : la plaque est périmée (cache périmé)

Quelqu’un a créé une tâche « fix the antenna ». GET `/tasks` — ils la voient. Puis ils l’ont renommée « fix the antenna now ». GET — toujours « fix the antenna », pas de « now ». Dix secondes ont passé. La personne râle que le serveur est cassé. Le serveur n’est pas cassé. **Vous** l’êtes : vous avez caché la liste et oublié de jeter la clé à la mise à jour.

C’est la principale question d’entretien sur le cache. Pas « qu’est-ce que Redis ». C’est : vous avez mis à jour, le cache est périmé — que se passe-t-il, et comment réparez-vous.

Réparez ainsi :

1.  À toute écriture (create / update / delete), invalidez chaque variante de liste affectée après un commit de base réussi. Une tâche peut changer filtres, contenu de page et totaux. Pour ce petit exercice, vider tout le cache nommé de liste de tâches est acceptable ; supprimer la clé d’une page ne suffit pas. Cela veut dire le cache de liste, pas toute la base Redis. Un callback après commit est montré en leçon 18 ; `@CacheEvict` seul ne veut pas dire « après commit ».
2.  Un TTL, pour que même une clé oubliée meure seule. 30 secondes pour l’étude. En bataille, vous choisissez un TTL, ce n’est pas la magie du nombre 30.
3.  Ne cachez pas les choses différentes chaque fois (une citation aléatoire du jour — bien ; « l’utilisateur courant vient d’enregistrer » — non).

Ralentissez

Reproduisez le cache périmé exprès. Commentez la chute de clé. Créez une tâche. GET. Mettez à jour le titre. GET immédiatement — le vieux nom. Attendez 31 secondes. GET — le nouveau. Voilà, vous avez **vu** TTL dans votre corps, pas dans un article. Remettez la chute. Maintenant le deuxième GET est immédiatement frais. README : comment répéter les deux variantes. Il est utile de savoir casser votre propre station exprès. Sinon en entretien vous direz « bon en théorie », et la théorie vous sourira avec un carton jaune.

#### 9.1.4 Histoire deux : cent éléphants sur une passerelle (cache stampede)

Le cache a expiré. Pas de clé. Dans cette milliseconde, cent GET `/tasks` sont arrivés. Cent requêtes n’ont pas trouvé la plaque, cent sont descendues à la soute. Postgres a reçu un troupeau. Ça s’appelle cache stampede ou thundering herd — un troupeau bruyant. Sur la station : le capteur s’est éteint, et tout l’équipage a couru pour une écoutille.

Avec trois utilisateurs, vous pouvez ne pas voir ça. Pour la démo, gardez Redis tournant, attendez qu’une clé chaude expire, puis envoyez plusieurs GET pour cette clé en parallèle. Si la charge base est trop rapide, ajoutez temporairement un délai d’enseignement avant elle. Comptez les `SELECT` identiques dans le log. Arrêter Redis est un autre échec : sans fallback explicitement configuré, vous pouvez obtenir une erreur de cache plutôt qu’une lecture base.

Vous ne réparez pas avec « réinstaller Redis ». Redis vient d’expirer, c’est la blague. Vous réparez ainsi :

- **chute à l’écriture** compte plus qu’un TTL court « pour que ce soit toujours frais ». Frais et stampede sont voisins ;
- un recalcul : qui n’a pas trouvé la clé d’abord va à la base, les autres l’attendent (en Java c’est déjà un verrou / `synchronized` sur la clé, ou des bibliothèques comme Caffeine avec refresh ; en prod aussi singleflight — souvenez-vous du mot, n’écrivez pas l’implémentation depuis zéro aujourd’hui) ;
- parfois servez honnêtement quelque chose d’un peu périmé pendant que la nouvelle clé calcule. Ce sont des jeux d’adulte. Pour le manuel, il suffit de connaître le **nom de l’ennui**.

En entretien, ça suffit : « si beaucoup de requêtes frappent une clé vide à la fois — elles vont toutes à la base ; je garderais un court verrou sur le recalcul ou ne mettrais pas un TTL d’une seconde sur une clé chaude ». C’est mieux que « Redis est très rapide ».

#### 9.1.5 Lisp : un Redis bâton-et-ficelle

Nous n’avons pas besoin d’un socket. Il nous faut une hash-table et le temps. Le temps en Common Lisp est `(get-universal-time)`, secondes depuis 1900, comme une horloge de navire qui se fiche de votre fuseau.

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

`cset` met une valeur et écrit sur la caisse « bon jusqu’à ». `cget` regarde l’horloge. Expiré — `nil`, comme si la clé n’avait jamais été là. Pas besoin de supprimer : on peut supprimer, on peut laisser un cadavre. Pour l’étude, `nil` suffit.

Ce qui vient de se passer

Mettez `'tasks` pour 2 secondes. `cget` immédiat — la liste. Attendez trois secondes dans le REPL : `(sleep 3)`. `cget` de nouveau — `nil`. Vous venez de toucher TTL sans Docker. Redis en prod fait à peu près ce geste, seulement avec un réseau, persistance, et un tas de boutons dont vous n’avez pas encore besoin.

Chute à l’écriture est juste `(remhash key h)`. Oubliez `remhash` — vous obtenez un conte de fées jusqu’à l’échéance. Même mensonge qu’en Java, seulement sans YAML.

Quête 17.L1 · Lisp

Une hash-table qui expire par le temps. `get` après l’échéance — `nil`. Un Redis bâton-et-ficelle.

Quête 17.J1 · Java

Cachez la liste, 30 secondes, invalidez ses variantes après qu’une écriture commite. Chauffez deux pages et les variantes `done=true` / `done=false` ; vérifiez qu’elles ne partagent pas les résultats, puis changez une tâche et vérifiez de nouveau chaque variante affectée. README : comment voir le cache mentir **si vous oubliez** la chute. Il est utile de savoir casser votre propre station exprès.

Quête 17.J2 · Java

Utilisez un TTL court (une seconde ou deux). Attendez que la clé expire, puis envoyez vingt `curl` en parallèle (`xargs -P` ou plusieurs fenêtres). Comptez les appels base dans le log. Une boucle séquentielle donne normalement un miss suivi de hits ; c’est attendu. Si les requêtes parallèles donnent encore un SELECT, vérifiez si elles se chevauchaient et si le chargement est coalescé. C’est une observation, pas un benchmark.

Mauvaise idée

Ne cachez pas les réponses avec données personnelles « pour tout le monde » sous une clé `tasks`. La clé doit savoir **à qui** c’est et **quelle liste** : l’ID de l’utilisateur authentifié plus chaque argument formant le résultat (`done`, `page`, `size`, et les champs de tri ordonnés et directions), après application des défauts et limites. Par exemple : `tasks:user:42:done:all:page:0:size:20:sort:id,asc`. Ici `all` veut dire pas de filtre `done` ; c’est différent de `false`. Prenez l’utilisateur de l’authentification, pas d’un paramètre de requête arbitraire. Sinon un voisin sur la station lit votre liste intitulée « ne le dis à personne », ou la page deux devient page un. Un cache n’est pas où les permissions disparaissent soudain.

Cachez-le sur GitHub

Un commit comme `week17: redis cache ttl 30s`. Dans le README — deux scénarios : le mensonge sans chute et la vérité avec chute. Une capture de log est optionnelle. Les mots « j’ai vu périmé » sont requis.

### 9.2 Leçon 18. « Fais-le plus tard » : une file, pas un deuxième serveur

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Un e-mail « une tâche a été créée » ne doit pas renverser HTTP si le courrier est tombé. Imaginez : vous êtes de quart, quelqu’un demande « note la tâche et dis au sol ». Si vous appelez le sol d’abord et l’antenne se tait trois minutes, la personne au sas reste là et vous déteste. Juste : écrivez la tâche, répondez « reçu », et mettez le mot « dire à l’humain » dans un plateau. Le plateau est une file.

D’abord un événement Spring ou une `BlockingQueue` dans le même processus. Puis RabbitMQ — **un** scénario. Kafka n’est pas nécessaire aujourd’hui, combien de fois il apparaisse dans l’offre de rêve. Kafka est un journal dans la leçon suivante. Une file est un plateau. Ce sont des objets différents, même si les CV les écrivent par une virgule comme des frères.

#### 9.2.1 D’abord un plateau dans la cabine : `BlockingQueue`

Java a une file qui peut **attendre**. Pas tourner en `while (true)` et brûler CPU, mais dormir jusqu’à ce que quelqu’un mette un mot.

``` text
import java.util.concurrent.ArrayBlockingQueue;
import java.util.concurrent.BlockingQueue;

BlockingQueue<String> q = new ArrayBlockingQueue<>(16);
```

Capacité 16 — sur la station le plateau n’est pas en caoutchouc. Si vous mettez un 17e pendant que personne n’en a pris, `put` **s’arrête et attend**. Ce n’est pas un bug. C’est « ne perds pas les mots et ne gonfle pas la mémoire ».

Ralentissez

Deux personnages. Le producteur est l’officier de quart. Le consommateur est le coursier.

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

`take` sans mot — attend. `put` sans place — attend. `InterruptedException` est « on m’a demandé d’arrêter » ; nous remettons le drapeau et ne faisons pas semblant que rien n’est arrivé. Lancez-le dans `java-basics`, pas dans le serveur vivant. Regardez l’ordre des lignes : parfois « put » avant « took », parfois l’inverse — ce sont deux threads, pas une histoire de détective.

`offer` n’attend pas : pas tenu — `false`. `poll` n’attend pas : vide — `null`. Pour « fais-le plus tard » dans le même processus, vous voulez d’habitude `put`/`take` : mieux vaut rester debout que perdre « dire à l’humain ».

Pourquoi pas une `ArrayList` plus votre propre thread avec `sleep(100)` ? Parce que `sleep` est de la divination. `take` est un contrat. En entretien, « j’ai tourné sleep en boucle » sonne comme « j’ai réparé le sas au marteau ». Un marteau marche parfois. Puis l’écoutille tombe.

#### 9.2.2 Spring : un événement, pas un deuxième microservice

Dans un monolithe, un événement peut séparer le code : créer une tâche, publier un événement, et laisser un écouteur le journaliser après commit. Dans la version montrée, l’écouteur est synchrone : HTTP l’attend encore. C’est un premier pas vers les notifications, mais pas encore une file d’arrière-plan.

Un squelette grossier :

``` text
public record TaskCreatedEvent(long id, String title) {}
```

Dans une méthode de service public annotée `@Transactional`, après `save` mais avant de renvoyer, publiez par un `ApplicationEventPublisher publisher` injecté. La publication doit arriver dans cette transaction : sans transaction active, cet écouteur n’est pas invoqué par défaut.

``` text
publisher.publishEvent(new TaskCreatedEvent(saved.getId(), saved.getTitle()));
```

Écouteur :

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

`AFTER_COMMIT` — ne criez pas « créé » si la transaction a reculé. C’est un gestionnaire après commit dans le même processus, sans stockage ni garanties de livraison. Le travail d’arrière-plan demande un exécuteur configuré séparément / `@Async` ou une file ; survivre à un plantage demande aussi un stockage d’événement durable. Aujourd’hui, gardez une courte ligne de log.

Ne branchez pas de vrai courrier. Un log suffit. SMTP sur une station de manuel est une invitation à passer vendredi sur un mot de passe Gmail.

#### 9.2.3 Quand RabbitMQ déjà, et quand pas encore

RabbitMQ est un broker séparé : vous mettez un message, un autre processus le prend, même si votre serveur est mort et revenu. C’est déjà « un plateau dans la pièce voisine ». Ça a du sens quand :

- « dire à l’humain » doit survivre à un redémarrage JVM ;
- ou un autre service le fera (vous ne découpez **pas** ça aujourd’hui).

Un scénario : après create, vous mettez JSON sur la file `task-created`. Un `@RabbitListener` séparé écrit le même log. Image Docker `rabbitmq:3-management`. Si le broker ne se dresse pas en une soirée — retombez sur `BlockingQueue` / un événement Spring et écrivez-le honnêtement dans le README. L’honnêteté est plus jolie qu’une case à cocher de nouveau.

Mauvaise idée

Ne dressez pas un « microservice notifications » comme dépôt séparé pendant que le compose du monolithe ne se dresse pas. Découper un service est facile. Puis réparer « la tâche est dans la base mais l’e-mail est parti sur un rollback » ne l’est pas. Douleur de transactions entre deux bases que nous n’avons pas commandée.

#### 9.2.4 Lisp : une file comme liste au mauvais caractère

``` text
(defparameter *q* nil)

(defun enqueue (x)
  (setf *q* (append *q* (list x))))

(defun dequeue ()
  (let ((x (first *q*)))
    (setf *q* (rest *q*))
    x))
```

`append` marche toute la liste chaque fois. Pour une étude, c’est bien. Pour une station en bataille — comme porter des boulons un à un de la soute au nez, en partant de l’écoutille chaque fois. En Java pour une file — `ArrayDeque` ou `ArrayBlockingQueue`, n’inventez pas `append`.

`drain` — jusqu’à vide, imprimez :

``` text
(defun drain ()
  (loop while *q*
        do (format t "~a~%" (dequeue))))
```

Ce qui vient de se passer

Trois `(enqueue ...)`, puis `(drain)`. La file est vide. Un autre `(drain)` — silence. FIFO : qui était dans le plateau d’abord est lu d’abord. Ce n’est pas la priorité « l’antenne bat laver un hublot ». La priorité est une autre histoire, pas celle d’aujourd’hui.

Quête 18.L1 · Lisp

Une file de notifications. `drain` les imprime toutes. Comme un officier de quart qui a enfin atteint le tas de mots.

Quête 18.J1 · Java

Après create — un événement, l’écouteur écrit dans le log « tell ground … ». Un test d’écouteur est optionnel. Du code qui marche est requis.

Quête 18.J2 · Java

Une classe séparée dans `java-basics` : une `BlockingQueue` de 4 emplacements, le producteur met 8 mots, le consommateur les prend. Log : quand `put` a attendu, quand `take` a attendu. README — cinq lignes « ce qu’est une file bloquante ». Pas de Spring. À la main.

Sabotage du dimanche

Dessinez sur papier : requête HTTP → service → base → événement → plateau → « e-mail ». Où l’humain a-t-il déjà reçu 201 ? Si après la base — bien. Si après l’e-mail — l’antenne tient de nouveau le sas. Le papier coûte moins cher que Kafka.

### 9.3 Leçon 19. Kafka : un journal, pas un téléphone

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Kafka n’est pas « appeler le service voisin ». C’est un journal : un écrivain a ajouté à un topic, un lecteur rampe depuis un offset. Comme un journal de bord qu’on ne peut pas effacer à la gomme. Sur MODULE, on tient un tel journal au réacteur : le quart a écrit « pression 1.2 », le quart suivant lit **depuis un signet**, ils n’appellent pas le précédent pour demander « répète, je ne l’ai pas noté ».

Si Docker est déjà un ami : un broker, un topic `task-events`, un producteur depuis le service, un consommateur qui journalise. Si c’est dur — un plan honnête dans `docs/kafka.md` et **ne cassez pas** le monolithe. Kafka sur un CV seulement si **ce** code s’ouvre. Un mot sans dépôt est un sifflet sans air.

#### 9.3.1 Comment un journal n’est pas un téléphone (Kafka contre HTTP)

HTTP est un téléphone. Vous appelez, attendez une tonalité, entendez « 201 » ou « 500 », raccrochez. Si l’autre partie dort, vous pendez ou obtenez une erreur **maintenant**. Deux services par HTTP se connaissent par nom et par le contrat « j’attends une réponse ».

Kafka est un journal sur le bureau de quart.

- L’écrivain ne sait pas si quelqu’un lit. Ajouté une ligne — parti réparer l’antenne.
- Le lecteur vient quand il veut. Dormi une heure — il rattrapera. Le signet (offset) se souvient jusqu’où il a lu.
- Les lignes ne sont pas « réécrire ». D’habitude on ajoute. Le vieux reste. Ça énerve jusqu’à comprendre pourquoi : on peut rejouer la journée, déboguer « qui a mis quoi à 03:12 ».
- Si deux lecteurs ont des signets différents — les deux lisent la même chose, chacun à son rythme. Un téléphone ne peut pas ça sauf conférence de l’enfer.

Donc la phrase d’offre « intégration via Kafka » ne veut pas dire « au lieu de REST ». Souvent REST reste pour l’humain et pour « fais-le maintenant ». Le journal est pour « c’est arrivé, tu comprendras ». Tâche créée — HTTP 201 à l’humain. Dans le journal — événement `TaskCreated`, pour plus tard e-mail, recherche, analytique, qui que ce soit, **sans tenir le combiné**.

Ralentissez

Comparez à voix haute, même au chat :

1.  Un humain POST `/tasks`. Le service écrit dans Postgres. Réponse 201. C’est HTTP.
2.  Le même service met en plus JSON `{ "id": 7, "title": "airlock" }` sur le topic `task-events`. C’est un producteur. Il n’attend pas que l’e-mail parte.
3.  Un autre processus (ou thread) lit le topic depuis offset 0, puis 1, puis 2. C’est un consommateur. Il a planté — s’est dressé, a demandé au broker « je suis à 2 », lit la suite.
4.  Un appel HTTP direct à un « service courrier » échoué peut faire attendre ou échouer le POST de tâche ; l’application choisit le statut exact. Si le broker a accusé l’événement et le retient encore, le consommateur courrier peut rattraper plus tard. Mais l’écriture Postgres et l’envoi Kafka ne sont pas une opération atomique ici : un échec entre elles peut perdre la notification.

Si vous les confondez — retour au papier. Téléphone contre journal de bord. Pas « une autre file, seulement à la mode ».

Une file remet un mot à un travailleur. Lire Kafka ne supprime pas un enregistrement : l’offset bouge. Mais le papier n’est pas éternel : la rétention limite le temps ou la taille de stockage, et la compaction peut retirer les vieilles valeurs pour une clé. Un offset appartient à une partition ; les groupes de consommateurs indépendants gardent leurs propres signets. Notre vecteur ci-dessous modélise seulement ajouter/lire, sans ces règles de stockage.

#### 9.3.2 Un broker, un topic, pas de clusters dans la cuisine

Dans Docker pour l’étude, on prend souvent une image où Kafka n’a plus besoin d’un ZooKeeper séparé (les versions changent, lisez le README de l’image aujourd’hui, pas « comme l’article 2020 »). Un broker. Un topic `task-events`. Réplication « trois brokers, conscience de rack » n’est pas votre quart.

Un producteur depuis Spring (noms de classes encore, vérifiez la version) :

``` text
kafkaTemplate.send("task-events", String.valueOf(id), json);
```

`send` est asynchrone : revenir de l’appel ne confirme pas encore que le broker a stocké l’enregistrement. Vérifiez le résultat future ou callback et traitez l’échec. Ce fragment d’enseignement n’implémente pas une livraison sûre aux plantages.

Consommateur :

``` text
@KafkaListener(topics = "task-events")
public void on(String payload) {
    log.info("from the log: {}", payload);
}
```

Si ça se dresse — dans le README : comment `compose up`, comment voir une ligne dans le log après POST. Si ça ne se dresse pas en une soirée — **arrêtez**. Le monolithe n’est pas coupable. Écrivez `docs/kafka.md`.

#### 9.3.3 Un plan honnête si le broker vous a mangé

Dans `docs/kafka.md` avec vos mots, pas un collage Wikipédia :

- pourquoi un journal si vous avez déjà HTTP ;
- ce qu’est un topic, une partition (au moins : « un dossier du journal » et « plusieurs cahiers pour écrire en parallèle ») ;
- ce qu’est un offset ;
- en quoi un groupe de consommateurs diffère de « juste deux lecteurs » ;
- ce que vous n’avez **pas** dressé (un cluster, exactly-once, Schema Registry).

C’est plus fort en entretien que « j’ai suivi un cours ». Un cours ne s’ouvre pas sur GitHub. Votre fichier, si.

#### 9.3.4 Lisp : un minuscule Kafka dans le REPL

Un vecteur, ajouter seulement, lire depuis un index. Ne supprimez pas le vieux.

``` text
(defparameter *log* (make-array 0 :adjustable t :fill-pointer 0))

(defun produce (x)
  (vector-push-extend x *log*))

(defun consume (offset)
  (when (< offset (length *log*))
    (aref *log* offset)))
```

`produce` toujours à la fin. `consume` depuis zéro, depuis un, depuis sept — comme un signet. Pas de touche « supprimer événement 3 ». Vous voulez « ne pas lire » — déplacez l’offset.

Ce qui vient de se passer

`(produce 'airlock)` `(produce 'alarm)` `(consume 0)` → `AIRLOCK`. `(consume 1)` → `ALARM`. `(consume 2)` → `nil`. Le journal fait toujours longueur 2. Vous n’avez pas effacé l’air. Vous avez seulement regardé.

Nous ferons un journal. Le jeu peut attendre dimanche.

Quête 19.L1 · Lisp

Un vecteur-journal : ajouter seulement, lire depuis un index. Ne supprimez pas le vieux. Un minuscule Kafka dans le REPL. Nous ferons un journal.

Quête 19.J1 · Java

Soit un producteur/consommateur vivant, soit une page avec vos mots : pourquoi un journal, en quoi ce n’est pas HTTP. L’honnêteté compte plus qu’une case. La vérité a meilleure allure en entretien que « bon j’ai suivi un cours ».

Quête 19.J2 · texte

Dans `docs/kafka-vs-http.md`, un tableau de cinq lignes : l’action de l’humain, HTTP, le journal. Exemple : « le service courrier est tombé ». Ce que POST `/tasks` voit dans chaque monde. Pas de mur de jargon emprunté. Vos mots, comme un mécanicien de navire, pas comme une page d’atterrissage.

SICP · n’ouvrir que si ça démange

Un journal comme séquence est un parent du « flux d’événements » des chapitres sur les flux. Si soudain ça démange, pas au lieu de Docker. Après. La station doit d’abord partir dans une boîte.

### 9.4 Leçon 20. La boîte dans laquelle la station part

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Jusqu’ici la station vivait dans la cabine : IDEA, Postgres local, « marche sur ma machine ». Aujourd’hui elle doit partir chez une autre personne (ou chez vous sur un autre OS) avec une commande du README. La boîte est Docker. L’horaire des boîtes est Compose. Sous Windows, Docker Desktop est le même compose, les mêmes fichiers. YAML accepte LF et CRLF. Mais enregistrez un script `mvnw` lancé par Linux avec LF : CRLF peut casser ce lancement. Vérifiez aussi que personne n’a oublié `.dockerignore`.

La vérification : une autre personne fait `docker compose up` et marche les curls du README. Si c’est seulement « marche dans mon IDEA » — ce n’est pas encore une station, c’est une maquette dans la cabine.

#### 9.4.1 Dockerfile, ligne par ligne

Un fichier sans extension, nom `Dockerfile`, à la racine de `task-manager`. Les instructions définissent les étapes de build. `RUN` et `COPY` peuvent ajouter des couches de système de fichiers, tandis que `CMD`, par exemple, règle les métadonnées de lancement. Pas chaque ligne crée une nouvelle couche de système de fichiers. Les résultats d’étapes de build sont cachés : vous avez changé du code Java — vous n’avez pas à télécharger le JDK de nouveau si `FROM` et les dépendances au-dessus n’ont pas bougé. Donc **manifeste d’abord**, puis sources. Pas l’inverse.

Manuel, honnête, Java 21 :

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

Ralentissez

Lisez-le comme un journal de quart, pas comme un sort.

`FROM maven:3.9-eclipse-temurin-21 AS build` — une image avec Maven et JDK 21 : il faut l’outil de build et le compilateur. Nom d’étape `build`. Pas `latest`.

`WORKDIR /src` — « à partir d’ici chaque commande est depuis ce dossier ». Comme `cd`, seulement dans une couche.

`COPY pom.xml .` — description du projet d’abord, puis sources. Dans cette version simple, Maven tourne après `COPY src`, donc changer `.java` relance le build et la résolution de dépendances. Un `RUN mvn dependency:go-offline` séparé avant `COPY src` cacherait les dépendances séparément. Aujourd’hui l’essentiel : le jar est construit dans Linux, pas « j’ai apporté un jar d’un Mac ».

`RUN ... package` — construire le jar dans Linux. `skipTests` dans l’image est discutable : les tests doivent vivre en CI, pas forcément dans un build d’image. Si les tests touchent localhost-Postgres, l’image ne se construira simplement pas. Donc tests — dehors, dans GitHub Actions.

Le deuxième `FROM eclipse-temurin:21-jre` est une image **différente**, sans compilateur. En prod (et en prod de manuel), un JRE est plus léger. C’est multi-étapes : de la première étape nous prenons seulement le jar.

`COPY --from=build ... app.jar` — déplacer l’artefact. Pas les sources. Pas `.git`. Pas le `target/` hôte en gros.

`EXPOSE 8080` — une plaque « j’écoute sur 8080 ». Seul, il ne perce pas un trou vers l’hôte. `ports:` dans compose perce le trou.

`ENTRYPOINT ["java", "-jar", ...]` — **forme exec** (un tableau JSON). Pas `java -jar` comme chaîne par un shell, sauf si vous en avez besoin. Ainsi les signaux « stop » atteignent la JVM, pas `/bin/sh`.

À côté, `.dockerignore` :

``` text
.git
target
.idea
*.md
.env
.env.*
```

Sinon un demi-disque et vos secrets de `.env` voyagent dans le contexte, s’ils traînent à côté. Ne copiez pas `.env` dans l’image. Jamais. Même un mot de passe de manuel `postgres/postgres` vaut mieux nourri comme variable que cuit dedans.

Mac, Windows, WSL

Construire l’image : `docker build -t task-manager:dev .` dans le dossier du projet. Même sur Mac et dans WSL. Dans PowerShell aussi, si Docker Desktop tourne. L’étape de build montrée inclut déjà Maven. Si vous utilisez plutôt une image JDK simple et Maven Wrapper, copiez `mvnw` et `.mvn`, et donnez au script des fins de ligne LF et la permission d’exécution. Un JDK seul ne fournit pas `mvn`.

#### 9.4.2 Compose : trois locataires, un réseau, et le piège `localhost`

``` text
services:
  db:
    image: postgres:16
    environment:
      POSTGRES_DB: taskdb
      POSTGRES_USER: task
      POSTGRES_PASSWORD: ${TASK_DB_PASSWORD}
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
      SPRING_DATASOURCE_PASSWORD: ${TASK_DB_PASSWORD}
      SPRING_DATA_REDIS_HOST: redis
    ports:
      - "8080:8080"

volumes:
  pgdata:
```

Les noms de services `db`, `redis`, `app` sont DNS dans le réseau Compose. Le conteneur `app` frappe l’hôte **`db`**, pas `localhost`.

Ralentissez

Pourquoi tout le monde tombe dans une fosse.

Dans un conteneur, `localhost` est **lui-même**. L’application demande Postgres à `localhost:5432` — elle frappe sa propre poche vide. Il n’y a pas de Postgres là. Postgres est dans le conteneur voisin nommé `db`.

Depuis l’hôte (votre curl, votre IDEA), `localhost:5432` est le transfert `ports:`. Donc **depuis un Mac**, `psql -h localhost -U task -d taskdb` marche, et **depuis l’application dans Docker**, non.

Deux mondes, deux noms :

- Java dans IDEA sur l’hôte → `localhost`
- Java dans le conteneur `app` → `db` et `redis`

L’URL de base vient de l’environnement, pas cuite dedans. Un `application.yml` avec un défaut pour la cabine, dans compose — variables qui surchargent. Dans une image avec un `localhost` non marqué — un piège. Presque tout le monde tombe dedans. Vous connaissez maintenant le panneau « sol mouillé ».

`depends_on` sans healthcheck veut dire que le conteneur a démarré, pas que Postgres est prêt à accepter des connexions. `pg_isready` vérifie la disponibilité du serveur ; il ne valide pas le mot de passe d’application. Gardez le healthcheck, et testez séparément l’URL, le nom d’utilisateur et le mot de passe avec une vraie connexion d’application.

Mot de passe `task/task` acceptable seulement pour une base d’étude jetable. C’est pourquoi les ports de base et Redis sont liés à `127.0.0.1` : sans adresse, Docker publie normalement sur toutes les interfaces hôtes. Gardez aussi les vraies données hors du bac à sable. Un vrai mot de passe n’appartient pas à GitHub public, même dans un `docker-compose.override.yml` que vous avez « accidentellement » commité.

![Ici dépend d’où vous vous tenez. Dans cette configuration Compose, app atteint la base à db:5432. localhost pointe en retour dans le conteneur appelant.](assets/09-localhost.jpg)

Ici dépend d’où vous vous tenez.
Dans cette configuration Compose, app atteint la base à db:5432. localhost pointe en retour dans le conteneur appelant.

#### 9.4.3 CI : un robot qui se fiche de quel IDEA vous avez

Fichier `.github/workflows/ci.yml`. Pas « un jour ». À chaque push. Une coche verte sur GitHub est plus jolie que l’estime de soi.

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

Ralentissez

`name: ci` — comme signer le quart. L’onglet Actions montrera ce nom.

`on: push` — toute poussée dans le dépôt. `pull_request` — aussi sur une PR, pour voir l’erreur **avant** le merge. Vous pouvez rétrécir les branches plus tard. Pour l’instant laissez-le échouer toujours.

`jobs.build` — un job. Vous pouvez en avoir plusieurs, pas besoin.

`runs-on: ubuntu-latest` — la machine d’autrui, Linux. Donc « sur mon Mac » n’intéresse pas le robot. Les tests doivent être verts sans clics de souris.

`actions/checkout@v4` — chercher le code. Sans ça, le robot est assis dans une cabine vide.

`actions/setup-java@v4` + `temurin` + `21` — le même JDK que dans le livre. `cache: maven` — ne téléchargez pas la moitié d’Internet chaque fois.

`mvn -B test` — `-B` est batch : moins interactif, moins « appuyez Entrée ». Tests. Pas `package` sautant les tests. Si un test a besoin de Postgres, soit Testcontainers, soit H2 **seulement** dans `src/test`, et le README le dit. Mentir au robot « vert, mais je n’ai pas dressé la base » marche exactement jusqu’à la première personne qui croit la coche.

Ne mettez pas de secrets dans le YAML. Le robot n’a pas besoin de votre mot de passe vers la Terre. Si un jeton est un jour nécessaire — GitHub Secrets, pas une chaîne dans un fichier.

Mac, Windows, WSL

Premier push depuis Windows : utilisez UTF-8 et LF pour un `ci.yml` cohérent, bien que YAML accepte aussi CRLF. Si Actions signale un caractère bizarre, inspectez son emplacement exact, indentation et encodage ; un BOM au début de YAML n’est pas non plus intrinsèquement invalide. Gardez les scripts Linux comme `mvnw` en LF. Pas chaque build rouge est une guerre de systèmes d’exploitation.

#### 9.4.4 Une vérification que la station est partie

Utilisez un dossier frais et un projet Compose d’étude séparé sur un autre portable ou OS. Pour un redémarrage ordinaire, `docker compose down` puis `up` suffisent. Attention : `docker compose down -v` supprime aussi le volume `pgdata` et toutes les données de cette base. C’est une réinitialisation de bac à sable jetable, pas un redémarrage ordinaire.

``` text
docker compose up --build
```

Puis depuis l’hôte :

``` text
curl -s localhost:8080/health
```

Connexion, liste de tâches — comme dans le README. Si health est vivant et la base non — `localhost` dedans de nouveau. Si le port est pris — un vieux Postgres du mois 3 est déjà assis sur l’hôte. Éteignez le local ou changez le transfert en `5433:5432` et **écrivez ça dans le README**. Un port silencieux est un ennemi.

Quête 20.J1 · Java

Compose dresse la base et l’application. L’URL de base vient de l’environnement, pas un `localhost` cuit dans l’image sans note. Dans le réseau Docker, l’hôte de base s’appelle souvent `db`, pas `localhost`. Oui, c’est un piège. Presque tout le monde tombe dedans.

Quête 20.J2 · Java

`.github/workflows/ci.yml` — build et tests. Une coche verte sur GitHub est plus jolie que l’estime de soi.

Quête 20.J3 · texte

Dans le README une section « Pourquoi pas localhost » : cinq à sept phrases. Hôte contre conteneur. Noms `db` et `redis`. Où va curl depuis un Mac. Où va la JVM dans `app`. Si un camarade écrit encore `localhost` dans l’image après ça — c’est son quart, pas le vôtre.

Mauvaise idée

Ne découpez pas un « microservice notifications » pendant que le compose du monolithe ne se dresse pas. Si vous l’avez découpé — écrivez dans le README ce qui est devenu plus douloureux : données, transactions, débogage. La douleur est du matériel d’étude, pas de la honte.

Cachez-le sur GitHub

Commit `week20: compose postgres redis app`. Un tag si vous voulez. Le README commence par `docker compose up`, pas « ouvrez IDEA ». Sinon le tag est un mensonge.

Sabotage du dimanche

Cassez une ligne Dockerfile exprès (`FROM` un tag inexistant, ou une faute dans `ENTRYPOINT`). Lisez l’erreur à voix haute. Réparez-la. La peur « Docker est trop grand » passe quand l’erreur est devenue spécifique, pas cosmique.

Loi de la station

À la fin du mois, vous pouvez honnêtement souligner dans une offre : cache, une file **ou** un journal, une boîte. Souligner veut dire ouvrir un fichier. Ne soulignez pas un mot qui n’est pas dans `git log`.

## 10 Mois 6. Sortie dans l’espace ouvert, c’est-à-dire le marché

Presque pas de nouvelles technologies sacrées. Il y a un produit, et il y a des e-mails à des étrangers. Quarante minutes de Lisp restent : quand on vous rejettera (on le fera), les parenthèses écoutent encore, contrairement aux RH.

C’est un mois étrange. Vous savez déjà plus qu’il n’y paraît à 2 heures du matin. Le marché ne le sait pas jusqu’à ce que vous écriviez un README pour qu’un étranger comprenne, en une minute et demie, **quoi ouvrir**, et jusqu’à ce que vous envoyiez une lettre qui a de la vérité, pas « résistant au stress ». La station MODULE n’a rien à voir avec ça. Le calendrier et votre voix, si.

Loi de la station

La mesure du mois est les créneaux au calendrier et les lettres envoyées, pas un nouveau chapitre sur Kubernetes. Kubernetes peut attendre. Les RH n’attendront pas « encore un peu Kafka » : elles prendront simplement quelqu’un d’autre dont le README s’ouvre.

### 10.1 Leçon 21. README comme hublot, pas comme grenier

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

La personne de l’autre côté regarde une minute et demie. Parfois quarante secondes. Elle ne lit pas votre monologue intérieur sur « je le finirai plus tard ». Elle regarde le haut de l’écran. Si c’est vide, ou « task manager on spring boot » sans verbe, ou un mur d’emoji — elle ferme l’onglet. Comme un hublot barbouillé de l’intérieur : de l’extérieur, on dirait qu’il n’y a pas de station.

L’ordre qui marche :

1.  README `task-manager` : ce qu’il fait, un curl ou une capture, comment le lancer sur Mac **et** sous Windows/WSL, de quoi il est fait.
2.  Le dépôt n’a pas de `.env` avec secrets ni de dossier `target/`.
3.  Les commits ne sont pas `asdf`.
4.  Laissez `java-basics` vivre — c’est un chemin, pas une honte. La honte est faire semblant que Hello n’est jamais arrivé.

CV : une page. Stack, deux projets avec liens, comment vous joindre. Cours en bas ou pas du tout. Lisp — sous « aussi ».

#### 10.1.1 La boîte noire à traîner au soleil

Ouvrez votre README maintenant, avant éditions. Chronométrez une minute. Faites semblant d’être un camarade sous Windows, Docker Desktop installé hier, un autre IDEA. Qu’est-ce qui casse d’abord ?

D’habitude :

- pas de commande de lancement, juste « ouvrez le projet » ;
- Postgres est « vous savez, l’habituel » ;
- curl seulement pour GET, et connexion est silence ;
- Java 17 dans le texte, 21 dans le `pom`, ou l’inverse ;
- une capture de 2024, les endpoints ont bougé depuis.

Ce n’est pas de la honte. C’est un grenier. Tout le monde a un grenier. On essuie un hublot avec un chiffon, pas avec l’estime de soi.

#### 10.1.2 README d’exemple (volez la structure, pas la biographie)

Ci-dessous un texte **d’enseignement**. Mettez vos URLs, vos endpoints, votre mot de passe de base d’étude. Si vous avez JWT — montrez deux curls : inscription et « la liste avec votre jeton ». Si vous avez une session — montrez le cookie. N’écrivez pas « etc. ». « Etc. » en entretien veut dire « je n’ai pas vérifié ».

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

Une capture Postman ou curl est un plus, pas une exigence. L’exigence est qu’un camarade **sans vous en chat** voie health `UP`.

Mac, Windows, WSL

Deux colonnes de commandes dans le README sont de la survie. Mac et WSL : `./mvnw`, antislash dans curl multiligne. Windows cmd : `mvnw.cmd`, `^`. PowerShell est souvent plus simple en une ligne avec `curl.exe`. Ne promettez pas `localhost` partagé dans chaque mode WSL2 : avec NAT par défaut, WSL a besoin de l’IP hôte pour atteindre un serveur Windows ; le réseau miroir supporte `localhost`. Commencez par lancer le serveur et curl dans le même environnement.

#### 10.1.3 Un dépôt qui ne sent pas le dortoir

`.gitignore` doit exister : `target/`, `.idea/`, `.env`, `*.iml`, `.DS_Store`. Si `target/classes` est sur GitHub — un recruteur peut ne pas comprendre, mais un développeur en entretien comprendra et soupirera. Un soupir en entretien est une mauvaise monnaie.

Secrets : un `task/task` d’étude dans compose — bien, c’est un bac à sable. Un jeton e-mail, un mot de passe « comme production », une clé AWS que vous avez lâchée « une seconde » — pas bien. Même dans l’historique git. Si vous avez déjà poussé — tournez-la, ne faites pas semblant « personne n’a vu ». Les bots ont vu.

Commits : `week12: flyway tasks table` se lit. `fix`, `asdf`, `doesn't work` — le journal d’un quart ivre. Ne réécrivez pas tout l’historique pour la beauté. À partir de lundi prochain, écrivez-les correctement.

Laissez `java-basics` et `lisp-experiments` rester publics. C’est le chemin depuis Hello. Une personne qui cache le premier programme cache souvent le deuxième. Vous ne cachez pas.

#### 10.1.4 Un CV sur une page, pas un roman

Nom, ville (ou « remote »), e-mail, GitHub, téléphone si vous êtes prêt à entendre des numéros inconnus.

Puis **pas** « objectif : grandir dans une équipe amicale ». L’objectif est déjà clair : un emploi. Puis la stack en une ligne : Java 21, Spring, PostgreSQL, Docker, Git.

Deux projets :

- task-manager — ce qu’il fait, un lien, un détail (« JWT, cache Redis, compose »).
- un deuxième, si vous en avez un : boutique, android-calc, même une liste console. Mieux un petit vivant que « microservices prévus ».

Expérience : école, un petit boulot, « j’ai écrit ceci et cela ». Ne mentez pas sur les dates. Cours — en bas, une ligne, ou pas du tout. Lisp : « pour moi, Common Lisp, études d’étude » — sous « aussi », pas dans l’en-tête au lieu de Java.

Quête 21.J1 · Java

Réécrivez le README pour qu’un camarade dresse le projet sans vous en chat. Mac et Windows. Si « bon c’est évident » surgit — ce n’est pas évident.

Quête 21.J2 · texte

Huit à douze lignes sur task-manager : pourquoi, ce que vous avez construit, ce que vous avez utilisé, un lien. Pas de « communicatif, résistant au stress ».

Quête 21.J3 · texte

Un CV sur une page. Photographiez-le ou PDF. Lisez-le à voix haute en quarante secondes. Si en quarante secondes on ne comprend pas **en quoi vous êtes utile** — coupez les adjectifs, pas la stack.

Cachez-le sur GitHub

Vérifiez avec les yeux, pas « git status est vert » : ouvert GitHub en incognito, README, pas de `target/`, il y a compose, il y a une coche CI. Incognito — pour ne pas confondre « je suis connecté et je sais tout » avec « un étranger ».

### 10.2 Leçon 22. Répétition dans la cabine

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Trois morceaux de quinze–vingt minutes. Pas « quand j’en aurai envie ». L’envie n’arrivera pas à l’entretien. Une personne avec un portable arrivera, et la question « parlez-moi du projet ».

1.  Java et SQL (joindre des tables, un index, une transaction, en quoi 401 n’est pas 403).
2.  « Parlez-moi de task-manager » sans écran, trois minutes, puis « et si la base meurt ».
3.  Un problème de vingt minutes à voix haute. Le silence en entretien se lit comme « je suis mort ».

Enregistrez votre voix. S’écouter est embarrassant. L’embarras coûte moins qu’un refus où vous n’avez jamais compris **où** vous avez dérivé.

#### 10.2.1 Un mauvais pitch, trois minutes (ne faites pas ça)

« Bon c’est comme un gestionnaire de tâches sur Spring. Bon Boot le dresse un peu lui-même, et Java, et une base Postgres. J’ai ajouté des endpoints. Et Redis, parce que Redis est dans les offres. Je voulais aussi Kafka mais pas eu le temps. Bref, CRUD régulier. Et il y a des tests, un peu. »

Ce que l’autre côté entend :

- vous n’êtes pas l’auteur, vous êtes un témoin de Spring ;
- Redis « parce qu’offres » — un drapeau rouge ;
- Kafka, qui n’est pas là, a pris du temps d’histoire à ce qui **est** là ;
- « CRUD régulier » — vous vous êtes rétréci, même si vous avez JWT et les tâches des autres ne fuient pas.

Spring ne racontera **pas** l’entretien tout seul. Vous, si.

#### 10.2.2 Un bon pitch, les mêmes trois minutes (volez le cadre)

« J’ai construit un service de tâches personnelles — REST, Java 21, Spring Boot, PostgreSQL.

Le problème est un problème d’étude, mais réel : une liste à faire qui survit à un redémarrage, et on ne peut pas lire les éléments des autres. Donc une tâche a un propriétaire : l’id utilisateur depuis la connexion, pas depuis un paramètre d’URL.

Les pièces mobiles : inscription et connexion, JWT, CRUD, pagination. Migrations Flyway — le schéma est dans git, pas “dans ma tête”. Sur les lectures de liste, il y a Redis pour 30 secondes ; la clé inclut l’utilisateur, les filtres, la page et le tri, et après qu’une écriture commit je invalide les variantes touchées ; sans la chute, le cache glitche, j’ai cassé ça exprès et écrit dans le README.

Les notifications utilisent un événement après commit de transaction et un court gestionnaire synchrone qui journalise “dire à l’humain”. Je n’ai pas encore construit de file d’arrière-plan. Je n’ai pas mis Kafka en production : je comprends un journal contre HTTP, et le dépôt a soit un minuscule broker soit des notes, ce qui est honnête.

Si la base est indisponible, les requêtes qui en ont besoin peuvent renvoyer 5xx. Les hits de cache peuvent encore servir de vieilles données jusqu’à expiration du TTL ; ce n’est pas une récupération de base, seulement un délai limité. Compose dresse l’application, Postgres et Redis ; le README a curl depuis Mac et depuis Windows.

Testcontainers lance déjà les vérifications de base du mois 3 sans “la base sur mon bureau”. Ensuite j’élargirais les tests de rollback et séparerais les notifications plus proprement. »

Utilisez seulement les affirmations de ce cadre que votre dépôt peut démontrer. Si les tests du mois 3 sont inachevés, dites-le explicitement. Chronométrez. Si c’est plus de quatre minutes — coupez. Si c’est moins d’une minute et demie et il n’y a pas une seule décision **à vous** — ajoutez pas des technologies, mais « pourquoi ».

Ralentissez

Un cadre sur papier, quatre blocs, une phrase chacun, puis faites-les grandir :

1.  Ce que c’est, pour qui.
2.  Une règle dont vous êtes fier (vos propres tâches, une transaction, chute du cache).
3.  Ce que ce n’**est pas** (pas microservices, pas Kafka en production).
4.  Comment le dresser et ce qui casse si Postgres tombe.

Pas d’écran. Les mains sont permises. Un portable, non. En entretien on peut ne pas vous donner d’écran à toucher — on peut vous donner « racontez ». L’histoire doit tenir seule.

#### 10.2.3 Un morceau Java et SQL, pour ne pas marmonner

Dites de courtes vérités. Pas un cours.

- **Joindre des tables :** `tasks.user_id` pointe `users.id`. JOIN est « les mettre côte à côte ». Sans JOIN vous obtenez soit un id brut soit N+1, que vous avez déjà senti au mois 3.
- **Index :** une antisèche pour « où sont les tâches de cet utilisateur ». Écrit un peu plus lentement, trouve plus vite. Sur trois lignes Postgres peut sauter l’index — vous avez déjà écrit ça dans le README aussi.
- **Transaction :** plusieurs écritures comme un geste. Tombé — rien ne s’est passé. `@Transactional` sur une méthode de service publique, pas sur `private`, pas « sur chaque contrôleur au cas où ».
- **401 et 403 :** 401 est « je ne sais pas qui vous êtes » (pas de jeton / expiré). 403 est « je sais qui, vous ne pouvez pas entrer ici ». Les confondre est comme confondre « le sas est verrouillé parce que vous n’avez pas donné de nom » et « vous avez donné un nom, mais vous ne pouvez pas aller dans le réacteur ».
- **equals et hashCode :** `==` est la même boîte. Pour une clé de map — le contenu. Un `record` vous donne déjà les deux.

Si vous ne vous souvenez pas — dites « je ne peux pas le formuler exactement maintenant, voici comment je l’ai fait en code » et décrivez votre fichier. « Je ne sais pas » plus une carte bat un conte sur MVCC par le milieu.

#### 10.2.4 Lisp : un minuscule `eval`, la raison pour laquelle les parenthèses sont à l’horaire

Pas tout le langage. Une soirée de joie. Pouvoir évaluer `(+ 1 2)` et `(- 5 3)` et l’imbrication. Ce n’est pas « écrire SBCL ». C’est comprendre que les parenthèses sont un arbre, et un arbre peut se marcher.

Ralentissez

Une forme est soit un nombre, soit une liste dont la tête est une opération et la queue des arguments. Les arguments sont aussi des formes : c’est pourquoi l’imbrication marche.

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

`(ev 3)` — un nombre, le renvoyer tel quel. `(ev '(+ 1 2))` — pas un nombre, tête `+`, queue `(1 2)`, passer chaque queue par `ev` (ce sont des nombres), additionner. `(ev '(+ 1 (- 5 3)))` — l’intérieur `(- 5 3)` devient `2`, puis `(+ 1 2)`.

Cassez-le : `(ev '(+ 1 foo))`. Erreur. Réparez soit en n’acceptant pas les symboles, soit en apprenant à `foo` à être une variable — c’est déjà la soirée suivante, ne soyez pas gourmand.

Vous voulez un peu plus de langage — ajoutez `*` avec le même `cond`. Vous voulez moins unaire `(- 3)` — souvenez-vous que `apply #'-` en Common Lisp peut déjà. Ne traînez pas `lambda` et `defun` dans `ev` la même soirée : vous obtiendrez un manuel de compilateurs, et demain vous avez une lettre. Un dé à coudre. Pas une station dans une station.

Dessinez l’arbre sur papier. Sans papier, la moitié des gens décide qu’`eval` est de la magie REPL. Ce n’est pas de la magie. C’est `first`/`rest` et la foi qu’un morceau plus petit s’évalue.

Ce qui vient de se passer

`(ev '(+ 1 2))` → `3`. `(ev '(- 5 3))` → `2`. `(ev '(+ 1 (- 5 3)))` → `3`. Vous venez d’écrire un langage de la taille d’un dé à coudre. Le dé compte plus que « j’ai lu sur les compilateurs ». En entretien vous pouvez sourire : « j’ai évalué des parenthèses pour moi ». Quelqu’un sourira en retour. C’est assez.

Quête 22.J1 · pratique

Enregistrez un exposé sur le projet. Écoutez. Si toutes les cinq secondes c’est « bon Spring fait ça lui-même » — racontez jusqu’à ce que **vous** apparaissiez.

Quête 22.L1 · Lisp

Un minuscule `eval` : `(+ 1 2)`, `(- 5 3)`, imbrication. Pas tout le langage. Une soirée de joie. C’est le jeu pour lequel Lisp est à l’horaire.

Quête 22.J2 · texte

Sur une page : un mauvais pitch (le vôtre, honnêtement, comment vous parlez maintenant) et un bon (du cadre de ce chapitre). N’inventez pas de technologies qui ne sont pas dans le dépôt. S’il n’y a pas Kafka, laissez-le dehors : décrivez le gestionnaire d’événement après commit et dites « je n’ai pas encore construit de file d’arrière-plan ».

Sabotage du dimanche

Appelez un humain vivant quinze minutes. Laissez-le demander « et si la base meurt » et « en quoi 401 n’est pas 403 ». Un humain vivant est pire qu’un chat : un chat ne grimace pas. Grimacer est utile.

### 10.3 Leçon 23. Lettres dans l’inconnu

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Cinq à dix candidatures par semaine. Pas cinquante par copier-coller. Pas une « quand la lettre sera parfaite ». Les lettres de motivation parlent de **votre** serveur, pas « j’apprends vite ». Une offre avec Kafka et kube : vous pouvez écrire si vous êtes prêt à dire la vérité : « je ne l’ai pas mis en production, voici un monolithe et voici une file ». Un mensonge brûle à la deuxième question. Parfois à la première.

Les RH ne lisent pas une âme. Les RH lisent s’il y a Java, s’il y a un lien, si la lettre crie « PRÊT POUR LES DÉFIS !!! » Puis la lettre atteint une personne qui **peut** ouvrir GitHub. Elle a besoin d’un crochet, pas d’un roman.

#### 10.3.1 Lettre d’exemple (courte, avec une vérité)

Objet : Java / junior, task-manager — candidature pour « Backend Java, équipe X »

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

Ce qui marche ici : le nom de l’entreprise, **un** détail de l’offre que vous avez vraiment (Postgres, REST), un détail que vous n’avez pas — honnête tout de suite. Un lien. Comment vous joindre.

Ce qui ne marche pas : « Je suis un individu orienté objectifs. » « Je considérerai un stage et junior et middle. » « Kafka, Kubernetes, AWS, Grafana » comme liste, si de ceux-là vous n’avez que le mot Grafana dans un titre de cours.

#### 10.3.2 Une mauvaise lettre (pour avoir à quoi comparer)

``` text
Hello!!! My name is Alex.
I really want to work at your company, I learn fast,
I'm stress-resistant, communicative, ready for challenges.
I've studied Java, Spring, Kafka, Docker, k8s, React.
Please find my résumé attached.
```

Trois points d’exclamation — un capteur de panique. Un mur de stack — un capteur de mensonge : React à côté de k8s sans lien veut dire « j’ai lu des mots ». Pas de nom d’entreprise. Pas de GitHub. Pas **une** phrase sur ce que vous avez **construit**. Vous pouvez ne pas envoyer une telle lettre : ça épargne le temps d’autrui et votre propre embarras.

Le deuxième mauvais genre — une feuille de trois écrans : enfance, cours, « j’aimais les maths à l’école ». La personne de l’autre côté n’embauche pas une école. Elle embauche si le lien s’ouvre et si vous mentez sur Kafka.

#### 10.3.3 Réponses honnêtes à dire à voix haute

En entretien (et en lettre, si on demande), une courte vérité bat un long conte. Voici des brouillons. Dites-les avec vos mots, ne les mémorisez pas comme un serment.

**« Quelle est votre expérience Kafka ? »**

« Je ne l’ai pas mis en production. J’ai dressé un broker d’étude / j’ai lu le modèle journal : topic, offset, en quoi ce n’est pas HTTP. Dans le projet, les événements passent par un événement Spring après commit. Si vous avez Kafka — il me faudra du temps pour apprendre **votre** cluster et vos conventions, pas Wikipédia. »

Si le broker est vraiment dans votre compose et les messages apparaissent dans le log — dites ça. Ne vous sous-vendez pas. Ne vous sous-vendez pas **et** ne dites pas « bon en gros production ».

**« Pourquoi Redis ? »**

« La liste de tâches est lue souvent, écrite moins. Je l’ai cachée 30 secondes, avec utilisateur, filtres, pagination et tri dans la clé. Après qu’une écriture commit, j’invalide les variantes de liste touchées. J’ai cassé la chute exprès — vu du périmé. Je n’ai pas attrapé une ruée avec trois utilisateurs, mais je sais qu’un TTL court plus une foule de GET simultanés frappera la base. »

**« Microservices ? »**

« Un processus, une base. Je n’ai pas découpé les notifications : sinon l’e-mail part sur un rollback. Quand un geste composé survit à une transaction — alors on parle. »

**« Pourquoi Lisp sur le CV ? »**

« Quarante minutes par jour pour ne pas m’ennuyer et voir les listes. Je ne candidate pas comme Lisper. Je peux montrer un minuscule eval. Si ce n’est pas intéressant — bien, faisons Java. »

**« Où vous voyez-vous dans cinq ans ? »**

Pas « CTO de votre entreprise ». « J’écris un backend que je n’ai pas honte de réparer la nuit, et je comprends ce que je fais. » Ennuyeux. Ennuyeux bat la science-fiction.

**« Des questions pour nous ? »**

Oui. « À quoi ressemble le premier mois d’un junior ? » « Qui relit ? » « Sur quoi est prod, et aurai-je accès aux logs ? » La question « avez-vous Kafka ? » a du sens si vous êtes prêt pour la réponse. La question « combien payez-vous » — mieux plus tard, quand on l’amène, ou très calmement si c’est déjà la deuxième conversation.

**« Parlez-moi de HashMap »**

« Une clé, un seau, en moyenne on obtient vite. Deux objets de même sens doivent être égaux via equals et avoir le même hashCode, ou la map les mettra sur des étagères différentes. Une clé mutable est douleur : on la met, on change un champ, on ne la retrouve pas. Pour les ids j’utilise un record. »

**« Qu’est-ce qu’une transaction ? »**

« Plusieurs écritures en base comme un geste. Soit toutes, soit aucune. Dans Spring — `@Transactional` sur une méthode de service. Si je crée un projet et une tâche, et le titre est vide — je veux le projet parti aussi. C’est dans mon code du mois 3, je peux l’ouvrir. »

Si vous ne pouvez pas l’ouvrir — ne le citez pas. Dites l’idée. Un lien vers un fichier qui n’est pas là brûle plus vite qu’un mensonge Kafka.

#### 10.3.4 Où envoyer pour ne pas crier dans le vide

Sites d’emploi, chats telegram de stages, gens du cours, lettres **chaudes** (« tu disais qu’ils embauchaient »). Cinq à dix froides par semaine. Si vous avez envoyé cinquante copies en une nuit — vous n’êtes pas un héros, vous êtes spam. Le spam se marque.

Une offre « trois ans d’expérience, Kafka, k8s, highload » — vous pouvez envoyer une lettre honnête si le reste (Java, SQL) correspond. Vous ne pouvez pas passer dix heures à boulonner Kafka pour cette seule offre. Le calendrier compte plus que leur stack de rêve.

Un stage non payé : décidez vous-même, ne le hérosifiez pas par honte. Trois mois « pour l’expérience » sans mentor et sans code dans git coûtent souvent plus cher que dix lettres de plus. S’il y a un mentor, il y a du code, Java est vivant — peut-être. Si c’est « faire du café et regarder Jira » — non, même si c’est écrit Kafka sur la porte.

Quête 23.J1 · texte

Un modèle de lettre : nom d’entreprise + un détail de l’offre que vous avez **vraiment**. Pas « prêt pour les défis ».

Quête 23.J2 · pratique

À voix haute, sur enregistreur : la réponse Kafka (pas mis / voici ce que j’ai mis), Redis, microservices. Trois minutes pour les trois. Écoutez. Si ça sonne comme des excuses d’être vivant — réécrivez le ton. Vérité sans hérisson dans la voix.

Mauvaise idée

Ne collez pas le README d’autrui et les curls d’autrui dans la lettre. Au deuxième entretien on vous demandera « ouvrez votre dépôt et changez ceci ». Le dépôt d’autrui ne s’ouvrira pas avec vos mains.

### 10.4 Leçon 24. Après un échec — le même jour, pas un mois de honte plus tard

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

On vous rejettera. Parfois par silence, pire que des mots. Parfois « nous avons décidé d’avancer avec un autre candidat ». Parfois sur une question HashMap où vous avez commencé un conte. Ce n’est pas une sentence sur la station. C’est un capteur.

Une liste de questions où vous avez dérivé. D’habitude SQL, `HashMap`, transactions, codes HTTP. Fermez le trou localement. Pas « relire tout le manuel depuis la leçon 0 ». On répare la station par capteur aussi, on ne reconstruit pas depuis la quille à chaque quart.

Le même jour, pendant que la mémoire est chaude :

1.  Ce qu’on a demandé (littéralement, même de travers).
2.  Ce que vous avez répondu (honnêtement, « j’ai marmonné »).
3.  Quelle réponse n’aurait pas été embarrassante — cinq à huit phrases.
4.  Un lien vers votre fichier si le sujet est dans votre code. Sinon — une petite étude dans `java-basics`, pas un nouveau framework.

La carte vit dans un dossier `interview-log/` ou un cahier papier. Le papier n’a pas honte. Vous n’avez pas à pousser sur GitHub si dedans c’est écrit « j’étais bête ». Vous pouvez pousser sans le bête : juste la question et une réponse soigneuse. Comme un journal de station.

#### 10.4.1 Trous typiques et comment ne pas les traiter

Dérivé sur JOIN — n’achetez pas un cours « SQL en 48 heures ». Écrivez trois requêtes sur **vos** tables : tâches d’un utilisateur, tâches avec nom du propriétaire, compte de tâches par personne. À voix haute.

Dérivé sur « et si deux requêtes à la fois » — retour au compteur et `@Transactional`, pas à un livre entier sur la JMM.

Dérivé sur « parlez du projet » — c’est la leçon 22, pas Kafka. Kafka n’a rien à voir, même si vous aimeriez vous cacher dans un nouveau sujet.

Le silence après dix lettres est aussi un capteur. Vérifiez : y a-t-il un lien, compose se dresse-t-il, le README se plaint-il sous Windows. Parfois le marché est simplement lent. Parfois le hublot est sale. La saleté se répare. Un marché lent — plus de lettres, pas « j’attendrai dans la honte ».

#### 10.4.2 Carte d’exemple (vous pouvez presque copier la forme)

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

Trois de ces feuilles en un mois — plus « je suis toujours bête », c’est une carte de trous. Une carte se répare. La bêtise éternelle, non.

Quête 24.J1 · Java

Une carte pour un trou : la question, une réponse de cinq à huit phrases, un lien vers votre fichier s’il y en a un. C’est votre nouveau journal de station.

Quête 24.J2 · texte

Trois cartes d’avance, avant le premier échec : 401 contre 403 ; pourquoi un index ; ce que fait une transaction à la création d’un projet avec une tâche. Écrivez comme vous parlez, pas comme Wikipédia. Alors, quand ça surgira en entretien, ce ne sera pas « j’aurais dû préparer », ce sera « j’ai déjà dit ça à voix haute ».

Loi de la station

Interdit après un refus : supprimer le dépôt, se taire un mois, commencer une « réécriture complète en microservices ». Permis : une carte, une étude, la lettre suivante cette semaine.

### 10.5 Leçon 25. Code à la main, pas de bouton magique

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

Quarante-cinq minutes, un problème facile, la bibliothèque standard, même dans Bloc-notes. Sous Windows — Notepad++ ou IDEA sans autocomplétion, si vous avez le nerf. À voix haute : quel est l’invariant, quel est un exemple, à quelle vitesse.

Un tableau blanc (ou Miro, ou une feuille A4) n’est pas un lieu pour montrer que vous avez mémorisé les streams. C’est un lieu pour montrer que vous **pensez** : un exemple, un bord, complexité « je marcherai la liste / je mettrai dans une map ».

Trois d’étude, méchants au chronomètre :

- anagrammes : mêmes lettres, ordre différent ;
- fusionner deux tableaux déjà triés en un tableau trié ;
- e-mails uniques (comme le problème dit : points, plus — lisez l’énoncé, ne devinez pas Gmail).

Ralentissez

Avant que le chronomètre ticte, répétez le rituel :

1.  Redites le problème avec vos mots. Si vous ne l’avez pas redit — déjà un échec, vous avez résolu le mauvais problème.
2.  Exemple : `"ab"`, `"ba"` — oui ; `"ab"`, `"abc"` — non.
3.  Bord : chaîne vide, un caractère, casse différente — demandez, ou choisissez et dites-le à voix haute.
4.  Idée : trier les caractères ou un tableau de fréquences. Complexité.
5.  Codez. Ne vous taisez pas. « Je mettrai les fréquences dans une HashMap » — on entend que vous êtes vivant.
6.  Marchez l’exemple au doigt. Trouvez le trou vous-même, avant l’intervieweur.

Si vous êtes coincé cinq minutes — dites « je vois deux chemins, je prends le plus simple, celui-ci ». Le silence se lit « je suis mort ». Un bug dans le code se lit « une personne avec qui on peut réparer ».

Sur Java 21 vous pouvez utiliser un `record`, des tableaux `char[]`. Vous n’avez pas besoin de `Stream` pour Stream. Sur tableau blanc, un stream est souvent de travers et impossible à lancer.

Une version Lisp des anagrammes est le même geste, parenthèses différentes. En entretien c’est une blague à la fin, pas l’acte principal. L’acte principal est Java, pour lequel on embauche.

#### 10.5.1 Anagrammes au doigt, pendant que le chronomètre n’est pas encore méchant

Le problème : deux chaînes faites des mêmes lettres.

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

À voix haute : « longueur différente — non tout de suite. Sinon je trie les caractères et compare les tableaux. » Exemple : `listen` / `silent` — oui. Complexité : tri, pas « je marcherai toutes les permutations ». Les permutations sont un chemin vers l’héroïsme et mourir sur `abcd`.

Deuxième chemin — fréquences dans `HashMap<Character,Integer>` : plus sur la première chaîne, moins sur la deuxième, tous zéros. Sur tableau blanc, le tri est plus court. En entretien dites les deux, prenez-en un, écrivez-en un. Deux chemins inachevés sont pires qu’un qui marche.

Fusionner des tableaux : deux indices `i` et `j`, un troisième tableau, le plus petit — mettre celui-là, avancer. Écrivez la queue. Ne `sort`ez pas tout après `concat` : on vérifie si vous pouvez utiliser le fait que c’est **déjà** trié.

Mac, Windows, WSL

Pratiquez dans la disposition où vous entrerez. Si l’entretien est sous Windows dans leur bureau et vous avez vécu sur Mac — une soirée dans Bloc-notes ne vous tuera pas. Parenthèses et points-virgules sont les mêmes. Les boutons sont différents. Mieux jurer à la maison que dans une pièce avec un marqueur.

Quête 25.J1 · Java

Trois au chronomètre : anagrammes ; fusionner deux tableaux triés ; e-mails uniques. Le chronomètre est méchant. C’est le point.

Quête 25.L1 · Lisp

Les mêmes anagrammes en Lisp. Alors en entretien vous pouvez dire : « je l’ai aussi fait avec des parenthèses ». Quelqu’un sourira. C’est assez.

### 10.6 Leçon 26. Marcher, pas « encore un peu Kafka »

Pratique quotidienne : Lisp  40 min · Java  120 min. Ce sujet et ses exercices s’étendent sur une semaine.

La mesure du mois est les créneaux de calendrier, pas un nouveau chapitre. Lisp quarante minutes. Dimanche — une promenade. Sérieusement, une promenade.

« Marcher » veut dire : une candidature est partie, un créneau est au calendrier, vous avez dormi, le README s’ouvre, le pitch a été dit à voix haute au moins deux fois. Ça ne veut pas dire : vous avez appris un broker de plus la nuit avant l’appel. Un broker de nuit en entretien sent la peur. La peur s’entend.

#### 10.6.1 À quoi ressemble une semaine quand on est déjà sur le marché

Lundi : deux candidatures du modèle, offres différentes, dans chaque lettre une vérité de **leur** texte.

Mardi : une carte du dernier refus ou une question de pratique. Quarante-cinq minutes de tableau blanc.

Mercredi : un créneau, si on vous en a donné un. Sinon — deux lettres de plus. Pas « attendre le destin ».

Jeudi : Lisp, un petit bug dans task-manager que vous vous êtes promis après le pitch (« une vérification rollback avec Testcontainers », « une erreur 401 plus claire »). Un bug, pas un refactor d’univers.

Vendredi : finissez ce qui est cassé. N’ouvrez pas de nouveaux manuels. Surtout sur Kubernetes.

Samedi : le projet comme projet, pas comme sacrifice à l’entretien.

Dimanche : jambes, air, station MODULE sans portable. Un cerveau sans air ment que « un chapitre de plus vous sauvera ». Non.

#### 10.6.2 Le jour même de l’entretien

Portable chargé. IDE ouvert sur le projet, si on vous demande « montrez ». Zoom/Meet vérifié hier, pas cinq minutes avant. Écouteurs. Un verre d’eau. Vous connaissez le README par cœur — pas parce que mémorisé, parce que vous l’avez écrit.

Trois minutes de retard — écrivez. Le silence est pire que trois minutes.

On vous a demandé quelque chose que vous ne savez pas : « je ne le sais pas en production, voici comment je le comprends, voici où mon modèle ment ». Puis vous pouvez demander « comment c’est chez vous ». Une conversation. Pas un examen d’expulsion, même si ça y ressemble.

Après l’appel — une carte le même jour. Même si ça semble « tout s’est bien passé ». Bien doit aussi être répétable.

#### 10.6.3 Un appel, un bureau, un tableau blanc dans la pièce d’autrui

Zoom : caméra à hauteur d’yeux, pas dans les narines. Un fond calme. Mettez le téléphone en Ne pas déranger ; si c’est votre hotspot de secours, gardez les données mobiles activées et testez la connexion d’avance. Le lien Meet ouvert dix minutes tôt, pas dix secondes : une mise à jour de navigateur aime coïncider avec votre entrée.

Bureau : passeport, s’il y a un badge. Un cahier. Votre propre stylo. Eau. Écouteurs inutiles si on vous emmène en salle de réunion. Portable — si on a dit « apportez-le », et un chargeur pour **leurs** prises. En Russie les prises sont d’habitude les mêmes ; en coworking parfois non.

Sur le tableau blanc écrivez grand. Une minuscule écriture dans un coin est « j’ai honte de mon code ». En haut, le problème avec vos mots. À gauche, un exemple. À droite, code. Effacez pas de panique, de « ce morceau ment, en voici un nouveau ». Demander une minute pour penser — normal. Demander un indice après sept minutes de lutte honnête — aussi normal. Demander un indice après trente secondes de silence — trop tôt.

Si on partage un écran et vous demande d’ouvrir IDEA : éteignez l’autocomplétion si vous avez le nerf, ou laissez-la et n’acceptez **pas** la première bêtise que l’IDE suggère. L’intervieweur voit quand vous tapez Tab sans regarder.

#### 10.6.4 Quand le livre est fini

Vous avez fini le livre quand :

- sur GitHub on voit le chemin de Hello à un serveur avec base ;
- vous réparez votre monolithe sans théâtre ;
- vous dites honnêtement ce que vous n’avez pas fait.

Une offre n’est pas un bouton à la fin d’un chapitre. C’est une probabilité. Un plan l’augmente. Il ne promet pas de date. Personne n’avait promis que la station MODULE ne tomberait pas non plus — et elle est toujours là. D’une façon ou d’une autre.

La soirée avant un créneau : pas Kafka. README à voix haute. Un curl. Le pitch une fois sur enregistreur. Dormir. Si vous ne pouvez pas dormir — un bout de papier avec les quatre blocs du pitch sous l’oreiller, pas un article Habr « comment Raft marche ». Raft peut attendre mardi après un refus. Ou après une offre. Ça lui est égal.

Si les lettres se taisent — ce n’est pas forcément encore six mois de Kafka. Plus loin dans le livre il y a une petite trappe de secours : Android, une calculatrice, Studio depuis developer.android.com. Même Java. Écran différent.

Quête 26.J1 · pratique

Un calendrier pour deux semaines : créneaux de candidatures (dates), un créneau « répéter le pitch », un créneau « trois problèmes au chronomètre ». Accrochez-le au mur ou mettez-le dans un calendrier que vous **voyez**. Un plan invisible est un rêve, pas un quart.

Quête 26.L1 · Lisp

Quarante minutes le jour où on vous a rejeté. N’importe quelle étude de station, même `ev`, même un capteur d’oxygène. Les parenthèses ne savent rien des RH. C’est le point des quarante minutes.

Cachez-le sur GitHub

Sur le profil GitHub : épinglez `task-manager`. Bio du profil — une ligne, pas une citation sur la passion du code. Le lien dans le CV s’ouvre. Vérifiez depuis un téléphone.

Un profil sans dépôt épinglé est un grenier. La personne de l’autre côté ne chassera pas `task-manager` dans une liste de vingt forks de tutoriels d’autrui. Épinglez-le. Désépinglez le fork `spring-petclinic` si vous ne l’avez pas réparé. Un fork sans commits n’est pas un projet.

Vérifiez les liens depuis un téléphone : GitHub, PDF du CV, e-mail dans le profil. Un recruteur est souvent dans le métro, pas devant un grand moniteur. Si le README sur écran étroit est un mur — coupez. Si l’e-mail a une faute — les lettres « sont parties dans l’espace », et la station n’y est pour rien.

Et là-dessus le livre comme manuel se termine. Ensuite — pièces d’autrui, questions d’autrui, vos fichiers. La station MODULE ne va nulle part. Les parenthèses non plus. Allez.

Si vous avez peur — c’est normal. C’est effrayant de réparer un réacteur au mois un, c’est effrayant d’appuyer Envoyer. Appuyez quand même. Une lettre qui n’est pas partie ne s’ouvre pas. Une station qui n’a pas été allumée ne bipe pas de capteurs — et ce n’est pas du calme, c’est le silence d’un couloir vide.

Thé. Envoyer. Une carte. Parenthèses.

Mauvaise idée

Ne disparaissez pas dans « je réécrirai tout en Kotlin + Kafka + k8s en août ». Août finira, il n’y aura pas de lettres, le monolithe sera mort sur une branche `rewrite`. Le marché prend ce qui est vivant. Vivant est ce qui se dresse aujourd’hui.

## 11 S’ils ne vous prennent pas pour backend

Parfois le marché backend regarde un junior comme un sas regarde un météore : poliment, mais il ne s’ouvre pas. Kafka dans l’offre, « un an d’expérience », silence après dix lettres. Ça ne veut pas dire que vous avez jeté six mois. Java n’est allé nulle part. La porte est simplement différente : une **poche**. Un téléphone dans la main est le même ordinateur, seulement sans salle serveur et avec un bouton Retour.

Les applications Android s’écrivent en Kotlin depuis un moment, mais Java y est vivant, et Studio le mange. Vous connaissez déjà les classes, `if`, et « pourquoi c’est souligné comme erreur ». C’est assez pour construire une calculatrice et ne pas mourir. Si ça va bien — vous attraperez Kotlin en quelques semaines : c’est de la même famille que Java, juste moins d’eau.

Vous n’avez pas à mettre Lisp sur un téléphone. Les quarante minutes de parenthèses peuvent rester. La station MODULE se fiche de quel écran vous réparez les capteurs.

Ce n’est pas « lâcher backend ». C’est une trappe de secours. Une calculatrice en une soirée coûte moins que trois mois de plus de « j’ajusterai Kafka et alors on me prendra sûrement ». Les gens ont besoin de téléphones chaque jour. De serveurs aussi, mais les RH serveur sont plus difficiles.

### 11.1 Où prendre Studio (et pourquoi la première soirée est douleur)

Le site : [developer.android.com/studio](https://developer.android.com/studio) — officiel, pour Mac, Windows et Linux. Ne téléchargez pas « android studio cracked » de la page quatorze de recherche. Ce n’est pas une économie, c’est une aventure avec un virus. La station est déjà au ruban adhésif ; elle n’a pas besoin d’un virus.

Ça prend longtemps à installer : Studio lui-même, le SDK Android, un émulateur, des images système. L’espace disque est des gigaoctets, pas « encore un VS Code ». Vingt gigaoctets est une facture normale, pas un bug. Si le disque en a cent et quatre-vingt-dix-huit sont utilisés — soit nettoyez, soit un téléphone USB sans émulateur. Un émulateur sur disque plein meurt timidement, avec des erreurs android-30 qui ne parlent pas d’android-30.

Mac, Windows, WSL

Sur Mac, Studio est natif ; Apple Silicon (M1/M2/M3) veut une image émulateur **arm**, pas un vieux x86 « parce que le guide 2019 le disait ». Studio suggère d’habitude lui-même. Si vous avez téléchargé x86 sur une puce M — ce sera lent par traduction, ou pas du tout. Ne hérosifiez pas.

Sous Windows c’est une fenêtre **native**, pas WSL : l’émulateur a besoin de Hyper-V ou de son propre moteur, et dans Ubuntu-dans-Windows il boude souvent. WSL lance votre Spring magnifiquement. Un émulateur de téléphone — non, ne confondez pas les portes.

Linux : possible, mais pilotes GPU et KVM sont un quart séparé. Si Linux est « pour l’avoir » et le portable principal est Windows — mettez Studio sous Windows. Une douleur vaut mieux que deux.

Premier lancement : un assistant, une connexion Google est optionnelle pour une calculatrice (vous pouvez la sauter). Puis SDK Manager téléchargera un autre morceau d’Internet. Thé. Pas deux thés et « j’ai probablement cassé » — c’est ainsi qu’une barre de progression Android respire.

New Project → **Empty Views Activity** (pas Compose, ne paniquez pas au mot Jetpack encore). Langage : **Java**. SDK minimum — ce que Studio suggère, pas le plus ancien et pas le plus nouveau « pixels du futur seulement ». Un nom de package comme `com.example.calc` — vous le remplacerez plus tard si `example` embarrasse. Pour l’étude, `example` n’embarrasse pas.

Le projet s’indexe des minutes la première fois. La bande Gradle en bas se tortille. Un `R` rouge dans les deux premières minutes est souvent « pas encore réveillé », pas « vous êtes un idiot ». Build → Make Project. Attendez. Si après Make `R.id` est encore rouge — Build → Clean Project, puis Make de nouveau. Parfois Studio ne s’est simplement pas réveillé. Comme un capteur sur MODULE.

#### 11.1.1 Émulateur contre câble : deux façons de voir un bouton

Émulateur : Device Manager → Create → un Pixel sans écran 16K et sans ailes pliantes. Image système — une stable fraîche, avec Google APIs, pas « Android Canary de Mars ». Premier démarrage — thé. Parfois deux. Un démarrage froid d’émulateur sur portable faible est un petit péché d’industrie, pas le vôtre.

Si le portable est faible, le ventilateur hurle, l’émulateur dessine un diaporama — **ne hérosifiez pas**. Activez le débogage USB sur votre propre téléphone et lancez sur matériel :

1.  Paramètres → À propos du téléphone → sept tapes sur Numéro de build. « Vous êtes maintenant développeur » apparaît. Oui, sept. Ce n’est pas une blague 2012, c’est encore comme ça.
2.  Options développeur → Débogage USB.
3.  Un câble qui **déplace un fichier**, pas « charge seulement » d’un tiroir.
4.  Autorisez le débogage sur l’écran du téléphone quand il demande. La case « toujours depuis cet ordinateur » — au goût.
5.  En haut de Studio, l’appareil doit changer de nom de l’émulateur au modèle du téléphone.

Pas embarrassant. Sur une vraie station on regarde aussi d’abord le capteur dans le couloir, on ne construit pas un simulateur de couloir.

Mauvaise idée

Un téléphone de travail est un monde séparé : profils d’entreprise, « non ». Pour l’étude, votre propre appareil va bien. Ne mettez pas debug sur le téléphone de grand-mère « une minute ». Grand-mère ne s’est pas inscrite à cette quête.

Si Studio ne voit pas le téléphone : autre câble, autre port, sous Windows — le pilote du fabricant, mode Transfert de fichiers / PTP, pas Charge seulement. C’est la douleur la plus terne du chapitre. La douleur terne se traite en essayant des choses, pas par un nouveau manuel.

#### 11.1.2 Licences, un hyperviseur, et Gradle qui « télécharge encore »

Le premier build peut passer une demi-heure à télécharger Internet dans `~/.gradle`. Il n’est pas coincé si la barre bouge. Si elle n’a pas bougé en dix minutes — regardez le réseau, un proxy d’entreprise, un VPN qui coupe dl.google.com. Sous Windows, l’antivirus passe parfois longtemps à scanner les jars du cache Gradle. Vérifiez d’abord ses logs et les conseils officiels pour une installation Studio de confiance. Ne désactivez pas la protection ni excluez tout le cache « au cas où » ; sur ordinateur de travail, dépannez avec l’administrateur.

Licences SDK : Studio demande d’habitude Accept. Si le log dit `You have not accepted the license agreements` — SDK Manager, cases, Accept. En ligne de commande vous rencontrerez un jour `sdkmanager --licenses`. Aujourd’hui un bouton GUI suffit.

Un émulateur sous Windows sans virtualisation est un diaporama ou un refus. Dans BIOS/UEFI on active VT-x / AMD-V. Sur portable maison c’est parfois « je ne sais pas ce qu’est BIOS ». Les docs Microsoft sur Hyper-V et WSL2 sont déjà sur la machine si vous avez installé Docker Desktop : la virtualisation est souvent déjà activée. Si Docker est vivant et l’émulateur non — ce n’est pas forcément BIOS ; vérifiez si Hyper-V a tout mangé, et quelle image vous avez téléchargée.

Sur Mac « l’émulateur ne démarre pas » se répare souvent par : télécharger l’image système, Cold Boot Now dans Device Manager, ne pas paniquer au premier `Waiting for target device`. Cold boot est comme redémarrer la station, pas comme « tout supprimer ».

#### 11.1.3 Erreurs qui ne veulent pas dire « vous êtes un idiot »

`SDK location not found` — Studio ne sait pas où est le SDK. File → Settings → Appearance & Behavior → System Settings → Android SDK (sur Mac c’est Android Studio → Settings). Le chemin doit exister. Si vous avez déménagé sur un nouveau disque — le chemin est vieux, Studio se plaint. Pointez-le vers le nouveau, ne réinstallez pas tout de zéro.

`Failed to install the following Android SDK packages` — réseau, licence, ou disque fini. Téléchargez par SDK Manager. Ne téléchargez pas un zip « sdk-tools » de la page quatorze.

`INSTALL_FAILED_INSUFFICIENT_STORAGE` sur l’émulateur — vous pouvez créer un nouvel AVD plus grand. Wipe Data dans Device Manager réinitialise l’émulateur existant : ses applications installées et leurs données seront supprimées. Sauvegardez ce qu’il faut d’abord. Téléphone : nettoyez le cache, c’est la vie quotidienne, pas Java.

`Duplicate class` / conflit Gradle — vous avez ajouté une bibliothèque que Studio tire déjà. Pour une calculatrice vous avez à peine besoin de bibliothèques. Si vous avez erré dans Firebase « cinq minutes » — le voilà. Jetez-le jusqu’à ce que la calculatrice compte.

Un `R` rouge après renommage d’un id en XML — Make Project. Le nom en XML et `R.id.name` doivent correspondre lettre pour lettre. `plus` et `Plus` sont différents. Android ne pardonne pas la casse, comme les classes Java, seulement plus méchant, parce que l’erreur ne surgit pas tout de suite.

Invalidate Caches est le dernier bouton, pas le premier. D’abord Make, Clean, « lancez-vous le bon module ». Invalidate est comme redémarrer toute la station : ça aide quand plus rien n’a de sens, et parfois ça n’aide pas.

Aussi : vous lancez la mauvaise Run Configuration — la flèche verte est sur une bibliothèque, pas sur `app`. À gauche choisissez `app`. Ou l’appareil est « No devices » : l’émulateur n’a pas attendu, le téléphone est tombé. Ce n’est pas Java. C’est une fiche dans la mauvaise prise.

### 11.2 Une calculatrice bricolée

Deux nombres, plus et moins, puis multiplier et diviser, la réponse à l’écran. Pas une banque et pas Telegram. Mais vous verrez : un bouton → votre code Java → chiffres. Comme `Scanner` en console, seulement au doigt.

Dans `activity_main.xml` (l’onglet Code, pas seulement Preview) :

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

`LinearLayout` — boîtes en colonne. `orientation="vertical"` — comme une liste dans un couloir. `EditText` — un champ qu’on touche. `inputType` demande un clavier numérique avec signes et décimales, pas tout un roman. Le séparateur décimal du clavier dépend de sa langue et de ses réglages. `TextView` — montre seulement, on n’y tape pas au doigt.

L’onglet Preview a tort moins souvent qu’avant, mais Code est la source de vérité. Si Preview est joli et le téléphone n’a pas de bouton — vous regardiez le mauvais XML.

`dp` veut dire pixels indépendants de la densité, pour qu’un bouton ne soit pas microscopique sur un téléphone et énorme sur un autre. `sp` veut dire pixels indépendants de l’échelle : unités de taille de texte qui tiennent compte de la densité d’écran et du réglage de taille de police de l’utilisateur. Ne réglez pas la taille de texte en `dp` sans raison : une personne à mauvaise vue a droit à de grandes lettres. `match_parent` — prendre largeur/hauteur du parent. `wrap_content` — selon contenu. Si tout est `wrap_content` en colonne — les champs vont bien. Si un `ListView` est aussi `wrap`, il peut rétrécir et vous déciderez que la liste « ne marche pas ».

Dans `MainActivity.java` — le même Java, seulement l’entrée n’est pas `Scanner`, ce sont des champs à l’écran :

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

Remplacez le package `com.example.calc` par celui que Studio a choisi lui-même. Flèche verte. Si `R.id` est rouge — Clean ; parfois Studio ne s’est simplement pas réveillé.

#### 11.2.1 Champ vide, lettres, et division par zéro — ce n’est pas « plus tard »

Entrée vide : une personne a ouvert l’application et touché immédiatement `+`. Sans vérification, `parseDouble("")` lance `NumberFormatException`, l’activité meurt, Android dessine « l’application s’est arrêtée ». Ce n’est pas ainsi qu’on répare un capteur d’oxygène sur la station : on ne souffle pas le compartiment parce que quelqu’un a oublié un chiffre.

Dans le code ci-dessus, vide → `0`. C’est un geste d’enseignement, comme en console « zéro s’ils se taisent ». Vous pouvez faire autrement : écrire « entrez deux nombres » dans `out` et ne pas calculer. Choisissez-en un et tenez-vous-y. L’essentiel est **ne pas planter**.

`NumberFormatException` : `inputType` n’est pas un rideau de fer. Des choses bizarres fuient encore parfois du clavier, et du collage encore plus. `parseDouble` a le droit d’être offensé. Attrapez-le. `NaN` dans la réponse bat un plantage ; encore mieux — le mot « non » à l’écran. `Double.NaN` dans `+` infecte la somme, l’utilisateur verra `NaN`. Vous pouvez vérifier `Double.isNaN` et écrire « pas un nombre ». Faites ça quand la calculatrice additionne déjà.

Dans cet exercice, `Double.parseDouble` attend un point décimal : entrez `1.5`, pas `1,5`. Il ne traduit pas une virgule décimale locale, même si le clavier en offre une. Une application localisée a besoin d’une analyse de nombres consciente de la locale ; c’est une étape séparée.

Division par zéro avec `double` ne lance pas d’exception : un nombre fini non nul divisé par zéro donne `Infinity` ou `-Infinity`, tandis que `0.0 / 0.0` donne `NaN`. La vérification `y == 0` ci-dessus arrête les deux cas. L’utilisateur est mieux avec « impossible » qu’un résultat inexpliqué. Nous n’utilisons pas la division entière : les champs sont décimaux.

Ralentissez

Au doigt, pas aux yeux.

1.  Entrez `2` et `3`, tapez `+`. Doit être `5.0` ou `5`.
2.  Effacez les deux champs, tapez `+`. Ne doit pas planter. Soit `0.0`, soit votre message.
3.  Entrez `8` et `0`, tapez `÷`. « impossible », pas un plantage, pas `Infinity`.
4.  Multipliez `1.5` et `2`. Si vous avez `2` — vous avez coupé la fraction en `int` quelque part. Retour à `double`.

Quête A.J1 · Java

Les boutons `×` et `÷` sont vivants. Division par zéro — le texte « impossible », l’application est vivante. Une capture dans le README du dépôt `android-calc`.

Quête A.J2 · Java

Un champ vide ne tue pas l’activité. Attrapez `NumberFormatException`. Écrivez dans `out` que l’entrée est mauvaise, ou traitez soigneusement vide comme zéro — mais alors **écrivez dans le README** quelle règle. Un « vide est zéro » caché sans mots est un piège pour le vous futur.

Vous pouvez être explicite, sans NaN :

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

Dans l’écouteur : si `null` — `out.setText("enter numbers")` et `return`. Vide et « asdf » se comportent également honnêtement. Zéro comme « l’humain se tait » ment parfois : `2+` vide est devenu `2+0`. Pour une calculatrice de station, montrez une erreur et revenez de l’écouteur plutôt qu’inventer un nombre ou planter l’application.

### 11.3 Cycle de vie : pourquoi une activité n’est pas « juste main »

En console il y avait `main`. Vous l’appeliez — il vit jusqu’à finir. Sur téléphone, l’écran vit plus longtemps et est plus difficile : la personne a minimisé, quelqu’un a appelé, elle a tourné le téléphone, le système manque de mémoire. Une activité n’est pas un processus éternel. C’est un quart avec un journal « je suis à l’écran maintenant / je n’y suis pas ».

Grossièrement, pas de thèse :

- `onCreate` — né. Ici `setContentView`, ici vous trouvez les boutons. Pour chaque nouvelle instance, y compris quand l’écran est recréé.
- `onStart` — ils **peuvent** me voir maintenant.
- `onResume` — je suis au premier plan, on me touche.
- `onPause` — l’activité quitte l’état Resumed, par exemple quand une autre activité prend le relais ; une partie de l’écran peut encore être visible. Ne calculez pas de grosses sommes ici, ici c’est « pause ».
- `onStop` — je ne suis pas visible (on est allé à un autre écran, on a appuyé Home).
- `onDestroy` — l’instance d’activité finit ou est recréée, par exemple à la rotation. Si le système tue tout le processus pour récupérer la mémoire, ce callback n’est pas garanti.

La rotation d’écran par défaut **tue** souvent l’activité et la crée de nouveau. Donc un champ gardé dans une variable ordinaire peut oublier le chiffre. Pour une calculatrice de cinq minutes c’est tolérable. Pour une liste de tâches — déjà insultant. Plus tard il y aura `ViewModel` et « l’état survit à la rotation ». Aujourd’hui il suffit de connaître le nom de l’ennui : « j’ai tourné le téléphone et le compteur s’est réinitialisé — ce n’est pas de la magie : on a créé une nouvelle Activity et appelé `onCreate` ».

Ralentissez

Mettez un log dans chaque méthode :

``` text
Log.d("CALC", "onCreate");
```

Le même dans `onStart`, `onResume`, `onPause`, `onStop`. Logcat en bas de Studio, filtre `CALC`. Appuyez Home. Revenez. Tournez le téléphone. Lisez la bande. Ce n’est pas un rituel pour le rituel : vous verrez que Home n’égale pas « le processus est mort », et rotation égale souvent « l’activité est morte, une nouvelle est née ».

Si Logcat est vide : onglet Logcat à droite, l’appareil est le même que la flèche verte, niveau Debug, pas Error. Le package de l’application dans le filtre s’il y a trop de logs : l’émulateur est bavard, comme les capteurs de MODULE à pleine lune. `Log.d` n’est pas visible au niveau Error — vous regardez la mauvaise étagère.

Officiellement et sans nos blagues : le [guide du cycle de vie](https://developer.android.com/guide/components/activities/activity-lifecycle) dans les docs Android.

Rotation et mort d’une activité ne sont pas le seul piège. Le système peut tuer le processus quand vous êtes en arrière-plan longtemps, puis vous ramener à `onCreate` avec `savedInstanceState`. Le système restaure normalement lui-même le texte des vues `EditText` avec ids uniques. Mettez votre propre état transitoire, comme le résultat calculé, dans un `Bundle` dans `onSaveInstanceState` et lisez-le dans `onCreate` si `savedInstanceState != null`. Ce n’est pas un substitut à sauver les données importantes sur disque. C’est déjà « l’état survit au quart ». Pas exigé la première soirée. Exigé de savoir qu’une variable de classe n’est pas un coffre.

Quête A.J3 · Java

Logs sur `onCreate` / `onStart` / `onResume` / `onPause` / `onStop`. README : ce qui s’imprime si vous appuyez Home et revenez, et quoi — si vous tournez le téléphone. Avec vos mots, cinq phrases. Pas un collage du guide.

### 11.4 Une liste de tâches sur le téléphone — une esquisse, pas un troisième manuel

La calculatrice compte. Vous avez déjà écrit une liste à faire en console et par HTTP. Sur téléphone c’est le même `ArrayList<String>`, seulement la liste est **dessinée**. Ne traînez pas Firebase, cartes et « comme Instagram » tout de suite. D’abord une liste qui **montre**.

Une esquisse pour une ou deux soirées, pas pour l’architecture Google :

1.  Un nouvel écran ou le même : un `EditText` « titre », un bouton « ajouter », un `ListView` ou `RecyclerView`. La première fois, `ListView` + `ArrayAdapter` est plus simple. `RecyclerView` est plus correct et plus méchant. Si `ListView` a marché — vous avez déjà gagné. Puis `RecyclerView`.
2.  En mémoire, `ArrayList<String> tasks`. Ajoutez un élément, appelez `adapter.notifyDataSetChanged()`. Minimiser simplement garde normalement la liste. Recréation d’activité ou mort du processus perd cet état sauf si vous le sauvez.
3.  Vous voulez l’immortalité — `SharedPreferences` (un petit tas clé-valeur) ou un fichier, comme `tasks.txt`. SQLite / Room — quand la liste est vivante et vous êtes fâché contre le fichier. Pas la première soirée.
4.  Plus tard vous pouvez taper un élément et le marquer fait. Plus tard — parler à **votre** `task-manager` par HTTP. C’est déjà « le téléphone comme client de votre serveur ». Joli pour un portfolio. D’abord laissez la liste vivre sans réseau : dans le métro, le serveur MODULE ne répond pas.

XML pour l’esquisse (ne copiez pas les ids aveuglément s’ils sont déjà pris) :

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

`layout_weight` dans un `LinearLayout` vertical est « prendre le reste de l’écran ». Sans lui la liste rétrécit parfois en bande et vous pensez qu’Android est cassé. La mise en page est écrasée, pas Android.

En Java — une esquisse, pas du code sacré :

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

N’ajoutez pas une tâche vide. Vous avez déjà posé cette règle dans le service serveur. Même ici : le quart ne prend pas un mot vide. Ici nous utilisons `trim()` et `TextUtils.join` : une méthode disponible dans le JDK de l’ordinateur ne garantit pas qu’elle existe sur Android plus vieux. `String.strip()` exige API 33 et `String.join()` API 26 sauf désucrage adapté configuré.

Vous voulez que la liste survive au bouton Back — une esquisse sur `SharedPreferences` :

``` text
prefs.edit().putString("tasks", android.text.TextUtils.join("\n", tasks)).apply();
```

Lisez au démarrage : `getString`, `split`, dans la liste. Ce n’est pas une base. C’est `tasks.txt` dans une poche. Pour dix éléments ça suffit. Pour mille — Room, quand vous vivrez jusque-là. N’écrivez pas votre propre SQL « parce qu’en backend c’est Postgres » : sur téléphone la vie quotidienne est différente, le disque différent, « le processus a été tué » différent.

Réseau vers votre `task-manager` : sur l’émulateur `localhost` est **l’émulateur lui-même**, pas votre Mac ni Docker. On écrit souvent `10.0.2.2` comme « la machine hôte de l’émulateur ». Sur un vrai téléphone sur le même Wi‑Fi — l’IP LAN de l’ordinateur, et le serveur doit écouter plus que `localhost`. C’est le même piège que `db` contre `localhost` dans Compose, seulement en poche. Tant que la liste n’a pas de réseau — vous ne vous devez pas encore ce piège. Quand vous irez là — un README, pas « bon c’est local ».

HTTP en clair : Android par défaut n’aime pas `http://` sans TLS. Un serveur d’étude à `http://10.0.2.2:8080` peut obtenir `Cleartext HTTP traffic not permitted`. Pour l’étude, `usesCleartextTraffic` ou une network-security-config — oui, avec une note dans le README « local seulement ». Vous ne prenez pas ça en prod. Comme le mot de passe d’étude `task/task` : bien à la maison, pas vers la Terre.

Quête A.J4 · Java

Une esquisse de liste : un champ, un bouton, un `ListView`, trois tâches au doigt. Une capture. N’a pas à survivre à rotation et disque. Dans le README, honnêtement : « mémoire seulement pour l’instant ». L’honnêteté est de nouveau plus jolie qu’une case « presque comme Todoist ».

Cachez-le sur GitHub

Dépôt `android-calc`. README : comment l’ouvrir dans Android Studio, quelle API, une capture. C’est aussi un portfolio — « je n’ai pas seulement touché JSON dans Postman ». Si vous êtes arrivé à la liste — soit un deuxième dépôt `android-tasks`, soit un dossier dans le même. Ne mélangez pas calculatrice et liste en un chaos sans mots sauf si vous devez.

Mauvaise idée

Ne traînez pas Firebase, cartes et « comme Instagram » tout de suite. D’abord une calculatrice qui **compte**. Puis une liste de tâches sur le téléphone — vous l’avez déjà écrite en console.

### 11.5 Manifest, chaînes, et une deuxième porte

`AndroidManifest.xml` est le passeport de l’application. Sans lui le système ne sait pas comment s’appelle l’activité et laquelle démarrer. Studio l’écrit lui-même. Vous y entrez quand :

- vous ajoutez une **deuxième** activité — il faut la déclarer, ou « activity not found » ;
- il vous faut Internet : `<uses-permission android:name="android.permission.INTERNET" />` ;
- vous voulez que l’icône et le nom sur l’écran d’accueil ne soient pas `com.example.calc`.

Ne codez pas en dur le nom d’écran d’accueil comme chaîne dans le manifest. Mettez-le dans `res/values/strings.xml` :

``` text
<resources>
    <string name="app_name">MODULE calculator</string>
    <string name="hint_a">first number</string>
</resources>
```

Sur le XML d’écran : `android:hint="@string/hint_a"`. Pourquoi : demain une traduction, après-demain une grande police, et vous ne rampez pas chaque mise en page. Pour l’étude, deux chaînes sont déjà un geste adulte. Pour Instagram — exigé. Nous ne sommes pas Instagram. Deux chaînes valent quand même le coup.

Une deuxième activité est un deuxième quart. New → Activity → Empty Views Activity, nom `AboutActivity`. Studio l’écrit d’habitude lui-même dans le manifest. Le saut :

``` text
startActivity(new Intent(this, AboutActivity.class));
```

`Intent` est un mot : « ouvre cette classe ». Vous pouvez mettre des données extra :

``` text
Intent i = new Intent(this, AboutActivity.class);
i.putExtra("last", out.getText().toString());
startActivity(i);
```

De l’autre côté : `getIntent().getStringExtra("last")`. Ce sont des paramètres de lancement d’écran, pas HTTP ou une base. N’utilisez pas un Intent comme stockage pour une liste de tâches changeante. Utilisez l’état d’instance sauvé ou un ViewModel pour l’état d’écran, et un fichier ou une base pour le stockage durable.

Ralentissez

Un bouton « à propos de la station » sur la calculatrice. Deuxième écran : deux phrases et le dernier nombre calculé. Back — la flèche système, vous ne la programmez pas la première soirée. Si le nombre sur le deuxième écran est vide — vous avez oublié `putExtra` ou fauté la clé. Les clés sont des chaînes, Java ne les vérifiera pas. Une faute `last` / `Last` est un classique, comme `R.id.plus` et `Plus`.

Quête A.J5 · Java

Une deuxième activité, Intent, `putExtra` avec la dernière réponse de la calculatrice. Une capture des deux écrans. Si le Back système ne revient pas à la calculatrice — vous avez probablement erré dans un launchMode bizarre du manifest. Remettez comme Studio l’avait réglé.

### 11.6 Gradle : pourquoi la flèche verte pense parfois une demi-heure

Un projet Android n’est pas un `javac Hello.java`. C’est Gradle : un script qui télécharge le SDK, les dépendances, les ressources, colle un APK. Deux fichiers que vous touchez :

- `build.gradle.kts` (ou `.gradle`) du **module** `app` — `minSdk`, `targetSdk`, dépendances ;
- parfois celui racine — dépôts d’où télécharger.

`minSdk` est le plus vieux Android que vous accepterez. Plus il est bas, plus de téléphones de grand-mère, plus de « cette API n’est pas là ». Pour l’étude, laissez ce que Studio a suggéré. Ne réglez pas 14 « pour couvrir tout le monde » : vous ne les couvrirez pas, mais `HttpURLConnection` sera soudain de 2009.

Les dépendances pour une calculatrice sont presque inutiles. `implementation(...)` apparaît quand vous allez dans le réseau ou Room. Chaque ligne est une promesse de télécharger Internet et un jour attraper un conflit de versions. Une calculatrice vide avec vingt bibliothèques est une station sans murs mais avec un catalogue de pièces de rechange.

Le premier build télécharge le monde. Le deuxième est plus rapide. `Build → Clean` — quand Studio perd la tête, pas chaque fois « au cas où ». Clean chaque fois est comme reconstruire le réacteur avant chaque vérification de capteur.

Mac, Windows, WSL

Le cache Gradle vit dans le dossier maison : `~/.gradle` sur Mac et dans WSL, `C:\Users\<you>\.gradle` sous Windows natif. Android Studio est une fenêtre Windows native, pas WSL : ne cherchez pas le cache dans Ubuntu, il n’y est pas. Le disque fini — le plus souvent c’est `.gradle` qui a gonflé, plus les émulateurs dans `Android/Sdk`.

### 11.7 Mémoire de rotation et SharedPreferences sans mysticisme

Avec les réglages habituels, la rotation recrée souvent l’activité. Les champs ordinaires de la nouvelle instance commencent frais ; un `ArrayList` non sauvé dans un champ `MainActivity` est perdu. Donc une liste « trois tâches au doigt » vide après rotation n’est pas un bug Android, c’est vous stockant la vie quotidienne dans une créature que le système a le droit de tuer.

Un coffre minimal pour un écran. `a` et `b` sont les champs `MainActivity` de l’exemple antérieur, initialisés après `setContentView` ; les variables locales de `onCreate` ne sont pas accessibles ici. Un `EditText` avec id unique a normalement son texte déjà sauvé par le système. Ci-dessous un usage d’enseignement explicite de `Bundle` ; vous pouvez sauver le résultat calculé de la même façon pour démontrer votre propre état.

``` text
@Override
protected void onSaveInstanceState(Bundle outState) {
    super.onSaveInstanceState(outState);
    outState.putString("a", a.getText().toString());
    outState.putString("b", b.getText().toString());
}
```

Dans `onCreate`, après `setContentView` et assignation de `a` et `b` par `findViewById` :

``` text
if (savedInstanceState != null) {
    a.setText(savedInstanceState.getString("a", ""));
    b.setText(savedInstanceState.getString("b", ""));
}
```

Un `Bundle` est un sac clé-valeur que le système **peut** rendre à la recréation. Pas une base. Pas un fichier. Rotation et « pas assez de mémoire en arrière-plan » — oui. Vous avez réinstallé l’application — non.

Pour survivre à la fermeture — `SharedPreferences` :

``` text
SharedPreferences prefs = getSharedPreferences("station", MODE_PRIVATE);
prefs.edit().putString("tasks", android.text.TextUtils.join("\n", tasks)).apply();
```

Lisez : `getString("tasks", "")`, `split`, dans la liste. `apply()` planifie l’écriture disque de façon asynchrone ; ce n’est pas une promesse que de fréquentes grosses écritures ne peuvent jamais retarder l’UI. `commit()` attend le disque, rarement nécessaire pour l’étude. Ne mettez pas de mots de passe là « comme dans Spring Security ». C’est un mot sur le frigo, pas un coffre.

ViewModel est une poche qui survit à la rotation mais pas à la mort du processus. Pour une liste de soirée vous pouvez le sauter. Pour un entretien Android-junior le mot est utile à connaître : « l’état d’écran est dans le ViewModel, le disque dans le repository, l’activité dessine seulement ». Vous avez déjà entendu ça comme contrôleur / service. Même geste, trappe différente.

Quête A.J6 · Java

Calculatrice : deux champs survivent à la rotation par un `Bundle`. README : ce qui se passe si vous retirez la tâche de l’application de Recents et la rouvrez (les champs ne sont **pas** exigés de survivre — c’est honnête). Puis, si vous voulez — une liste de tâches dans SharedPreferences, pour que Recents ne l’efface plus.

![Même écran. Nouveau gardien de quart. Une Activity peut être recréée. L’état UI sauvé et les données d’application persistantes ont des durées de vie différentes.](assets/12-activity.jpg)

Même écran. Nouveau gardien de quart.
Une Activity peut être recréée. L’état UI sauvé et les données d’application persistantes ont des durées de vie différentes.

### 11.8 Le téléphone comme client de votre serveur

Quand une liste en mémoire devient ennuyeuse, vous pouvez visiter **votre** `task-manager`. C’est joli pour un portfolio : « voici le backend, voici la poche ». Lisez d’abord les pièges, puis écrivez `HttpURLConnection`.

- Émulateur : `localhost` est l’émulateur lui-même, pas le Mac ni Docker. La machine hôte est souvent `10.0.2.2`. Un vrai téléphone sur Wi‑Fi — l’IP LAN de l’ordinateur, le serveur écoute sur `0.0.0.0`, pas seulement `127.0.0.1`.
- HTTP sans TLS, Android coupe. Un drapeau cleartext d’étude — dans le README « local seulement ».
- On ne peut pas faire de réseau depuis le thread UI : `NetworkOnMainThreadException`. Soit `new Thread`, soit (mieux) un executor. Sinon la calculatrice « a gelé » sur Wi‑Fi lent, et c’est vous allant au réseau depuis `onClick`.
- JSON : le même texte que curl imprimait au mois 2. `org.json.JSONObject` est intégré. Traîner Jackson sur un téléphone pour deux champs est gourmandise.

Une esquisse, pas un client sacré :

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

`runOnUiThread` — retour à l’écran : on ne peut toucher un `TextView` que depuis le quart UI. Sinon un plantage rare qui sur émulateur est « parfois ». La station n’aime pas ces « parfois ».

Le timeout de connexion limite l’attente de connexion ; le timeout de lecture limite l’attente de données ensuite. `finally` libère la connexion même en échec. Cette petite démonstration suppose l’écran reste ouvert : un thread brut n’est pas lié au cycle de vie Activity et peut envoyer son résultat à un vieil écran après rotation. Un vrai client a besoin d’annulation consciente du cycle de vie et livraison à l’écran courant ; `runOnUiThread` seul ne fournit pas ça.

Quête A.J7 · Java

Un bouton « ping » : GET `/health` de votre serveur depuis l’émulateur **ou** du téléphone. Dans le README — quelle URL et pourquoi pas `localhost`. Si le serveur ne tourne pas — une erreur à l’écran, pas un plantage. C’est un client.

### 11.9 Kotlin depuis le même bouton, pas d’un nouveau manuel

Studio peut mélanger Java et Kotlin dans un module. Ne le faites pas. Mais voir une fois à quoi ressemble un écouteur est utile — pour que « Kotlin exigé » dans une offre ne sonne pas comme une autre langue de Mars.

``` text
plus.setOnClickListener {
    out.text = (num(a) + num(b)).toString()
}
```

Le même `setOnClickListener`, moins de lettres, `text` au lieu de `setText`. Vieilles idées. Nouvelle syntaxe. Apprenez-le quand la calculatrice Java **compte**, la liste **montre**, la rotation n’**efface pas** les champs. Plus tôt — trois magies, zéro réparations.

Cours officiels : [developer.android.com/courses](https://developer.android.com/courses) — souvent Kotlin tout de suite. Vous pouvez les regarder comme sous-titres : « aha, c’est mon `onCreate` ». Pas comme ordre de jeter Java.

### 11.10 Un entretien depuis un téléphone, si la trappe est devenue porte

On ne demandera pas Kafka. On demandera :

- en quoi une activité n’est pas `main`, ce qui se passe à la rotation ;
- pourquoi `strings.xml`, pourquoi le manifest ;
- pourquoi le réseau n’est pas depuis le thread UI ;
- en quoi `ListView` diffère de `RecyclerView` : les deux réutilisent les lignes ; RecyclerView a un `ViewHolder` explicite, des gestionnaires de mise en page flexibles, et des mises à jour d’éléments individuels ;
- où mettre l’état : écran / ViewModel / disque.

Les réponses sont déjà dans ce chapitre plus mois 1 (la liste) et mois 2 (HTTP). N’apprenez pas « Android Architecture Components » en paquet avant le premier écran. Un écran qui s’ouvre, plus un README honnête — encore plus fort qu’un certificat.

Un APK sur votre téléphone sans le magasin : Build → Build APK(s). Le fichier est dans `app/build/outputs/apk/`. Sur le téléphone, autorisez les installations depuis cette source. Ce n’est pas publier sur Google Play. Play est une console, une signature, des frais, modération. Pour un junior, « voici un APK et voici une capture » suffit. Le magasin peut attendre une offre ou l’entêtement.

#### 11.10.1 `RecyclerView` en deux mots, quand ListView n’embarrasse plus

`ListView` est honnête pour l’étude et réutilise aussi les lignes par `convertView`. La réponse courte à « pourquoi RecyclerView » est un `ViewHolder` explicite, des mises en page flexibles, et des mises à jour pratiques d’éléments individuels. Aucun n’a à créer mille lignes à la fois. Pour trois tâches l’option simple suffit ; après choisissez pour le travail.

C’est plus méchant à écrire : votre propre `Adapter`, votre propre `ViewHolder`, `onCreateViewHolder` / `onBindViewHolder`. Studio peut l’échafauder. Ne copiez pas le premier guide 2016 avec `android.support` — c’est un package mort. Maintenant c’est `androidx.recyclerview`.

Règle de trappe : ListView vivant → puis RecyclerView. Pas l’inverse. Sinon vous passerez une semaine à vous lier d’amitié avec un holder, et le bouton plus n’ajoutera toujours pas.

#### 11.10.2 Quand l’application « s’est arrêtée »

Un dialogue rouge sur le téléphone n’est pas du mysticisme. Dans Logcat cherchez `FATAL EXCEPTION` et la première ligne de **votre** package, pas trois écrans de `android.view`. Puis Java ordinaire : NPE, le mauvais id, réseau depuis le thread UI, `findViewById` a renvoyé null parce que la mise en page est différente.

`NullPointerException` sur `plus.setOnClickListener` — le bouton n’est pas dans **ce** XML. Vous regardez `activity_main`, et `setContentView` tire une autre mise en page. Ou l’id `plus` est en Preview, et en Code il y a une faute. Faites correspondre `R.id` et XML lettre pour lettre.

`CalledFromWrongThreadException` — vous avez touché un `TextView` depuis `new Thread`. Ramenez-le par `runOnUiThread`. Ce n’est pas « Android est dur ». Ce sont deux quarts : réseau et écran, et ils ne sont pas les mêmes.

Lisez la pile de haut en bas, comme dans Spring : la première ligne **à vous** compte plus que `Handler.dispatchMessage`. Collez-la en recherche sans le nom de package `com.example.calc` si c’est embarrassant. L’erreur ne change pas de ça.

### 11.11 Ensuite — les docs, pas un troisième manuel

Officiel et au point :

- [developer.android.com/docs](https://developer.android.com/docs) — comment une activité, une mise en page, un cycle de vie sont construits.
- [developer.android.com/courses](https://developer.android.com/courses) — cours Google, souvent avec Kotlin. Ne paniquez pas : nouvelle syntaxe, vieilles idées.
- Recherche dans Studio : double Shift, le nom `findViewById` — vous sauterez dans les sources. Ce n’est pas de la magie, c’est Java.

Si backend vous a pris après tout — vous pouvez laisser Android tranquille. Sinon — une calculatrice en une soirée coûte moins que trois mois de plus de « j’ajusterai Kafka et alors on me prendra sûrement ». Les gens ont besoin de téléphones chaque jour. De serveurs aussi, mais les RH serveur sont plus difficiles.

Kotlin, quand la calculatrice devient ennuyeuse : le même `onCreate`, les mêmes ids, moins de mots autour. N’apprenez pas Kotlin **au lieu** du premier écran. L’écran compte plus que le dialecte.

View Binding et Jetpack Compose sont des mots que Studio murmure depuis le seuil. Binding — pour ne pas écrire `findViewById` à la main. Compose — une autre façon de dessiner un écran, sans XML. Les deux peuvent attendre jusqu’à ce que `findViewById` et XML aient du sens pour vous. Sinon vous apprendrez trois magies à la fois et n’en réparerez aucune. La station aime un capteur par soirée.

Thème sombre : un `Theme` dans `themes.xml`, ou juste un fond sombre sur le `LinearLayout` et texte clair. Pour un portfolio, une capture « clair / sombre » a l’air plus adulte qu’une dépendance de plus. N’installez pas une bibliothèque de thème pour deux couleurs.

Sabotage du dimanche

Ajoutez un bouton `×` et `÷` si d’une façon ils n’y sont toujours pas. Puis un thème plus sombre. Puis « hé, ça pourrait être une calculatrice de station : watts et oxygène ». Si vous glissez dans un jeu — c’est normal. Une calculatrice de station est encore plus honnête qu’une bibliothèque de plus.

Loi de la station

Une trappe de secours n’est pas honte. La honte est une année à faire semblant « encore un peu backend » et ne pas avoir un seul écran qui s’ouvre sans vous. Une flèche verte sur un téléphone compte. Même si elle calcule seulement `2+2`.

Si en une semaine la calculatrice est ennuyeuse et backend se tait toujours — ce n’est pas embarrassant de rester plus longtemps sur le téléphone. Même Java. Un entretien Android-junior demande aussi les listes, le cycle de vie, et « pourquoi ça a planté ». Vous savez déjà quoi dire sur l’entrée vide. C’est plus que « j’ai téléchargé Studio ».

Quarante minutes de Lisp tiennent aussi dans cette trappe. Les parenthèses ne concurrencent pas XML. Soirée : XML et boutons. Matin : `ev` ou un capteur d’oxygène. La station MODULE n’est pas jalouse d’un Pixel.

Une capture dans le README n’est pas vanité. C’est la preuve que vous **aviez** une flèche verte, pas « bon ça a un peu lancé ». Un téléphone sur le bureau, une calculatrice avec `2+2`, une date. Comme curl au mois 2. Même geste, hublot différent.

Si Studio télécharge encore le SDK pendant que vous lisez ceci — laissez-le télécharger. Thé. Puis Empty Views Activity, Java, deux boutons. Pas un troisième manuel. Pas Firebase. Deux boutons. La station MODULE aussi a commencé un jour avec un capteur qui mentait, et une personne qui l’a remarqué.

Checklist de trappe, si vous avez oublié :

- Studio depuis developer.android.com, pas « cracked » ;
- Empty Views Activity, Java ;
- émulateur ou débogage USB ;
- plus, moins, multiplier, diviser, vide ne plante pas ;
- une capture dans `android-calc`.
- une deuxième porte (`AboutActivity`) — si ce n’est plus effrayant ;
- les champs survivent à la rotation — si ce n’est vraiment plus effrayant.

Ensuite, les docs Google, pas un troisième manuel et pas Firebase « cinq minutes ». La station MODULE aussi a commencé avec un capteur.

## 12 Réponses

Essayez d’abord vous-même. Vraiment. Si vous sautez directement ici — le cerveau n’obtient rien, seulement le sentiment chaud de « je sais un peu ça ». Ci-dessous une version qui marche, pas une écriture sainte.

#### 12.0.1 Leçon 0

Réponse 0.L1

``` text
(+ 1 2 3 4 5)        ; 15
(* 2 3 4)            ; 24
(* (- 10 3) 2)       ; 14
```

Réponse 0.J1

``` text
public class Hello {
    public static void main(String[] args) {
        System.out.println("Name: Alex");
        System.out.println("Date: 2026-08-13");
    }
}
```

Dans le terminal : `javac Hello.java && java Hello`.

Réponse 0.G1

`git add -A && git commit -m "week0: hello name" && git push`. Dans le navigateur sur GitHub on voit les fichiers sur la branche `main`.

Réponse 0.L2

`(+ 2 "station")` — erreur de type : `+` mange des nombres. `(concatenate 'string "MODULE-" "1")` → `"MODULE-1"`. Journal : l’erreur et le résultat réussi côte à côte, pour que dans un mois vous ne chassiez pas dans la mémoire.

Réponse 0.J2

Un deuxième `println` avec le nombre de compartiments. Sans relancer `javac`, l’écran montre encore le vieux nombre : la JVM lance le `.class`, pas le `.java`. Après `javac` — le nouveau. C’est pourquoi il y a deux étapes.

#### 12.0.2 Leçon 1

Réponse 1.L1

``` text
(defun dock-ok (speed)

  (if (< speed 5) "soft" "too fast"))
```

Réponse 1.L2

``` text
(defun airlock (inside outside)
  (if (= inside outside) 'open 'sealed))
```

Réponse 1.J1

``` text
Scanner in = new Scanner(System.in);
int a = in.nextInt(), b = in.nextInt(), c = in.nextInt();
double avg = (a + b + c) / 3.0;
System.out.println(avg);
if (a < 0 || b < 0 || c < 0) System.out.println("ALARM");
```

La division entière `(a+b+c)/3` jette la fraction — pour une moyenne utilisez `3.0`.

Réponse 1.J2

``` text
int secret = 1 + (int) (Math.random() * 10);
int g = new Scanner(System.in).nextInt();
if (g == secret) System.out.println("right");
else if (g < secret) System.out.println("too low");
else System.out.println("too high");
```

Réponse 1.L3

``` text
(defun lamp (energy)
  (cond
    ((>= energy 80) 'green)
    ((>= energy 40) 'yellow)
    (t 'red)))
; (lamp 100) GREEN, (lamp 80) GREEN, (lamp 79) YELLOW,
; (lamp 40) YELLOW, (lamp 0) RED
```

Réponse 1.J3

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

#### 12.0.3 Leçon 2

Réponse 2.L1

``` text
(defun rooms-report (lst)
  (loop for room in lst
        for i from 1
        do (format t "~a. ~a~%" i room)))
```

Réponse 2.L2

``` text
(defun has-reactor-p (lst)
  (not (null (member 'reactor lst))))
```

Réponse 2.J1

Boucle `while (true)`, `String line = in.nextLine()`, `split(" ", 2)`. `add` — `tasks.add(parts[1])`. `list` — `for` numéroté. `del` — `remove(Integer.parseInt(n) - 1)` avec vérification de bornes. `quit` — `break`.

Réponse 2.J2

``` text
Map<String, Integer> ages = Map.of("Ann", 20, "Bob", 15, "Cyd", 33);
ages.forEach((name, age) -> {
    if (age > 18) System.out.println(name);
});
```

`Map.of` — une map immuable ; assez pour un affichage d’enseignement.

Réponse 2.L3

``` text
(defun prepend-airlock (rooms)
  (cons 'airlock rooms))
; (defparameter *r* '(corridor))
; (prepend-airlock *r*) => (AIRLOCK CORRIDOR), *r* is still (CORRIDOR)
```

Réponse 2.J3

``` text
Map<String, Integer> energy = new HashMap<>();
energy.put("reactor", 80);
energy.put("antenna", 20);
energy.put("garden", 0);
energy.forEach((room, n) -> {
    if (n < 30) System.out.println(room);
});
```

#### 12.0.4 Leçon 3

Réponse 3.L1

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

Réponse 3.L2

``` text
(defun render-room (room) (format nil "[~a]" room))
(defun print-rooms (lst)
  (dolist (r lst) (format t "~a~%" (render-room r))))
```

Réponse 3.J1

`done 2` → `store.complete(2)` trouve le `Task` avec `id == 2` et appelle `complete()`. Imprimer : id, titre, le drapeau fait.

Réponse 3.J2

Champ `private int priority` par défaut `0` dans le constructeur. Un setter ou un paramètre `add(title, priority)`. `list` imprime `priority + " " + id + " " + title`.

Réponse 3.L3

``` text
(defun docking-score (speed fuel angle)
  (let ((speed-part (if (< speed 5) 10 0))
        (fuel-part (if (> fuel 20) 5 0))
        (angle-part (if (< (abs angle) 10) 3 0)))
    (+ speed-part fuel-part angle-part)))
```

Réponse 3.J3

Dans `TaskStore` : boucler sur `tasks`, `t.getId() == id`, sinon `null`. Dans `main` : `show 2` → `findById(2)`, sur `null` imprimer `missing`.

#### 12.0.5 Leçon 4

Réponse 4.L1

``` text
(defun max-list (lst)
  (if (null (rest lst))
      (first lst)
      (let ((m (max-list (rest lst))))
        (if (> (first lst) m) (first lst) m))))
```

Réponse 4.L2

``` text
(defun filter-positive (lst)
  (cond
    ((null lst) nil)
    ((> (first lst) 0)
     (cons (first lst) (filter-positive (rest lst))))
    (t (filter-positive (rest lst)))))
```

Réponse 4.J1

Au démarrage `titles = TaskFile.load(Path.of("tasks.txt"))`, reconstruire `Task` avec nouveaux ids dans l’ordre. Sur `quit` — `titles` depuis `store.all()` via `getTitle()`, `save`. Fichier vide / pas de fichier → liste vide.

Réponse 4.J2

README : JDK 21, `javac`/`java` ou IDEA, un tableau de commandes, un dialogue d’exemple. Sans ça, la semaine 4 n’est pas fermée.

Réponse 4.L3

``` text
(defun rooms-length (lst)
  (if (null lst) 0 (+ 1 (rooms-length (rest lst)))))
(defun find-room (room lst)
  (cond
    ((null lst) nil)
    ((eq (first lst) room) lst)
    (t (find-room room (rest lst)))))
```

Réponse 4.J3

Quatre désastres dans le README : pas de `javac` → installer JDK 21 et PATH ; `cannot find symbol` → import ou compiler chaque `.java` ; pas de `tasks.txt` → liste vide, pas un plantage ; lettres au lieu d’un nombre → demander de nouveau.

#### 12.0.6 Leçon 5

Réponse 5.L1

``` text
(mapcar (lambda (n) (min 100 (* n 2))) '(10 60 40))
; (20 100 80)
```

Réponse 5.L2

``` text

(defun offline-modules (alist)
  (mapcan (lambda (pair)
            (if (eq (cdr pair) 'down) (list (car pair)) nil))
          alist))
```

Réponse 5.J1

`addIncreasesSize` ; `completeMarksDone` ; `completeMissing` — `assertThrows(NoSuchElementException.class, () -> store.complete(99))` ou `assertFalse(store.complete(99))`, si vous avez choisi `boolean`.

Réponse 5.J2

Commentez temporairement `task.setDone(true)`. Test rouge. Remettez-le. README : `mvn test` ou la flèche verte d’IDEA.

Réponse 5.L3

``` text
(defun energy-of (module alist)
  (cdr (assoc module alist)))
; (energy-of 'reactor *energy*) => 80, 'observatory => NIL
```

Réponse 5.J3

`git checkout -b feat/tests`, commit, `git switch main`, `git merge feat/tests`. Dans le README trois lignes de `git log --oneline`.

#### 12.0.7 Leçon 6

Réponse 6.L1

``` text
(defun http-not-found ()
  (format nil "HTTP/1.1 404 Not Found~%Content-Type: text/plain~%~%missing"))
```

Réponse 6.L2

``` text
(defun json-task (id title)
  (format nil "{\"id\":~a,\"title\":\"~a\"}" id title))
```

Réponse 6.J1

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

Réponse 6.J2

Cinq curls : health, liste vide, POST, liste un, GET par id. JSON attendu, court.

Réponse 6.L3

``` text
(defun http-created (body)
  (format nil "HTTP/1.1 201 Created~%Content-Type: application/json~%~%~a" body))
; (http-created (json-task 2 "antenna"))
```

Réponse 6.J3

`curl -i -X POST ... -d '{}'` — copiez la ligne `HTTP/1.1 ...` dans le README. Avant la leçon 7 c’est souvent 500 ; après l’avoir attrapé — 400. Enregistrez honnêtement ce que vous voyez.

#### 12.0.8 Leçon 7

Réponse 7.L1

``` text
(defun create-task (title)
  (if (or (null title) (string= title ""))
      (error "title required")
      (list :title title :done nil)))

(defun try-create (title)
  (handler-case (create-task title)
    (error () 'bad-request)))
```

Réponse 7.J1

Un contrôleur avec `private final TaskService service` et un constructeur. Annotations `@RestController`, `@Service`. Pas de liste dans le contrôleur.

Réponse 7.J2

Service `boolean delete(int id)` / `void` + une exception. Contrôleur 204 `noContent` ou 404. Un test unitaire du service sans `@SpringBootTest`.

Réponse 7.L2

``` text
(defun blank-p (s)
  (or (null s) (string= (string-trim '(#\Space) s) "")))
(defun create-task (title)
  (if (blank-p title)
      (error "title required")
      (list :title (string-trim '(#\Space) title) :done nil)))
```

Réponse 7.J3

`create` attrape `IllegalArgumentException` → 400 et `{"error":"title required"}`. Deux `curl -i` dans le README : `""` et `"   "`.

#### 12.0.9 Leçon 8

Réponse 8.L1

``` text
(defun log-info (fmt &rest args)
  (format t "INFO ")
  (apply #'format t fmt args)
  (terpri))
```

Réponse 8.J1

`LoggerFactory.getLogger`. `log.info("created id={}", id)`.

Réponse 8.J2

``` text
@GetMapping("/tasks")
public List<Task> all(@RequestParam(required = false) Boolean done) {
    if (done == null) return service.findAll();
    return service.findAll().stream()
        .filter(t -> t.isDone() == done)
        .toList();
}
```

Réponse 8.L2

``` text
(defun log-warn (fmt &rest args)
  (format t "WARN ")
  (apply #'format t fmt args)
  (terpri))
; in try-create: success — log-info, error — log-warn and 'bad-request
```

Réponse 8.J3

`log.warn("task not found id={}", id)` dans le service ou le contrôleur sur 404. Dans le README une ligne de la console Run / `mvnw`.

#### 12.0.10 Leçon 9

Réponse 9.L1

Voir `save-tasks` / `load-tasks` dans le texte du chapitre. Dans une nouvelle session `(load-tasks "module-tasks.lisp-data")`.

Réponse 9.J1

Trois `INSERT`, `SELECT id, title FROM tasks;`, copiez la sortie dans le README en bloc de code.

Réponse 9.J2

`spring.datasource.url=jdbc:postgresql://localhost:5432/taskdb`. `JdbcTemplate.query` avec un `RowMapper`. `GET /tasks` lit la base.

Réponse 9.J3

Mauvais mot de passe : `password authentication failed`. Pas de base : `database "taskdb" does not exist`. Pas de table : `relation "tasks" does not exist`. Trois citations dans le README, puis un yml qui marche.

#### 12.0.11 Leçon 10

Réponse 10.L1

``` text
(defun tasks-of (pid projects)
  (cdr (assoc pid projects)))
; example: '((1 . (a b)) (2 . (c)))
```

Réponse 10.J1

`JpaRepository<Task, Long>`, `POST` → `save`, Flyway `V1__tasks.sql` correspond à `@Table`. `ddl-auto: validate`.

Réponse 10.J2

`GET` construit un DTO : id projet, nom, une liste de `{id,title}` sans projet imbriqué sur chaque tâche.

Réponse 10.J3

Un champ sur l’entité sans colonne → `Schema-validation: missing column [...]`. Suivez la chaîne `Caused by` jusqu’au message de discordance de schéma et citez cette cause dans le README. Puis `V2__...sql` avec `ALTER TABLE ... ADD COLUMN`.

#### 12.0.12 Leçon 11

Réponse 11.L1

``` text
(defun apply-ops (state ops)
  (if (find 'fail ops)
      state
      (append state ops)))
```

Modèle d’enseignement : « tout ou rien ».

Réponse 11.J1

Une méthode `@Transactional` : `projectRepository.save` puis `taskRepository.save`. Titre vide — `IllegalArgumentException` avant le deuxième save ou après une vérification. Test : le compte de projets n’a pas grandi.

Réponse 11.J2

Dans le log, comptez les `select`. Mettez le nombre dans le README. Si c’est une requête par élément — vous avez vu N+1.

Réponse 11.J3

`JOIN FETCH` ou une requête DTO. Dans le log un (ou deux : compte + données) `select` avec un `join`, pas une pulvérisation d’identiques `where project_id=?`. Deux nombres : avant / après.

#### 12.0.13 Leçon 12

Réponse 12.L1

``` text

(save-tasks "t.dat" '((1 . "airlock")))
; new SBCL session:
(equal (load-tasks "t.dat") '((1 . "airlock")))
; T, otherwise (error "station lost the log")
```

Réponse 12.J1

Quatre tests : create renvoie un id ; get d’inconnu — vide/404 ; update change le titre ; delete puis get est vide.

Réponse 12.J2

README : version Postgres, `flyway`, `mvn test`, curl CRUD, la limitation H2 s’il y en a une.

#### 12.0.14 Leçon 13

Réponse 13.L1

Modèle d’enseignement seulement : `sxhash` n’est pas une protection de mot de passe. Les vrais comptes ont besoin d’un hachage de mot de passe salé dédié, comme dans la leçon Java.

``` text
(defparameter *users* (make-hash-table :test 'equal))
(defun register (email password)
  (when (gethash email *users*) (error "exists"))
  (setf (gethash email *users*) (sxhash password))
  t)
(defun login (email password)
  (eql (gethash email *users*) (sxhash password)))
```

Réponse 13.J1

`Task.userId` depuis `Authentication`. Repository `findByUserId`. Sécurité : authentifié pour `/tasks/**`.

Réponse 13.J2

Service : si `!java.util.Objects.equals(task.getUserId(), current)` → 404 (cacher le fait) ou 403. Un test avec deux utilisateurs.

Réponse 13.J3

Sans `Authorization` — 401. L’id d’autrui — 404 ou 403 (comme vous avez choisi en 13.J2). Le vôtre — 200 et un corps. Trois curls dans le README.

#### 12.0.15 Leçon 14

Réponse 14.L1

Balayage : `(loop for (u . tid) in pairs if (eql u user) collect tid)`. Index : `gethash user table`. Pour 10000 c’est déjà notable dans le REPL si vous le tournez des milliers de fois.

Réponse 14.J1

`V2__idx_tasks_user.sql` : `CREATE INDEX ...`. Contrôleur `Page<Task>` + `Pageable`.

Réponse 14.J2

Deux blocs `EXPLAIN ANALYZE` dans le README : Seq Scan contre Index Scan (dépend du volume ; sur trois lignes l’optimiseur peut sauter l’index — versez des milliers de lignes).

Réponse 14.J3

`page=0&size=5&sort=id,asc` et `page=1&size=5&sort=id,asc`, contre les mêmes données inchangées. Les ids dans `content` ne doivent pas se chevaucher. S’ils le font, vérifiez le tri unique stable, les changements de données concurrents, et si Pageable a atteint le repository.

#### 12.0.16 Leçon 15

Réponse 15.L1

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

Réponse 15.J1

``` text
record UserId(long value) {}
// a record already gives equals/hashCode.
// If you write your own class — Objects.equals / Objects.hash(value).
```

Réponse 15.J2

Inverser : deux indices `i,j`. Fréquence : `HashMap<Character,Integer>`. Parenthèses : `ArrayDeque<Character>` comme pile.

Réponse 15.J3

Une classe sans equals : `get(new UserId(1))` → `null` après `put(new UserId(1), ...)`. `record UserId(long v)` — le trouve. Deux `println` dans le README.

#### 12.0.17 Leçon 16

Réponse 16.L1

Au lieu de `*energy*` — `(defun tick (energy cost) ...)`. La chaîne d’appels passe la nouvelle valeur. Le global n’est pas lu.

Réponse 16.J1

Deux `Thread`, 100000 `inc` chacun. Imprimer `n`. Puis `synchronized void inc()`. Comparer.

Réponse 16.J2

Pas du code : un fichier `core-answers.md` ou votre voix. La checklist du texte de leçon 16.

Réponse 16.J3

`AtomicInteger n = new AtomicInteger();` dans `inc` — `n.incrementAndGet()`. Trois lancements : le trou / 200000 / 200000.

#### 12.0.18 Leçons 17–20

Réponse 17.L1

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

Réponse 17.J1

`@Cacheable` / un `RedisTemplate` fait main. La clé inclut l’utilisateur authentifié et `done`, page, taille, et champs/directions de tri ordonnés effectifs ; un filtre `done` absent est distinct de `false`. Après que create / update / delete commitent, invalidez chaque variante de liste touchée. Pour cet exercice, nettoyez tout le cache de liste de tâches nommé, pas toute la base Redis. `convertAndSend` n’évince pas les entrées. `@CacheEvict(allEntries = true)` nettoie son cache nommé quand invoqué par le proxy cache ; arrangez l’exécution après commit explicitement, comme en leçon 18. README : résultats distincts page/filtre et reproduire périmé quand l’invalidation est omise.

Réponse 17.J2

TTL 1–2 s, la clé périme, une rafale de GET. Dans le log plusieurs SELECT identiques — ruée. README : le nombre et comment vous l’avez lancé (`xargs -P` ou deux fenêtres).

Réponse 18.L1

`enqueue` via `append` ou une queue. `drain` : `dolist` tant que la file n’est pas vide, `format t`.

Réponse 18.J1

Publiez une charge `TaskCreatedEvent` avec `ApplicationEventPublisher.publishEvent(...)` dans la méthode de service publique `@Transactional`. Traitez-la avec `@TransactionalEventListener` et journalisez-la. L’écouteur par défaut a besoin d’une transaction active ; il tourne de façon synchrone après un commit réussi sauf si l’exécution asynchrone est explicitement configurée.

Réponse 18.J2

`ArrayBlockingQueue<>(4)`, producteur `put` 8 fois, consommateur `take`. Log « waiting on put » / « took ». Pas de Spring.

Réponse 19.L1

``` text
(defparameter *log* (make-array 0 :adjustable t :fill-pointer 0))
(defun produce (x) (vector-push-extend x *log*))
(defun consume (offset)
  (when (< offset (length *log*)) (aref *log* offset)))
```

Réponse 19.J1

Soit `KafkaTemplate.send("task-events", json)`, soit un honnête `docs/kafka.md`.

Réponse 19.J2

Un tableau : POST de tâches pendant que le courrier est mort — HTTP 201 contre le journal rattrapant. Cinq lignes avec vos mots, pas Wikipédia.

Réponse 20.J1

Compose : services `db`, `app`, `depends_on`, un healthcheck Postgres. App : `SPRING_DATASOURCE_URL=jdbc:postgresql://db:5432/taskdb`.

Réponse 20.J2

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

Réponse 20.J3

Depuis l’hôte, curl → `localhost:8080`. La JVM dans le conteneur `app` → hôte `db`, pas `localhost`. `localhost` dans un conteneur est le conteneur lui-même.

#### 12.0.19 Leçons 21–26

Réponse 21.J1

Vérification : un nouveau dossier, README seulement. Chronomètre. Si vous vous coincez — un trou dans le README, pas dans « l’évidence ».

Réponse 21.J2

Modèle : « REST pour tâches personnelles. Java 21, Spring Boot, PostgreSQL, JWT. Inscription, CRUD, pagination. Lien : github.com/…/task-manager ».

Réponse 21.J3

Une page : nom, contact, stack en une ligne, deux projets avec liens. Cours en bas. Lisp sous « aussi ceci ». Quarante secondes à voix haute.

Réponse 22.J1

3 minutes : problème → quoi démontrer (API, base, auth) → un choix technique dont vous êtes fier → ce que vous réécririez.

Réponse 22.L1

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

Réponse 22.J2

Mauvais : « Spring lui-même, CRUD, je voulais Kafka ». Bon : problème → mes propres tâches/JWT → un cache avec invalidation → ce qui manque (Kafka en prod) → compose. Seulement ce qui est dans git.

Réponse 23.J1

« Vu offre N. Construit CRUD avec PostgreSQL et tests (lien). Je n’ai pas livré Kafka en prod ; file/événements vivent dans le monolithe. Heureux de parler. »

Réponse 23.J2

À voix haute : « pas livré en prod, voici journal contre HTTP ; Redis — TTL et invalidation, j’ai cassé périmé ; je n’ai pas découpé microservices à cause de la transaction ». Pas d’excuses d’exister.

Réponse 24.J1

Une carte = question + réponse + un lien vers un fichier du projet (`TaskService.java:40`).

Réponse 24.J2

Trois cartes avant l’entretien : 401 contre 403 ; un index ; la transaction qui crée un projet+tâche. Avec vos mots, pas Wikipédia.

Réponse 25.J1

Anagramme : trier le tableau de caractères ou fréquences. Fusion : deux indices. E-mails : normaliser `+` et points dans la partie locale selon l’énoncé du problème.

Réponse 25.L1

``` text
(defun anagram-p (a b)
  (string= (sort (copy-seq a) #'char<)
           (sort (copy-seq b) #'char<)))
```

Le codage vivant compte plus que l’idéal : ça compile, il y a des exemples, vous pouvez dire la complexité.

#### 12.0.20 Chapitre « comment un ordinateur est construit »

Réponse 0b.1

Mac / WSL :

``` text
mkdir module-cabin
cd module-cabin
echo "station MODULE" > note.txt
pwd
ls
cat note.txt
```

La deuxième ligne dans `note.txt` est exactement ce que `pwd` a imprimé (par exemple `/Users/you/dev/module-cabin` ou `/home/you/module-cabin`). PowerShell : `New-Item`, `Get-Location`, `Get-Content`. Si le chemin est « faux » — vous avez créé le dossier depuis ailleurs que là où vous vous teniez. C’est la réponse.

Réponse 0b.2

Garde-manger : le fichier `Hello.java` (et après `javac` — `Hello.class`). Comptoir : bytecode et variables du processus `java` en cours. Cuisinier : le CPU exécutant les instructions JVM. L’icône Run demande seulement au chef (l’OS) de démarrer cette recette.

Réponse 0b.3

Les octets sont les mêmes. Ce qui a cassé est le contrat de comment les lire. En UTF-8, `é` utilise deux octets ; Windows-1252 lit ces octets comme deux caractères séparés, donc `café` peut apparaître comme `cafÃ©`. Rouvrez les octets originaux en UTF-8 et `café` revient. Ne sauvegardez pas le mojibake comme nouveau texte : ça peut changer les octets eux-mêmes.

#### 12.0.21 Journal de station MODULE

Réponse S.L1

``` text
(defun ticks (n)
  (loop repeat n do (tick))
  *energy*)
```

Récursion : `(defun ticks (n) (if (<= n 0) *energy* (progn (tick) (ticks (- n 1)))))`. `clamp-energy` est déjà dans `tick` — vous n’irez pas sous zéro.

Réponse S.L2

``` text
(defun exits-report ()
  (dolist (pair *doors*)
    (format t "~a -> ~a~%" (car pair) (cdr pair))))
```

Réponse S.L3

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

Vérification : ramassez-le dans le réacteur, `walk` au couloir, `drop`, revenez — le réacteur est vide.

Réponse S.L4

``` text
(defparameter *lamp* 'dead)
(defun whack ()
  (cond
    ((not (eq *here* 'galley)) 'wrong-room)
    ((not (member 'wrench *pocket*)) 'need-wrench)
    (t (setf *lamp* 'ok) 'fixed)))
```

Dans le couloir `look` : si `*lamp*` est `'ok` — une ligne différente sur le ballast. Sinon un commentaire honnête : c’est un accessoire.

Réponse S.L5

``` text
(defun save ()
  (save-world "module-save.lisp-data"))
(defun load-game ()
  (if (probe-file "module-save.lisp-data")
      (load-world "module-save.lisp-data")
      'no-save))
```

`(load-game)` lit votre sauvegarde. `load` reste le chargeur de fichiers Common Lisp ; la commande texte `load` peut dispatcher vers `load-game`.

`probe-file` — « le pot est-il sur l’étagère ». Après avoir scotché la fuite, `*fixed*` doit être dans la plist, ou le chargement oubliera le ruban adhésif.

Réponse S.L6

Une ligne d’un tableau manuel, depuis `airlock` : airlock 0, corridor 1, galley 2, reactor 2, cupola 3. Une solution tableau complète a besoin d’une ligne pour chaque `*here*` possible ; utilisez `nil` pour une destination inatteignable. Ou traversez depuis `*here*` avec un ensemble visité et un compte d’étapes. Le chemin n’a pas à être le plus court. `airlock` → `cupola` est 3 sas par le couloir et la cuisine, pas 1.

Réponse S.L7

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

#### 12.0.22 Laboratoire Java

Réponse J.L1

D’abord la fosse : `nextInt` + `nextLine` → crochets vides. Puis :

``` text
int energy = Integer.parseInt(in.nextLine().trim());
String cmd = in.nextLine();
```

Commentaire : `nextInt` laisse le `end of line` dans stdin, et le prochain `nextLine` le mangera.

Réponse J.L2

`split(" ")`, longueur 3, `parseInt` dans un `try`. `energy`/`oxygen` 0..100, `temp` −20..40. Pas un nombre — un message, `continue`. Le processus ne meurt pas.

Réponse J.L3

`Files.exists` — pas de fichier → défauts et la ligne `no station.txt, using defaults`. Chaque ligne obtient son propre `try` autour de `parseInt`, une cassée — `System.err`, les autres clés vivent. Pas un `catch (Exception e)` autour de tout le chargement.

Réponse J.L4

``` text
return "{\"energy\":" + e + ",\"oxygen\":" + o + ",\"temp\":" + t + "}";
```

Validateur vert. Un nom de pièce avec un `quote` et pas d’échappement — rouge. README : Jackson échappe les chaînes et l’imbrication pour ne pas assembler JSON par concaténation.

Réponse J.L5

`HttpClient.send` GET `https://httpbin.org/get` — statut et `body.substring(0, Math.min(200, body.length()))`. Deuxième URL `/status/404` — imprimer 404, ce n’est pas un client cassé. Troisième — `catch`, le nom de classe d’exception + `getMessage()`.

Réponse J.L6

Trois fichiers, état seulement dans `Station`.

``` text
javac Station.java StationFile.java StationDash.java
java StationDash
```

README : ces commandes + un dialogue de `status` / `set energy 55` / `save` / `quit`.

Réponse 26.J1

Deux semaines sur un calendrier : dates d’e-mails, un créneau pitch, un créneau pour trois problèmes. Visible à l’œil, pas « dans votre tête ».

Réponse 26.L1

Le jour du refus — n’importe quelle étude de station, même `(ev '(+ 1 2))`. Les parenthèses ne connaissent pas les RH.

#### 12.0.23 Android

Réponse A.J1

Écouteurs sur `mul` et `div`. Si le diviseur est 0 — `out.setText("can't")`, pas `Infinity` et pas un plantage.

Réponse A.J2

Vide : `trim().isEmpty()` avant analyse. Attrapez `NumberFormatException`. README : vide veut dire zéro **ou** l’étiquette « entrez des nombres ».

Réponse A.J3

`Log.d` dans `onCreate`/`onStart`/`onResume`/`onPause`/`onStop`. Home : pause+stop, retour start+resume. Tourner : souvent destroy+un nouveau onCreate.

Réponse A.J4

`ArrayList` + `ArrayAdapter` + `ListView`. Trois tâches au doigt. README : « pendant que c’est en mémoire ». Une capture.

Réponse A.J5

`AboutActivity`, `Intent` + `putExtra("last", ...)`. De l’autre côté `getStringExtra`. Le Back système sans magie à vous.

Réponse A.J6

`onSaveInstanceState` / le lire dans `onCreate` pour deux champs. Recents tuant le processus — les champs peuvent disparaître, c’est dans le README. La liste — `SharedPreferences` optionnel.

Réponse A.J7

Pas le thread UI, GET health, URL `10.0.2.2` depuis l’émulateur. Une erreur à l’écran, pas un plantage. README : pourquoi pas localhost.

#### 12.0.24 Macros, CLOS, l’image vivante

Réponse M.L1

`macroexpand-1` sur `(module-when test a b)` donne `if` avec `(progn a b)`. Sans `progn`, `if` a une forme par branche : `b` est perdu ou devient le « else ».

Réponse M.L2

`with-energy` : `gensym` pour le coût, comparer avec `*energy*`, si trop bas `'too-low` sans `decf`. Si assez — `decf`, puis le corps. Deux lancements : 10 contre 15 et 20 contre 15.

Réponse M.L3

`twice-wrong` substitue l’argument deux fois : deux `tick`. `twice-right` — `let` + `gensym`, un effet de bord. Regardez `macroexpand-1` des deux, pas « ouais ils se ressemblent ».

Réponse C.L1

`defclass module`, `make-instance`, `setf` via l’accesseur, `module-status` — une ligne avec le nom et l’énergie.

Réponse C.L2

`antenna` hérite de `module`. Son propre `defmethod module-status`. `(mapcar #'module-status (list reactor dish))` — deux lignes différentes.

Réponse C.L3

`:around` + `call-next-method`, quand l’énergie est 0 ajouter ` ALARM`. Un emballage pour tous, pas deux `if` identiques.

Réponse C.L4

Classe `station`, un slot qui est une liste de modules, `station-report` = `mapcar #'module-status`. Deux classes différentes dans la liste.

Réponse C.L5

`(defclass comm-antenna (module powered radio) ())`, `typep` sur les trois — `t`. Les slots des deux côtés sont lisibles. En Java il n’y a pas deux classes parentes avec slots, seulement un `extends`.

Réponse C.L6

`sb-mop:finalize-inheritance`, puis `sb-mop:class-precedence-list`, avant et après échange de l’ordre dans `defclass`. Les noms dans la CPL bougent. Ce n’est pas un bug, c’est un levier.

Réponse I.L1

Sans `(quit)` : vieux `defmethod`, un appel, nouveau `defmethod`, un appel sur la même instance. Données les mêmes, chaîne de statut différente. Si seul un nouveau `make-instance` a aidé — vous avez tué l’image.

## 13 Appendices

### 13.1 A. Une semaine sur une serviette

- **Lun–Jeu :** 40 min Lisp (station MODULE) + 120 min Java (regarder un peu, puis jusqu’à ce que ça tourne).
- **Ven :** Lisp + finir ce qui est tombé.
- **Sam :** deux ou trois heures sur le projet seulement.
- **Dim :** une promenade, ou un petit sabotage. Pas un troisième chapitre.

SICP — quand vous vous êtes demandé. Microservices — après un programme normal. GitHub — depuis la leçon 0.

Si la soirée a été mangée — ne « rattrapez pas trois chapitres ». Un morceau de Lisp **ou** un morceau de Java, et un commit. La serviette n’est pas un juge.

### 13.2 B. Une antisèche pour le couloir avant l’entretien

Lisez-la à voix haute, pas aux yeux. Les yeux mentent : « ouais je sais ça ». La bouche vérifie.

**Java :** `==` et `equals`, chaînes, listes et « est-ce rapide / non », `ArrayList` contre `LinkedList`, `HashMap`, génériques sans fanatisme, checked/unchecked, `try-with-resources`, objets sur votre propre `Task`, `final`. `int` contre `Integer` en une phrase. Pourquoi on ne peut pas changer une chaîne de l’intérieur.

**Spring :** une boîte de dépendances, un bean, un contrôleur mince, un service, ce que `@Transactional` rollback, le contrôleur ne marche pas lui-même dans le repository. D’où vient l’objet dans le constructeur si vous n’avez jamais écrit `new`.

**HTTP et SQL :** GET on peut répéter, POST deux fois — attention. 401 n’est pas 403, 400 n’est pas 500. Clés, un index, une transaction, JOIN contre deux requêtes. `EXPLAIN`, au moins l’idée.

**Matériel :** comment l’application démarre, où vont les logs, pourquoi Docker, en quoi une image n’est pas un conteneur, pourquoi dans compose l’hôte de base est `db`, pas `localhost`.

Si la question « qu’est-ce qu’une transaction » sort comme « bon c’est quand » puis silence — retour à la leçon 11, ne lisez pas sur Kafka.

### 13.3 C. Quoi d’autre lire, si vous n’êtes pas encore ennuyé

- Conrad Barski, **Land of Lisp** — orcs, jeux, le même Common Lisp. Si vous voulez un autre univers dans ces mêmes quarante minutes.
- Une référence Java, pas trois cours à la fois. Horstmann ou n’importe quoi, tant que c’est **une**.
- Spring Guides — un par sujet de semaine, pas « tous les guides du week-end ».
- Postgres sur votre propre table `tasks`. Les docs postgresql.org, la section SQL. Ennuyeux, utile.
- Aditya Bhargava, **Grokking Algorithms** — images, conscience propre.
- SICP — par endroits, quand vous vous êtes demandé sur la récursion ou « données comme code ».
- Matériel d’apprentissage Java officiel : <https://dev.java/learn/> . L’ancien <https://docs.oracle.com/javase/tutorial/> vise JDK 8 ; bases utiles, mais vérifiez les fonctionnalités modernes contre la documentation Java 21.

Ne lisez pas cinq livres en parallèle. Lisez-en un, écrivez du code. Un livre sans code est une série TV.

### 13.4 D. Le colocataire IA

Permis : « pourquoi ça ne compile pas », « qu’est-ce que ce mur de texte dans l’erreur », « compare mes deux versions », « explique cette ligne comme si je venais d’apprendre les parenthèses ».

Pas permis : « écris un task-manager de zéro » et faire passer celui d’autrui pour un portfolio. On vous demandera une ligne que vous n’avez jamais touchée. Ce sera insultant et juste.

Zone grise : « esquisse un squelette de test, je remplirai les asserts ». Permis si vous les remplissez. Pas permis si le squelette a déjà toute la logique et vous avez seulement renommé des variables.

Loi de la station

La règle du colocataire : après un indice vous devriez pouvoir **fermer le chat** et répéter l’étape de vos mains. Si vous ne pouvez pas — ce n’était pas un colocataire, c’était un génie, et vous devez une dette qui surgira dans une pièce avec un tableau blanc.

### 13.5 E. Sur la copie

Code du manuel — dans vos dépôts d’étude, s’il vous plaît. Les réponses de quêtes ne sont pas un produit commercial sans votre propre travail. La station MODULE est déjà au ruban adhésif ; sautons les procès.

Code d’autrui de GitHub dans un portfolio sans note — un mensonge. Un fork signé « j’ai changé ceci ici » — bien. La différence est une phrase dans le README.

### 13.6 F. Mac, Windows, WSL — une antisèche de commandes

À partir d’ici, « comme le livre » = Mac ou Ubuntu dans WSL2. Windows natif est la colonne de droite, quand il faut vraiment.

| **Pour quoi**       | **Mac / WSL (Ubuntu)**          | **Windows sans WSL**                     |
|--------------------|---------------------------------|---------------------------------------------|
| Paquets           | `brew` / `sudo apt`             | Installateurs, `winget`, Chocolatey            |
| SBCL               | `brew/apt install sbcl`         | sbcl.org → Windows                          |
| JDK 21             | `openjdk@21` / `openjdk-21-jdk` | Adoptium MSI, PATH                          |
| Git                | `brew/apt install git`          | git-scm.com                                 |
| Postgres           | `brew/apt` + service            | Installateur depuis postgresql.org               |
| Maven wrapper      | `./mvnw …`                      | `mvnw.cmd …`                                |
| Saut de ligne dans curl | antislash `\`                   | cmd : `^` ; mieux PowerShell en une ligne     |
| Quitter SBCL         | `(quit)` ou Ctrl+D              | `(quit)`                                    |
| Docker             | Docker Desktop / moteur         | Docker Desktop + WSL2                       |
| Projet dans IDEA    | ouvrir le dossier                 | ou `\\wsl$\Ubuntu\home\…`                   |
| Où suis-je         | `pwd`                           | `cd` sans args dans cmd ; `pwd` dans Git Bash |
| Lister fichiers         | `ls -la`                        | `dir` / `Get-ChildItem`                     |
| Copier un fichier        | `cp a b`                        | `copy a b`                                  |
| Permissions mvnw   | `chmod +x mvnw`                 | pas nécessaire : `mvnw.cmd`                      |

Une règle qui sauve un mois de vie : sous Windows **WSL2 immédiatement**, copiez les commandes Java du manuel dans Ubuntu. IntelliJ peut rester « fenêtré » et ouvrir un dossier dans WSL. Postgres et Docker — mieux d’un côté du mur aussi : soit tout en WSL, soit tout natif. Deux capitaines, souvenez-vous.

Si `localhost` depuis WSL ne voit pas une base installée par MSI sous Windows — ce n’est pas vous bête. Ce sont deux mondes. Installez Postgres dans Ubuntu (`apt`) et vivez en paix.

PATH cassé : fermez chaque fenêtre de terminal. Pas une. Toutes. Ouvrez-en une nouvelle. Si ça n’a pas aidé — redémarrez. Ce n’est pas du chamanisme, c’est un cache d’environnement qui serre un chemin mort comme un trésor.

### 13.7 G. Si vous êtes vraiment coincé

Ordre, pas panique :

1.  Lisez la **première** erreur entière. Pas une capture de la moitié supérieure.
2.  Vérifiez le dossier : `pwd` / `ls`. Le fichier est-il là ?
3.  Vérifiez que vous avez appelé le bon programme : `which java`, `java -version`.
4.  Un exemple minimal : une fonction, pas tout le serveur.
5.  Puis le colocataire IA ou une recherche. Mettez l’erreur dans la requête, pas « mon spring ne marche pas ».

Coincé trois jours sur Hibernate — c’est la profession, pas un signe de partir. Coincé trois jours à installer un JDK — retour à l’atelier, ne sautez pas au mois 3.

### 13.8 H. Ce qui compte comme « j’ai fini le livre »

Pas la dernière page. Ceci :

- sur GitHub on voit le chemin de Hello à un serveur avec base ;
- le README dresse le projet sur la machine d’autrui (ou votre deuxième OS) ;
- vous dites honnêtement ce que vous n’avez pas fait ;
- vous allez aux entretiens au lieu de stocker des chapitres.

Une offre n’est pas un bouton. Les pages après le mois 6 parlent de lettres et de refus, pas d’un framework de plus. Si vous voulez un framework de plus au lieu d’une lettre — c’est la peur, pas l’étude. Peur compréhensible. La lettre doit quand même partir.

## 14 Glossaire de station

Pas Wikipédia. Wikipédia explique comme si vous connaissiez déjà les trente mots voisins. Ici — comme un mécanicien dans le couloir : une blague pour ne pas s’endormir, et une explication que vous pouvez **utiliser**.

Gardez les noms que les outils utilisent. Appeler `null` « rien » peut aider une fois, dans votre tête. En code et en entretien c’est toujours `null`.

Feuilletez ici quand il faut. Mémoriser depuis lundi est une mauvaise quête.

### 14.1 REPL

Read-Eval-Print Loop : lire, calculer, imprimer, attendre de nouveau. Un perroquet avec une calculatrice.

En pratique : la fenêtre noire de SBCL avec une étoile `*`. Vous tapez une forme, appuyez Entrée, voyez la réponse. Pas « lancer le projet ». Une conversation. Si vous ne l’avez pas touché de vos mains — vous avez lu sur Lisp, vous n’avez pas fait Lisp.

### 14.2 JDK

Java Development Kit. La boîte qui tient le fourneau **et** le traducteur.

`java` lance ce qui est déjà cuit. `javac` compile la source. Sans JDK vous n’avez parfois que `java` (JRE / un runtime) — vous pouvez lancer les trucs d’autrui, vous ne pouvez pas construire les vôtres. Ce livre veut 21. Pas « ce que le magasin d’applications avait ».

### 14.3 JVM

Java Virtual Machine. Le fourneau sur lequel le bytecode tourne. Pas votre OS, une autre couche : « nous ferons semblant d’être la même machine sur Mac, Windows et serveur ».

C’est pourquoi un `.class` n’est pas « un programme Windows ». C’est pourquoi OutOfMemory parle de la mémoire de **ce** fourneau, pas toujours du disque. C’est pourquoi « c’est une chose dans IDEA, une autre dans le terminal » veut souvent dire : deux JVM, différentes.

### 14.4 classe

Un plan d’une chose. Pas la chose elle-même.

`class Task` dit : une tâche aura un id, un titre, un drapeau. `new Task(...)` — déjà un gadget en mémoire. Le fichier est d’habitude nommé d’après le plan : `Task.java`. Java aime ça. La station aime aussi les étiquettes sur les caisses.

### 14.5 méthode

Un verbe sur une chose. « Ce qu’elle peut faire. »

`complete()` sur une tâche, `add(...)` sur le magasin. `main` est une méthode spéciale : la JVM entre ici, comme le sas principal. Une fonction en Lisp est un parent en esprit, juste sans la paperasse `public static`.

### 14.6 HTTP

La langue des lettres entre un navigateur (ou votre `curl`) et un serveur. Pas « tout Internet ». Internet est un couloir. HTTP est le formulaire : méthode, chemin, en-têtes, corps.

GET — « montre-moi ». POST — « accepte cette nouvelle chose ». 200 — ok. 404 — pas une telle porte. 500 — il y a un feu dans leur cuisine. Jusqu’à apprendre le formulaire, Spring aura l’air de magie de bouton.

### 14.7 JSON

Texte faisant semblant d’être des données : `{"energy": 80, "room": "reactor"}`. Accolades — objet, crochets — liste. Guillemets sur les clés obligatoires, contrairement à votre humeur.

Ce n’est pas une base. C’est une enveloppe. La base vit chez eux, JSON voyage par HTTP. Cassez une virgule — « leur machine » dira « impossible à mâcher », et elle aura raison.

### 14.8 Git

Pas GitHub. Git est un journal de dossiers sur votre disque : quoi a changé, quand, pourquoi. GitHub est un casier sur Internet où ce journal se met aussi.

Sans Git vous avez « version finale » et « final2_for_real ». Les stations ne volent pas ainsi. `git status` — regardez vos pieds. Faites ça plus souvent que `git commit`.

### 14.9 commit

Un instantané : « le dossier avait cette allure, voici un message pourquoi ». Pas sauver un fichier. L’éditeur sauve le fichier. Un commit est une marque où revenir.

Écrivez le message pour un humain dans six mois. `week4: save tasks` bat `asdf`. Un commit n’a pas à être joli. Il doit exister.

### 14.10 SQL

La langue pour parler aux tables. `SELECT` — donne-moi les lignes. `INSERT` — mets ceci. `UPDATE` / `DELETE` — comme ça sonne, juste sans « bon, presque toutes ».

Ce n’est pas Java. C’est un dialecte d’entrepôt séparé. Spring le cache jusqu’à le cacher mal — alors vous ouvrez quand même une console Postgres et écrivez `SELECT` à la main. Mieux savoir comment avant ce jour.

### 14.11 JOIN

Coller les lignes de deux tables par une clé. Tâches plus noms de gens, compartiments plus capteurs.

Sans JOIN un débutant fait deux requêtes et les colle dans sa tête. Avec JOIN la base les colle, c’est pour ça qu’elle est là. Oubliez la condition de jointure — vous obtenez un produit cartésien : chaque tâche avec chaque personne, une fête, puis l’espace disque pleure.

### 14.12 index

Une table des matières pour une colonne. « Où sont toutes les tâches de l’utilisateur 42 » sans lire toute la table à la lampe.

Un index prend de la place et ralentit un peu les écritures : il faut mettre à jour la table **et** la table des matières. Sur trois lignes vous n’en avez pas besoin. Sur trois millions — beaucoup. `EXPLAIN` montrera s’il est utilisé. Deviner aux vibes — non.

### 14.13 transaction

« Tout ou rien. » Drainer l’énergie du réacteur **et** allumer l’antenne. Si le deuxième tombe — le premier ne doit pas rester à moitié fait.

`@Transactional` sur un service — « ce travail est une bouillie ». Pas magie de vitesse. Magie d’honnêteté. Deux boutons Save sans transaction — une façon d’obtenir une station qui n’existe pas dans la nature : argent pris, billet non émis.

### 14.14 bean

Un objet que Spring gère : l’a créé, l’a donné à d’autres dans un constructeur, souvent un pour tous.

Pas un grain de café. Pas la blague café, bien que tout le monde la fasse, moi inclus. Si vous avez écrit `new` sur un service vous-même — ce n’est pas un bean, c’est vous. Le conteneur hausse alors les épaules.

### 14.15 contrôleur

Une porte mince depuis la rue. HTTP arrive ici. Plus loin — pas ici.

Le contrôleur traduit une lettre en appel de service et retour en JSON. S’il y a SQL dans le contrôleur — la station vous regarde. Si la règle métier « pas de nom vide » vit seulement dans le contrôleur — quelqu’un appellera le service autour, et le nom sera vide.

### 14.16 service

Les règles de la station. Pouvons-nous accoster, y a-t-il assez d’énergie, la tâche est-elle un doublon.

Le sens va ici. La transaction va ici. Les tests sans le web vivent ici. S’il n’y a pas de service et tout est dans le contrôleur — vous n’avez pas d’architecture, vous avez un gros `main` avec annotations.

### 14.17 repository

La porte dans la base. « Mets une tâche », « donne-moi une tâche par id ». Pas « décide si l’utilisateur a le droit ».

Un repository JPA a souvent l’air d’une interface sans corps — Spring écrit l’implémentation. C’est pratique jusqu’à trop pratique : alors vous écrivez la requête vous-même et vous souvenez SQL sans honte.

### 14.18 Docker

Une façon de dire : « lance cette même cuisine chez toi, pas seulement chez moi ». Pas une machine virtuelle avec Windows dedans (bien que ça vive à côté). Une boîte avec un processus et ses jars.

« Marche sur ma machine » se guérit pas par un mème mais par un Dockerfile et `compose`. La première fois fera mal. La deuxième — moins. Sous Windows allez droit à WSL2, ou la douleur est éternelle.

### 14.19 image

Un instantané de la cuisine : quels jars mettre, quelle recette lancer. Un fichier (presque) qu’on peut télécharger.

Une image ne tourne pas. Elle est assise. `postgres:16` — l’image de base d’autrui. L’image de votre application — « JDK + mon jar + comment démarrer ». Épinglez les versions d’image. `latest` est une surprise de 3 heures du matin.

### 14.20 conteneur

Une image en cours. Bouillie sur le fourneau depuis cet instantané.

Arrêtez un conteneur — son processus s’arrête, mais sa couche inscriptible reste. Retirez-le et remplacez-le — les données gardées seulement dans cette couche peuvent disparaître. Les données qui vous importent vont dans un volume. Deux conteneurs d’une image — deux bouillies, pas une.

### 14.21 cache

Une antisèche près du comptoir : « nous avons déjà calculé ça récemment ». Rapide. Ment si vous oubliez de la jeter.

Un cache sans invalidation est un capteur montrant l’air d’hier. `@Cacheable` est joli. `delete` à la mise à jour est obligatoire. Sinon la démo : « je l’ai changé, le site non ». Le site est honnête. L’antisèche est vieille.

### 14.22 file

Une file de travail : vous mettez un message, quelqu’un le prend plus tard. Pas « fais-le maintenant dans cette même requête ».

La lettre « tâche créée » peut attendre. L’utilisateur a déjà eu 200. Un autre cuisinier traitera la lettre. Si ce cuisinier est mort — la lettre doit **rester**, pas se dissoudre. Sinon la file est du théâtre.

### 14.23 Kafka

Une file qui est aussi un journal : les messages sont mémorisés, on peut les relire depuis un endroit.

Pas le premier outil d’un junior. Pas une preuve d’âge adulte. Sur un CV sans code à vous — un chiffon rouge. Dans ce livre il apparaît tard et pour une raison : « beaucoup d’événements, nous ne voulons pas les perdre ». Si le travail tient dans un monolithe — vivez sans Kafka, la station survivra.

### 14.24 stack trace

Un drap de « qui a appelé qui quand c’est tombé ». Lisez **de bas en haut** ou de haut en bas — ce qui aide, mais **votre première ligne compréhensible** compte plus que les entrailles de Spring.

Ce n’est pas un chiffre. C’est une carte de couloirs au moment d’un feu. Le numéro de ligne est un cadeau. S’il n’y en a pas, vous regardez le mauvais build. Ne craignez pas la longueur. Craignez un `catch` vide.

### 14.25 null

« Il n’y a pas de boîte. » Pas zéro. Pas une chaîne vide. Pas de caisse.

En Java `null` mord : `NullPointerException` — vous avez demandé une méthode d’une absence. En Lisp le parent en esprit est `nil`, mais avec un autre tempérament. En entretien « qu’est-ce que null » n’est pas une blague. Dites : une référence vers nulle part. Puis dites comment vous évitez de l’amener dans le service sans besoin.

### 14.26 exception

Une façon de crier « tu ne peux pas faire ça » au lieu de mentir silencieusement.

`throw` — le cri. `try/catch` — vous l’avez entendu. Attrapez la spécifique. Un `catch` vide — scotcher la sirène. Checked en Java (`IOException`) — un compilateur rapporteur : admettez que le disque est parfois contre vous. Énervant. Utile.

### 14.27 récursif

Une fonction s’appelle sur un morceau **plus petit**. Vous nettoyez le couloir : ce compartiment, puis le reste.

Sans arrêt (liste `null`, `n == 0`) — `Control stack exhausted` / `StackOverflowError`. Pas du mysticisme. Poupées imbriquées sans dernière poupée. La récursion n’est pas « pour gens intelligents ». La récursion est pour listes et arbres jusqu’au clic. Alors vous pouvez `loop`.

### 14.28 cons

Coller une tête et une queue. Le principal constructeur de liste en Lisp. `(cons 'airlock '(corridor))` → `(AIRLOCK CORRIDOR)`.

A l’air d’une faute dans les manuels de grand-père. Ce n’est pas une faute. Une liste est une chaîne de cons. Comprendre cons — comprendre pourquoi `rest` est bon marché et « ajouter à la fin » de la façon évidente ne l’est pas.

### 14.29 symbole

Une étiquette. Un nom. En Lisp `'reactor` n’est pas la chaîne `"reactor"`. Les chaînes se comparent d’une façon, les étiquettes d’une autre.

Un symbole est un mot du langage. Il peut nommer une variable ou une fonction, ou étiqueter un compartiment. L’apostrophe veut dire « n’évalue pas, mets tel quel ». `reactor` nu dans une expression cherche une variable ; non liée, elle cause une erreur. `(reactor)` appelle une fonction. Même étiquette, travaux différents.

### 14.30 t

Oui. Vérité. « Dans tous les autres cas » dans `cond`.

Pas le nombre 1. Pas la chaîne `"true"`. En Lisp juste `t`. Vous n’écrivez pas `truth` dans le code. Vous n’avez pas à écrire `true` non plus — c’est du langage voisin. Ici c’est `t`.

### 14.31 nil

Non. La liste vide. « Rien. » Un acteur, deux rôles, et tout le monde est d’accord.

`(if nil ...)` n’entrera pas. `(rest '())` donne `nil`. Fausseté et vide se sont rencontrés dans le sas et ne se sont pas disputés. Java ne peut pas ça : là `false`, `null` et une `List` vide sont trois citoyens différents.

### 14.32 Maven

Le constructeur de projet Java : dépendances, tests, emballage. Le fichier rituel `pom.xml`.

`./mvnw test` — « installe ce qui est écrit, lance les tests ». Le wrapper (`mvnw`) va dans le dépôt pour qu’un voisin ait la même version Maven. Pas besoin de « télécharger Maven séparément et le configurer comme un prêtre ». Sous Windows sans WSL — `mvnw.cmd`.

### 14.33 Flyway

Migrations de base : fichiers `V1__tasks.sql`, `V2__idx.sql`. Une histoire du schéma, pas « ajusté à la main en prod ».

L’ordre compte. Une fois appliqué — n’éditez pas le vieux fichier comme si personne n’avait vu. On a vu. La base a vu. Un nouveau fichier — un nouveau numéro. C’est ennuyeux et ça sauve des stations.

### 14.34 JPA

Le contrat « classe ↔ table ». Champs — colonnes. `save` — presque INSERT/UPDATE.

Hibernate est souvent sous le capot. `@Entity` — « ceci est une ligne de table, pas juste un POJO dans le vide ». Pratique jusqu’à ce que N+1 arrive. Alors vous vous souvenez qu’il y a SQL sous la couverture, et c’est bien, pas tricher.

### 14.35 equals

« Est-ce la même tâche en sens ? », pas « est-ce la même caisse en mémoire ? »

`==` pour objets en Java — « la même adresse sur le comptoir ». `equals` — « nous les comptons égaux ». Pour chaînes presque toujours `equals`. Oubliez — un bug en entretien et en prod. Un record donne souvent `equals` lui-même. Votre propre classe — écrivez-le, ou vivez avec la douleur.

### 14.36 thread

Un fil d’exécution. Plusieurs cuisiniers dans un programme.

Par défaut votre `main` est un thread. Un serveur web — beaucoup : par requête. Deux threads wreckent un compteur sans `synchronized` / une file correcte — une course. Ne commencez pas par « parallélisme pour le CV ». Commencez quand un cuisinier ne suit plus, et mesurez.

### 14.37 port

Une porte sur la machine. Un nombre. 443 — https, 8080 — le serveur d’enseignement, 5432 — Postgres.

Deux processus ne partagent pas une porte : « port already in use ». Veut dire le vieux serveur est vivant ou Slack l’a pris. `localhost:8080` — cette machine, cette porte. Pas « un site dans le nuage ». Une porte.

### 14.38 localhost

Vous-même. `127.0.0.1`. La cuisine, pas la rue.

Un navigateur sur `localhost` ne va pas « à Internet », il frappe un processus dans cette même boîte. Dans WSL parfois « Windows localhost » et « Ubuntu localhost » sont deux cuisines avec un trou entre elles. Si la base « n’est pas visible », vérifiez **de qui** est la porte.

### 14.39 API

Un contrat : comment appeler le programme d’autrui. Souvent HTTP+JSON, pas toujours.

« Il y a une API » veut dire : vous pouvez le faire par lettre, pas seulement à la souris. Votre contrôleur Spring **est** une API. Le httpbin d’autrui — aussi. Docs API — quelles portes, quelles lettres, quelles réponses. Sans elles vous êtes un archéologue.

### 14.40 REST

Un style d’API HTTP : ressources, verbes, statuts. `/tasks/3` — tâche 3. GET — lire. PUT/PATCH — changer.

Pas une religion. Pas « microservices exigés ». Dans les offres le mot veut dire : « vous pouvez faire CRUD sans inventer votre propre Skype ». Si l’argument « est-ce vrai REST » dure une heure — allez écrire un GET qui marche.

### 14.41 bytecode

Ce en quoi `javac` mâche `.java`. Un fichier `.class`. Pas le code machine de votre CPU, un dialecte JVM.

C’est pourquoi un programme Java tourne sur différents OS — le fourneau a l’air différent dehors, dedans le bytecode est le même. Vous n’avez pas à regarder le bytecode chaque jour. Vous devez savoir que le bouton vert le produit.

### 14.42 annotation

Une étiquette sur le code : `@Override`, `@RestController`, `@Test`. Le compilateur ou le framework lit l’étiquette et se comporte différemment.

Ce n’est pas un commentaire. Les gens mentent dans les commentaires. Un outil mange l’annotation. Un `@Transactional` extra sur une méthode `private` est une étiquette qui **ne marchera pas**, comme un panneau « sol mouillé » sur sol sec. Lisez où vous la collez.

### 14.43 DTO

Data Transfer Object. Une boîte de « voici ce que nous donnons à la rue », pas forcément toute l’entité de la base.

Pour que le JSON ne fuie pas un champ `passwordHash`. Pour ne pas traîner une association lazy et attraper un feu lazy. Un mot ennuyeux. Une habitude adulte. Tôt vous pouvez renvoyer l’entité — puis vous vous brûlez, et le glossaire soudain ressemble à la maison.

### 14.44 IDE

Un éditeur qui compile aussi, débogue, suggère. IntelliJ est le nôtre. VS Code aussi, installez juste les plugins Java.

Pas un compilateur. Pas Git. Pas un substitut à une tête. Le bouton Run dedans appelle le même `javac`/`java`, seulement sans votre `pwd`. Une fois par semaine lancez depuis le terminal, pour vous souvenir.

### 14.45 PATH

La liste de dossiers où le système cherche les programmes quand vous tapez `javac` sans chemin complet.

« Command not found » veut souvent dire : le pot est là, il n’est pas dans le PATH du couloir. Installé un JDK — réglez PATH ou fermez et rouvrez le terminal. Sur WSL et Mac c’est une douleur ordinaire de premier jour, pas une sentence.

### 14.46 stdin / stdout

Entrée et sortie standard. Clavier et écran par défaut.

`Scanner(System.in)` lit stdin. `System.out.println` écrit stdout. Vous pouvez échanger un fichier : `java Energy < input.txt`. Les erreurs vont souvent séparément : stderr. Donc « la sortie a disparu » veut parfois dire : vous regardez le mauvais flux.

### 14.47 hash

Une empreinte de données. Même entrée sous la même fonction de hachage — même empreinte. Des entrées différentes peuvent partager une empreinte : c’est une collision. Un hash est un indice, pas une preuve d’égalité.

`HashMap` cherche par l’empreinte de la clé, donc la clé doit égaler correctement (`equals` + `hashCode`). Les vrais mots de passe ont besoin d’un schéma de hachage de mot de passe adaptatif dédié avec sel, comme le BCrypt enseigné dans le cours ; un hash générique ne suffit pas. `sxhash` en Lisp d’enseignement est un jouet, pas un coffre.

### 14.48 N+1

D’abord une requête « donne-moi la liste », puis une requête **par** élément. Cent tâches — cent un voyages à la base.

Sur trois lignes on ne le voit pas. En prod, si. Guéri par JOIN / `join fetch` / ne pas toucher les associations en boucle. Si le log SQL ressemble à une mitrailleuse — vous avez vu N+1. Félicitations. Maintenant ça a un nom.

### 14.49 ramasse-miettes

Le ramasse-miettes. La JVM (et SBCL aussi) jette les pots que personne ne pointe plus.

Vous ne `free`z pas chaque objet. Ça ne veut pas dire « la mémoire est infinie ». Une fuite en Java est tenir une liste de références à tout ce que vous avez jamais vu. GC est honnête : il ne touche pas ce que vous pouvez encore atteindre.

### 14.50 endpoint

Une porte API : méthode + chemin. `GET /tasks`. `POST /tasks`.

Pas « tout le serveur ». Une poignée. Dans Postman / curl vous tirez un endpoint. Dans un contrôleur une méthode égale souvent un endpoint. Si la poignée fait cinq travaux différents selon l’humeur d’un paramètre — ce n’est pas une porte, c’est un grenier.

### 14.51 entity

Un objet qui **vit dans la base**. Une ligne de table comme classe.

Pas chaque classe est une entity. `Task` avec `@Entity` — oui. `EnergyReport`, que vous avez assemblé de trois tables seulement pour renvoyer JSON — plutôt un DTO. Confondre — vous obtiendrez un `save` bizarre et un JSON bizarre.

### 14.52 clé primaire

La clé principale d’une ligne. D’habitude `id`. Unique. JOIN passe par elle, « donne-moi la tâche 3 » passe par elle.

Pas le titre de tâche : les titres se répètent. Pas « le numéro dans la liste à l’écran » : la liste ment après un tri. Un vrai id. La station n’a pas discuté ça en soixante ans.

### 14.53 clé étrangère

Un pointeur vers la clé primaire d’autrui. Sur une tâche — `project_id`. « Cette ligne parle de ce projet. »

La base peut surveiller que le projet existe. C’est une contrainte, pas un caprice. Sans elle vous obtenez des tâches de projets fantômes. Avec elle — une erreur à l’insert, et c’est un cadeau.

### 14.54 log

Un journal de processus : lignes pendant sa vie. Pas `print` pour vous dans `main`, mais des niveaux corrects : info, warn, error.

Les logs se lisent quand ça fait déjà mal. Écrivez pour que le vous futur comprenne **quel id** et **ce que vous vouliez**. N’écrivez pas de mots de passe. N’écrivez pas de données personnelles « pour déboguer ». La station enregistre l’énergie, pas la correspondance de l’équipage.

### 14.55 pom.xml

Le passeport du projet Maven. Coordonnées, version Java, dépendances, plugins.

XML est méchant sur les espaces dans votre âme ; en fait il est juste verbeux. Ne copiez pas le `pom` d’autrui entier « au cas où ». Chaque dépendance est le code d’autrui sur votre station. Parfois nécessaire. Parfois un cirque transitif.

### 14.56 Spring

Un cadre où accrocher web, beans, accès base. Boot — « le cadre a déjà des piles, appuyez Run ».

Pas un langage. Pas un remplacement Java. Une couche de commodité et de surprises. Jusqu’à pouvoir assembler une classe, une liste et un fichier sans Spring — trop tôt. Quand vous pouvez — Spring sauve des semaines. Quand vous ne pouvez pas — il sauve la compréhension.

### 14.57 constructeur

Une déclaration spéciale qui initialise une nouvelle instance sur `new`, avec le même nom que la classe. Ce n’est pas une méthode ordinaire. Pour une classe ordinaire sans constructeur déclaré, Java fournit un constructeur par défaut sans argument, à condition que la superclasse ait un constructeur sans argument accessible. Les champs obtiennent d’abord des défauts comme zéro ou `null` ; les initialiseurs de champs explicites tournent ensuite aussi.

Blague de station : le constructeur est le seul moment où vous pouvez honnêtement dire « tu ne nais pas sans id ». Après, les setters commencent à mentir.

### 14.58 static

« Appartient au plan, pas à un gadget. » `main` est static parce que la JVM n’a pas encore fait `new` de votre classe, et elle doit quand même entrer.

Abuser de `static` sur tout — vous avez de nouveau des globaux avec étoiles, seulement sans étoiles. Parfois il le faut. Souvent c’est paresse.

### 14.59 package

Un couloir de noms. `com.module.tasks`. Pour que deux classes `Task` ne se battent pas. Première ligne du fichier. Le dossier sur disque doit correspondre, ou Java s’offense comme un magasinier.

Pas une religion de « comment les grandes entreprises font ». Ne mettez juste pas cent classes à la racine sans panneau.

### 14.60 import

« Prends le plan de ce couloir. » Pas copier-coller de code. Pas « télécharger d’Internet ». Sans import — écrivez le nom complet, comme une adresse avec code postal.

Une étoile `import java.util.*` marche. Alors dans l’IDE on ne voit pas d’où `List` vient. Pour l’étude, les imports explicites sont meilleurs.

### 14.61 boolean

Oui/non. `true` / `false`. Pas `t` et pas `nil`. Pas 1 et 0, bien que d’autres langages mentent que c’est pareil.

`if (energy)` en Java ne volera pas si `energy` est un `int`. Le magasinier veut une question explicite. Parfois énervant. Moins souvent menteur.

### 14.62 String

Texte. Un objet, pas « un tableau de lettres que vous soudez vous-même », bien que dedans c’est presque ça.

Coller avec `+` est pratique et parfois honteux pour la vitesse. Pour un tableau de bord ça suffit. `equals` pour comparaison, nous l’avons déjà dit. Guillemets seulement doubles : `'a'` en Java est un caractère, pas une chaîne.

### 14.63 int

Un entier dans une boîte de taille fixe. Division `7 / 2` donne `3`. La fraction est partie par le sas sans sirène.

Pour une moyenne écrivez `3.0` ou `double`. Pour l’argent au travail — pas `double`, mais ce n’est pas le premier mois, Dieu merci.

### 14.64 tableau / liste

Un tableau — une caisse de N emplacements, N décidé à la naissance. `ArrayList` — une caisse qui peut ajouter.

Indices depuis zéro. Les gens depuis un. Le traducteur c’est vous. `IndexOutOfBounds` est un cadeau : il n’y a pas d’emplacement, pas « l’élément est null ».

### 14.65 404 / 500

404 — pas de porte. 500 — il y a une porte, feu derrière.

Les confondre est embarrassant en entretien et dans les logs. Parfois vous mentez 404 à un client au lieu de 403, pour ne pas annoncer que le secret existe. C’est politique, pas romance HTTP.

### 14.66 cookie / session / JWT

Façons de se souvenir qui vous êtes entre lettres. HTTP lui-même est oublieux, comme un CPU sans RAM.

Cookie — un mot dans le navigateur. Session — un mot sur le serveur plus un numéro. JWT — un mot que le serveur a signé et vous a donné à porter. Pour le glossaire : **pas une connexion à chaque clic**. Détails — quand vous arriverez à Spring Security. Pas plus tôt, s’il vous plaît.

### 14.67 curl

Un navigateur terminal sans images. `curl URL` — envoyer GET, imprimer le corps.

Drapeaux plus tard : `-i` en-têtes, `-X POST`, `-d` corps. Si vous pouvez curl, vous pouvez vérifier une API sans Postman. Postman est plus joli. curl apparaît sur un serveur sans souris.

### 14.68 WSL

Windows Subsystem for Linux. Ubuntu vit souvent **dans** Windows. Pas un deuxième Windows dans une fenêtre et pas « installer Linux au lieu ». Un terminal Linux et fichiers à côté, avec un trou vers l’extérieur.

Ce livre sous Windows vit ici : `sbcl`, `javac`, `./mvnw` — dans WSL, pas dans CMD. Le disque Windows dépasse comme `/mnt/c/`. Vous pouvez. Les permissions de fichiers là sont des clowns. Mettez le code d’étude dans le dossier maison Ubuntu, `~/dev/...`. Si « je le vois dans Explorer, pas dans WSL » — vous regardez **deux** cuisines. PATH est deux aussi : celui dans PowerShell ne nourrit pas la station.

### 14.69 SDK

Software Development Kit. Une boîte pour **construire** du logiciel pour une plateforme : compilateur, bibliothèques, docs, parfois un émulateur.

Le JDK est un SDK pour Java. Le SDK Android — pour le téléphone. Un runtime (`java` sans `javac`) est un fourneau sans soudeur : vous pouvez lancer ceux d’autrui, vous ne pouvez pas cuire les vôtres. Un IDE n’est pas un SDK. Un IDE est un atelier qui **appelle** le SDK. Dans une offre « expérience avec SDK » veut souvent dire : vous avez installé la boîte et construit quelque chose, pas seulement ouvert un éditeur.

### 14.70 JAR

Java ARchive. Presque un zip : `.class`, ressources, un manifeste. Extension `.jar`.

`java -jar app.jar` — lancer la chose cuite comme programme. Maven `package` met ce fichier dans `target/`. Ce qui va au serveur est un jar, pas un dossier de `.java`. Vous pouvez dézipper un jar comme un zip pour regarder. Patcher `.class` avec un éditeur hex est cirque. Vous patchez la source, puis `package` de nouveau.

### 14.71 classpath

La liste d’endroits où la JVM cherche classes et jars **quand le programme tourne déjà**.

`ClassNotFoundException` veut souvent dire : le fichier est sur disque, il n’est pas dans le couloir classpath. Dans l’IDE le bouton vert construit le classpath lui-même. Dans le terminal `java -cp "lib/*:classes" Main` — c’est vous. Avec l’Exec Maven Plugin configuré, Maven ajoute les dépendances à cette liste, donc `./mvnw compile exec:java -Dexec.mainClass=Main` et un `java` « nu » se comportent différemment. Jusqu’à ce que ça clique, la phrase « ça marche dans IDEA » visitera une fois par semaine, comme une fuite dans le réacteur.

### 14.72 new

L’opérateur « fais un gadget du plan ». `new Task()` — un objet en mémoire, vous êtes le propriétaire.

À côté : bean. Spring crée le service **lui-même** et le donne au constructeur. Si dans le contrôleur vous avez écrit `new TaskService()` — ce n’est pas un bean, c’est une deuxième station parallèle dans votre poche. Les tests mentent, la transaction est la mauvaise, la base est une autre. Règle : `new` pour vos propres données (`Task`, `ArrayList`, DTO). Pour un service et un repository — le conteneur. C’est toute la différence bean contre `new`, pas une philosophie de grains de café.

### 14.73 migration

Un script « le schéma de base est devenu différent ». Un fichier avec un numéro. Flyway ou Liquibase l’appliquent **une fois** et s’en souviennent dans un tableau de comptabilité.

Ce n’est pas `UPDATE` à la main en prod. Prod a déjà mâché V3, et vous avez ajusté V1 — localement « ça ira », pour l’équipe c’est l’enfer. Un nouveau fichier — un nouveau numéro. Rollback est souvent une autre migration qui répare, pas une machine à temps. Une réplique lit la même histoire. Sinon les nœuds dérivent, et ce n’est plus une blague de ruban adhésif.

### 14.74 réplique

Une copie d’une base (ou d’un service) : pour lire de plusieurs comptoirs et ne pas mourir seul.

On écrit d’habitude au primaire / leader. On lit parfois d’une réplique. Blague de physique : la copie retarde d’une seconde, et `GET` « ne voit pas » la ligne que vous venez de sauver. C’est le retard de réplication, pas un bug dans votre `save`. Sur la station d’enseignement un Postgres — vous n’avez pas besoin d’une réplique. En entretien le mot veut dire « une copie », pas « un deuxième Docker pour le CV ».

### 14.75 offset

Un signet dans un journal Kafka : « j’ai lu jusqu’ici ». Un nombre. Pas un id de tâche et pas un numéro de ligne en SQL.

Le consommateur déplace l’offset quand il a traité. Déplacez-le tôt — vous avez perdu le message pour vous. Ne le déplacez pas — après redémarrage vous le mangerez de nouveau. C’est pourquoi « au moins une fois » et idempotence viennent en paire. Jusqu’à Kafka — imaginez un signet dans le journal de station : page 47, pas « quelque part vers le ruban adhésif ».

### 14.76 groupe de consommateurs

Plusieurs mangeurs Kafka qui partagent **un** journal pour qu’un message dans le groupe soit mangé par **un**.

Deux groupes — deux lectures indépendantes : tableau de bord et facturation peuvent manger le même événement. Deux mangeurs **dans un** groupe — ils partagent les partitions, pas le travail. Le nom du groupe fait partie du contrat : changez la chaîne — offsets différents, « comme si vous n’aviez rien lu ». Le débogage commence par « quel groupe ? », pas par redémarrer le broker en panique.

### 14.77 CI

Continuous Integration. Un robot lance les tests à chaque push ou PR, pas « c’est vert sur mon portable ».

GitHub Actions, GitLab CI, Jenkins — cuisines différentes, une idée : un clone frais, `./mvnw test`, une coche ou une croix. CI rouge, le vôtre vert — la cuisine de **quelqu’un** ment. Souvent : un fichier pas dans git, une version JDK différente, un test qui regarde l’horloge. Guéri pas par le bouton « Run again ». Guéri par le log du robot. CD (livraison/déploiement) est le voisin : aussi **livrer**. Apprenez d’abord pour que le robot puisse dire « tests échoués ».

### 14.78 linter

Un programme qui râle sur le style et les erreurs bêtes **avant** un lancement.

Pas un compilateur. Le compilateur dit « ce n’est pas Java ». Le linter dit « c’est Java, mais `==` sur chaînes, et une variable pend ». Checkstyle, SpotBugs, ESLint dans le monde voisin. Les règles vivent dans le dépôt, pas dans « c’est jaune dans mon IDE ». Éteindre tout le linter — ruban adhésif sur la sirène. Une règle est bête — éteignez **celle-là**. Un formateur (espaces, sauts de ligne) est un parent, pas un ennemi. Les bagarres « tabs contre espaces » se guérissent par un fichier dans le dépôt, pas un chat jusqu’au matin.

### 14.79 PR

Pull Request. Dans GitLab plus souvent Merge Request. Une demande : « prends ma branche dans la partagée ».

Pas un commit. Une PR peut avoir un tas de commits. Il y a un diff, une description, un bot CI, des commentaires de gens. Une petite PR est plus facile à regarder. Une PR de trois mille lignes « j’ai tout fait » — personne ne la lit, on merge de fatigue, puis on chasse le feu. Pour l’étude : une PR à vous-même apprend aussi à écrire « quoi et pourquoi », pas seulement du code. Review — un humain regarde le diff. Pas un procès. Pas « trouve dix nits ».

### 14.80 rebase

Poser vos commits sur un `main` frais, comme si vous aviez commencé aujourd’hui.

L’histoire devient une ligne droite. `merge` fait un nœud : « deux lignes se sont rencontrées ici ». Rebase ment élégamment. Ne rebasez pas une branche que d’autres tirent déjà : vous réécrirez l’histoire sous leurs pieds. Votre propre branche d’étude avant une PR — vous pouvez. Si vous avez peur — `merge`. La station ne vous échouera pas pour zen manquant. `git rebase -i` en semaine un est une façon de casser le quart et apprendre `reflog` plus tôt que voulu.

### 14.81 conflit

Deux changements en **un** endroit. Git ne sait pas quelle ligne est sainte.

Marqueurs `<<<<<<<`, `=======`, `>>>>>>>` ne sont pas un fichier ruiné, c’est un formulaire. Retirez le formulaire, gardez le sens, `git add`. Un conflit n’est pas « Git a cassé ». Un conflit est deux mécaniciens tournant une valve. Guéri en lisant **les deux** morceaux, pas le bouton « prendre tout à gauche ». Après — construisez et lancez les tests. Sinon vous mergerez une station qui ne compile pas, mais l’histoire est « propre ».

### 14.82 8080

Le port de serveur web d’enseignement. Pas 80 : souvent pris et veut des droits admin. Pas 443 : c’est https en prod.

`localhost:8080` — le navigateur frappe **cette** machine, **cette** porte. « Connection refused » — pas de processus derrière la porte. « Already in use » — il y a un processus, un deuxième ne tiendra pas. Tuez le vieux ou changez le port. 8081 dans le guide d’autrui n’est pas un nombre sacré, c’est une autre porte quand 8080 est pris. localhost — voir ci-dessus : la cuisine, pas l’orbite.

### 14.83 CORS

Cross-Origin Resource Sharing. Le navigateur ne laissera pas un site d’une adresse tirer une API d’une autre jusqu’à ce que le serveur dise « vous pouvez ».

C’est protection de **l’utilisateur dans le navigateur**, pas un chiffre et pas « le backend a cassé ». `curl` n’obéit pas à CORS : curl n’est pas un navigateur. Donc « 200 dans curl, rouge sur le front » est souvent CORS. Jusqu’à un front séparé sur un autre port, vous n’avez pas à le réparer. Quand il y en a un — un en-tête sur le **serveur**. Une extension « éteindre la sécurité navigateur » n’est pas une profession, c’est du ruban adhésif sur la sirène.

### 14.84 lazy

« N’y touche pas encore. » En JPA une association se charge quand vous touchez le champ, pas au premier `SELECT`.

Pratique pendant que la session de base est vivante. Session fermée, vous avez touché `task.getProject()` — `LazyInitializationException`. Classique de station. Guéri pas par « mettre EAGER sur tout » (bonjour N+1 et un JOIN large d’un demi-écran). Guéri : cherchez ce qu’il faut pendant que le repository est encore en transaction ; ou un DTO ; ou un fetch explicite. La paresse n’est pas un programmeur paresseux. C’est **quand** aller à la base.

### 14.85 eager

« Apporte-le maintenant. » L’association se charge avec l’entité.

Sur une tâche avec un projet — bien. Sur une liste de cent tâches, chacune avec commentaires, commentaires avec auteurs — un arbre SQL. Eager comme ruban adhésif sur chaque tuyau : ça tient jusqu’à ne plus respirer. Pour beaucoup de `@ManyToOne` le défaut est eager, et vous payez déjà sans voir la facture. Regardez le log SQL. Une mitrailleuse — le phénomène a des noms : N+1, lazy, eager. Clé primaire et clé étrangère n’ont rien à voir : l’association **existe**. L’argument est seulement **quand** la chercher.

### 14.86 NULL

En SQL : « il n’y a pas de valeur ». Pas zéro. Pas une chaîne vide. Une bête séparée.

`WHERE energy = NULL` ne trouvera **pas** les lignes à énergie vide. Il faut `IS NULL`. Comparaison avec NULL donne UNKNOWN, pas true — donc `AND`/`OR` flottent différemment qu’en Java. En Java `null` est « il n’y a pas de référence ». Lettres semblables, rituel différent. `Integer energy` peut être `null` (la boîte est vide). `int energy` ne peut pas être `null`. Un champ `int` ou élément de tableau par défaut zéro. Un `int` local doit être assigné avant usage, ou le compilateur se plaint. Traiter un zéro par défaut comme « le capteur a montré zéro » peut déjà être un mensonge. JDBC : `wasNull()`, ou zéro et NULL se collent en une bouillie. Éteindre le réacteur avec un zéro, pensant l’éteindre avec une absence — c’est une intrigue Щ.

### 14.87 schéma

Un plan de tables : colonnes, types, clé primaire, clé étrangère, contraintes.

Données — lignes. Schéma — les règles des étagères. Une migration change le schéma. `SELECT` sans schéma est archéologie. Dans Postgres le mot est aussi un espace de noms dans la base (`public`). Au mois un : « comment les tables sont construites », pas trois sens des docs. Dessinez les tables sur papier. Le papier ment moins que « il y a une entité là-dedans ».

### 14.88 variable d’environnement

Une variable d’environnement. Une étiquette sur la porte du **processus** : `DATABASE_URL`, `JAVA_HOME`.

Pas un champ de classe. Pas un global avec étoiles. L’OS (ou Docker, ou CI) met une chaîne, le programme la lit. Mots de passe dans `application.properties` dans git — une mauvaise blague. Mots de passe en env — adulte ordinaire. `echo $PATH` — vous avez déjà regardé env. « Marche chez le voisin » — comparez env, pas seulement le code. Le code est le même. Les portes sont différentes.

### 14.89 répertoire de travail

Le dossier **depuis lequel** les chemins relatifs se comptent. `station.txt` sans chemin — « où le processus s’est dressé ».

Pas le dossier source. Pas la racine du dépôt, sauf si vous l’avez choisie. `pwd` dans le terminal. Répertoire de travail dans IDEA. WSL contre Windows Explorer. Trois « ici » différents. Une sauvegarde « disparue » — presque toujours ceci. Imprimez le chemin absolu une fois. Puis discutez avec la configuration, pas avec les fantômes.

### 14.90 branche

Une branche. Une ligne parallèle de commits. `main` — la partagée. `week4-save` — votre bac à sable.

`git switch` ne copie pas le dossier par magie : il réarrange les fichiers sous cette ligne. Le non-commité peut voyager avec vous ou gêner. Une branche est bon marché. La craindre est comme craindre une deuxième tasse. Craindre la bouillie non-commitée sur deux branches à la fois — sain. `origin` est le casier d’autrui (souvent GitHub), pas un synonyme saint de branche.

### 14.91 0.0.0.0

« Écouter sur toutes les interfaces de cette machine », pas seulement localhost.

Un serveur sur `127.0.0.1` est visible de lui-même. Sur `0.0.0.0:8080` — aussi depuis un téléphone sur le même Wi‑Fi, si le pare-feu laisse. Un débutant ouvre « sur tout » et pense que c’est Internet. C’est une cuisine avec fenêtre sur la cage d’escalier, pas l’orbite. Pour l’étude, localhost suffit. `0.0.0.0` — quand il faut vraiment depuis une autre boîte.

### 14.92 override

`@Override` — « je remplace la méthode d’un ancêtre », pas une nouvelle méthode de nom semblable.

Sans l’annotation une faute dans le nom donne une **nouvelle** méthode, et celle que vous pensiez surcharger reste vieille. Le compilateur se tait. L’annotation se plaint. Collez-la toujours. C’est une sirène sur une faute dans `equals` / `hashCode` / `toString`, pas bureaucratie. Overload est le voisin : même nom, arguments **différents**. Confondre overload et override en entretien est un classique, comme `==` sur chaînes.

### 14.93 interface

Un contrat : « tu peux faire ces méthodes », sans histoire de **comment**.

`List` est une interface. `ArrayList` est une implémentation, `LinkedList` une autre. Dans le type de variable écrivez `List` sauf raison de coller. Spring aime les interfaces repository : le conteneur glissera un corps. Au mois un une interface est une prise, pas « architecture hexagonale ». Prise comprise — l’hexagone peut attendre.

### 14.94 401 / 403

401 — vous ne vous êtes pas présenté (ou le billet n’a pas été accepté). 403 — vous vous êtes présenté, vous ne pouvez pas aller ici.

Les confondre avec 404 est embarrassant autrement : 404 pas de porte, 403 il y a une porte, la sécurité est contre vous. Votre API : ne barbouillez pas tout 500. 400 — le client l’a écrit de travers. 500 — vous. Le client doit comprendre **de qui** est le problème, sans lire votre âme.

### 14.95 volume

Un volume Docker : un dossier qui survit à la mort du conteneur.

Arrêter ou redémarrer le même conteneur n’efface pas sa couche inscriptible. Mais le retirer et le remplacer peut perdre les données stockées seulement là. Un volume est un garde-manger **à côté**, pas dans une bouillie jetable. Pour l’étude : un volume nommé pour la base. `compose down -v` prendra le volume avec le conteneur — le drapeau `-v` ici n’est pas « verbose », c’est « retirer le garde-manger ». Lisez deux fois, puis appuyez.

### 14.96 healthcheck

La porte « suis-je vivant ? » Souvent `GET /health` ou `/actuator/health`.

L’orchestrateur frappe ici, pas sur la page d’accueil. Health vert, réponses 500 — vous avez vérifié la mauvaise chose. Si health va à la base, une chute Postgres devient « tout le service est mort » aux yeux du robot. Parfois c’est honnête. Pour le tableau de bord de station, health est une commande `status` avec énergie. Même instinct, juste sans orchestrateur.

### 14.97 timeout

Combien de temps attendre avant de dire « la porte se tait ». Réseau, base, `HttpClient`.

Sans timeout la requête pend jusqu’à ce que l’OS s’ennuie. Trop court — une base vivante a l’air morte à l’heure de pointe. Pour l’étude dix secondes sur httpbin va bien. En prod le nombre vient de la mesure, pas de « mille, pour être sûr ». Retry sans timeout — une façon de frapper quelqu’un déjà à terre, encore.

### 14.98 idempotent

La même requête deux fois donne le même **sens**, pas forcément le même octet dans le log.

GET est d’habitude idempotent : « montre tâche 3 » dix fois. POST « créer une tâche » deux fois — deux tâches, si vous ne surveillez pas. Kafka au moins une fois + un gestionnaire non idempotent — doublons dans la base. Sur la station : `tape-leak` une deuxième fois ne doit pas dépenser un deuxième rouleau de ruban adhésif que vous n’avez plus. C’est le mot.

### 14.99 prepared statement

SQL avec trous pour valeurs que le pilote mettra **comme données**, pas comme texte de requête.

`WHERE name = ?` plus un paramètre — un nom avec guillemet ne deviendra pas une deuxième requête. Coller `'... ' + userInput` est injection SQL, un classique, la station ouvrant le sas à un étranger. Sur JPA `save` c’est caché. JDBC fait main — pas caché. Même un `SELECT` d’enseignement vaut mieux avec `?` qu’avec concaténation « c’est mon propre nombre pourtant ».

### 14.100 record

Une courte classe « juste données » : champs, constructeur, `equals`, `hashCode`, `toString` — Java les écrit lui-même.

Pratique pour un DTO. Pas une entité : JPA aime un constructeur vide et setters, un record discute avec ça. Pas un remplacement pour tout. Si vous vous attrapez sur une classe de huit lignes avec trois champs et un `equals` écrit main — record. Si vous vous attrapez sur « j’ajouterai un comportement » — une classe ordinaire, ne soyez pas héros.

### 14.101 CLOS

Le système d’objets de Common Lisp : classes avec slots, verbes dehors (`defgeneric` / `defmethod`), plusieurs parents à la fois. Java vous donne toujours un `extends`. Pas « Java en parenthèses ». Un centre différent : d’abord l’action, puis le passeport du gadget.

### 14.102 macro

Code qui écrit du code. Reçoit des formes, renvoie une forme. `macroexpand-1` est une radiographie. Une fonction que vous êtes « juste trop paresseux pour nommer » n’est pas une macro. Si un argument avec effet de bord a été substitué deux fois — vous avez écrit `twice-wrong`.

### 14.103 image vivante

Un processus Lisp où vous pouvez redéfinir une méthode sans tuer les données. C’est ainsi qu’on a patché Remote Agent sur Deep Space 1. Gradle ne peut pas ça, et ce n’est pas la faute de Gradle : personne ne l’a invité sur la sonde.

Si un mot n’est pas dans ce glossaire — pas de mal. Souvent c’est soit le nom de la bibliothèque d’autrui (googlez « quelle bête est-ce ») soit marketing d’offre. Demandez d’abord : **quel capteur sur la station ceci répare-t-il ?** Si aucun — vous n’avez pas à l’apprendre cette semaine.

## 15 Journal de station MODULE

Ce n’est pas un horaire. L’horaire est dans les mois 1–6. C’est quarante minutes extra pour quand la quête de la semaine est déjà verte et vos doigts veulent encore des parenthèses.

La station MODULE dans le cours principal est toujours en réparation. Dans le journal elle **se joue** aussi. Sa propre intrigue : pas orcs, pas donjons du livre d’autrui. Orbite, ruban adhésif, notes du mécanicien précédent. Son nom était… le journal de quart est barbouillé. Une lettre a survécu : Щ. Et une tache de café.

Loi de la station

Ces quêtes ne sont pas au lieu de Java. Pas au lieu d’une leçon. Si le serveur est tombé — dressez le serveur. Le journal est pour dimanche et pour parenthèses qui démangent.

Nous parlons à SBCL. Mettez les fichiers dans `lisp-experiments/station-log/`. Commitez quand ce n’est pas embarrassant **ou** surtout quand ça l’est.

### 15.1 Quart 1. Énergie qui s’enfuit

Le mécanicien précédent a laissé un bout sur la table :

Le réacteur ment. Le panneau dit 100. Le couloir est froid. Ne croyez pas le panneau. Croyez la fonction.

Nous ne ferons pas un jeu avec images. Nous ferons un monde de parenthèses. Un monde plus honnête que le panneau.

Démarrez le REPL, `sbcl`, l’étoile. D’abord un global — oui, étoiles, oui, nous crions :

``` text
(defparameter *energy* 100)
(defparameter *leak* 7)
```

`*leak*` — combien d’énergie chaque tick mange juste parce que. Une fissure dans la coque. Ou une bouilloire que quelqu’un a oubliée. Pour le modèle ça ne compte pas.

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

Ce qui vient de se passer

`tick` change un global et **renvoie** la nouvelle valeur. Dans le REPL vous verrez un nombre. Ce n’est pas « une procédure qui wreck silencieusement le monde » — vous avez aussi une réponse. Pratique à regarder, sans emballer dans `print`.

``` text
(tick)  ; 93
(tick)  ; 86
```

Deux ticks — et ce n’est plus cent. Le panneau mentirait si nous le dessinions une fois et oubliions d’appeler `tick`.

Rechargez du panneau solaire pendant que la station est côté soleil :

``` text
(defun recharge (delta)
  (setf *energy* (clamp-energy (+ *energy* delta)))
  *energy*)

(recharge 20)  ; depends how much has already leaked
```

Dépense d’urgence — ouvrir l’antenne, cligner vers la Terre :

``` text
(defun pulse-antenna ()
  (if (< *energy* 15)
      'too-dark
      (progn
        (setf *energy* (clamp-energy (- *energy* 15)))
        'ping)))
```

Ralentissez

`progn` — « fais plusieurs formes, renvoie la dernière ». Sans lui `if` n’a qu’un « then ». Vous voulez soustraire **et** renvoyer un symbole — emballez-les. Sinon vous obtenez le nombre de `setf`, et `'ping` ne voyage même pas.

Jouez dans le REPL : cinq ticks, un `pulse-antenna`, un autre tick. Regardez quand `'too-dark` apparaît. Ce n’est pas un bug. C’est l’intrigue.

Quête S.L1 · Lisp

`ticks` : un nombre n, répéter `tick` n fois, renvoyer l’énergie finale. Sans boucle vous pouvez aussi — récursion. Avec boucle — `(loop repeat n do (tick))`. N’allez pas sous zéro : `clamp-energy` est déjà de quart, ne le contournez pas.

### 15.2 Quart 2. Les compartiments sont un graphe, pas un couloir de brochure

Sur le plan à l’entrée il y a des rectangles et des flèches. Rectangles — pièces. Flèches — sas. C’est un **graphe** : nœuds et arêtes. Mot d’adulte. La chose est une liste de voisins.

Cinq compartiments du journal. Souvenez-vous-en, ils serviront dans l’aventure :

- `airlock` — le sas. Sent le métal et les gants d’autrui.
- `corridor` — le couloir. Une ampoule cligne Morse, mais c’est juste un mauvais ballast.
- `galley` — la cuisine. Une tasse avec la lettre Щ. Le café a fini le trimestre dernier.
- `reactor` — le réacteur. Chaud. Bourdonne. Mentir au panneau ici est indécent.
- `cupola` — la coupole. Terre dans la fenêtre. Pour l’intrigue : un récepteur fort vit ici.

Voisins — une alist. Clé — pièce, valeur — une liste où un sas va.

``` text
(defparameter *doors*
  '((airlock  . (corridor))
    (corridor . (airlock galley reactor))
    (galley   . (corridor cupola))
    (reactor  . (corridor))
    (cupola   . (galley))))
```

Du sas seulement dans le couloir. Du couloir — presque partout. Du réacteur retour au couloir, pas de tuyau secret. Nous pourrions ajouter un tuyau. Alors le graphe devient plus joyeux et plus dangereux. Pas de tuyau pour l’instant : sinon le premier jeu parlera de comment vous vous êtes coincé dans les conduits, pas des parenthèses.

``` text
(defun neighbors (room)
  (cdr (assoc room *doors*)))

(neighbors 'corridor)
; (AIRLOCK GALLEY REACTOR)
```

Pouvez-vous marcher ?

``` text
(defun connected-p (from to)
  (member to (neighbors from)))
```

`member` renvoie la queue depuis la trouvaille, ou `nil`. Pour `if` ça suffit : non-`nil` — oui.

Ce qui vient de se passer

`(connected-p 'airlock 'reactor)` → `nil`. Pas de sas. Pas « presque côte à côte sur le papier ». Côte à côte sur le papier est géométrie. Dans un graphe il n’y a que des arêtes. La station n’est pas obligée d’être un plan de bureau honnête.

Où vous vous tenez :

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

Dans le REPL :

``` text
(look)
(walk 'corridor)
(walk 'cupola)   ; no hatch, it complains
(walk 'galley)
(walk 'cupola)
```

Vous venez d’écrire un moteur d’aventure. Pas d’image. Une image aurait été un mensonge : comme si le monde était plus grand que cinq symboles. Le monde est cinq symboles et des sas. Honnête.

Quête S.L2 · Lisp

`connected-p` : de pièce A à B **en un pas** existe déjà. Faites `exits-report` : pour **chaque** pièce imprimer le nom et les voisins. Prenez les données de `*doors*`, ne copiez pas cinq `format` à la main. `dolist` sur `*doors*`.

![Je peux voir la pièce. Je ne peux pas voir une porte. Être proche dans un dessin n’est pas une arête. Une route doit utiliser les connexions réelles.](assets/10-graph.jpg)

Je peux voir la pièce. Je ne peux pas voir une porte.
Être proche dans un dessin n’est pas une arête. Une route doit utiliser les connexions réelles.

### 15.3 Quart 3. Notes de Щ et une tasse

Maintenant les objets. Pas un inventaire de quarante emplacements. Une poche : une liste de symboles.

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

`copy-tree` donne à l’inventaire des cellules cons fraîches. `take` et `drop` changent ces cellules, donc ils ne doivent pas changer le modèle cité. Utilisez une copie fraîche dans `reset-world` aussi.

`tape` — ruban adhésif. Vous patcherez la fuite avec, sinon à quoi sert l’intrigue. `mug` — la tasse de Щ. `note` — un mot. `wrench` — une clé de dix-sept, la seule. `photo` — Terre, prise sur film, parce que le module numérique est « en mise à jour » de nouveau.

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

Ralentissez

`setf` sur `(cdr (assoc …))` change une cellule dans **le même** cons qui vit dans `*at*`. C’est pourquoi le monde change. Si nous construisions une nouvelle liste « dehors » et oubliions de l’assigner — la pièce garderait la tasse pour toujours. Ce n’est pas de la magie. C’est un pointeur vers une paire.

``` text
(defun read-note ()
  (if (member 'note *pocket*)
      (format t "Щ.: leak in the reactor. duct tape in the corridor. don't drink from the mug.~%")
      (format t "no note in the pocket. maybe it's still in the galley.~%")))
```

Jouez-le comme répétition :

``` text
(defparameter *here* 'airlock)
(walk 'corridor)
(take 'tape)
(walk 'galley)
(take 'note)
(read-note)
(take 'mug)
```

Vous pouvez prendre la tasse. Nous ne boirons pas : le mécanicien précédent nous a avertis, et un manuel n’est pas une assurance.

Quête S.L3 · Lisp

`drop` : mettre un objet de la poche dans la pièce courante. Si l’objet n’y est pas — dites-le honnêtement. `remove` de `*pocket*`, `cons` sur la liste de la pièce. Vérification : pris la clé dans le réacteur, parti au couloir, lâchée, revenu — pas de clé dans le réacteur. Sinon vous avez changé la mauvaise liste.

### 15.4 Quart 4. Cinq pièces, une fuite

Tout le jeu. Un tick d’énergie à chaque `walk`. Vous pouvez patcher le réacteur seulement si vous êtes **dans** `reactor` et `tape` est dans la poche.

Mettez-le dans un fichier `module-adventure.lisp` (dans le REPL plus tard `(load "module-adventure.lisp")` depuis ce dossier, souvenez-vous `pwd`).

Le monde se réinitialise par une fonction, pas « fermer SBCL et prier » :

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

`*fixed*` — si la fissure est patchée. Tant que `nil`, chaque mouvement mange `*leak*`.

Un mouvement n’est pas un bouton séparé. Un mouvement est quand vous avez marché :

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

Le patch :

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

La victoire n’est pas un écran séparé. Demandez-vous :

``` text
(defun status ()
  (format t "energy ~a, crack ~a, pocket ~a~%"
          *energy*
          (if *fixed* 'taped 'hissing)
          *pocket*))
```

Ce qui vient de se passer

Un tour : `(reset-world)`, `(walk 'corridor)`, `(take 'tape)`, `(walk 'reactor)`, `(tape-leak)`, `(status)`. L’énergie a fui un peu en chemin. Les ticks suivants ne mangent pas. Vous pouvez aller regarder la Terre depuis la coupole, comme une personne dont le quart est soudain devenu ennuyeux.

Perdre : errer sans ruban adhésif jusqu’à ce que `*energy*` frappe 0. Alors `walk` refuse. La station n’explose pas en art ASCII. Elle n’ouvre simplement pas le sas. C’est plus méchant.

Le texte « aventure » vit dans `look` et dans le mot. Vous pouvez ajouter des descriptions de pièces — une alist de chaînes.

``` text
(defparameter *flavor*
  '((airlock  . "cold floor. someone else's gloves, not your size.")
    (corridor . "the bulb lies in Morse. it's just the ballast.")
    (galley   . "Щ's mug and the smell of what used to be coffee.")
```

    (reactor  . "warm. if it hisses — not poetry, a crack.")
    (cupola   . "earth is big. you are small. duct tape beats lyrics.")))

(defun look ()
  (format t "~a~%" (cdr (assoc *here* *flavor*)))
  (format t "compartment ~a | hatches: ~a~%" *here* (neighbors *here*))
  *here*)
```

Ne transformez pas ça en roman. Deux lignes par pièce. Un jeu REPL vit de mouvements, pas de paragraphes.

Quête S.L4 · Lisp

Objet `wrench` dans le réacteur. Commande `whack` : si la clé est dans la poche et vous êtes dans `galley` — vous avez « réparé » l’ampoule du couloir, réglez `*lamp*` à `'ok`. S’il n’y a pas de clé — `'need-wrench`. Décidez vous-même si la lampe affecte le jeu. Même une ligne dans `look`. Pas d’effet — un accessoire, ça compte aussi, mais écrivez honnêtement en commentaire que c’est un accessoire.

### 15.5 Quart 5. Sauver le monde, ou le sommeil mangera la bouillie

RAM est le comptoir. Vous quittez SBCL — la bouillie est essuyée. Un pot sur disque — `with-open-file`.

Nous sauverons pas « un joli format pour humains », mais ce que Lisp peut relire : `print` / `read`.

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

Ralentissez

`print` écrit pour que `read` comprenne. `format` écrit pour que vous compreniez. Pour une sauvegarde il faut `print`. Pour « on the floor: mug » — `format`. Ne confondez pas les fourneaux.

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

Un tour :

``` text
(reset-world)
(walk 'corridor)
(take 'tape)
(save-world "module-save.lisp-data")
```

Quittez SBCL. Ouvrez-le de nouveau. Chargez le fichier avec les définitions, puis :

``` text
(load-world "module-save.lisp-data")
(status)
(look)
```

La poche doit se souvenir du ruban adhésif. Sinon — soit vous avez sauvé dans le mauvais `pwd`, soit vous avez chargé les définitions **après** la sauvegarde et `reset-world` l’a écrasée. Ordre : code du jeu d’abord, puis `load-world`.

Mauvaise idée

`read` mange lisp-data. Ne lui donnez pas un fichier d’Internet « c’est juste du texte ». Ce n’est pas un analyseur JSON au régime. C’est le langage bouche ouverte. Une sauvegarde d’enseignement est la vôtre, du disque à côté de vous.

Quête S.L5 · Lisp

Commande `save` sans argument écrit `module-save.lisp-data` dans le dossier courant. La commande texte `load` lit ; utilisez une fonction nommée `load-game` pour elle, parce que `load` est déjà le chargeur de fichiers Common Lisp. S’il n’y a pas de fichier — `'no-save`, pas un plantage. Vérification : patché la fissure, sauvé, `reset-world`, chargé — la fissure est scotchée de nouveau. Sinon, vous avez oublié `*fixed*` dans la plist.

### 15.6 Quart 6. Une carte sur serviette et un petit mouvement « intelligent »

Le graphe est déjà là. Vous pouvez demander : y a-t-il un chemin **plus long** qu’un sas.

Une marche en profondeur d’enseignement, sans files d’un manuel d’algorithmes : récursion avec une poche de « déjà été ».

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

Arrêtez. Ceci veut déjà simplifier, parce que l’imbrication devient confuse. Plus simple ainsi :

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

Ce qui vient de se passer

`(reachable 'airlock)` doit renvoyer les cinq compartiments : le graphe est connecté. Coupez le sas couloir↔cuisine dans votre tête : alors la coupole devient une île si vous partez du sas. Essayez un `(setf *doors* …)` temporaire sans `galley` sur le couloir — et regardez `reachable`. Puis `(reset-world)`.

Ce n’est pas un mémoire sur les graphes. C’est la réponse à « pourquoi la pièce est sur le plan, mais `walk` ne me laisse pas entrer » : parce qu’un chemin est une chaîne d’arêtes, pas un voisinage sur une image.

Quête S.L6 · Lisp

`steps-to` : de `*here*` à pièce `to`, renvoyer le nombre de sas sur **un** chemin connu (pas forcément le plus court, mais pas infini). Pas de chemin — `nil`. Vous pouvez le faire à la main pour cinq pièces en tableau, ou par une marche. Un tableau sur cinq nœuds n’est pas honteux. Honteux est renvoyer 1 pour `airlock` → `cupola`.

### 15.7 Quart 7. Une mini-boucle « le jeu se demande lui-même »

Fatigué de taper `(walk 'x)` — faites une boucle. Toujours esprit REPL : vous ne compilez pas un moteur. Vous lisez une ligne.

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

Écrivez `split-line` vous-même : couper sur un espace. Enseignement :

``` text
(defun split-line (s)
  (let ((p (position #\Space s)))
    (if p
        (list (subseq s 0 p) (subseq s (1+ p)))
        (list s))))
```

Deux mots suffisent : `walk corridor`. Un troisième mot, la station l’avalera avec le deuxième. Vivez avec ou écrivez un vrai split plus tard.

`intern` + `string-upcase` — un pont de « texte humain » à un symbole Lisp. Sans lui `walk` compare un symbole avec une chaîne et ne marche jamais. Un classique. Щ. a probablement trébuché là-dessus, d’où la tasse.

Mauvaise idée

`(play)` prendra le REPL en lui-même. Sortie est `quit`. Ne Ctrl+C pas tout de suite, donnez-lui une chance. Si vous appuyez quand même Ctrl+C, SBCL ouvre normalement le débogueur. Choisissez le restart étiqueté ABORT pour revenir à `*` ; le monde peut être laissé en plein mouvement. Puis `(reset-world)`.

### 15.8 Quart 8. Une machine à café qui ment

Il y a une machine dans la cuisine. Le bouton dit « café ». Dedans — une fonction. Le mécanicien précédent Щ. l’a câblée à l’`*energy*` de la station. Chaque tasse — 4 unités. Si l’énergie est basse, la machine imprime vapeur et ne verse rien.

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

Ce qui vient de se passer

Ce n’est pas un nouveau jeu. C’est **le même monde**. `coffee` change le même global que `tick`. Le café dépense encore l’énergie après que la fissure est patchée ; éventuellement il en reste trop peu pour une autre tasse. Intrigue honnête : le ruban adhésif n’est pas un réacteur infini.

Ajoutez une commande `coffee` sans arguments à `play`. Rien de nouveau dans `world-plist` : l’énergie y est déjà. La sauvegarde elle-même se souvient combien vous avez « bu ».

Quête S.L7 · Lisp

La machine verse seulement si vous êtes dans `galley`. Sinon `'wrong-room`. Si la `mug` est dans la poche — texte différent : « au moins dans la tasse de Щ, pas sur le sol ». Sans la tasse — sur le sol, l’énergie est quand même facturée. La station n’est pas une nourrice.

La carte serviette ne change pas après la machine. Ce qui change est le sens de la cuisine : maintenant ce n’est pas un décor avec un mot, c’est une pièce avec effet de bord. C’est ainsi que les graphes vivent. Pas avec une image. Avec un verbe.

### 15.9 Quart 9. Antenne et cargo — le graphe grandit sans image

Cinq cercles sur la serviette. La station ment : il y a deux sas de plus que Щ. n’a pas fini de dessiner, parce que le crayon a cassé. Nous les finirons avec des parenthèses.

- `cargo` — la cale. Sent la poussière et les boîtes qui disent « ce côté haut » en trois langues, toutes mentent.
- `antenna` — la baie antenne. Froide. Une petite fenêtre. D’ici on clignait vers la Terre jusqu’à ce que le connecteur gèle.

Sas. Cargo depuis le sas : sensé, on ne traîne pas le fret par la cuisine. Antenne depuis la coupole : aussi sensé, le câble va déjà là. Dans un graphe, la logique est une arête, pas « bon c’est à côté ».

``` text
(defparameter *doors*
  '((airlock  . (corridor cargo))
```

    (corridor . (airlock galley reactor))
    (galley   . (corridor cupola))
    (reactor  . (corridor))
    (cupola   . (galley antenna))
    (cargo    . (airlock))
    (antenna  . (cupola))))
```

Ralentissez

Une arête s’écrit **deux fois** si le sas est à double sens. Vous avez ajouté `(airlock . (corridor cargo))` et oublié `(cargo . (airlock))` — vous ne pouvez pas quitter la cale. Ce n’est pas un bug Lisp. C’est vous dessinant une porte à sens unique et surpris. Vérifiez `(neighbors 'cargo)` tout de suite, pas après un arc d’intrigue.

Une pièce sans ligne dans `*flavor*` — `assoc` renvoie `nil`, `cdr` de `nil` dans `look` donne `nil`, `format` imprime `NIL`. Honnête et laid. Ajoutez une description au même moment que l’arête. `*at*` a aussi besoin d’une entrée, même `(cargo . nil)`. Sans elle `stuff-here` renvoie `nil`, mais `drop` ne peut pas changer le `cdr` de la paire manquante.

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

`solder` — soudure. Utile quand le givre sur l’antenne ne prendra pas le ruban adhésif. `frost-note` — un mot de Щ. : « ne souffle pas un sèche-cheveux. énergie. patience. »

`append` sur un global ne change pas la vieille liste en place — il **construit une nouvelle**. C’est pourquoi `setf`. Si vous écrivez un `append` nu et n’assignez pas, le monde reste cinq pièces, et vous crierez au REPL. Un classique.

Mettez à jour `reset-world` aussi. Sinon après un reset les nouveaux compartiments disparaissent, comme si le crayon de Щ. avait cassé de nouveau. Reset est un contrat avec vous-même : le monde **entier** en un endroit.

Dans le REPL après réparation des portes :

``` text
(neighbors 'airlock)  ; (CORRIDOR CARGO)
(walk 'cargo)
(take 'solder)
(walk 'airlock)
(walk 'corridor)
; ... to the cupola, then:
(walk 'antenna)
```

Si `walk` se plaint « no hatch », vous êtes soit dans la mauvaise pièce, soit l’arête est à sens unique, soit `*here*` n’est pas ce que vous pensez. `(look)` avant panique. Le panneau ment moins que la mémoire.

Quête S.L8 · Lisp

**Auto-vérification : pas de réponse séparée au chapitre Réponses.** Mettez `cargo` et `antenna` dans `*doors*`, `*at*`, `*flavor*`, et dans `reset-world`. Commande `read-frost-note` : si `frost-note` est dans la poche — imprimez l’avertissement de Щ. sur le sèche-cheveux. Pas dans la poche — dites honnêtement où il repose (antenna). Vérification : sas à cargo et retour ; coupole à antenne ; réacteur à antenne en un `walk` — non.

### 15.10 Quart 10. Deux bugs qui ressemblent à « Lisp a cassé »

Il n’a pas cassé. Vous avez oublié un guillemet. Ou construit des poupées imbriquées sans dernière poupée. Nous démonterons les deux, lentement, dans ce même monde.

#### 15.10.1 Bug 1. Oublié l’apostrophe

Vous voulez aller au réacteur. Vous tapez comme un humain :

``` text
(walk reactor)
```

SBCL se plaint quelque chose comme : variable `REACTOR` is unbound. Ici `reactor` est évalué comme variable, pas appelé comme fonction. Vous n’avez pas marché.

Ralentissez

Lisp **évalue** d’abord les arguments, puis appelle la fonction. `walk` veut un symbole de pièce. `'reactor` — « mets l’étiquette, n’évalue pas ». Sans l’apostrophe `reactor` est « trouve la valeur de cette variable ». Une fonction de ce nom vit dans un autre espace de noms : `defun` ne donne pas de valeur à la variable. Pas de variable. Feu.

Comparez dans le REPL, pas dans votre tête :

``` text
'reactor     ; REACTOR  — a tag
reactor      ; error, if the variable has no value
'corridor
(walk 'corridor)   ; a move
(walk corridor)    ; error again, unless you (defparameter corridor 'corridor) for a joke. don't.
```

La même fosse avec `take` :

``` text
(take tape)     ; looks for variable TAPE
(take 'tape)    ; takes the item
```

Et avec le `defparameter` du monde :

``` text
(defparameter *here* airlock)   ; evaluates airlock — no such thing
(defparameter *here* 'airlock)  ; standing in the airlock
```

Ce qui vient de se passer

L’apostrophe n’est pas décoration. C’est un ordre « ne cuis pas, mets cru ». La chaîne `"reactor"` est un autre type. `eq` d’un symbole et d’une chaîne ne marchera pas. `walk` compare les symboles. C’est pourquoi dans `play` nous avons fait `intern` et `string-upcase` : un pont de texte humain à étiquette.

Si l’erreur dit `undefined variable` / `unbound` et la forme n’a pas d’apostrophe sur un nom de pièce ou d’objet — mettez `'` d’abord, ne réécrivez pas le moteur.

#### 15.10.2 Bug 2. Récursion infinie

Le graphe de station est **cyclique** : sas ↔ couloir. Une marche sans poche « déjà été » tourne en cercle jusqu’à épuisement de la pile.

Voici la fonction « évidente » « chaque pièce que je peux atteindre » :

``` text
(defun reachable-broken (from)
  (cons from
        (mapcan (lambda (n) (reachable-broken n))
                (neighbors from))))
```

Appelez `(reachable-broken 'airlock)`. N’attendez pas une heure. Dans un moment : `Control stack exhausted` / débordement de pile. Ce n’est pas « l’ordinateur est faible ». Ce sont des poupées imbriquées : sas → couloir → sas → couloir → …

Ralentissez

Récursion sans arrêt sur **ce même** nœud est infini. Un arrêt « pas de voisins » ne sauve pas ici : il y a toujours des voisins, ils sont juste les vôtres. Il faut une liste `seen`. Le Quart 6 l’a déjà écrite. Cassez-la exprès, regardez le drap, **puis** remettez `seen`. Sinon le mot « pile » reste un son.

Deuxième classique — une fonction s’appelle **avec le même argument** :

``` text
(defun look ()
  (look)
  (format t "you're in ~a~%" *here*))
```

La première ligne du corps est `look` de nouveau. La file n’atteint jamais `format`. La pile grandit. Même erreur, cause encore plus bête : une faute « m’appeler au lieu de `look-at-doors` », ou `walk` à la fin appelle `look`, et `look` par gentillesse appelle `walk` dans la même pièce.

``` text
; ring walk → look → walk
(defun walk (to)
  (setf *here* to)
  (look))
(defun look ()
  (walk *here*))   ; "refresh," ha
```

Remède : dessinez les flèches de **qui appelle qui**. Si c’est un anneau sans changement d’argument — vous n’avez pas marché le graphe, vous vous êtes assis sur un ventilateur.

Comment lire l’erreur : du haut (ou du bas, ce qui aide) cherchez **votre** fonction, répétée beaucoup de fois d’affilée. `LOOK LOOK LOOK LOOK` — la voilà. Pas `SBCL internals` sur deux écrans.

La réparation `reachable` est celle déjà là : `seen`, `unless (member room seen)`, `push`, puis voisins. Vérification : `(reachable 'airlock)` renvoie sept compartiments, ne meurt pas. Coupez le sas `cupola → antenna` et partez du sas — `antenna` n’est pas dans la liste. C’est un graphe, pas une image.

Quête S.L9 · Lisp

**Auto-vérification : pas de réponse séparée au chapitre Réponses.** Reproduisez les deux bugs **exprès** : (1) `(walk reactor)` sans apostrophe — écrivez le texte d’erreur exact dans le journal ; (2) `reachable-broken` — voyez le débordement de pile, ne le laissez pas tourner. Puis réparez (2) via `seen`. Comparez la longueur de liste avec sept pièces. Si moins de pièces — vous avez oublié une arête dans un sens.

### 15.11 Quart 11. Givre sur l’antenne — réparation comme combat

Pas orcs. Givre. Épaisseur en centimètres inventés. Vous frappez avec chaleur, le givre frappe l’énergie de la station. Qui finit d’abord.

Le monde connaît déjà `*energy*`. Ajoutez un adversaire :

``` text
(defparameter *frost* 12)
```

12 — épaisseur. 0 — le connecteur est sec, l’antenne peut `ping`. Chaque `blast` est un éclair de chaleur : −3 au givre, −5 à l’énergie. Seulement dans `antenna`. Si l’énergie est sous 5 — l’éclair ne flash era pas, imprimez `'too-dark`.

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

Ce qui vient de se passer

`max 0` — pour que le givre n’aille pas négatif et devienne « encore plus sec ». Pas de sens, l’intrigue se gâte. `clamp-energy` est déjà sur l’énergie. Deux gardes, deux ressources. C’est tout le « système de combat » : deux nombres et une règle quand un mouvement est légal.

La soudure de la cale est un mouvement fort. Coûte 8 énergie, enlève 8 givre. Pas de soudure dans la poche — `'need-solder`. Avec soudure — retire l’objet (une fois, ce n’est pas une bobine infinie).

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

Le givre n’est pas un gentleman. Si vous restez dans l’antenne au lieu de réparer, laissez `wait` grandir le givre. Marcher utilise encore les règles `walk` antérieures :

``` text
(defun wait ()
  (unless *fixed*
    (tick))
  (when (and (eq *here* 'antenna) (> *frost* 0))
    (setf *frost* (+ *frost* 1))
    (format t "frost grew. now ~a~%" *frost*))
  (status))
```

Perdre : énergie 0, givre encore > 0. Pour gagner : givre 0, vous êtes dans l’antenne, et au moins 15 énergie reste pour le signal :

``` text
(defun ping-earth ()
  (cond
    ((not (eq *here* 'antenna)) 'wrong-room)
    ((> *frost* 0) 'iced)
    ((< *energy* 15) 'too-dark)
    (t
     (setf *energy* (clamp-energy (- *energy* 15)))
```

     (format t "ping gone. earth doesn't have to answer. you did what you could.~%")
     'ping)))
```

Un tour de répétition, pas un roman :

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

Ajoutez `*frost*` à `reset-world` (12 de nouveau) et à `world-plist` / `apply-world`. Sinon la sauvegarde oublie la guerre avec le givre, et c’est insultant après trois éclairs.

Dans `play` les commandes : `blast`, `solder`, `wait`, `ping`. Pas d’arguments. Un troisième mot, la station l’avalera encore. Vivez.

Mauvaise idée

N’ajoutez pas un « crit aléatoire » au premier quart. D’abord la règle doit être répétable : 12 givre, blast par 3, comptez sur papier combien d’éclairs. Si papier et REPL ne sont pas d’accord — le code ment. Puis `(random 3)`, si ça démange.

Quête S.L10 · Lisp

**Auto-vérification : pas de réponse séparée au chapitre Réponses.** `blast` / `solder-joint` / `ping-earth` comme ci-dessus. Gagner — `'ping` après un connecteur sec. Perdre — `walk` ou `blast` à énergie 0. Dans `status` imprimez le givre. La sauvegarde se souvient de `*frost*`. Vérification : sans soudure, nettoyez-le aux éclairs ; avec soudure — moins de mouvements. Écrivez en commentaire combien d’énergie chaque scénario a coûté.

### 15.12 Quart 12. Ce qui est dans la sauvegarde, syllabe par syllabe

Le fichier `module-save.lisp-data` n’est pas un roman et pas JSON. C’est ce que `print` a écrit pour que `read` le mâche. Ouvrez-le **aux yeux** après `(save-world "module-save.lisp-data")`.

Bouillie typique (vos nombres différeront) :

``` text
(:ENERGY 86 :LEAK 7 :HERE CORRIDOR :POCKET (TAPE) :AT ((AIRLOCK) (CORRIDOR) ...) :DOORS ((AIRLOCK CORRIDOR CARGO) ...) :FIXED NIL :FROST 12)
```

Nous allons de gauche à droite, comme un magasinier.

**Une liste.** Les parenthèses extérieures — une forme. `read` la mangera entière. Perdez une fermante — `read` attendra jusqu’à fin de fichier et s’offensera. Ajoutez une extra — la forme suivante, `load-world` ne l’attend pas, le monde mâchera seulement la première, ignorera la queue ou tombera. Pas « presque JSON ». Les parenthèses comptent.

**Clés avec deux-points.** `:ENERGY` est un mot-clé. Il est sa propre valeur, pas de guillemet nécessaire. `getf` cherche exactement ça. Écrivez `ENERGY` sans deux-points — un autre objet, `getf` renvoie `nil`, l’énergie devient `nil`, `tick` explose sur soustraction. Les deux-points ne sont pas décoration.

**Nombres.** `86` est un nombre. Pas `"86"`. Si vous tapez des guillemets à la main, `*energy*` devient une chaîne, `(- *energy* 7)` dira erreur de type. Éditer une sauvegarde à la main va bien pour l’étude, ne changez pas le type.

**Symboles.** `CORRIDOR`, `TAPE`, `NIL`. Pas des chaînes. `NIL` est à la fois faux et liste vide, nous avons déjà mangé ça. `:FIXED NIL` veut dire « la fissure siffle encore », pas « la chaîne nil ».

**Parenthèses imbriquées.** Poche `(TAPE)` — une liste d’un symbole. Poche vide — `NIL` ou `()`. `*at*` et `*doors*` sont des alists, listes de paires. `(AIRLOCK . (CORRIDOR CARGO))` et `(AIRLOCK CORRIDOR CARGO)` sont deux orthographes de la même liste : `cdr` renvoie `(CORRIDOR CARGO)` dans les deux. `print` choisit normalement l’orthographe plus courte. Mais `(AIRLOCK (CORRIDOR CARGO))` ajoute un niveau d’imbrication : maintenant la queue est `((CORRIDOR CARGO))`. Cette paire de parenthèses extra confondra vraiment `neighbors`.

Ralentissez

`print` écrit pour `read`. `format` écrit pour vous. Une sauvegarde est `print`. Si « pour faire joli » vous mettez des virgules comme JSON, `read` s’étranglera. Une virgule en Lisp est une autre syntaxe (pas votre amie ici). Espaces bien. Virgules — non.

Un sabotage main utile :

``` text
(reset-world)
(save-world "module-save.lisp-data")
```

Ouvrez le fichier dans un éditeur. Changez `:ENERGY 100` en `:ENERGY 3`. Sauvegardez. Dans le REPL :

``` text
(load-world "module-save.lisp-data")
(status)
```

L’énergie doit être 3. Si c’est 100 — vous avez chargé le mauvais chemin, ou après `load-world` vous avez appelé `reset-world`. Ordre : code du jeu → `load-world` → **pas** de reset.

Deuxième sabotage : supprimez une parenthèse fermante. `load-world` doit tomber. Lisez l’erreur. Remettez la parenthèse. Ce n’est pas « le fichier est mystiquement cassé ». La forme n’est pas fermée.

Troisième : écrivez `:ENERGY "lots"`. Le chargement peut passer, le monde devient poison. Le premier `tick` montrera la vérité. Il n’y a pas de validation dans `apply-world` — c’est une sauvegarde d’enseignement, pas une banque. C’est pourquoi `read` de **votre** disque va bien, d’un disque sur Internet — non. Nous l’avons déjà dit, nous le redisons.

Quête S.L11 · Lisp

**Auto-vérification : pas de réponse séparée au chapitre Réponses.** Sauvegardez le monde, à la main réglez `:FROST 1` et `:HERE ANTENNA`. Chargez. Un `blast` doit faire givre 0 (si l’énergie suffit). Deuxième fichier : cassez une parenthèse, attrapez l’erreur `read`, réparez-la. Dans le journal de quart — une phrase : en quoi une sauvegarde `print` diffère de `energy=80` dans le tableau de bord Java.

### 15.13 Pourquoi c’était ici

Vous avez fait : état, un graphe, objets, un effet de bord, une sauvegarde, un minuscule langage de commandes, deux nouveaux compartiments, deux bugs démontés, une guerre avec le givre. C’est toute la profession, seulement sans salaire et sans Jira.

Dans le cours principal les mêmes idées arriveront comme `TaskStore`, HTTP, et une table. Ici elles sentent le métal du sas. Vous pouvez revenir au quart 1 et ajouter une deuxième fissure. Vous pouvez ne pas revenir. Le journal ne vous note pas.

Si vous êtes accroché et écrivez une station texte pour une troisième nuit — mettez une alarme pour Java. La station MODULE sur un CV ne vous nourrit pas. Les parenthèses nourrissent le cerveau. Le cerveau nourrit ensuite Java.

Sabotage du dimanche

Dessinez sept cercles et les sas. Marchez un jeton. Puis marchez dans le REPL. S’ils ne sont pas d’accord — soit le papier ment, soit `*doors*`. D’habitude `*doors*`.

## 16 Macros et CLOS : la station apprend de nouveaux mots

Ce n’est pas un mois de l’horaire. C’est un trou de dimanche pour gens qui n’ont pas assez de parenthèses : d’abord macros — code qui écrit du code, puis CLOS — objets à la Lisp, pas « comme Java, seulement en parenthèses ».

Si task-manager est tombé — dressez task-manager. Si Hibernate est rouge depuis trois jours — lisez `Caused by`, pas ce chapitre. Vous venez ici quand le cours principal est vert, ou quand dimanche démange et Java a déjà dit « assez ».

Loi de la station

Une macro n’est pas un « defun avancé ». Une fonction calcule des valeurs. Une macro reçoit **des formes** et renvoie une autre forme, que Lisp calcule ensuite. Confondre — vous obtenez soit une magie qui n’est pas là, soit une bouillie que vous avez honte de lire dans une semaine.

CLOS est le Common Lisp Object System. Pas « classes comme en Java ». Là, les méthodes vivent **dans** la classe. Ici les méthodes vivent dehors : une fonction générique, et les classes disent seulement **quelle** méthode choisir. Sur la station c’est pratique : un `status` pour le réacteur, l’antenne et la bouilloire, sans hiérarchie de dix étages.

Fichiers : `lisp-experiments/macros-clos/`. Commitez. Même une macro de travers.

### 16.1 Pourquoi une macro, s’il y a une fonction

Une fonction voit des valeurs. Une macro voit du code **avant** qu’il soit calculé.

``` text
(+ 1 2)
```

`+` obtient `1` et `2`. Il se fiche si vous avez écrit `(+ 1 2)` ou `(+ x y)`, où `x` est déjà 1.

Mais `if` ne peut pas être une fonction ordinaire au sens naïf : si les deux arguments étaient calculés d’avance, la branche « else » tournerait toujours. En Common Lisp `if` est un **opérateur spécial**. Les macros sont une façon de faire de telles choses vous-même, sans demander au comité du langage.

L’exemple d’enseignement le plus honnête est « faites votre propre `when` ». `when` existe déjà. Nous écrirons le nôtre pour voir les entrailles, puis l’oublierons immédiatement en faveur de l’intégré. Comme démonter un capteur qui marche déjà.

D’abord — que le code en Lisp est **déjà données**.

``` text
'(+ 1 2)
; (+ 1 2)

(first '(+ 1 2))
; +

(second '(+ 1 2))
; 1
```

Vous pouvez construire la liste `(+ 1 2)` à la main :

``` text
(list '+ 1 2)
; (+ 1 2)
```

Et la **lancer** :

``` text
(eval (list '+ 1 2))
; 3
```

`eval` en code ordinaire sent le ruban adhésif brûlé. Une macro est exactement pour **ne pas** appeler `eval` à la main : vous renvoyez une forme, et le compilateur/interprète l’insère où la macro a été appelée.

Ralentissez

Fonction : nombres et valeurs-liste dedans, une valeur dehors.  
Macro : morceaux de code dedans (pas encore calculés), un morceau de code dehors.  
Puis Lisp calcule ce morceau **au site d’appel**. Comme si vous aviez ajouté les parenthèses vous-même, seulement la station les a ajoutées pour vous.

#### 16.1.1 Backquote : un modèle avec trous

Écrire `(list 'if test (list 'progn ...))` à la main fait mal. Il y a un modèle : le backquote `` ` `` et la virgule `,`.

``` text
(let ((n 3)) `(+ 1 ,n))
; (+ 1 3)
```

Tout sous `` ` `` est comme quote, *sauf* ce qui suit une virgule : c’est substituer la valeur.

Virgule-arobase `,@` — épisser les *éléments* d’une liste, pas la liste entière :

``` text
(let ((body '(a b c))) `(progn ,@body))
; (PROGN A B C)
```

Sans `,@` ce serait `(PROGN (A B C))` — un argument qui est lui-même une liste. Le chien déballe. Sur la station : ruban adhésif **dans** la caisse contre une caisse de ruban adhésif dans une autre caisse.

Ce qui vient de se passer

Une apostrophe ordinaire cite une forme. Un backquote fait un modèle ; une virgule est un trou évalué. Oubliez la virgule et le modèle garde le symbole `n`, pas le nombre 3. Quand la forme résultante tourne, Lisp cherche la variable `n` au site d’appel : elle peut être non liée ou avoir la mauvaise valeur. Lisez ce que la macro a **renvoyé** avant de blâmer SBCL.

#### 16.1.2 Première macro : votre propre `when`

`when` intégré : si la condition, faire le corps (peut être plusieurs formes). Sinon `nil`.

``` text
(defmacro module-when (test &body body)
  `(if ,test
       (progn ,@body)
       nil))
```

`&body` est le même que `&rest`, seulement poli pour macros : « voici un corps ». Les éditeurs vous remercient par l’indentation.

La vérification n’est pas « appelez-la et croyez », c’est **expandre** :

``` text
(macroexpand-1 '(module-when (> *energy* 10)
                  (format t "still alive~%")
                  (tick)))
```

Quelque chose comme ceci doit sortir :

``` text
(IF (> *ENERGY* 10)
    (PROGN (FORMAT T "still alive~%") (TICK))
    NIL)
```

`macroexpand-1` expandre l’appel de macro extérieur une fois. `macroexpand` répète jusqu’à ce que la forme extérieure ne soit plus un appel de macro ; il ne marche pas chaque sous-forme imbriquée. Dans notre exemple les deux s’arrêtent à `if`, laissant le `format` du corps inchangé. Commencez par `-1` pour voir chaque étape extérieure.

Ralentissez

1.  Tapez `defmacro` comme ci-dessus.  
2.  Appelez `macroexpand-1` sur une forme avec deux lignes de corps.  
3.  Assurez-vous que les deux lignes sont dans `progn`.  
4.  Seulement alors appelez `module-when` en vivant.  

Si vous allez « vivant » d’abord — vous testez la chance, pas une macro.

Pourquoi `progn` ? `if` a une forme par branche. Le corps de macro est plusieurs. Collez-les en une — `progn`. Une fonction ne fera pas ça : au moment où la fonction est appelée, le corps aurait déjà été calculé.

Mauvaise idée

N’écrivez pas une macro si une fonction suffit. Une macro est justifiée quand il faut **ne pas calculer** un argument, ou introduire un nouveau nom (`let` dedans), ou pour que l’appel ressemble à une nouvelle grammaire. « Pour que ce soit cool » est une mauvaise raison. Cool est lire votre `defun` dans une semaine.

#### 16.1.3 Une macro qui garde le réacteur

Vous voulez écrire :

``` text
(with-energy 15
  (print 'warming-up)
  (print 'ready))
```

Sens : si l’énergie est sous 15 — ne lancez pas le corps, renvoyez `'too-low`. S’il y en a assez — lancez-le, facturez l’énergie **une fois** au début. Maladroit comme fonction : le corps calculerait avant l’entrée de nouveau. Une macro :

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

`gensym` est un nom frais qui n’apparaît pas dans votre code. Le danger n’est pas l’initialiseur dans `(let ((cost ,cost)) ...)` : celui-là voit le `cost` extérieur. La capture arrive dans le corps inséré. Avec assez d’énergie, `(let ((cost 99)) (with-energy 15 cost))` doit renvoyer 99 ; une macro dangereuse avec une variable interne nommée `cost` renverrait 15. C’est **capture**. Elle attend déjà à la quatrième ligne. Habitude : les noms internes de macro passent par `gensym`.

Ce qui vient de se passer

`(gensym "COST")` renverra quelque chose comme `#:COST1234`. Laid dans l’expand. Mais il ne collisionnera pas avec votre `cost`. Laid vaut mieux que silencieusement faux.

Vérification :

``` text
(defparameter *energy* 10)
(macroexpand-1 '(with-energy 15 (print 'boom)))
(with-energy 15 (print 'boom))
; TOO-LOW
*energy*
; 10
```

L’énergie n’a pas été facturée — le corps n’a pas vécu. Maintenant `*energy*` = 20, `with-energy` 15 de nouveau — le corps vit, énergie 5.

Quête M.L1 · Lisp

`module-when` et `macroexpand-1` sur une forme avec **deux** expressions dans le corps. En commentaire — ce qui arriverait si vous oubliiez `progn`.

Quête M.L2 · Lisp

`with-energy` : pas assez d’énergie — `'too-low` et `*energy*` ne change pas ; assez — le corps et la facture. Vérifiez les deux. Le compteur `cost` par `gensym`, pas « eh mon nom est rare ».

#### 16.1.4 Quand une macro glitche : calculé deux fois

Un classique :

``` text
(defmacro twice-wrong (x)
  `(+ ,x ,x))
```

Un appel `(twice-wrong (tick))` substitue `(tick)` **deux fois** : deux ticks, pas un. Si `tick` écrit dans `*energy*`, la station perd double. Expandrez — vous voyez des jumeaux.

Correct : d’abord un nom dans `let`, puis le nom deux fois.

``` text
(defmacro twice-right (x)
  (let ((g (gensym "X")))
    `(let ((,g ,x))
       (+ ,g ,g))))
```

`(twice-right (tick))` → un `tick`, additionner la valeur à elle-même. Pas deux ticks.

Ralentissez

Après chaque macro demandez : **si l’argument est une forme avec effet de bord, combien de fois tournera-t-il ?** Si pas une fois — il faut presque toujours `let` + `gensym`. Ce n’est pas paranoïa. C’est un capteur de fuite.

![Deux copies d’une commande. Deux travaux. L’expansion copie les formes ; l’exécution les lance plus tard. Une liaison let peut réutiliser une valeur calculée.](assets/11-macro.jpg)

Deux copies d’une commande. Deux travaux.
L’expansion copie les formes ; l’exécution les lance plus tard. Une liaison let peut réutiliser une valeur calculée.

#### 16.1.5 Macros que vous avez déjà mangées sans savoir

`defun` est une macro (sur quelque chose de plus bas). `loop` est une macro, tout un langage. `with-open-file` est une macro : ouvrir, faire le corps, fermer même si tombé. `setf` est une macro. Vous les utilisez depuis la semaine 1.

Java ne peut pas ça. Il a annotations, codegen, lombok, processeurs — galaxies voisines. C’est pourquoi en Java vous écrivez plus de lettres, et en Lisp vous écrivez parfois un nouveau mot du langage. Ne traînez pas les macros dans une tête Java comme « il me faut ça au travail ». Au travail vous avez Spring. Une macro est pour que le cerveau sache que la grammaire n’est pas une vache sacrée.

SICP · n’ouvrir que si ça démange

« Code comme données » est le cœur de SICP et Lisp. Si ça démange pourquoi `eval` et quote — allez là, les morceaux sur quotation. Pas au lieu de ce chapitre : d’abord votre propre `module-when`, puis Abelson.

### 16.2 CLOS : objets dont les méthodes vivent dehors

En Java : classe `Task`, dedans méthodes `complete()`, `getTitle()`. L’objet porte données et verbes.

En CLOS : la classe porte **slots** (champs). Les verbes vivent en **fonctions génériques**. Une fonction `status`, plusieurs méthodes : pour le réacteur, pour l’antenne, pour « n’importe quoi ». Quand vous appelez `(status x)`, Lisp regarde la classe de `x` et choisit une méthode.

Ce n’est pas « pire que Java » et pas « mieux ». C’est un centre différent : le verbe compte plus que le passeport de l’objet. Pratique sur la station : vous appelez `status` tout le temps, et les gadgets sont différents.

#### 16.2.1 Une classe — un plan de slots

``` text
(defclass module ()
  ((name :initarg :name
         :accessor module-name)
   (energy :initarg :energy
           :initform 0
           :accessor module-energy)))
```

`defclass` — déclarer une classe. Nom `module`. `()` — pas de parents (encore). Puis slots :

- `:initarg :name` — à la création vous pouvez dire `:name "reactor"`.
- `:accessor module-name` — Lisp écrira un lecteur et un écrivain. Pas un getter de trois lignes.
- `:initform 0` — si vous n’avez pas dit énergie, ce sera 0.

Créez :

``` text
(defparameter *reactor*
  (make-instance 'module :name "reactor" :energy 80))

(module-name *reactor*)
; "reactor"

(module-energy *reactor*)
; 80

(setf (module-energy *reactor*) 75)
```

`make-instance` — comme `new`, seulement le mot est plus honnête : une instance. `setf` avec un accesseur — comme un setter, seulement sans `setEnergy` séparé.

Ce qui vient de se passer

`*reactor*` n’est maintenant pas un nombre et pas une alist. C’est un objet. `describe` dans le REPL montrera les slots, si vous avez oublié ce qui est dedans :

``` text
(describe *reactor*)
```

Utile quand il y a cinq slots et la mémoire glitche déjà.

Sans accesseur vous pouvez `(slot-value obj 'energy)` — brut, comme ouvrir un panneau au tournevis. Un accesseur est une porte normale. `slot-value` — quand vous écrivez de l’infrastructure. Dans les quêtes de ce chapitre — accesseur.

#### 16.2.2 Fonction générique et méthode

``` text
(defgeneric module-status (m)
  (:documentation "A string for the panel. One verb, different gadgets."))

(defmethod module-status ((m module))
  (format nil "~a energy=~a"
          (module-name m)
          (module-energy m)))
```

`defgeneric` — « il y aura une fonction `module-status` d’un argument ». Vous pouvez le sauter : le premier `defmethod` démarre parfois le générique lui-même. Explicite est plus honnête, comme un README.

`((m module))` — paramètre `m`, et il est **spécialisé** sur classe `module`. Pas un type Java au sens compilateur. Choix de méthode au runtime : quelle classe est arrivée, cette méthode.

``` text
(module-status *reactor*)
; "reactor energy=75"
```

Maintenant un enfant — une antenne, qui a aussi un niveau de signal :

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

`antenna (module)` — une antenne **est** un module. Elle hérite des slots nom et énergie. La méthode pour `antenna` est **plus spécifique**, donc c’est celle qu’on prend. Pour un `module` nu — la générale.

Ralentissez

En Java vous écririez `Antenna extends Module` et `@Override status()`. En CLOS l’override vit pas dans la classe mais dans un `defmethod` séparé. Vous pouvez laisser la classe tranquille et ajouter des méthodes dans un autre fichier. C’est bizarre si vous venez de Java. C’est normal si vous pensez en verbes : « une façon de plus de montrer le statut ».

#### 16.2.3 Plusieurs arguments — pas seulement « cet objet »

En Java une méthode appartient à une classe. En CLOS vous pouvez spécialiser **plusieurs** arguments. Un geste d’enseignement, pas une thèse :

``` text
(defgeneric dock (ship port))

(defmethod dock ((ship module) (port module))
  (format nil "~a -> ~a" (module-name ship) (module-name port)))
```

Puis vous ajouterez une méthode `(dock (ship shuttle) (port airlock))` — texte différent. Choix par **paire** de classes. En Java c’est danses visitor. Ici — un deuxième paramètre dans `defmethod`. Pas exigé dans la quête. Exigé de voir une fois, pour que « le modèle objet » n’ait pas l’air d’une copie de Java.

#### 16.2.4 `call-next-method` : ne copiez pas le parent à la main

``` text
(defmethod module-status :around ((m module))
  (let ((s (call-next-method)))
    (if (<= (module-energy m) 0)
        (concatenate 'string s " ALARM")
        s)))
```

`:around` — un emballage autour des autres méthodes. `call-next-method` — « fais ce qu’elles auraient fait de toute façon ». Puis nous avons ajouté `ALARM` si l’énergie est zéro.

Il y a aussi `:before` et `:after` — avant et après la primaire. Pour l’étude, `:around` ou une méthode simple sur l’enfant suffit. Ne construisez pas un combinateur de cinq étages la première soirée. La station tient au ruban adhésif, pas au MOP.

#### 16.2.5 Plusieurs parents à la fois. Java ne peut toujours pas

En Java une classe a un `extends`. Puis autant d’`implements` que vous voulez — mais ce sont **interfaces** : promesses avec (presque) pas d’état. Il n’y a pas deux vrais pères avec slots. Vous écrivez `extends Module implements Powered, Radio` puis à la main triez quoi va où.

CLOS permet plusieurs parents **comme classes** :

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

`comm-antenna` est un module, et puissance, et radio. Slots `energy`, `watts`, `freq` tous présents. Pas « faire semblant d’être une interface ». Les ancêtres sont réels.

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

La méthode `module-status` pour `module` marche déjà : une antenne **est** un module. Vous pouvez ajouter une méthode spécialement pour `comm-antenna` ou pour `powered` — le générique choisira la plus adaptée.

L’ordre des parents compte. Lisp construit une **liste de précédence de classes** (CPL) : qui est plus spécifique, quel `:initform` de slot prendre, quelle méthode est plus proche. Si deux grands-pères partagent un nom de slot — il y aura une règle, pas une loterie. Common Lisp spécifie ses propres règles d’ordre CPL. Vous n’avez pas à mémoriser l’algorithme. Vous devez : `(sb-mop:class-precedence-list (find-class 'comm-antenna))` dans le REPL si soudain on ne sait pas **quelle** méthode a été choisie.

``` text
(sb-mop:finalize-inheritance (find-class 'comm-antenna))
(mapcar #'class-name
        (sb-mop:class-precedence-list (find-class 'comm-antenna)))
; (COMM-ANTENNA MODULE POWERED RADIO ... STANDARD-OBJECT ... T)
```

`sb-mop` est le package protocole métaobjet de SBCL ; cet appel n’est pas une fonction ANSI Common Lisp. D’autres implémentations exposent leur MOP différemment. `finalize-inheritance` rend l’information d’héritage de la classe disponible avant la requête.

`STANDARD-OBJECT` et `T` sont ancêtres de ces classes. Vous ne les avez pas écrits. Les points ci-dessus représentent de possibles classes internes d’implémentation ; la liste complète exacte peut dépendre de l’implémentation Lisp. Si `POWERED` est avant `RADIO` dans la liste — c’est ainsi que vous les avez mis dans `defclass`. Échangez-les — ils s’échangent. Ce n’est pas un bug. C’est un levier.

Ralentissez

Java : un père, beaucoup de plaques « je peux faire ceci ».  
CLOS : plusieurs pères, slots et méthodes de tous.  
Un diamant « deux grands-pères → un petit-enfant » est interdit pour classes en Java précisément parce que c’est effrayant. En CLOS ce n’est pas interdit : l’ordre dans `defclass` et la CPL règlent la bagarre. Ce n’est pas « mieux pour Spring ». Ceci **existe**, et dans beaucoup de langages encore non. Python peut un peu. Java — non. C# — non. Souvenez-vous-en comme capteur : « le modèle objet » n’égale pas « comme en Java ».

Mauvaise idée

Ne construisez pas un pedigree de six étages « parce que vous pouvez » pour l’étude. L’héritage multiple se transforme facilement en cale où personne ne se souvient de quel `status` c’est. Deux ancêtres de sens différents (`powered` et `radio`) — ok. Deux ancêtres qui veulent tous deux être « le module principal » — une odeur. Comme microservices : possibilité n’est pas nécessité.

Quête C.L5 · Lisp

Une classe avec **au moins deux classes parentes directes** : par exemple `powered` + `radio`, ou `module` + `powered`. Faites une instance, vérifiez `typep` sur chaque ancêtre, lisez les slots des deux côtés. En commentaire une phrase : ce que Java n’a pas pour ceci (pas « une interface », mais exactement **deux classes parentes avec slots**).

Quête C.L6 · Lisp

`(sb-mop:class-precedence-list (find-class 'comm-antenna))` — ou votre classe. Notez les noms. Échangez les parents directs indépendants dans `defclass` et répétez. Après chaque définition, appelez `(sb-mop:finalize-inheritance (find-class 'comm-antenna))` avant de lire la CPL. Même des parents indépendants vides changent l’ordre. Si ça n’a pas changé, vérifiez que la nouvelle définition a tourné et que vous avez interrogé la bonne classe dans le même package.

Mauvaise idée

N’apprenez pas « tout CLOS » comme table de multiplication. `defclass`, `make-instance`, accesseur, `defgeneric`/`defmethod`, un enfant — déjà plus qu’il faut pour ne pas vous taire en entretien Lisp (rare), et pour que les classes Java aient l’air d’**une** façon, pas la seule.

#### 16.2.6 Une station d’objets, pas de globaux

Dans le journal MODULE le monde vivait dans `*energy*` et `*here*`. C’est bien pour un jeu de trois écrans. Quand il y a cinq entités, les globaux commencent à mentir : l’énergie de qui, quel compartiment.

Une esquisse, pas tout le moteur :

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

Une liste d’objets. `mapcar` sur le verbe `module-status`. Chaque objet sait répondre, parce que la méthode a été choisie par classe. En Java c’est `for (Module m : list) m.status()` — même geste, autre adresse pour le verbe.

Quête C.L1 · Lisp

Classe `module` avec slots nom et énergie. `make-instance`, changer l’énergie par l’accesseur, `module-status` imprime les deux. Pas besoin de mettre `describe` en commentaire — en vivant dans le REPL.

Quête C.L2 · Lisp

Classe `antenna` enfant de `module`, slot `signal`. Son propre `module-status`. Deux objets dans une liste, `mapcar #'module-status` — deux chaînes différentes, un verbe.

Quête C.L3 · Lisp

Une méthode `:around` ou une fonction séparée `alarm-p` : énergie 0 — le statut a `ALARM`. Un réacteur à 0 et une antenne à 0 se plaignent tous deux. Pas copier-coller de deux `if` dans deux méthodes, si vous connaissez déjà `call-next-method`. Sinon — deux `if`, mais écrivez en commentaire en quoi c’est pire.

### 16.3 Macro + CLOS : ne les mélangez pas la première nuit

Vous pouvez écrire une macro `define-module` qui s’expandre en `defclass` + une méthode. La deuxième soirée. La première — **non**. D’abord chaque outil séparément. Sinon un bug : on ne sait pas si la macro, CLOS, ou vous est coupable.

Un ordre qui n’explose pas :

1.  Fonctions et listes (vous déjà).
2.  Une macro que vous avez expandée et **lu** l’expand.
3.  Une classe, une méthode.
4.  Un enfant.
5.  Seulement alors « une macro écrit defclass ».

Loi de la station

Si vous n’avez pas lancé `macroexpand-1` — vous n’avez pas une macro, vous avez de l’espoir. Si vous n’avez pas appelé `describe` sur une instance — vous n’avez pas une classe, vous avez un `defparameter` avec un objet que vous avez peur d’ouvrir.

### 16.4 Comment ceci rime avec Java, sans sermon

- Une classe Java ≈ une classe CLOS + méthodes **clouées** dessus. Les méthodes CLOS vous pouvez les ajouter dans un autre fichier.
- Une `interface` Java ≈ « un ensemble de génériques », mais Java exige que la classe **déclare** qu’elle peut. CLOS n’exige pas de déclaration : une méthode pour une classe peut être définie à côté.
- Java a déjà `try-with-resources` pour ouvrir et fermer fiablement une ressource. Lisp utilise `with-open-file`. Les macros diffèrent en vous laissant ajouter d’autres constructions de contrôle vous-même ; Java ne manque pas de fermeture automatique de fichier.
- `record` en Java 21 — slots sans cérémonie. Plus proche de `defclass` avec accesseur que d’un vieux JavaBean de cent lignes.
- Spring `@Service` n’est pas une macro, bien que le **sentiment** de « ils ont étendu le langage avec une annotation » soit semblable. Ne mentez pas en entretien qu’une annotation = une macro. Galaxies voisines.

On ne demandera pas ceci en entretien Java. Ça se posera dans la tête : un objet n’est pas la seule religion. Quand en Java vous rampez dans visitor ou sérialisation « duck », souvenez-vous `defgeneric`. Quand vous copiez le même try/catch pour la dixième fois — souvenez-vous qu’en Lisp ç’aurait été une macro, et en Java — une méthode avec lambda. Et écrivez la méthode avec lambda, n’attendez pas les macros d’Oracle.

### 16.5 Casse typique

**La macro ne s’expandre pas, elle est appelée comme fonction.** Vous avez oublié `defmacro`, écrit `defun`. Alors les arguments se calculent d’abord. `when` devient un piège. Regardez `macro-function` :

``` text
(macro-function 'module-when)  ; a function or NIL
```

`NIL` — ce n’est pas une macro.

**`comma not inside backquote`.** Une virgule en code ordinaire. Le backquote s’est perdu.

**Mauvais mot-clé d’initialisation.** `:initarg :name`, et vous créez avec `:title`. Un initarg non reconnu signale normalement une erreur ; il ne met pas silencieusement `nil` dans le slot. Dans notre `module`, omettre `:name` laisse le slot nom non lié, parce qu’il n’a pas de `:initform`. Le lire signale alors `unbound-slot`. Les noms sont des étiquettes, pas « allez tu as compris ».

**`there is no applicable method`.** Vous avez appelé un générique sur un nombre ou sur `nil`. Il y a une méthode pour `module`, autre chose est arrivé. `(class-of x)` dans le REPL.

**L’enfant ne voit pas le slot.** Une faute dans le nom du parent. Dans SBCL, `(defclass antenna (modlue) ...)` peut laisser `modlue` comme superclasse référencée en avant. Finaliser la classe ou créer une instance échoue alors jusqu’à ce que cette superclasse soit définie ; le parent voulu est `module`. Parenthèses autour du parent exigées : `(module)`, pas `module` seul dans certaines dispositions du cerveau. Écrivez comme l’exemple.

Quête M.L3 · Lisp

Cassez `twice-wrong` via `(twice-wrong (tick))` (ou un compteur `incf`). Montrez en commentaire : deux effets de bord. Réparez via `twice-right`. `macroexpand-1` des deux.

Quête C.L4 · Lisp

Station : classe `station`, un slot qui est une liste de modules, fonction `station-report`. Au moins deux modules de classes différentes. Imprimez le rapport. Ce n’est pas tout le journal MODULE — c’est un panneau d’objets.

Cachez-le sur GitHub

Dossier `macros-clos/` : `when.lisp`, `energy-mac.lisp`, `modules.lisp`. README : comment charger dans SBCL (`(load ...)` dans l’ordre). Collez un `macroexpand-1` dans le README comme preuve que vous avez expandé, pas seulement appelé.

Sabotage du dimanche

Écrivez une macro `dountil-energy` (pendant que l’énergie est au-dessus de N, faire le corps). Expandrez. Ne lancez pas sans expand : facile d’attraper une boucle infinie si la condition est fausse. `Ctrl+C` dans SBCL est votre combinaison spatiale.

### 16.6 Un programme qui ne demande pas un redémarrage

En Java la boucle est : écrit → `javac` ou Maven → construit un jar → arrêté le serveur → téléversé → démarré → vous priez que `main` soit le bon. Sur téléphone c’est pire : APK, installer, flèche verte, l’activité naît de nouveau. Hot swap dans l’IDE glitche parfois. « Réécrire une méthode sur un objet vivant » le langage ne le promet pas comme fonctionnalité standard du langage.

Common Lisp en fait une partie du développement interactif normal. Le REPL n’est pas un jouet de semaine un. C’est **le même** monde où le programme tourne. `defun` et `defmethod` ne « compilent pas le projet ». Ils remplacent une fonction **dans une image déjà vivante**.

``` text
(defmethod module-status ((m module))
  (format nil "~a energy=~a"
          (module-name m)
          (module-energy m)))

(module-status *reactor*)
; "reactor energy=75"
```

Ne quittez pas SBCL. Ne chargez pas le fichier « de zéro » si vous ne voulez pas. Tapez juste une méthode **différente** :

``` text
(defmethod module-status ((m module))
  (format nil "[~a] ~a%"
          (module-name m)
          (module-energy m)))

(module-status *reactor*)
; "[reactor] 75%"
```

Le même objet `*reactor*`. Le même processus. Un nouveau verbe. Pas de `mvnw`, pas de « attends, Gradle télécharge ». La station n’a pas redémarré. Le capteur a échangé son firmware à la volée.

Même avec une fonction ordinaire : vous avez redéfini `tick` — le prochain appel est déjà nouveau, les globaux sont en place. Cassé — redéfinissez de nouveau. L’image se souvient des données. Vous changez le comportement.

Ce qui vient de se passer

C’est de la programmation interactive, pas « une console pour toucher des plus ». Vous ne reconstruisez pas le monde. Vous le réparez pendant qu’il est allumé. Emacs a vécu ainsi des décennies : vous redéfinissez une fonction — l’éditeur est déjà différent, la session est la même. Pas un accident que ce livre ait été écrit dans Emacs. Récursion, oui. Encore.

Presque nulle part ailleurs n’est ainsi maintenant. Smalltalk pouvait. Certaines images Erlang/Elixir hot-swapent un module, mais c’est une autre religion. Python « relancer la cellule notebook » est un cousin, plus râteaux avec objets déjà créés. Java HotSwap dans le débogueur — parfois, si la signature de méthode n’a pas changé, et pour ne pas vous détendre. Lisp n’en fait pas un truc de débogueur. C’est une façon d’**écrire**.

Ralentissez

1.  Créez `*reactor*`, appelez `module-status`.  
2.  Pas de `(quit)`. Tapez un nouveau `defmethod`.  
3.  `module-status` de nouveau sur **le même** objet.  
4.  Si vous avez vu la vieille chaîne, vérifiez l’image, le package, le spécialiseur de méthode, et toute méthode plus spécifique. Une redéfinition `defclass` ordinaire met à jour les instances existantes ; elle ne les laisse pas automatiquement dans une « vieille » classe séparée. Vérifiez `(class-of *reactor*)`, puis la méthode de nouveau.

Quête I.L1 · Lisp

Un objet vivant, deux `defmethod` d’affilée sans quitter SBCL. En commentaire : ce qui est resté même (données) et ce qui a changé (le verbe). Si ça n’a changé qu’après `make-instance` de nouveau — vous avez fait le mauvais exercice, vous avez redémarré la station.

### 16.7 Cent millions de miles et un REPL

Parfois cette histoire se raconte comme « un satellite a quitté l’orbite, ils se sont connectés, ils l’ont patché ». Plus près de la vérité — encore plus étrange.

1.  Sonde NASA **Deep Space 1**, loin de la Terre (dizaines de millions de miles, délai aller-retour — dizaines de minutes, pas « un ping de la pièce voisine »). À bord, l’expérience Remote Agent : un morceau d’autonomie, écrit surtout en Common Lisp (Harlequin Lisp sur VxWorks). Pas un REPL d’enseignement. Un vrai. Sur matériel valant plus de cent millions de dollars.

Le logiciel devait lancer la sonde plusieurs jours seul. Au sol on l’a lancé des mois, un morceau on l’a même « prouvé » avec un vérificateur de modèle. Le deuxième jour un événement attendu n’est pas arrivé. Une course qui n’était **jamais** apparue en tests : un deadlock. On ne peut pas flasher le firmware comme une application téléphone : le courrier ne va pas à Mars, et la cérémonie « compiler — mettre en jar — téléverser — redémarrer `main` » ici coûte de la lumière et le risque de perdre la machine.

Il y avait un REPL à bord. De la Terre, par les antennes Deep Space Network, on a demandé un backtrace : qui attend qui. On a trouvé le blocage. Pas « on a reconstruit le projet ». On a touché manuellement l’événement que le code attendait — et l’agent a continué. Ron Garret, qui raconte ceci, le dit droit : sans une boucle « lire — calculer — imprimer » sur le navire, on n’aurait pas patché cette chose.

Loi de la station

C’est pourquoi au chapitre un la fenêtre noire n’était pas un jouet. Le même geste que `(+ 2 3)` : un langage vivant près de données vivantes. Sur DS1 les données étaient une station au prix d’une petite ville. Les vôtres sont `*reactor*`. Même rituel. Échelle différente.

Dans le compte personnel de Ron Garret, des décisions de gestion avaient réduit Remote Agent à une courte expérience avant qu’il vole. Son succès technique n’a pas restauré la position de Lisp au JPL. C’est l’évaluation d’un participant, pas la position officielle NASA. Ce n’est pas une morale de « Lisp a gagné ». C’est une morale de « un langage où un programme n’est pas un binaire sacré mais une conversation sauve parfois du matériel qu’on ne peut pas atteindre des mains ». La station MODULE est inventée. DS1 non. Source du conte : le texte de Garret **Lisping at JPL** et son exposé sur déboguer depuis soixante millions de miles.

Ne mentez pas en entretien que « j’ai patché un satellite ». Mentez moins : « en Lisp on peut redéfinir une méthode sans tuer le processus ; c’est ainsi qu’on a un jour débogué une sonde ». C’est assez pour que la personne en face sourie ou demande sur `HotSwap`. Les deux résultats sont bons.

### 16.8 Lisp et intelligence artificielle, l’originale

John McCarthy a inventé Lisp en 1958 pas pour nourrir les juniors Java. Pour parler à une machine de **symboles** : pas seulement nombres, mais listes, règles, « si ceci — alors cela ». Pendant vingt ou trente ans Lisp a été la langue native de l’intelligence artificielle. MIT, Stanford, systèmes experts, « machines Lisp » Symbolics — ordinateurs séparés, parce que les ordinaires haletaient alors.

L’idée était belle : intelligence comme manipulation de symboles. Code = données, une macro étend le langage pour la tâche, un REPL laisse aiguiser une pensée sans reconstruire le monde. Sur papier et au labo ça marchait. En pratique on a fait face à des limites du matériel et des méthodes elles-mêmes. Peu de mémoire, un ramasse-miettes sur machines de ce jour — un luxe, la recherche symbolique explose combinatoirement plus vite qu’on peut acheter un autre kilo-octet. Les promesses couraient souvent devant ce qui pouvait être livré. Un autre kilo-octet n’a pas résolu chaque problème.

Puis l’hiver est venu : l’argent est parti, les machines Lisp ont fait faillite, l’industrie était suralimentée de promesses. Pas parce que les parenthèses sont bêtes. Limites techniques, attentes gonflées, coûts de livraison, et support rétrécissant ont tous joué un rôle. C’est une courte esquisse historique, pas une explication à cause unique.

Sur la boîte séparément, parce que ce n’est pas une métaphore. Une machine Lisp Symbolics — un ordinateur séparé, pour que le ramasse-miettes et les listes n’aient pas honte du matériel maison. Coûtait autant qu’une voiture décente. Un PC bureau ordinaire de la même année mangeait Lisp lentement et avec ressentiment. Quand on promettait « intelligence artificielle pour lundi », lundi il s’avérait qu’il n’y avait pas assez de mémoire pour des règles sur tout le monde, et la combinatoire si-alors grandit plus vite que la facture. On pouvait acheter une autre machine Lisp. On ne pouvait pas acheter un autre monde en kilo-octets. Mais les ennuis de l’industrie n’étaient pas juste un manque de mémoire : attentes de marché et coût de déploiements utiles comptaient aussi. Les parenthèses n’ont pas signé les factures.

Maintenant « IA » est de nouveau sur les affiches, seulement la boîte est différente : cartes vidéo, tenseurs, statistiques, pas un système expert à règles.

Le matériel est devenu beaucoup plus capable. L’approche n’est pas la même — et c’est bien. Lisp de ceci n’a pas à redevenir un langage d’offres. Il a déjà fait l’essentiel : montré qu’un programme peut être **plastique**. Une macro, CLOS avec plusieurs parents, une méthode qu’on change pendant que l’objet est vivant, une sonde qu’on ne redémarre pas pour une course — branches d’un arbre. McCarthy a planté l’arbre, les labos IA l’ont arrosé à travers booms et hivers.

Ralentissez

Si on demande « Lisp est mort, non ? » — ne défendez pas les offres. Dites : la recherche IA précoce a grandi dessus, l’enthousiasme commercial a plus tard refroidi pour plusieurs raisons, et les idées (REPL, code comme données, image vivante) ont rampé dans d’autres langages en morceaux. Java a pris objets et ramasse-miettes, n’a pas pris macros, n’a pas pris plusieurs parents, n’a pas pris hot-swap d’une méthode. Morceaux, pas l’arbre. C’est pourquoi quarante minutes de parenthèses dans ce livre ne sont pas nostalgie pour CV. C’est regarder l’arbre, pas seulement les meubles IKEA.

Ce livre a été écrit dans Emacs. Beaucoup de la fonctionnalité de l’éditeur est écrite en Emacs Lisp ; vous pouvez ajouter une commande sans redémarrer l’éditeur. Un livre sur un langage vivant, écrit dans un éditeur avec un langage vivant. La station aime ces boucles.

### 16.9 Pourquoi Lisp alors. Un résumé, pas un sermon

Mettez-le sur un panneau avant qu’il se disperse en chapitres :

- **Code est données.** Vous pouvez construire une liste, la démonter, la nourrir à une macro. Le langage n’est pas fermé par un comité. Vous étendez la grammaire quand un geste se répète. En Java pour ça vous avez annotations, codegen, lombok — galaxies voisines, plus une cérémonie de build.
- **Une macro calcule des formes, pas des valeurs.** C’est pourquoi `when` et `with-open-file` existent. C’est pourquoi `(twice-wrong (tick))` est dangereux. C’est pourquoi `macroexpand-1` est un capteur, pas érudition.
- **CLOS : le verbe dehors.** Une méthode n’est pas clouée à une classe pour toujours. Plusieurs parents avec slots — oui, en 2026 Java ne le fait toujours pas. Plusieurs arguments sur un générique — oui. `call-next-method` — pas copier-coller de papa.
- **Image vivante.** Vous avez redéfini `defmethod` — la station est déjà différente, les objets sont les mêmes. Programmation interactive, pas « une console pour Hello ». Presque nulle part ailleurs ne vous nourrit encore à la cuillère ainsi.
- **IA.** Lisp a été un langage majeur de l’IA précoce. Les hivers avaient des causes techniques et économiques, pas une parenthèse coupable. Les parenthèses survivent aux hivers mieux que les subventions.
- **DS1.** Un REPL sur une sonde. Une course. Un backtrace au délai lumière. Un patch sans « téléverser l’APK ». Pas un conte sur un satellite tombant — un compte par un participant du projet.

Pourquoi un junior Java a-t-il besoin de ceci ? Pas pour écrire Spring en CLOS. Pour voir le **bord** d’un langage : qu’est-ce qui est un choix en Java, et qu’est-ce qui est habitude d’industrie. Quand un motif de flux de contrôle personnalisé se répète au-delà des constructions intégrées du langage, souvenez-vous une macro. Quand un `extends` d’un père ne suffit pas — souvenez-vous que c’est une limite Java, pas physique. Quand Gradle passe cinq minutes à construire pour changer une chaîne de statut — souvenez-vous `defmethod` dans le même REPL. Quand on dit en entretien « un vrai langage est Java » — vous pouvez hocher : il vous nourrit. Et avoir en poche quarante minutes qui nourrissent la curiosité.

Un langage peut être bizarre **et** utile pour une tête. Nous montrons ça avec une station qui fuit et la sonde d’autrui.

Cachez-le sur GitHub

Dans le README du dossier `macros-clos/` trois preuves, pas slogans : sortie `macroexpand-1` ; `typep` sur un objet avec deux parents ; deux `module-status` différents sur la même instance sans `(quit)`.

### 16.10 Quoi ne pas prendre au travail demain

Ne réécrivez pas Spring en CLOS. Ne macroez pas chaque éternuement en Lisp d’enseignement. Faites :

- pouvoir lire `macroexpand-1` ;
- distinguer « ne pas calculer l’argument » de « calculer et passer » ;
- créer une classe avec slots et deux méthodes d’un verbe ;
- savoir que plusieurs parents en CLOS sont normaux, en Java non ;
- une fois redéfinir une méthode **sans** tuer le processus ;
- ne pas mentir qu’une classe Java et une classe CLOS sont le même mot ;
- si IA surgit — ne mélangez pas 1958-avec-parenthèses et 2026-avec-cartes-vidéo, mais souvenez-vous de quel premier atelier c’était.

C’est assez pour que les macros n’aient pas l’air d’espace extérieur, et les objets Java n’aient pas l’air d’une religion. La station MODULE après ceci fuit toujours. Les fuites ont juste obtenu **des types de gadget**, et le langage a obtenu **de nouveaux mots**. Le ruban adhésif n’est allé nulle part. La sonde, au cas où, a aussi un jour tenu sur plus que ruban adhésif. Aussi sur un REPL.

### 16.11 Si on demande à dîner pourquoi il vous faut des parenthèses

Une réponse courte, pas de cours et pas de honte sur Java.

Lisp est un langage où un programme n’est pas cloué à un fichier sur disque. Une macro étend la grammaire. CLOS permet plusieurs parents, ce que Java ne fait toujours pas avec classes. Vous pouvez changer une méthode pendant que l’objet est vivant. La recherche IA précoce a aussi grandi là-dessus, à travers booms et hivers. Une sonde l’a aussi un jour lancé, pendant que les gens sur Terre lisaient son backtrace.

Vous n’avez pas besoin de ceci pour passer Spring. Vous en avez besoin pour ne pas prendre Spring pour physique. Physique — un ordinateur obéit à des instructions exactes. Spring est une façon d’emballer ces instructions. Les parenthèses en sont une autre. Les deux honnêtes. Une vous nourrit. La deuxième ne vous laisse pas vous ennuyer. Le livre l’a promis dès la page de titre.

Si après ce chapitre vous voulez jeter Java — non. Les huskies vous réveilleront toujours à sept heures, et l’offre sera toujours Java. Si après ce chapitre vous voulez jeter Lisp — non plus. Les quarante minutes ne sont allées nulle part. Vous savez juste maintenant **où** elles vont : dans l’arbre, pas dans une annotation de plus.

## 17 Laboratoire : plus de Java à la main

Spring n’entre pas dans ce chapitre. Quiconque est entré — escortez-le dehors. Ici : une console, fichiers, texte faisant semblant d’être données, et une lettre dans le réseau sans framework.

Le laboratoire ne remplace pas les mois 1–2. C’est pour une soirée quand `TaskStore` est déjà vert et vous voulez toucher le fourneau à mains nues de nouveau. Dossier : `java-basics/lab/`. Commandes — comme dans le livre : Mac ou Ubuntu dans WSL. `javac`, `java`, JDK 21.

Loi de la station

Cassez chaque programme vous-même d’abord. Puis réparez-le depuis le texte d’erreur. Un laboratoire où tout a marché au premier copier-coller est une visite, pas un laboratoire.

### 17.1 Laboratoire 1. Tableau de bord de station, avec erreurs comme les gens

Nous voulons une console :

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

Après un nouveau lancement — `load` ramène les nombres du disque. Jusqu’ici ça sonne comme leçon 3. Maintenant nous y arriverons **par les fosses**.

#### 17.1.1 Fosse 0. Un main vide, pour avoir quelque chose à lancer

`StationDash.java` :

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

Si `javac` « n’est pas reconnu comme commande » — mauvaise fenêtre ou PATH. C’est le chapitre ordinateur, le compartiment PATH. Pas ce laboratoire. D’abord le fourneau.

#### 17.1.2 Fosse 1. Scanner et « il a mangé la ligne »

Nous ajoutons l’entrée. Le péché premier typique :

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

Lancez-le. Tapez `80`, Entrée. Le curseur n’attend **pas** une commande. Il imprime `you said []`. Magie ? Non.

Ralentissez

`nextInt` a mangé le nombre et **laissé** la fin de ligne dans stdin. `nextLine` a vu cette fin et était ravi : une commande vide. Ce n’est pas un bug Java « sur ma machine ». Ce sont deux façons de manger un flux : par jetons et par lignes. Mélangez-les — obtenez du vide.

La réparation, d’enseignement, pas religion :

``` text
int energy = Integer.parseInt(in.nextLine().trim());
```

Tout par chaînes. Puis analyser. Alors Entrée vous appartient, pas à un fantôme.

Deuxième réparation : après `nextInt` appelez un `nextLine()` extra pour jeter la queue. Ça marche. Facile à oublier. Pour le tableau de bord, prenez `nextLine` toujours.

Quête J.L1 · Java

Reproduisez la fosse : `nextInt` + `nextLine`, voyez les crochets vides. Puis réécrivez en `parseInt(nextLine())`. En commentaire au-dessus de `parseInt`, une ligne : **pourquoi**. Pas « c’est comme ça qu’on fait ». Pourquoi.

#### 17.1.3 Fosse 2. Une boucle qui connaît quit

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

Une ligne vide n’est pas une erreur. Une personne appuie Entrée d’ennui. `continue`. `quit` est `break`, pas `System.exit(0)` comme un canon sur une mouette.

Comparez les chaînes avec `equals`, pas `==`. Sinon dans certains lancements ça « marche » (le pool de chaînes), dans d’autres non, et vous écrirez en chat « Java a cassé ». Java n’a pas cassé. Vous avez comparé des adresses de bols.

#### 17.1.4 Fosse 3. set energy 55 — diviser la ligne

Nous voulons `set energy 55`. Trois morceaux.

``` text
String[] parts = line.split(" ");
```

Fosse : deux espaces d’affilée. `set  energy 55` donnera un morceau vide dans le tableau. Fosse : `set energy`. Pas de nombre. Fosse : `set energy lots`.

Écrivez-le honnêtement :

``` text
if (parts.length == 3 && parts[0].equals("set")) {
    String what = parts[1];
    int value;
    try {
        value = Integer.parseInt(parts[2]);
    } catch (NumberFormatException e) {
```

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

Ce qui vient de se passer

Ce n’est pas un REPL Lisp, mais le geste est le même : lire une ligne, décider, répondre, `>` de nouveau. Le tableau de bord est un REPL pour les pauvres. Nous sommes pauvres aujourd’hui.

N’avalez pas `NumberFormatException` en silence. Imprimez le morceau qui n’est pas un nombre. Le vous futur dira merci quand vous collerez un espace insécable d’un messager.

Quête J.L2 · Java

Une commande `set` pour `energy` et `oxygen`, bornes 0..100, mauvais nombres ne tuent pas le processus. Ajoutez un capteur `temp` (température du couloir, soit −20..40). Trois vérifications à la main : ok, pas un nombre, hors plage.

#### 17.1.5 Fosse 4. Un fichier. Le disque dit non

``` text
import java.nio.file.Files;
import java.nio.file.Path;
import java.io.IOException;
import java.util.List;
```

Sauvegarder en deux lignes — humain, pas JSON encore :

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

`throws IOException` — honnête. Le disque est parfois occupé, le chemin parfois fantaisie.

Charger :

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

Fosse : pas de fichier — **ne plantez pas**. Défauts. Fosse : le fichier est là, dedans `energy=abc` — nous mourrons sur `parseInt`. Attrapez-le :

``` text
try {
    energy = Integer.parseInt(...);
} catch (NumberFormatException e) {
    System.err.println("bad line: " + s);
}
```

Dans `main`, commandes `save` / `load`, chemin `Path.of("station.txt")`. C’est le dossier **courant** du processus. Pas « à côté de la source dans votre tête ». `pwd` avant `java StationDash`. Si le fichier est apparu « pas là » — vous vous teniez pas là.

Mauvaise idée

Java peut travailler avec des chemins contenant espaces ou caractères cyrilliques. Pour cette première sauvegarde, utilisez `station.txt` dans le répertoire de travail. Laissez les chemins arbitraires pour plus tard. Assez.

Un échec typique : vous avez sauvegardé, ouvert le fichier dans un éditeur, vous voyez tout, le programme charge les défauts. Cause : vous avez lancé depuis IDEA avec le répertoire de travail ailleurs. Soit imprimez `Path.of("station.txt").toAbsolutePath()` à la sauvegarde — et arrêtez de deviner.

Quête J.L3 · Java

`save` / `load` pour trois capteurs (avec température, si vous l’avez faite). Pas de fichier — défauts vivants, le message `no station.txt, using defaults`. Un nombre cassé — une ligne sur stderr, les autres capteurs vivent. Pas « tout le chargement en un catch Exception ».

#### 17.1.6 Fosse 5. Coupez main pendant que ce n’est pas encore embarrassant

Quand `main` est plus long que l’écran, tirez :

- champs d’état — une petite classe `Station` avec `energy`, `oxygen`, méthodes `statusText()`, `set(String, int)` ;
- le fichier — `StationFile.save(Station, Path)` ;
- la boucle de commandes — `main` ou `run()`.

Ce n’est pas Spring. C’est « pour ne pas vous perdre ». Le même instinct que service et repository, seulement sans annotations et sans CV.

Cassez `set` exprès : oubliez la borne supérieure. Tapez 10000. Regardez le tableau de bord glitcher. Remettez la borne. C’est du travail de laboratoire. Le rapport est un diff git, pas un essai.

### 17.2 Laboratoire 2. JSON à la main et une mention de Jackson

Le serveur dans le cours principal crachera JSON. Avant Spring il est utile de **construire une chaîne vous-même** une fois et **avoir peur** une fois.

Donné : énergie 80, oxygène 40. Nous voulons :

``` text
{"energy":80,"oxygen":40}
```

``` text
static String toJson(int energy, int oxygen) {
    return "{\"energy\":" + energy + ",\"oxygen\":" + oxygen + "}";
}
```

En Java un guillemet dans une chaîne est `\"`. Ce ne sera pas joli. Mais on voit : JSON est texte.

Fosse : un nom de compartiment.

``` text
static String roomJson(String room, int energy) {
    return "{\"room\":\"" + room + "\",\"energy\":" + energy + "}";
}
```

Entrez pièce `corridor`. Bien. Entrez pièce `cor"idor` avec un guillemet. JSON casse : la chaîne finit tôt, le mangeur de l’autre côté s’étrangle. Entrez un antislash. Même.

Ralentissez

Vous pouvez faire JSON à la main pendant que les données sont nombres et mots sans guillemets. Le moment où une chaîne vient de la rue — vous écrivez l’échappement ou prenez une bibliothèque. Sinon ce n’est pas JSON, c’est un costume d’Halloween.

Un mini-analyseur pour **notre propre** format, sans prétentions. Seulement un objet plat avec deux ints que **nous** venons d’écrire :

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

C’est un couteau d’enseignement. Il mourra sur un espace après `:`, sur un nombre négatif, sur imbrication. **Laissez-le mourir**. Vous verrez le bord du couteau.

Mauvaise idée

Ne traînez pas ce `grabInt` dans task-manager. Là c’est Jackson / Gson / ce que Spring donne. Ici c’est un couteau, pour comprendre **pourquoi** ils existent.

Jackson est une bibliothèque : objet ↔ JSON, échappement, listes, dates. Dans Maven c’est une dépendance. Dans le laboratoire il suffit de **connaître le nom** et la raison : guillemets, unicode, imbrication, ne pas inventer. Quand vous arriverez à Spring, `@RestController` cache souvent Jackson entièrement sous une couverture. La couverture n’annule pas que dessous il y a du texte.

Essayez à la main dans le tableau de bord une commande `json` — elle imprime `toJson`. Une commande `json` après `load` — les mêmes nombres, un costume différent. Ce n’est pas une base. C’est une enveloppe.

Quête J.L4 · Java

`toJson` pour trois capteurs. Vérifiez aux yeux : collez la sortie dans <https://jsonlint.com> ou tout validateur. Puis cassez-le : ajoutez un guillemet au **nom** d’un champ pièce inventé sans échappement — le validateur doit être offensé. Écrivez une phrase dans le README pourquoi Jackson existe.

### 17.3 Laboratoire 3. HTTP sans Spring : HttpClient et la cuisine d’autrui

Le réseau est des lettres. Vous pouvez envoyer une lettre **depuis** Java, pas seulement d’un navigateur.

Le package `java.net.http` est dans JDK 11+ lui-même. Pas Maven. Pas Spring. Le fourneau peut déjà.

Le service httpbin.org (ou `https://httpbin.org/get`) répond GET avec JSON : quelle URL est arrivée, quels en-têtes, d’où on a frappé. Un mur écho d’enseignement. Si httpbin est tombé (arrive) — tout GET simple vers `https://example.com` : c’est HTML, pas JSON, mais une lettre est toujours une lettre.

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

Ralentissez

`send` est synchrone : nous nous tenons à la porte, attendons l’enveloppe. Le thread Java est occupé ce temps. Pour un tableau de bord, bien. Pour mille lettres par seconde — déjà un autre quart.

`InterruptedException` est « on nous a touchés pendant que nous attendions ». `IOException` est enveloppes, DNS, Wi‑Fi tombant. Ne les attrapez pas avec un catch vide. Imprimez `e.getMessage()`.

Fosse : pas de réseau. Il y aura une exception, pas JSON. C’est un comportement correct. Attrapez-la, imprimez « le réseau n’a pas décroché », ne plantez pas sans texte.

Fosse : une faute dans l’URL. `httpbin.org/gеt` avec un « е » cyrillique — un chef-d’œuvre. Copiez latin.

Fosse : http contre https. httpbin veut souvent https. `301` / une redirection. HttpClient peut suivre une redirection, mais il faut regarder le statut. Si 301 et un corps vide — vous n’avez pas « pas obtenu JSON », vous avez obtenu un pointeur « regarde là-bas ».

Une minuscule analyse, pas d’analyseur JSON complet : trouvez `"url"` dans le corps aux yeux. Puis `indexOf`. Puis comprenez qu’à la main c’est embarrassant, et arrêtez. Le laboratoire parle d’une **lettre**, pas d’un deuxième Jackson.

Ajoutez une commande `ping` au tableau de bord : frappe httpbin, imprime seulement `statusCode`. Si ce n’est pas 200 — imprimez le code quand même. Le 503 de la cuisine d’autrui n’est pas votre bug. 404 — mauvaise porte. Vous n’obtiendrez pas 0 : un statut est toujours arrivé **si** `send` n’a pas lancé. Il a lancé — la requête ne s’est pas complétée : inspectez le type d’exception et le message. Le réseau peut encore marcher.

Mac, Windows, WSL

**Mac / WSL.** D’habitude marche juste.

**Proxy d’entreprise.** Vous pouvez obtenir un refus de connexion, une erreur TLS, ou une attente jusqu’à un timeout configuré. Ne contournez pas les restrictions d’accès : vérifiez les réglages réseau permis ou faites le laboratoire sur un réseau maison.

**Hors ligne.** Un résultat normal est une IOException attrapée. Ça compte si le message est humain.

Quête J.L5 · Java

Une classe `StationPing` ou une commande `ping` dans le tableau de bord. Imprimez le statut et les **premiers 200 caractères** du corps, pas un roman. Deuxième requête : `https://httpbin.org/status/404` — voyez 404 et ne l’appelez pas « ça a cassé sur ma machine ». Troisième : un mauvais hôte `https://no-such-module-xxxx.example` — attrapez l’exception, imprimez le type (nom de classe) et le message.

### 17.4 Laboratoire 4. Collez-le : le tableau de bord peut sauver et envoyer une lettre

Pas exigé. S’il vous reste de l’énergie : une commande `report` construit JSON à la main et… ne le POST nulle part, si vous ne voulez pas vous inscrire aux APIs d’autrui. Imprimez le JSON. À côté, une commande `ping`. Deux mondes : disque et réseau. Aucun n’est magie.

Si vous voulez POST (pas exigé pour fermer le journal) :

``` text
HttpRequest req = HttpRequest.newBuilder()
        .uri(URI.create("https://httpbin.org/post"))
        .header("Content-Type", "application/json")
        .POST(HttpRequest.BodyPublishers.ofString(toJson(energy, oxygen)))
        .build();
```

httpbin renverra votre JSON dans son JSON. Un miroir. Vous verrez **quoi** a volé, guillemets inclus. S’il a volé de travers — `toJson` est coupable, pas « HTTP ».

Mauvaise idée

Ne POSTez pas votre tableau de bord à des URLs aléatoires d’autrui « pour vérifier ». httpbin est pour ça. La prod d’autrui non. La station MODULE est déjà au ruban adhésif ; sautons les incidents.

### 17.5 Assembler le tableau de bord entier, sans héroïsme

Ci-dessous un squelette que vous pouvez taper **après** les fosses, pas au lieu d’elles. Si vous le copiez tout de suite — les fosses n’arriveront pas, les doigts n’obtiendront rien.

`Station.java` :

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

`StationFile.java` — `save`/`load` comme en fosse 4, seulement trois clés. Les noms de champs correspondent au fichier : moins de fantaisie, moins de bugs.

`StationDash.java` — une boucle `while (true)`, `split`, `quit` / `status` / `set` / `save` / `load` / `json` / `ping`.

Compiler deux ou trois fichiers dans un dossier :

``` text
javac Station.java StationFile.java StationDash.java
java StationDash
```

IDEA fait ceci avec un bouton. Le terminal le fait explicitement. Explicite est plus utile pour une soirée.

Erreur `cannot find symbol Station` — vous compilez depuis le mauvais dossier ou avez oublié un fichier dans la liste. `pwd`. `ls *.java`.

Ralentissez

Classe `Station` est état sur le comptoir. `StationFile` est le garde-manger. `HttpClient` dans `ping` est lettres. Si dans un mois quelqu’un dit « contrôleur, service, repository », vous l’avez déjà senti. Seulement sans annotations et sans chèque de paie.

#### 17.5.1 Une fosse de plus : dossier de travail d’IDEA

Run → Edit Configurations → Working directory. Si c’est la racine du projet et vous pensiez « à côté du fichier java », `station.txt` naîtra à la racine. Git verra un fichier extra. Vous ne le verrez pas dans `ls` du dossier d’étude. Les deux ont raison. Les chemins sont différents.

Imprimez le chemin absolu à la première `save`. Une fois. Puis soit vivez avec, soit réparez la configuration. Ne réparez pas ceci en copiant le fichier à la main « bon le voilà ».

#### 17.5.2 Une fosse de plus : séparateurs de ligne

`Files.writeString` écrit les caractères de fin de ligne déjà présents dans la chaîne fournie : notre `\n` reste LF sous Windows aussi. La méthode ne le transforme pas en `\r\n` elle-même. `readAllLines` reconnaît LF, CRLF et CR. S’il vous faut le séparateur plateforme, choisissez-le explicitement avec `System.lineSeparator()`.

#### 17.5.3 HttpClient un peu plus soigneusement

Un timeout, pour ne pas pendre pour toujours :

``` text
HttpRequest req = HttpRequest.newBuilder()
        .uri(URI.create("https://httpbin.org/get"))
        .timeout(java.time.Duration.ofSeconds(10))
        .GET()
        .build();
```

Un en-tête `User-Agent` est parfois demandé par des serveurs polis. httpbin ne chipote pas. La prod d’autrui chipote. Pour le laboratoire vous n’avez pas à faire semblant d’être un navigateur.

Le corps peut être énorme. `substring(0, Math.min(200, body.length()))` — les premiers 200. Sans `Math.min` vous attraperez `StringIndexOutOfBounds`, et ce sera drôle exactement une fois.

Quête J.L6 · Java

Tirez l’état dans `Station`, le fichier dans `StationFile`, laissez la boucle dans `StationDash`. Trois fichiers compilent depuis le terminal. README : les commandes compiler et lancer et un dialogue d’exemple de cinq lignes. Sans README le laboratoire n’est pas fermé — comme en semaine 4, seulement plus court.

### 17.6 Ce qui doit rester dans les doigts

- Entrée : ne mélangez pas `nextInt` et `nextLine`.
- Commandes : divisez la ligne, vérifiez la longueur du tableau.
- Fichier : pas de fichier — un défaut ; une ligne cassée — un message, pas un plantage silencieux.
- JSON : texte ; guillemets dangereux ; une bibliothèque existe pas par snobisme.
- HTTP : un client, une requête, un statut, un corps, une exception à la chute.

C’est la même cuisine que dans le chapitre ordinateur : cuisinier, comptoir, garde-manger, lettres. Seulement maintenant vous écrivez aussi les recettes.

Sabotage du dimanche

Lancez le tableau de bord depuis le terminal, pas depuis la flèche. Sauvegardez. Trouvez `station.txt` via `ls` dans **le** dossier où est `pwd`. Si le fichier n’est pas dans Finder « à côté de la source » — félicitez-vous : vous venez de sentir un processus.

Le laboratoire est fermé quand : (1) la fosse `Scanner` est reproduite de vos propres mains ; (2) `station.txt` est trouvé via `pwd`, pas via prière ; (3) JSON a été vérifié dans un validateur au moins une fois ; (4) HTTP a renvoyé un non-200 au moins une fois et vous n’avez pas paniqué. Spring peut attendre. Il ne va nulle part, malheureusement.

## Copyright et licence

Édition illustrée · octobre 2026. Texte : Evgeniy Tyurkin et Grok. Les dessins au graphite et les légendes marginales sont des dispositifs d’enseignement créés pour cette édition ; ils ne reproduisent pas de marques d’un exemplaire réel de bibliothèque. Les illustrations ont été générées avec assistance IA.

Les exemples du cours utilisent les versions et hypothèses d’apprentissage énoncées dans le texte. La relecture éditoriale et les tests d’exemples ciblés ne remplacent pas la vérification des dépendances, réglages de sécurité et comportement de déploiement dans votre propre environnement.

MIT License

Copyright (c) 2026 Evgeniy Tyurkin

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the “Software”), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
