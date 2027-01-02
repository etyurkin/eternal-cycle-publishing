---
title: "Blueprint. On a réussi !"
subtitle: "Saint-Pétersbourg, Toronto et les gens entre les deux"
author: "Evgeniy Tyurkin"
date: "18 septembre 2026"
series: "Café de la Luna Research Series"
publisher: "« Eternal Cycle » Publishing"
publication_place: "Krasnoyarsk · 1979"
copyright: "© Evgeniy Tyurkin, 2026"
edition: "0–10 · édition de l'auteur"
sale_status: "NOT FOR SALE"
language: "fr"
---
# Blueprint. On a réussi !

*Saint-Pétersbourg, Toronto et les gens entre les deux*

> Cette histoire est reconstruite de mémoire. Certains dialogues sont reproduits selon le sens plutôt que comme des citations mot pour mot. Chaque fois que je décris les motifs d'une autre personne, j'essaie de distinguer ce qui s'est passé de ma propre interprétation de la raison pour laquelle cela s'est passé.

## L'âme du projet

Quand je suis entré chez Blueprint Systems à Saint-Pétersbourg, l'entreprise se tenait déjà au bord d'une grande transition technologique. La décision avait été prise d'abandonner l'ancien client Java pour une pile .NET, et à peu près au même moment, une nouvelle équipe se formait à Toronto.

Le bureau de Saint-Pétersbourg était petit, une dizaine de personnes, surtout des développeurs Java et des testeurs. Mais l'effectif n'explique pas grand-chose. Ce petit groupe portait une part énorme de la mémoire du produit. Pas seulement la connaissance du code et de l'architecture, mais aussi les raisons, les compromis, les coins bizarres, les vieilles décisions et tous les liens invisibles entre eux.

À l'époque, je n'appelais pas encore cela un *écosystème*. Plus tard, une personne m'a appris à regarder les systèmes exactement ainsi.

Il s'appelait Israel Ben-Ishai.

Il est venu plusieurs fois à Saint-Pétersbourg avec Mike Reidl. Nous avons longuement parlé de ma vision de l'architecture de Blueprint. Il a parlé avec Sasha Utkin, avec d'autres développeurs, avec les testeurs. Et je crois qu'il a très vite compris quelque chose d'important : Saint-Pétersbourg ne contenait pas simplement des connaissances qu'on pouvait extraire, documenter et transmettre à une nouvelle équipe.

Il contenait l'âme du projet.

Je reviendrais bien des fois à cette leçon plus tard dans ma carrière. L'architecture d'un système ne s'arrête pas au code. Si l'on monte d'un niveau, le système comprend les gens, la confiance, l'historique des décisions, la culture, les clients, la direction, la géographie, et même les relations informelles entre des gens qui prennent une bière après le travail et continuent à parler du produit longtemps après la fin de l'ordre du jour.

Israel regardait les systèmes ainsi.

Je ne peux pas affirmer comme un fait que le passage à .NET visait à fermer le bureau de Saint-Pétersbourg. Mais à l'époque, je soupçonnais que cette possibilité faisait partie du tableau : construire une nouvelle équipe à Toronto, transférer les connaissances, et finir par rendre l'ancien bureau remplaçable. Au minimum, la trajectoire organisationnelle le rendait possible.

Israel s'y est opposé. Il a convaincu la direction que fermer simplement Saint-Pétersbourg ne marcherait pas. Ce qui serait perdu, ce ne serait pas seulement une base de connaissances. Le noyau serait perdu.

En conséquence, une partie de l'équipe a eu la possibilité de déménager au Canada aux frais de l'entreprise.

## Le nouveau produit

Quand je suis entré chez Blueprint pour moderniser le système, ma première proposition architecturale a été simple : couper le visage du client lourd.

L'ancien client de bureau était une grande application Java. Au lieu de tout réécrire à partir de zéro, j'ai proposé de déplacer l'interface dans le monde HTML5 en plein essor. WebKit pouvait même être emballé dans un installeur, ce qui nous donnait quelque chose de proche de la magie pour les mises à jour : lancer le client, charger la dernière version, aucun déploiement traditionnel d'application.

L'idée a été rejetée.

La principale inquiétude était Citibank, notre plus gros client, et son environnement de navigateur très ancien. Les consultants de Microsoft ont recommandé Silverlight. Leur argument était rassurant : un plugin se comporterait de façon cohérente dans tous les navigateurs, et Citibank n'aurait pas besoin de changer son environnement.

Je n'étais pas d'accord. Silverlight était arrivé comme concurrent de Flash et Flex, et la trajectoire de Flash était déjà visible. Mon argument était en gros : regardez où va le web. Dans quelques années, HTML5 poussera ce modèle dehors. Et réécrire tout le produit à partir de zéro est étrange en soi.

À ce moment-là, Microsoft a paru plus convaincant que moi.

Le directeur qui croyait que le produit pouvait être réécrit rapidement a promis à la direction une première version en environ un an. La première version vraiment fonctionnelle mais encore très brute est apparue plutôt deux ans plus tard. Il y avait de petits bogues partout, des problèmes de performance, et une pression constante pour faire rentrer la réalité dans le calendrier d'origine. Le directeur a ensuite été congédié.

Puis une des hypothèses derrière le plan Silverlight s'est aussi effondrée. L'ancien environnement de navigateur chez Citibank s'est avéré ne pas prendre en charge ce sur quoi le projet comptait. Je ne me souviens plus de la version minimale exacte d'IE, alors je ne veux pas l'inventer.

Plus tard, Microsoft lui-même s'est tourné vers HTML5 et JavaScript, et a introduit TypeScript comme moyen d'apporter dans le navigateur un modèle de programmation structurée plus familier.

L'ironie était presque parfaite.

Ma dernière grande décision architecturale chez Blueprint a été le passage de Silverlight à HTML/TypeScript.

À ce stade, nous avions déjà un prototype d'éditeur fonctionnel, la décision avait été approuvée, les tâches avaient été écrites, et les développeurs avaient commencé le travail.

Après plusieurs années, le système est arrivé là où j'avais proposé de commencer.

## Les gens

Le côté technique de Blueprint comptait, mais sans les gens, cette histoire n'a aucun sens.

Tony Higgins était, pour moi, le cerveau de Blueprint du côté de la direction. Il regardait loin devant, vers ce que le produit devait devenir des années plus tard. Nous parlions beaucoup. Tony me montrait l'avenir, et je posais cet avenir sur le système réel et lui disais si l'architecture était d'accord.

John Stetic voyait l'avenir différemment. Si Tony donnait la direction, John la transformait en vision tangible du produit. Que devait exactement voir l'utilisateur ? Comment le produit devait-il évoluer ? Quelles capacités devaient apparaître, et comment devaient-elles s'articuler ? Parfois, nous parlions tous les trois ensemble : Tony, John et moi.

Mike Reidl est devenu un ami. Quand il visitait notre bureau, Masha et moi l'emmenions dans un pub irlandais. Plus tard, dans un de ces moments merveilleusement humains, il m'a demandé si cela me dérangerait si Vera et lui commençaient à sortir ensemble.

Vera Rumyantseva testait mon éditeur de diagrammes. Nous sortions ensemble pour les pauses cigarette. Elle était le genre d'ingénieure QA qui faisait plus que trouver des bogues. Elle aidait un développeur à voir son propre système avec les yeux de quelqu'un d'autre.

Adam White dirigeait les testeurs. Jeune, drôle, parfaitement capable de mettre les pieds sur une table pendant une réunion tout en discutant sérieusement de quelque chose, puis de faire une blague une minute plus tard. L'équipe QA l'adorait. Plus tard, Adam m'inviterait chez ViB. Nous sommes toujours en bons termes.

Sasha Utkin était alors programmeur. Aujourd'hui, il est architecte chez Autodesk. Nous avons beaucoup travaillé ensemble, et en pratique, je lui ai pas mal appris. Je savais que Sasha n'avait généralement besoin que d'une direction. Ensuite, il commençait à creuser comme une taupe et finissait par arriver lui-même à la bonne réponse.

Marko Vucic a relevé de moi presque immédiatement après notre déménagement à Toronto. À ce stade, l'éditeur de base était déjà construit, et les autres éditeurs se créaient par-dessus. Nous étions assis côte à côte, et je lui expliquais l'architecture de toute l'application : base de données, API, côté serveur, éditeurs et les liens entre eux. Des années plus tard, Marko m'a dit que je lui avais paru effrayant à l'époque. Sérieux, concentré, méticuleux : « Qu'as-tu compris ? Non, pas tout à fait. Réfléchis encore. Voilà. »

Nous sommes devenus des amis proches. Notre sens de l'humour est très semblable. Marko est depuis retourné vivre en Serbie avec sa femme et son enfant.

Andrew Datars était l'architecte en chef. Son rôle dans cette histoire devient particulièrement important plus tard.

Vlad Tyuterev a rejoint la première équipe de Toronto avec une solide expérience de Silverlight et .NET. Son parcours est un bon exemple de la façon délibérée dont la nouvelle équipe se construisait autour du nouveau choix technologique.

Et puis il y avait Daniel Shevchenko.

Il a pris la photographie qui, bien des années plus tard, est devenue mon portrait LinkedIn.

## Les vendredis

Blueprint avait une merveilleuse tradition du vendredi qui précédait Dan Shimmerman. Vers trois heures de l'après-midi, le travail s'arrêtait en pratique. Bière, boissons et collations apparaissaient. Les gens restaient au bureau, parlaient, riaient, discutaient du travail et de tout le reste.

Puis Mike, Vera, Adam, Tony et moi allions souvent au bar de l'autre côté de la rue, sur Toronto Street. Marko et Sasha se joignaient plus tard. John faisait souvent aussi partie du cercle élargi du vendredi.

Ce n'était pas la « culture d'entreprise » d'une présentation RH. C'était le tissu humain réel de l'équipe.

Et c'est pourquoi j'ai fini par poser à Dan Shimmerman une question qui m'a probablement coûté mon emploi.

## La question

Sous la nouvelle direction, certaines choses qui avaient auparavant été normales ont commencé à disparaître. En particulier, une année s'est écoulée sans les primes habituelles ni les ajustements de salaire.

Pour moi personnellement, l'argent n'était pas critique. J'étais déjà bien payé.

Ce qui m'inquiétait, c'est que je voyais une équipe exceptionnellement bonne commencer à se défaire.

Lors d'une réunion générale, j'ai demandé publiquement à Dan ce qui se passait avec les primes et les révisions de salaire.

Je me souviens clairement de son regard. Froid. Et un sourire qui, pour moi, semblait prédateur. Il a dit quelque chose comme : « Je me souviendrai de toi. »

Je ne prétends pas que ce soit une citation exacte. Le sentiment du moment, en revanche, m'est resté.

De mon point de vue, j'avais posé une question sur la santé du système. De son point de vue, cela a pu sonner comme un défi public à l'autorité. Cette partie est mon interprétation.

Environ un mois plus tard, le problème a en effet été « résolu ». J'ai reçu une augmentation et une prime substantielle pour *travail exceptionnel*.

J'ai utilisé cette prime pour acheter un Fujifilm X100S.

L'appareil venait de sortir. Avant lui, il y avait eu le X100. J'ai tout de suite aimé le X100S parce qu'il me rappelait les vieux appareils FED de mon enfance.

Je l'ai apporté à la réunion du vendredi suivant pour photographier des amis et, il faut l'admettre, montrer mon nouveau jouet.

Tony l'a regardé et a dit :

« J'ai le même. »

Je ne l'ai pas cru.

« Impossible. Il vient littéralement de sortir. »

Tony a sorti son téléphone et m'a montré une photographie de son propre X100S.

Comme il s'est avéré, c'était un moment très Blueprint : « Impossible » signifiait souvent seulement « montre-moi la preuve ».

## Lutter contre la stupidité

À peu près à la même période, il y a eu une autre conversation avec Dan.

Il voulait que les documents Word générés par le produit s'affichent directement dans Blueprint au lieu d'être téléchargés et ouverts dans Word.

La réunion comprenait Dan, moi et quelqu'un du Produit. Pas Andrew, et pas Tony.

J'avais déjà construit un prototype. Techniquement, nous pouvions montrer le document à travers un iframe superposé à Silverlight. Ça marchait, mais c'était instable et architecturalement fragile. L'iframe ne faisait pas partie de Silverlight, et la frontière entre les deux promettait une longue liste de problèmes étranges.

Ma recommandation était simple : la meilleure solution était de ne rien faire.

L'utilisateur télécharge le document et l'ouvre dans Word, l'application conçue exactement à cette fin. Une réponse très Unix : que chaque outil fasse son propre travail.

Si un visualiseur intégré était vraiment obligatoire, je pouvais étudier des composants Silverlight. Mais la structure d'un document Word est complexe, et trouver un composant qui rendrait tout sans erreurs semblait improbable. J'étais prêt à faire la recherche.

Dan a insisté sur l'iframe.

J'ai de nouveau expliqué les risques.

Il a dit que ce n'était pas seulement souhaitable. C'était nécessaire.

Puis il a demandé une estimation.

J'ai dit :

« Six mois minimum pour arriver à un résultat fini. »

« Six mois ?! »

« Oui. De façon prudente. »

Ce fut la fin de la conversation.

## La photographie

Environ deux semaines après la prime est venue la réunion du vendredi où Daniel m'a dit qu'il partait chez Google.

J'étais sincèrement heureux pour lui.

« Avec ton cerveau, c'est exactement là que tu dois être. »

Nous parlions à voix basse. Je lui ai dit ce que je commençais déjà à voir : sous la nouvelle direction, Blueprint coulait, et les gens allaient commencer à partir. Je ne voulais pas partir moi-même. Le produit me semblait presque comme mon enfant. Mais je ne voulais pas non plus regarder l'équipe disparaître.

Quelqu'un a rapporté l'essentiel de cette conversation à Dan.

Je ne sais pas qui, et je ne veux pas spéculer.

Ce soir-là même, Daniel a pris mon nouveau Fuji X100S et a fait mon portrait.

Environ deux semaines plus tôt, j'avais reçu une prime pour *travail exceptionnel*.

Environ deux semaines plus tard, j'ai été licencié.

Tout l'intervalle, de la prime au licenciement, a duré environ un mois, et la photographie se situe presque exactement au milieu.

Des années plus tard, cette photographie est devenue mon portrait LinkedIn. La bannière derrière est une autre photographie faite avec le même X100S, cette fois par moi : un escargot traversant lentement le sol, avec une longue ombre s'étirant à côté de lui.

Entre ces deux photographies se trouvent maintenant deux mots :

**Systems Observer.**

Le titre n'existait pas alors.

La façon de regarder, si.

## Le jour où j'ai été licencié

J'étais malade ce jour-là.

Je suis quand même venu au bureau parce qu'il y avait une réunion importante sur le développement futur du produit.

Pendant la réunion, on m'a appelé dehors.

Tout avait déjà été préparé : Dan, un avocat, des documents, une indemnité de départ. On m'a dit la phrase dont je me souviens encore :

> « Il est venu à mon attention que vous avez des problèmes de loyauté. »

À ce stade, pour Dan, la loyauté semblait être devenue une conclusion plutôt qu'une question.

L'ironie, de mon côté, était presque l'inverse.

Je discutais parce que j'étais trop attaché au produit et aux gens.

La loyauté envers le produit et l'équipe avait été lue comme déloyauté envers le directeur.

On m'a pris mon ordinateur presque immédiatement.

Je suis sorti et me suis assis sur les marches du bureau, fumant cigarette sur cigarette.

Puis Andrew Datars a appelé.

Il a dit quelque chose comme :

« Détends-toi. Ça va. Mieux que ça. J'ai déjà un pied chez Oracle. Tu ne disparaîtras pas. »

Et soudain, il est devenu clair qu'une grande partie de cette même équipe noyau regardait déjà vers l'extérieur.

Mais cela est venu plus tard.

D'abord, il y avait eu le déménagement.

## Israel

Le licenciement était encore à des années quand la décision a été prise de relocaliser une partie de l'équipe de Saint-Pétersbourg à Toronto.

Israel a fait plus que pousser la relocalisation elle-même. Il a tout fait pour rendre la transition aussi indolore que possible.

L'entreprise a payé le travail juridique et d'immigration. Elle a payé le premier mois d'hôtel. Quand je me suis rendu compte à Toronto que je n'allais pas trouver de logement convenable dans ce mois, l'entreprise a payé deux semaines de plus.

Le plus important : Israel nous a accueillis lui-même à l'aéroport.

Il n'a pas délégué cela aux RH.

Il est venu en personne.

Ce n'est que plus tard que j'ai compris la leçon.

Si vous déplacez une partie d'un système vivant, vous ne pouvez pas penser seulement au code et aux contrats. Vous devez réduire la friction pour les gens qui portent ce système en eux.

L'architecture comprend parfois un aéroport, un hôtel, une famille et une personne qui attend à la sortie des arrivées.

## Deux semaines avant le départ

Deux semaines avant le déménagement, une situation critique s'est développée au sein de la famille.

Je ne veux pas en divulguer les détails ici. Ce qui compte pour cette histoire, c'est qu'au moment du départ, la pression émotionnelle était énorme, et le déménagement ne ressemblait plus à un plan familial ordinaire.

Je savais une chose : Eva et moi, nous partions.

Tout le reste devait se résoudre séparément.

Eva avait huit ans.

Pour elle, toute l'expérience a dû ressembler à un film avec des sous-titres manquants : emballage, valises, aéroport, avion, adultes préoccupés par des choses qu'elle ne pouvait pas pleinement comprendre, et le monde qui changeait autour d'elle.

## Saint-Pétersbourg, Helsinki, cognac

L'itinéraire était Saint-Pétersbourg, Helsinki, Toronto.

Le vol pour Helsinki durait environ deux heures. La correspondance aussi, environ deux heures.

Au duty free, j'ai acheté une bonne bouteille de cognac. Un litre, quarante pour cent.

Dans l'avion, Masha et Eva étaient assises séparément de moi. À côté de moi se trouvait un homme âgé, petit, d'Asie de l'Est. Je ne veux pas affirmer maintenant s'il était chinois ou japonais. Ce qui reste en mémoire est une image, pas un passeport.

Il n'y avait pas de gobelets.

J'ai bu quelques gorgées directement à la bouteille.

Après deux semaines de tension, la chaleur a traversé mon corps et les muscles ont enfin commencé à se relâcher.

J'ai regardé mon voisin.

Offrir à un étranger âgé une bouteille à laquelle j'avais déjà bu me semblait impoli.

Alors j'ai versé du cognac dans le bouchon de la bouteille.

Il a paru surpris, mais a accepté l'invitation et a bu.

J'ai bu de nouveau.

Puis je lui ai versé un deuxième bouchon.

À ce stade, je lui expliquais avec enthousiasme, dans un anglais qu'il ne comprenait apparemment pas, que nous, Sibériens, et les peuples de l'Est avions beaucoup en commun et devrions développer la coopération culturelle.

Le contenu du discours n'est pas passé.

L'attitude, apparemment, oui.

Environ une heure plus tard, la bouteille était vide.

Et les deux semaines précédentes ont enfin rattrapé mon corps.

Je me suis éteint.

## Le Helsinki dont je ne me souviens pas

Mon propre souvenir est très simple.

Je me suis endormi dans l'avion pour Helsinki.

Je me suis réveillé dans un avion qui descendait sur Toronto.

Helsinki existe à peine dans ma mémoire.

Masha a plus tard reconstruit cette partie pour moi.

Après l'atterrissage, je n'étais pas en état de fonctionner normalement. Elle me guidait par le bras, pendant que je déplaçais les bagages en pilote automatique. Eva, huit ans, n'avait aucune idée de la raison pour laquelle son père était soudain devenu bizarre.

À la porte d'embarquement du vol pour Toronto, le personnel a regardé mon état et a commencé à réfléchir sérieusement à la sécurité des passagers.

Puis un autre problème est apparu.

De nous trois, j'étais le seul à parler anglais aisément.

Masha pouvait se débrouiller avec des phrases simples. Eva ne parlait pas anglais du tout.

Masha a supposé que personne à Helsinki ne parlerait russe, alors elle a essayé de discuter avec le personnel de la porte à l'aide de gestes et d'un anglais rudimentaire.

D'une manière ou d'une autre, j'ai évalué la situation.

J'ai rassemblé les cellules cérébrales encore disponibles et dit lentement :

« Simplifions. Explique la situation calmement. En russe. »

Ils ont trouvé un membre du personnel russophone.

Au moment où Masha a entendu sa langue maternelle, tout est devenu plus facile. Elle a calmement expliqué que nous déménagions à Toronto en famille, que des gens nous attendaient là-bas, que je devais être au bureau dans deux jours, que les semaines précédentes avaient été extrêmement stressantes, et que je m'étais simplement trop détendu.

Ils nous ont laissés embarquer.

Après cela, il n'y a de nouveau aucune image dans ma mémoire.

La suivante est l'avion qui descend au-dessus de Toronto.

Je me suis réveillé complètement sobre.

Pas de gueule de bois.

## 29 février

C'était le 29 février 2012.

Bien sûr que ça l'était.

À l'immigration canadienne, nous avions trois statuts différents. J'avais un permis de travail fermé, Masha un permis ouvert, et Eva, huit ans, un permis d'études.

L'agent a demandé le but de notre arrivée.

Je lui ai montré les documents et le contrat de travail.

Il a décidé de vérifier l'employeur.

J'avais le numéro du bureau en secours. Israel connaissait l'heure exacte d'arrivée et avait promis de nous accueillir.

Il était environ neuf heures du matin.

Un mercredi.

L'agent a appelé le bureau.

Personne n'a répondu.

J'ai suggéré de réessayer.

Il a attendu environ vingt minutes et a rappelé.

Personne n'a répondu.

Mercredi. Vers 9 h 30.

Pas lundi. Pas vendredi. Un matin ordinaire de milieu de semaine.

J'ai dit :

« Il y a une option de secours. La personne la plus haut placée de l'entreprise nous accueille personnellement. Voici son numéro de téléphone. »

L'agent a appelé Israel.

Pas de réponse.

J'ai expliqué avec une confiance totale :

« Il est définitivement ici. J'en suis sûr à cent pour cent. Vice-président principal de l'ingénierie. Veuillez réessayer. »

L'agent a réessayé.

Israel n'a pas répondu.

Après le miracle d'avoir traversé Helsinki, il ne restait qu'une étape entre nous et la nouvelle vie, et maintenant l'entreprise que nous avions traversé un océan pour rejoindre ne pouvait confirmer sa propre existence par aucune interface disponible.

L'agent nous a regardés attentivement.

Mari.

Femme.

Enfant de huit ans.

Valises.

Trois documents concordants.

Contrat de travail.

Il a regardé les papiers une fois de plus.

« D'accord. Allez-y. »

Et nous y sommes allés.

## Mais qu'est-ce que... ?

Israel nous attendait en effet de l'autre côté.

Il nous a serrés dans ses bras comme de la famille et a dit qu'il était déjà là depuis environ une heure.

Ma première question après les embrassades a été :

« Mais qu'est-ce que c'est que ce bordel ?! »

Israel a calmement expliqué :

« J'ai vu que quelqu'un m'avait appelé deux fois d'un numéro inconnu. Je ne réponds pas aux numéros inconnus. »

C'était tout le mystère.

Nous avions passé presque une heure à prouver à un agent d'immigration qu'un homme existait, pendant que ce même homme se tenait à seulement quelques dizaines de mètres et ignorait délibérément un numéro inconnu.

La personne était pleinement présente.

L'interface vers sa présence était indisponible.

## On a réussi

Israel nous a mis dans sa voiture et nous a conduits de l'aéroport à l'hôtel.

Au début, il y avait des espaces ouverts dehors, par la fenêtre. Puis la ville a peu à peu commencé à s'assembler : routes, bâtiments, circulation. Nous approchions.

Et soudain, la silhouette classique de Toronto est apparue dehors, par la fenêtre de la voiture.

Matin.

Soleil.

Froid.

Après tout ce qui s'était passé, cela ressemblait à un miracle.

Nous étions arrivés.

À l'hôtel, Israel a aidé avec les bagages, est monté avec nous au deuxième étage et s'est occupé de quelque chose avec le personnel en chemin.

Il est resté cinq minutes dans la chambre.

A regardé autour.

Confortable.

Tout allait bien.

Puis il a dit au revoir. Il nous a de nouveau serrés dans ses bras, chacun à son tour, et m'a serré la main.

« À demain. Au bureau. »

Il y avait beaucoup de travail important devant nous.

La porte s'est fermée.

Nous étions restés à trois dans une chambre d'hôtel, dans une ville inconnue, dans un nouveau pays.

Dehors, un matin lumineux et glacial.

**On a réussi.**

---

Ce qui a suivi était une autre histoire.

Trois ans dans un nouveau pays. Statut de résident permanent. Licenciement. Citoyenneté. Un examen de citoyenneté devenu sa propre comédie.

Mais tout cela vient plus tard.

Pour l'instant, une chose suffit :

**On a réussi.**
