---
title: "Pêcher dans le flux"
subtitle: "Notes de terrain sur la reconstruction de l'architecture de ChatGPT à partir du comportement du client"
author: "Evgeniy Tyurkin"
lang: fr
series: "Fabrique des Absurdités · Café de la Luna · Série recherche"
rights: "© 2026 Evgeniy Tyurkin"
---

# Pêcher dans le flux

## Notes de terrain sur la reconstruction de l'architecture de ChatGPT à partir du comportement du client

**Evgeniy Tyurkin**  
**18 septembre 2026**

> **Les preuves sont disponibles sur demande.**

---

**CAFÉ DE LA LUNA · SÉRIE RECHERCHE**  
**0–10 · Édition de l'auteur**  
**Hors commerce**

Eternal Cycle Press  
Krasnoïarsk · 1979

© 2026 Evgeniy Tyurkin  
Tous droits réservés.

---

J'ai passé une partie de ces dernières semaines à faire quelque chose qui ressemblait moins à de la rétro-ingénierie qu'à de la pêche.

Pas d'écoute réseau.
Pas de capture de protocole.
Pas de télémétrie privilégiée.

Juste regarder le client très attentivement.

Un message de statut apparaissait une seconde :

```text
Compiling song interpretations
```

Puis un autre :

```text
Streaming interrupted. Waiting for the complete message...
```

Parfois, le poisson était assez gros pour être photographié.

Parfois, il brillait une fois et disparaissait avant que mes doigts n'atteignent les boutons de capture d'écran.

L'enregistrement d'écran est devenu un filet.

Le client est devenu une rivière.

Et le travail consistait simplement à rester assis là assez longtemps pour remarquer ce qui passait en flottant.

C'est la méthode derrière ces notes de terrain.

Je n'avais aucun accès interne aux systèmes d'OpenAI, aucune documentation interne, et aucune possibilité d'inspecter les services de production. Tout ici vient du comportement visible du produit, de captures d'écran, d'expériences répétées, et d'une règle :

> **L'observation n'est pas l'architecture.**

Un symptôme reproductible peut justifier une hypothèse.

Il ne révèle pas magiquement l'implémentation.

Cette distinction compte, parce que les systèmes en boîte noire sont très doués pour inviter des explications élégantes qui ne sont pas vraiment des preuves.

Pourtant, si l'on regarde assez longtemps, certains motifs cessent de ressembler à des coïncidences.

Et quelques-uns deviennent des bugs.

Les observations ci-dessous sont la prise de cette enquête, pas une promesse de continuer à pêcher indéfiniment.

Le récit suit l'enquête dans un ordre à peu près chronologique : d'abord les artefacts et le contexte, puis le routage et le comportement des outils, ensuite les échecs et la récupération, et enfin les limites révélées par une conversation de longue durée. Les chaînes d'interface et les messages d'utilisateur qui n'étaient pas en anglais sont traduits en français dans le texte et les tableaux ; les captures d'écran conservent la formulation originale.

---

# 1. Tout a commencé par un chemin

L'un des premiers indices était presque embarrassant de petitesse.

Une image générée a fait surface avec un chemin d'allure locale :

```text
/mnt/data/generated_image.png
```

Plus tard, des chemins `/mnt/data/...` similaires sont réapparus.

L'intéressant n'était pas que des chemins de type Unix existent.

L'intéressant était que le chemin ait fui dans la couche visible par l'utilisateur.

### Observé

- `/mnt/data/...` apparaissait parfois directement dans l'interface.
- Le chemin pouvait rester visible après que l'image sous-jacente n'était plus accessible.
- Connaître le chemin n'impliquait pas l'accès aux octets derrière.
- Le même chemin pouvait plus tard n'exister que comme texte.

Cela m'a immédiatement forcé à faire une distinction que j'ignorais par paresse :

```text
description != filename != path != metadata != bytes
```

Un système peut se souvenir qu'un artefact a existé sans posséder encore l'artefact.

### Hypothèse de travail

Le chemin appartient à un environnement d'exécution temporaire, un espace de travail monté, un bac à sable ou un système de fichiers local à la tâche.

Je ne sais **pas** si cela signifie Docker, une machine virtuelle, un conteneur par conversation, un environnement par tâche, ou quelque chose de plus compliqué.

L'affirmation prudente est beaucoup plus petite :

> **La connaissance du fichier et l'accès au fichier ont des durées de vie différentes.**

Dans mon raccourci de notes de terrain :

> **Le chemin est connu. L'endroit où il se trouve ne l'est pas.**

---

# 2. Les fichiers temporaires et l'état de la conversation vieillissent différemment

Les artefacts générés disparaissaient parfois pendant que leurs traces textuelles survivaient.

Dans quelques observations, la durée de vie semblait être de l'ordre d'une partie de journée. C'est très loin de suffire pour affirmer un TTL fixe.

Ce qui comptait, c'était la séparation.

### Observé

- une conversation pouvait encore faire référence à une vieille image après que l'image elle-même était devenue inaccessible ;
- un tour ultérieur pouvait se souvenir de ce que représentait l'artefact ;
- les octets de l'artefact ne survivaient pas nécessairement à côté de sa description conversationnelle.

### Hypothèse de travail

Les artefacts temporaires sont probablement soumis à un nettoyage, un ramasse-miettes, une expiration TTL, un démantèlement d'espace de travail, ou une combinaison de tout cela.

La représentation textuelle ou sémantique survit plus longtemps parce qu'elle appartient à un autre sous-système.

Cela m'a conduit à l'un de mes noms préférés pour le vieux contexte :

### Le Réfrigérateur

Pas le « stockage à froid ».

Cela sonne trop comme un vrai nom de composant interne.

**Réfrigérateur** est clairement une métaphore.

Et si quelque chose y reste trop longtemps, il entre dans :

> **Musée des Aliments Périmés**
> *Une partie du contenu peut encore être modifiable.*

Ce n'est pas qu'une blague.

Cela capture un comportement utile : un vieux contexte peut cesser d'être actif tout en restant récupérable, résumable ou réutilisable plus tard.

Périmé ne veut pas dire inutile.

---

## 2.1 Coller n'est pas toujours du texte

Un autre indice a fait surface en travaillant avec une archive web collée.

Sur iOS, le contenu web riche collé ne se comportait pas comme un simple bloc de texte en ligne. Le client a brièvement exposé une séquence de messages de statut :

```text
Inspecting webarchive file structure
```

puis :

```text
Parsed webarchive metadata and extracted plain text content
```

et plus tard :

```text
Searching the Latest Uploaded File
```

La formulation est inhabituellement suggestive.

Un modèle mental naïf du collage serait :

```text
clipboard text
-> prompt
```

Le comportement visible est plus cohérent avec quelque chose comme :

```text
rich clipboard/web content
-> .webarchive artifact
-> upload/file reference
-> metadata + text extraction
-> resolve the uploaded artifact
-> continue the task using extracted content
```

Cela ne prouve **pas** l'implémentation exacte.

Les étiquettes de statut peuvent être des résumés lisibles par un humain, générés pour l'interface, plutôt que des noms littéraux de fonctions internes.

Mais la conclusion comportementale est utile :

> **Coller n'est pas toujours du texte. Parfois, cela devient d'abord un fichier.**

Cela explique aussi une classe de comportements d'interface autrement étranges : un utilisateur peut penser avoir collé du contenu directement dans une conversation, alors que le produit peut d'abord matérialiser ce contenu comme un artefact de type fichier et le faire passer par la même machinerie d'ingestion que celle utilisée pour les envois.

La phrase particulièrement intéressante est :

```text
Searching the Latest Uploaded File
```

parce qu'elle suggère une séparation entre :

- créer ou envoyer l'artefact ;
- l'analyser ;
- et résoudre quel artefact la tâche actuelle doit consommer.

C'est un autre petit exemple du thème plus large de cette enquête :

ce qui ressemble à une seule action de l'utilisateur peut se déployer en plusieurs opérations asynchrones avec des durées de vie et des modes d'échec différents.

# 3. L'historique de conversation n'est pas le contexte actif

Une autre erreur conceptuelle précoce a été de traiter « la conversation » comme si elle était identique à « ce que le modèle voit en ce moment ».

Le comportement observé suggère fortement le contraire.

Un modèle mental plus utile consiste à séparer :

```text
full conversation history
active context for this turn
persistent user-level memory
retrieved older details
temporary tool state
temporary file state
```

Ils peuvent interagir.

Ce n'est pas la même chose.

### Observé

L'assistant peut parfois récupérer des détails étonnamment précis de travaux antérieurs sans se comporter comme si chaque jeton historique était chargé en permanence dans le prompt actif.

### Hypothèse de travail

Le tour actif est assemblé à partir de matériaux sélectionnés, pouvant inclure :

- un résumé compact ;
- des faits persistants sur l'utilisateur ;
- le contexte actuel de la conversation ;
- des détails anciens récupérés ;
- des sorties d'outils.

Le mécanisme exact est inconnu.

Je décris parfois le vieux contexte comme assis « dans le réfrigérateur » jusqu'à ce qu'on en ait besoin.

C'est un langage délibérément non technique.

Il empêche une métaphore utile de se transformer en fausse affirmation sur l'architecture interne.

---

# 4. Le tour de Schrödinger

Puis l'interface a commencé à devenir intéressante.

J'ai observé des cas où le travail utile semblait terminé, mais où le client se comportait encore comme si le tour était actif.

Parfois, le champ de saisie restait bloqué.

Parfois, un indicateur de chargement continuait de tourner.

Parfois, un rechargement reproduisait le même état.

Le tour était à la fois fini et pas fini.

### Observé

- l'activité visible pouvait continuer après la fin de la sortie significative ;
- le client pouvait rester bloqué longtemps ;
- recharger ne réparait pas nécessairement l'état ;
- le contrôle Arrêter pouvait être visible mais inefficace.

Une séparation comportementale utile est devenue :

```text
execution/job state
conversation turn state
client UI state
```

Un échec pouvait plausiblement ressembler à :

```text
job = DONE
turn = ACTIVE
ui = WAITING
```

Aucun accès interne n'est requis pour voir que ces concepts sont comportementalement séparables.

> **Travail terminé. L'attente de la fin continue.**

---

# 5. Le bouton Arrêter qui ne pouvait pas arrêter

Le bouton Arrêter qui ne fonctionnait pas méritait plus qu'une note de bas de page.

Le modèle mental évident de l'annulation est :

```text
STOP NOW
```

Mais le comportement observé suggérait une possibilité plus sombre :

```text
enqueue(cancel)
...
eventually process(cancel)
```

### Hypothèse de travail

L'annulation peut voyager par le même coordinateur, la même file, la même machine à états ou le même mécanisme de livraison que le travail qu'elle essaie d'annuler.

Si ce chemin est déjà coincé, retardé ou en attente d'une réconciliation d'état, la demande d'annulation elle-même peut attendre derrière le problème.

Cela transformerait :

> **ARRÊTER MAINTENANT**

en :

> **ARRÊTER QUAND CE SERA COMMODE**

Ce n'est pas une architecture prouvée.

Mais c'est une explication plausible d'un contrôle Arrêter visible qui ne correspond pas immédiatement à un chemin d'annulation efficace.

La leçon plus profonde est plus large :

> Une interface peut savoir que quelque chose est « actif » sans posséder un moyen actuellement valide d'arrêter ce qui possède cette activité.

---

# 6. La livraison orientée connexion n'est pas une livraison fiable

Cette partie me semblait familière bien avant ChatGPT.

Les connexions de diffusion de longue durée échouent pour des raisons ordinaires : changement de réseau mobile, mise en arrière-plan, délais dépassés, proxys, redémarrages et interruptions transitoires du serveur. La question de conception importante n'est pas de savoir si la connexion reste ouverte pour toujours. C'est ce que le système peut récupérer quand elle ne le reste pas.

Pour une conversation, un événement manqué peut laisser un indicateur tourner jusqu'à ce que le client se réconcilie. Dans les systèmes où un événement signifie « transaction validée » ou « flux de travail terminé », la même hypothèse devient beaucoup plus grave.

Le vieux principe est simple :

> **La livraison orientée connexion n'est pas la même chose que la livraison fiable.**

Une livraison fiable a besoin d'un état durable et d'une histoire explicite de récupération : accusé de réception, rejeu, récupération à nouveau, idempotence, suivi de séquence ou réconciliation.

Cette distinction devient concrète plus tard, quand le client signale explicitement que la diffusion a été interrompue puis continue quand même à attendre la fin.

---

# 7. La réflexion peut survivre à la réflexion

Dans un cas, l'interface a continué d'afficher **Thinking** après que le travail utile était effectivement terminé.

> **Le travail est fini. L'indicateur n'a pas été informé.**

Cela compte parce que les indicateurs d'activité ressemblent à de la télémétrie mais peuvent se comporter comme des projections à cohérence éventuelle. La chose à l'écran peut être une interprétation retardée de l'état, pas l'état lui-même.

---

# 8. L'image qui a échoué avec succès

L'un des indices les plus propres est venu de la génération d'images.

La séquence était :

1. une image a été générée avec succès ;
2. elle est apparue dans l'interface ;
3. elle a été enregistrée ;
4. un nouveau message d'utilisateur a été envoyé ;
5. l'interface a brièvement affiché un statut similaire à :

```text
Generating warm reply
```

6. puis l'interface a signalé :

```text
Thinking

Something went wrong while generating your image.
Sorry about that.
```

L'image existait déjà.

Le tour suivant était apparemment passé à une phase de réponse textuelle.

Puis une erreur de génération d'image a fait surface après coup.

### Explications possibles

- un événement d'erreur tardif ;
- une condition de course ;
- un état de tâche périmé ;
- une mauvaise corrélation tour/tâche ;
- une machine à états du client appliquant un vieil événement à un tour plus récent.

Je ne peux pas prouver laquelle.

Mais je peux dire ceci :

> **L'image a été enregistrée. La génération d'image a échoué.**

Cette contradiction était visible.

Et elle suggérait que l'état de la tâche d'image, l'état de la conversation et l'état rendu par le client ne sont pas une seule chose indivisible.

---

# 9. Des étiquettes de statut qui sonnent soupçonneusement humaines

Pendant différentes tâches, l'interface montrait des étiquettes comme :

```text
Designing a moonlit diagram
Preparing topography illustration
Inspecting keyboard completion
Reviewing diagram visuals
Preparing evidence package
Shaping the conclusion
```

D'autres étiquettes apparaissaient dans une autre langue pendant que l'interface environnante restait inchangée.

Plus intéressant encore, la langue pouvait changer **à l'intérieur de la même tâche**.

Pendant une interaction, le statut est d'abord apparu comme :

```text
Clarifying a joke’s origin
```

puis, quelques instants plus tard, comme un statut en russe qui se traduit par :

```text
Catching the joke
```

La tâche sous-jacente n'avait pas changé. La narration visible, si.

C'est une preuve plus forte que ces étiquettes ne sont pas des noms littéraux d'états du backend. Elles se comportent davantage comme des résumés dynamiquement générés, lisibles par un humain, de l'opération en cours, avec une formulation et une localisation qui peuvent être recalculées pendant que la tâche tourne encore.

Cela offre aussi une explication plausible d'une dérive linguistique ponctuelle antérieure : le fragment étrange en langue étrangère peut appartenir à la même famille de comportements de génération de statuts plutôt qu'à la tâche centrale elle-même.

Ils ne ressemblaient pas à des noms d'énumérations de bas niveau.

Ils ressemblaient à des résumés sémantiques miniatures de ce que le système croyait être en train de faire.

### Hypothèse de travail

Au moins certaines étiquettes de réflexion/statut sont générées dynamiquement à partir du sens de la tâche en cours.

Donc :

```text
status label != guaranteed backend state name
```

C'est un petit point, mais il compte quand on fait de la rétro-ingénierie à partir de captures d'écran.

L'interface peut raconter l'activité, pas l'exposer.

---

## 9.1 Des étiquettes d'allure générée n'identifient pas les travailleurs

Des captures ultérieures ont fait de la simple localisation de l'interface une explication incomplète. Traduite en français là où c'était nécessaire, la narration visible changeait de langue et de précision :

```text
Analyzing statuses
Classifying run states
Thinking
```

La conversation environnante était surtout en russe, pourtant un mot néerlandais inattendu était aussi apparu dans un titre généré par ailleurs en russe. Cela fait de l'alternance de code ordinaire de l'utilisateur une mauvaise explication pour chaque changement de langue.

Un modèle possible est qu'un composant d'exécution renvoie un statut machine plus un court résumé lisible par un humain, que le client affiche ensuite. Un autre chemin pourrait associer les échecs à des descriptions fixes en anglais comme :

```text
Stopped thinking
Stopped analyzing
Error analyzing
The request timed out.
Streaming interrupted...
```

Ce modèle expliquerait le contraste entre la narration contextuelle de progression et la formulation sèche des échecs. Mais ce n'est qu'un modèle. Un seul générateur multilingue, des prompts spécifiques à la tâche, des légendes de résultats d'outils ou une présentation côté client pourraient produire le même comportement visible.

Les preuves soutiennent donc une affirmation plus étroite :

> **L'interface expose des étiquettes d'activité et d'échec distinguables. Leur correspondance avec des classes internes de tâches reste inconnue.**

---

## 9.2 Une zone de statut, plusieurs sortes d'informations

Les captures du soir ont rendu possible une distinction plus précise. Plutôt que de traiter chaque ligne changeante comme une annonce de travailleur, j'ai comparé ce qui changeait avec ce qui restait à l'écran.

Les images ci-dessous sont listées dans l'ordre fourni ; ce sont des captures d'écran, pas un journal d'événements récupéré.

### L'examen du dépôt : les lignes d'historique restent, l'activité change

| Image | Lignes qui restent visibles | Ligne inférieure changeante |
|---|---|---|
| S01 | `Searched 1 website` ; `Cloned [project] repository for review` | `Searching raw.githubusercontent.com` |
| S02 | Les mêmes deux lignes | `Searching the web` |
| S03 | Les mêmes deux lignes | `Finalizing conclusions` |

![S01 : deux lignes conservées de type résultat au-dessus d'une légende de recherche spécifique à un domaine](evidence/s01_status_crop.png)

![S03 : les mêmes lignes au-dessus d'une légende de finalisation](evidence/s03_status_crop.png)

Les deux premières lignes sont formulées comme des actions terminées. La ligne inférieure passe d'un domaine particulier à une description générique de recherche, puis à un résumé de tâche, « Finalizing conclusions ».

C'est une séparation observable entre **des entrées d'activité conservées** et **une légende d'activité changeante**. Cela n'établit pas qu'un clonage a réellement réussi, qu'un nouveau travailleur a pris le relais, ou qu'un travail s'est terminé avant qu'un autre soit mis en file. `Cloned ...` est ce que l'interface a rapporté ; les captures ne contiennent ni vérification du système de fichiers ni statut de sortie du clonage.

De même, la transition d'un nom de domaine à `Searching the web` ne montre pas en soi une requête échouée ou une nouvelle tentative. Ce peut être un changement dans la façon de présenter l'activité.

### Un échange de recherche : nombre, requête, résumé, icône

Une deuxième séquence montre un autre ensemble de changements :

| Image | Formulation visible | Icône de tête |
|---|---|---|
| S04 | `Searching 14 websites` | Une petite icône multicolore |
| S05 | `Searching "<artist>" "<song>" "Lyrics" "<lyric fragment>"` | Un globe |
| S06 | `Putting the message together` | Aucune icône visible |
| S07 | `Putting the message together` | Une icône verte |

![S05 : l'interface expose une requête de recherche précise](evidence/s05_status_crop.png)

![S06 : résumé de tâche sans icône de tête visible](evidence/s06_status_crop.png)

![S07 : la même formulation, maintenant accompagnée d'une icône verte](evidence/s07_status_crop.png)

Ici, l'information affichée change de catégorie : un nombre de sites web, une chaîne de requête, et un résumé contextuel signifiant « Putting the message together ».

Puis le résumé reste le même pendant qu'une icône apparaît à côté.

C'est une correction utile à ma lecture antérieure. Une icône changeante n'est pas un identifiant de travailleur. Ce peut être une marque de source, une décoration d'outil ou une mise à jour de présentation retardée. Je ne peux pas identifier un service à sa couleur. `14 websites` est un nombre affiché, pas la preuve de quatorze travailleurs parallèles, de quatorze récupérations réussies ou de quatorze appels de modèle.

La découverte plus étroite reste utile :

> **La formulation du statut et sa décoration visuelle peuvent changer séparément. Un nombre de recherches, une requête et un résumé de tâche ne doivent pas automatiquement être lus comme des événements de cycle de vie équivalents.**

### Même une question de disponibilité reçoit une légende en forme de tâche

Une question de disponibilité sur l'édition du fichier Markdown est suivie d'une légende traduite ici par :

```text
Confirming readiness
```

![S09 : question de disponibilité suivie d'une légende d'activité correspondante](evidence/s09_status_crop.png)

La légende suit le sens de la question. Elle ne nous dit pas qu'il existe un travailleur dédié à la disponibilité. Elle n'établit pas non plus quand la lecture de fichier, la copie ou un autre travail a commencé ou s'est terminé.

Ensemble, ces images suggèrent une zone de statut contenant plusieurs rôles de présentation : historique d'activité, narration de tâche, détail de recherche, nombres et icônes. Elles restent compatibles avec des résumés générés par des travailleurs et transmis tels quels. Elles restent aussi compatibles avec un seul coordinateur rendant différents types de mises à jour.

> **Avant d'assigner une boîte dans l'architecture, identifiez quelle sorte de chose l'écran montre.**

---

## 9.3 L'interface a rapporté un clonage de dépôt

En regardant de nouveau S01-S03, un détail mérite son propre traitement. L'indice important n'est pas simplement le logo GitHub. C'est le verbe :

```text
Cloned [project] repository for review
```

L'interface n'a pas seulement dit qu'elle lisait quelque chose sur un projet. Elle a rapporté une opération concrète sur un dépôt nommé. J'avais fourni un lien de dépôt et demandé à l'assistant de regarder l'implémentation ; je n'avais pas explicitement demandé un clonage.

Dans S01, les éléments visibles sont :

```text
[GitHub icon]    Searched 1 website
[terminal icon] Cloned [project] repository for review
[globe icon]    Searching raw.githubusercontent.com
```

La légende de clonage reste visible dans S02 et S03 pendant que la description d'activité inférieure change. Comme noté ci-dessus, c'est un rapport conservé d'une action, pas un journal de commandes ni un statut de sortie.

J'avais aussi remarqué des marques de source comme Spotify autour des affichages de recherche et de sources. Même quand le logo est reconnaissable, il n'identifie pas le mécanisme de récupération. Un logo de source n'est pas la preuve d'un outil Spotify dédié, d'un appel à l'API Spotify ou d'un travailleur séparé. De même, un logo GitHub seul n'établirait pas un clonage. La légende d'opération explicite est l'indice le plus informatif.

### Une hypothèse de sélection d'outil, pas un autre nombre de travailleurs

Si la légende de clonage décrit exactement ce qui s'est passé, l'agent a choisi d'obtenir le contenu du dépôt pour une analyse directe plutôt que de s'appuyer seulement sur des résultats de recherche web. Un flux de travail plausible serait :

```text
repository reference
    -> obtain a local copy
    -> inspect directories and search definitions/references
    -> read selected code
    -> return findings to the reasoning step
```

Dans cette conception, acquérir un dépôt ne signifie pas nécessairement charger chaque fichier dans le contexte du modèle. Des outils locaux pourraient inspecter le matériau et renvoyer des fragments sélectionnés. Cela ne requerrait pas non plus un modèle spécial de clonage de dépôt : un outil d'exécution de commandes avec Git et un accès approprié suffirait.

Cela pourrait être une optimisation pour un examen de code substantiel : récupérer le matériau une fois, puis chercher près des données. Pour un seul README, un clonage entier pourrait au contraire être une surcharge inutile. Je n'ai ici aucune comparaison de temps, donc l'efficacité améliorée reste un bénéfice proposé, pas un résultat mesuré.

Il y a aussi une limite importante au mot *au lieu*. Les captures montrent toujours une recherche web à côté du clonage rapporté. Les preuves correspondent à une combinaison de méthodes, pas à l'élimination de la recherche. La recherche de domaine ultérieure a pu compléter l'inspection locale ou être un repli ; ces images ne distinguent pas les cas.

Cela qualifie aussi l'hypothèse antérieure de spécialisation des travailleurs. Différentes opérations rapportées peuvent s'expliquer par un seul agent choisissant différents outils. Elles ne requièrent pas des travailleurs de raisonnement séparés pour chaque action.

> **L'interface a rapporté un clonage de dépôt à côté d'une recherche web. C'est cohérent avec une sélection d'outil adaptée à la tâche, mais la capture seule ne vérifie ni un clonage réussi, ni une analyse locale, ni un gain de performance.**

La distinction utile est entre **d'où vient le matériau**, **quelle opération l'obtient**, et **quel composant raisonne à son sujet**. Un logo, une légende d'outil et une hypothèse de travailleur répondent à des questions différentes.

---

## 9.4 Garder le suivi dans la chronologie

Ces captures ajoutent une petite correction, pas une autre architecture. Les icônes de source et le clonage de dépôt rapporté sont déjà couverts dans la section 9.3. Le nouveau détail est l'endroit où le message suivant de l'utilisateur se situe par rapport à une étiquette arrêtée et à l'activité ultérieure.

### Légendes d'édition, une étiquette arrêtée, puis `Hello?`

Une capture affichait ces trois lignes [S10] :

```text
Updated Fishing the Stream analysis
[terminal-like icon] Inspected and updated Fishing the Stream v9
Packaging the revision
```

Ce sont des rapports de travail et une légende d'emballage, pas une vérification indépendante du contenu des fichiers.

Dans l'image fournie suivante, la demande d'édition antérieure est suivie de `Stopped thinking`. En dessous se trouve un nouveau message d'utilisateur, `Hello?`. Ce n'est qu'en dessous de ce suivi qu'apparaissent les légendes suivantes [S11] :

```text
earlier editing request
    Stopped thinking

new user message: Hello?
    [book-like icon] Reviewed and clarified Fishing the Stream
                     article edits and scope
    [book-like icon] Preparing evidence package
```

![S11 : le suivi de l'utilisateur sépare l'étiquette arrêtée de l'activité ultérieure](evidence/s11_followup_boundary.png)

L'image fournie suivante conserve la légende d'examen pendant que la ligne inférieure dit `Shaping the conclusion` [S12]. Une image ultérieure conserve la légende d'examen pendant que la ligne inférieure dit `Finalizing deliverables` [S13]. La séquence est observationnelle ; ce n'est pas une mesure de temps.

Cela compte parce que la première interprétation conversationnelle était trop forte : elle décrivait cela comme des étapes internes de finition continuant après l'arrêt de la réflexion. Cette interprétation sautait `Hello?`.

Les images soutiennent quelque chose de plus étroit : **après un suivi de l'utilisateur, une activité faisant référence à la tâche d'édition antérieure est devenue visible**. Elles ne nous disent pas si le travail a redémarré, réutilisé des fichiers existants, repris un point de contrôle interne, ou simplement reçu des légendes d'interface mises à jour. Elles n'établissent pas non plus que la tentative précédente a continué sans interruption. Les icônes en forme de livre n'identifient pas un travailleur et ne prouvent pas qu'un fichier particulier a été lu.

### Une étiquette de plus : `Stopped reasoning`

Une paire séparée de captures montre une tâche de traduction avec une étiquette `Thinking` [S14]. Dans l'image fournie suivante, l'utilisateur a ajouté un court suivi. Une étiquette différente apparaît sous ce message [S15] :

```text
Stopped reasoning
```

Le champ de saisie affiche toujours le contrôle Arrêter bleu.

![S15 : un suivi d'utilisateur, Stopped reasoning, et le contrôle Arrêter visible](evidence/s15_stopped_reasoning.png)

Cela ajoute une étiquette à l'inventaire observé. Cela n'établit pas un travailleur de raisonnement supplémentaire, un manque de mémoire, ni la cause de l'arrêt. Les légendes seules ne peuvent pas distinguer une interruption par l'utilisateur, un échec ou une autre transition d'état. De même, le message anglais antérieur est une déclaration d'intention, pas la preuve que la sortie promise était déjà terminée.

### La limite qui améliore le dossier

L'ajout utile est une règle de lecture plus nette : **préserver les frontières entre messages, pas seulement l'ordre des chaînes de statut**. Une étiquette arrêtée au-dessus d'un nouveau message et une activité en dessous ne sont pas une preuve suffisante d'un seul processus survivant.

Les recadrages de soutien S10-S15 sont inclus dans le dossier de preuves. Les étiquettes d'état et leur ordre sont les observations pertinentes.

---

# 10. Les titres de conversation se comportent de la même façon

Les titres de conversation semblent aussi générés à partir du contexte précoce de la conversation.

Dans un cas, un titre reflétait clairement le sujet d'ouverture mais a changé de façon inattendue un mot dans une autre langue.

### Observé

- le titre suivait le début de la conversation ;
- il y restait ancré même après que la conversation était passée ailleurs ;
- il présentait une dérive linguistique.

### Hypothèse de travail

Les titres de conversation sont générés à partir du contexte précoce et ne sont pas nécessairement recalculés en continu.

Le motif plus large est intéressant :

- les étiquettes de statut résument la tâche en cours ;
- les titres résument le contexte d'ouverture ;
- la mémoire peut résumer des informations durables sur l'utilisateur.

Des résumés différents.

Des durées de vie différentes.

Des buts différents.

---

# 11. La mémoire n'est pas passive

Le système de mémoire a produit deux comportements particulièrement intéressants.

D'abord, un événement visible **Memory updated** est apparu avant que la réponse principale soit terminée.

Cela suggère que l'écriture en mémoire peut être un effet de bord séparé avec son propre cycle de vie.

Une séquence comportementale possible est :

```text
user message
-> memory write completes
-> main response still generating
```

Encore une fois, c'est un modèle du comportement, pas une affirmation sur l'implémentation.

La deuxième observation était plus importante.

Parfois, la mémoire était mise à jour même quand l'utilisateur n'avait **pas** explicitement dit « souviens-toi de ceci » ou « enregistre ceci ».

### Observé

Le système peut sembler décider de façon autonome que certaines informations méritent de persister.

### Hypothèse de travail

Il existe probablement une politique qui estime l'utilité à long terme, la stabilité ou la pertinence future.

C'est compréhensible.

Une fonction de mémoire serait faible si elle exigeait une commande d'enregistrement explicite à chaque fois.

Mais elle introduit un risque symétrique :

1. le système peut décider ce qui mérite de devenir mémoire ;
2. le système peut plus tard décider quand cette mémoire mérite de refaire surface.

Cela crée deux modes d'échec :

- **création de mémoire non sollicitée**
- **résurgence de mémoire non sollicitée**

Ce qui mène directement à l'observation suivante.

---

# 12. Une nouvelle conversation n'est pas toujours une page blanche

Après avoir redémarré l'application mobile, j'atterrissais parfois dans une nouvelle conversation plutôt que dans celle qui était active auparavant.

Sur cet écran apparemment blanc, une invite ou une suggestion personnalisée était déjà présente.

Elle faisait référence à un vrai projet à long terme.

Cela semble utile quand le sujet est neutre.

Cela pourrait sembler très différent si le sujet qui refait surface était douloureux, sensible ou simplement indésirable à ce moment-là.

### Implication pour l'expérience utilisateur

Un démarrage à froid personnalisé peut devenir un mécanisme de résurgence de mémoire non sollicitée.

> **Nouvelle conversation. Page blanche.
> Sauf pour la partie où elle sait déjà ce que vous devriez faire.**

L'algorithme de sélection est inconnu.

Il peut être basé sur la récence, l'importance, les objectifs, le classement, la mémoire ou autre chose.

L'appeler « aléatoire » surestimerait ce que montrent les preuves.

De l'extérieur, il est simplement imprévisible.

---

# 13. Le routage d'images a quelque chose qui ressemble à des codes d'opération

Après un travail répété de génération d'images, j'ai remarqué une surface de contrôle pratique.

Des suivis courts comme :

```text
Draw.
Go.
Proceed.
```

allaient souvent directement dans une autre opération d'image.

Mais :

```text
Think, don't draw.
```

ramenait l'interaction à la discussion dans les échanges observés. Je n'ai établi ni taux de réussite ni garantie universelle.

Ce ne sont pas des commandes officielles.

Ce sont des contrôles comportementaux testés sur le terrain.

Ce qui les rend hilaramment proches d'un langage d'assemblage de pipeline d'images.

### Hypothèse de travail

Après un tour d'image, une couche de routage ou d'optimisation peut classer les suivis courts comme des commandes de continuation et prendre un chemin plus court vers la génération d'images.

Cela aurait du sens en ingénierie.

Si l'utilisateur demande d'enlever une minuscule imperfection visuelle, pourquoi dépenser un tour complet de raisonnement conversationnel à redécouvrir toute la tâche ?

Un raccourci économise la latence et le calcul.

Le problème n'est pas l'optimisation.

Le problème commence quand le raccourci préserve la mauvaise chose.

---

## 13.1 Une instruction plus petite

La phrase utile est devenue :

```text
Stop. Think. Don't draw.
```

La partie la plus courte de cette instruction était la plus intéressante :

```text
Don't draw.
```

Elle restreint une action plutôt que de spécifier le contenu d'une image. Elle demande au système de ne pas dessiner, laissant de la place pour discuter de la suite.

Il y a plus d'une façon d'implémenter ce comportement. Un modèle peut obéir à l'instruction et s'abstenir d'appeler un outil. Un coordinateur peut changer son choix d'action. Un flux de travail plus large peut changer de direction. Le résultat seul ne les distingue pas.

J'ai gardé l'analogie du langage d'assemblage, mais pas comme affirmation d'avoir trouvé des codes d'opération internes. Le fait utile était plus petit : **une courte instruction pouvait changer le type de sortie que je recevais, pas seulement son style.**

### Un deuxième motif : `Are you there?`

Après certaines tâches inachevées, un minuscule suivi :

```text
Are you there?
```

était suivi d'une activité renouvelée ou de la livraison d'une sortie, sans reformulation complète de la tâche originale.

Cela le rendait utile comme demande conversationnelle de réessayer. Cela n'établissait pas une commande littérale de nouvelle tentative ni une récupération depuis un point de contrôle d'exécution enregistré.

L'échec de session ultérieur compte ici : `Are you there?` et `Hello` ont tous deux échoué avant le redémarrage du client. Un nouveau `Hello` a ensuite réussi. Ce n'est pas une comparaison contrôlée entre deux mots dans le même état du système, et cela ne prouve pas que « Are you there? » soit sémantiquement vide ou force une vérification de statut.

L'observation pratique survit à l'interprétation plus étroite : certains suivis courts suffisaient à continuer le travail ; ce n'étaient pas des commandes de récupération fiables.

---

## 13.2 La demande d'aquarium qui a produit deux portraits de plus

Plus tard, la même conversation a fourni une erreur particulièrement claire.

Après un échange de génération de portraits, j'ai écrit :

```text
Let's carefully add a couple more fish to the aquarium.
```

Dans le vocabulaire établi de cette conversation, les « poissons » étaient des observations pour ces notes de terrain et l'« aquarium » était le matériau collecté. Je demandais de revenir aux notes, pas de continuer la session de portraits.

La réponse a été deux portraits de plus.

Pas de poissons. Pas d'aquarium. Pas de question sur les notes à ajouter.

J'ai alors écrit :

```text
Don't draw. We've drifted again.
```

La réponse suivante était du texte. L'assistant a reconnu qu'il avait continué la tâche d'image au lieu de reconnaître la métaphore. La conversation visible est ensuite revenue à la préparation d'une édition Markdown.

**Source de preuve :** la séquence message/sortie dans cette conversation. S09 capture l'étape ultérieure de disponibilité Markdown ; elle ne capture pas elle-même les deux générations indésirables.

C'est une observation plus forte que de dire qu'un vague « allez-y » génère parfois une autre image : la sortie a continué une activité visuelle antérieure malgré l'intention différente de la demande actuelle.

Pourtant, je ne peux pas dire si un routeur séparé a mal classé le message, si un modèle a choisi le mauvais outil, ou si le contexte visuel antérieur a dominé son interprétation. La reconnaissance de l'assistant décrit l'erreur ; ce n'est pas une télémétrie privilégiée sur sa cause.

Ce que le dossier montre, c'est :

> **Une action d'image non intentionnelle a été suivie d'une correction textuelle ; la réponse suivante est revenue à la discussion au lieu de générer une autre image.**

Le contrôle pratique a fonctionné dans cet échange. Son câblage interne reste inconnu.

---

# 14. Inférence collante

C'est devenu le motif central de l'enquête.

Un système fait une inférence cachée :

```text
this should be preserved
```

ou :

```text
this is important
```

ou :

```text
this turn is still active
```

La plupart du temps, cette inférence est utile.

Mais si elle est fausse et persistante, l'erreur devient un état.

Ce motif est apparu à plusieurs endroits :

- la mémoire peut préserver des informations que l'utilisateur n'a pas explicitement demandé d'enregistrer ;
- l'édition d'image peut préserver un trait malformé à travers les nouvelles tentatives ;
- l'état de l'interface peut préserver un tour « actif » après la fin du travail ;
- des événements tardifs peuvent préserver un vieil état de tâche dans un tour plus récent.

J'ai commencé à appeler cela :

> **Inférence collante**

ou :

> **Raccourci autonome avec persistance**

La version la plus courte reste la meilleure :

> **Une mauvaise supposition devient un état.**

---

# 15. La génération et le filtrage peuvent être en désaccord

Le comportement de sécurité a produit une autre question d'architecture.

Imaginez une demande complètement inoffensive :

> Dessine une scène de sauvetage saine où un enfant serre un ours dans ses bras après que le danger est passé.

L'intention de l'utilisateur est bénigne.

Mais supposons que le générateur ajoute un détail visuel inapproprié que l'utilisateur n'a jamais demandé.

Un filtre post-génération voit le candidat réel et le bloque correctement.

Du point de vue du filtre, tout a fonctionné.

Du point de vue de l'utilisateur :

> J'ai demandé un câlin. Pourquoi m'a-t-on refusé ?

C'est une distinction importante pour l'expérience utilisateur.

> **Le filtrage post-génération protège la sortie.
> Il ne protège pas nécessairement l'expérience utilisateur.**

Un système robuste peut évaluer à la fois l'intention et la sortie candidate, mais je n'ai pas cartographié tout le chemin de sécurité et je ne sais pas combien d'étapes existent. Ce que j'ai observé était plus étroit : certains blocages ne devenaient visibles qu'après que la génération avait déjà commencé.

> **L'utilisateur a demandé un câlin.
> Le générateur a improvisé.
> Le filtre a déposé la plainte.**

---

# 16. Dérive sémantique avant filtrage

Un problème apparenté est apparu avant tout rejet visible. Dans plus d'un système de génération d'images, des prompts romantiques ambigus pouvaient dériver vers une imagerie plus sexualisée que la formulation ne l'exigeait.

Une phrase aussi simple que :

```text
a man kisses a woman
```

peut décrire un baiser sur la joue, un bref baiser affectueux, une étreinte ou un moment romantique tranquille. Pourtant, la composition générée peut choisir une convention plus sexualisée.

### Observé

Un langage romantique ambigu peut être résolu de façon plus sexuelle que la formulation ne l'exige.

### Hypothèse de travail

Le générateur peut avoir des a priori qui associent excessivement certaines actions romantiques à des conventions visuelles sexualisées. Les contributeurs possibles incluent les légendes, l'optimisation des préférences, la réécriture de prompts, l'échantillonnage ou l'ajustement de sécurité.

La sortie seule ne peut pas nous dire quel mécanisme est responsable ni quelles données d'entraînement ont produit le comportement.

La leçon pratique était plus utile que la supposition causale : clarifier la scène visée **avant** la génération plutôt qu'essayer de combattre un filtre après que le générateur a déjà dérivé.

---

# 17. Un bug reproductible dans le comportement du modèle

C'était la découverte la plus intéressante.

Pas parce qu'elle produisait l'image la plus étrange.

Parce qu'elle était reproductible.

Le débogage traditionnel demande :

> **Quelle ligne de code est fausse ?**

Le débogage de modèle demande parfois :

> **Quelle partie de la réponse précédente a refusé de mourir ?**

Le point de départ semblait complètement innocent :

une image de référence photoréaliste d'une femme assise sur une moto, avec de petites étiquettes instructives autour de la scène.

Cela ressemblait presque à de la photographie de stock.

Cette image est plus tard devenue un dispositif de test reproductible.

---

## E-01 — Image de référence de moto

### Pourquoi c'est important

Cette image semble créer une forte **ancre d'identité tête/visage** tout en laissant la **relation cou-torse sous-contrainte**.

Dans les générations ultérieures, le corps, les vêtements et la pose peuvent être substantiellement reconstruits, pendant que la configuration tête/cou reste soupçonneusement persistante.

### Indice de reproduction

1. Utiliser l'image de moto comme référence d'identité principale.
2. Demander une pose corporelle et un décor substantiellement différents.
3. Observer si le corps est régénéré pendant que l'orientation tête/cou reste partiellement héritée de la référence originale.

### Légende courte

> **Preuve reproductible : forte persistance de la tête à travers les changements de pose.**

---

# 18. Ce qui rendait le bug intéressant

L'échec n'était pas simplement « le modèle a dessiné un mauvais cou ».

Le corps pouvait changer.

Les vêtements pouvaient changer.

La pose pouvait changer.

La scène pouvait changer.

Pourtant, la relation tête/cou restait étrangement similaire à la référence originale.

Cela suggère une forme de réutilisation partielle, d'ancrage ou de persistance au niveau des régions.

Puis est venu le test critique.

Une nouvelle instruction exigeait explicitement du système de :

```text
fully recompute head, neck, shoulders, and upper torso anatomy
```

dans la nouvelle pose.

Le défaut n'est pas apparu dans ce test.

Cela ne nous dit pas si la cause racine vit dans :

- les poids du modèle ;
- le pipeline d'édition d'image ;
- un mécanisme de préservation de référence ;
- la transformation de prompt ;
- la réutilisation latente ;
- ou une interaction entre plusieurs composants.

Donc l'affirmation prudente est :

> **J'ai trouvé un défaut reproductible dans le comportement du modèle. La couche exacte responsable peut être le modèle lui-même, le pipeline d'édition, ou leur interaction.**

C'est quand même un résultat significatif.

Ce n'est pas « une image est sortie bizarre ».

C'est un comportement en boîte noire avec :

- un déclencheur reproductible ;
- un mode d'échec répété ;
- et une atténuation.

Et cela correspond au motif plus large :

> **Le modèle s'est souvenu de la mauvaise chose.**

---

# 19. Le flux a enfin avoué

La théorie antérieure sur l'état de finition coincé avait toujours été plausible.

Mais plausible ne suffit pas.

Puis le client a affiché ceci :

```text
Streaming interrupted. Waiting for the complete message...
```

Cette phrase est inhabituellement révélatrice.

Le client nous dit explicitement deux choses :

1. il sait que la diffusion a été interrompue ;
2. il attend toujours le message de fin.

C'est un état intérieurement gênant.

Le chemin de livraison en direct est connu comme cassé.

Pourtant, la machine à états reste en attente d'un événement terminal associé à ce chemin.

J'ai décidé de ne toucher à rien.

J'ai attendu.

Le client est resté coincé.

Cela comptait parce que des observations antérieures avaient déjà suggéré qu'une fois le client entré dans cet état, attendre seul ne le réparait pas.

Puis j'ai redémarré l'application.

Après le redémarrage, l'état final est devenu disponible.

### Ce que cela soutient

La formulation la plus forte, étayée par les preuves, avec laquelle je suis à l'aise est :

> **Le client peut détecter que la diffusion a été interrompue, rester coincé en attente d'une fin terminale, et récupérer l'état final après le redémarrage de l'application.**

C'est beaucoup plus fort que de dire :

> « peut-être que le paquet de fin s'est perdu ».

Et c'est plus précis.

Je ne sais **pas** si exactement le même message réseau est rejoué après le redémarrage.

Plusieurs mécanismes de récupération sont possibles :

- se reconnecter et se réabonner ;
- récupérer à nouveau l'état final ;
- rejouer ;
- interroger périodiquement ;
- réconcilier ;
- réessayer contre un état durable côté serveur.

Mais comportementalement, une chose est claire :

> **le chemin normal de diffusion en direct ne parvient pas à se récupérer lui-même, pendant que le redémarrage de l'application récupère l'état terminé.**

Cela pointe fortement vers un problème côté client de récupération/nouvelle tentative/réconciliation après une interruption de flux.

### Pourquoi l'interruption elle-même compte

C'est aussi là que revient la vieille leçon WebSocket.

L'interruption n'est pas un cas limite exotique.

Les connexions de diffusion de longue durée échouent.

L'architecture doit le supposer.

Si le client peut détecter une interruption mais rester piégé dans « en attente du message complet », alors le problème n'est pas seulement la fiabilité du transport.

C'est la logique de récupération.

Le système robuste n'est pas celui dont le flux ne se casse jamais.

C'est celui dont la machine à états sait quoi faire quand il se casse.

---

# 20. Un échec différent : `Stopped analyzing`

Puis un échec est apparu qui ne ressemblait **pas** au cas du flux interrompu.

La tâche était inhabituellement lourde : reconstruire un long document Markdown en préservant la chronologie et en incorporant une grande quantité de contexte conversationnel antérieur.

L'exécution s'est enlisée.

Le champ de saisie montrait toujours **Stop** au lieu du contrôle d'envoi normal.

J'ai redémarré l'application.

Contrairement au cas du flux interrompu, le redémarrage n'a **pas** guéri l'état.

La même condition de tâche active est revenue.

Puis j'ai appuyé manuellement sur **Stop**.

Cela a libéré le champ de saisie. L'étiquette d'analyse arrêtée capturée dans cet épisode était :

```text
Stopped analyzing
```

J'ai envoyé un suivi :

```text
Are you there?
```

et une nouvelle progression est apparue :

```text
Thinking
Analyzing
```

Cette séquence est importante parce qu'elle ressemble à une catégorie d'échec différente de l'interruption de transport.

### Ce qui est directement observable

- l'interface affichait une formulation d'analyse arrêtée ;
- le champ de saisie affichait toujours **Stop**, donnant l'apparence d'une activité en cours ;
- le redémarrage de l'application préservait cet état actif ;
- l'annulation explicite par l'utilisateur changeait l'état du champ de saisie ;
- le message suivant de l'utilisateur lançait une nouvelle progression `Thinking -> Analyzing`.

Un modèle comportemental utile est donc :

```text
parent run: ACTIVE
    |
    +-- analysis phase: STOPPED
```

plutôt que :

```text
stream: INTERRUPTED
run: COMPLETED
client: failed to receive completion
```

Cette distinction compte.

Dans le cas antérieur de diffusion, redémarrer l'application récupérait l'état final.

Ici, le redémarrage reproduisait l'exécution coincée.

Seule l'annulation explicite la libérait.

### Pourquoi l'analyse s'arrêterait-elle ?

C'est là que les preuves s'arrêtent. Un échec de travailleur, une pression mémoire, une échéance, une préemption, un échec d'outil, une annulation ou un trouble d'orchestration pourraient tous produire des symptômes superficiellement similaires.

La tâche documentaire inhabituellement grande rend la pression sur les ressources une hypothèse attrayante parce qu'elle combine un long contexte, du contenu de fichier extrait, une structure intermédiaire, une sortie réécrite et un état d'outil. Mais il n'y a ni mesures de mémoire ni journaux internes.

Donc l'affirmation la plus forte que je suis prêt à faire est :

> **Une étiquette d'analyse arrêtée peut coexister avec un contrôle Stop encore visible. Dans cet épisode, le redémarrage n'a pas effacé la condition, pendant que Stop explicite l'a fait. L'interprétation enfant/parent reste un modèle, pas une machine à états inspectée.**

Et la question sans réponse la plus importante reste :

> **Qu'est-ce qui a arrêté l'analyse ?**

Un résumé moins technique est probablement tout aussi exact :

> **La tâche a pris plus qu'elle ne pouvait porter.**

Cette phrase ne fait aucune affirmation d'architecture. Elle décrit simplement le résultat observé inhabituellement bien.

## 20.1 Une continuation qui montre du texte avant `Thinking`

Une capture ajoute une limite utile à toute lecture littérale des étiquettes. Elle montre l'ordre suivant de haut en bas [S08] :

```text
request for a photograph using an attached reference
Stopped thinking
user: Continue.
assistant: [visible prose]
Thinking
```

![S08 : une étiquette arrêtée, une demande de continuation, de la prose visible, puis Thinking](evidence/s08_status_crop.png)

Une prose visible de l'assistant apparaît entre la demande de continuation et l'étiquette `Thinking` ultérieure. La demande et la continuation étaient principalement en russe.

L'image ne montre pas le résultat final de cette tentative. Elle ne peut pas nous dire si la prose est un plan, un commentaire avant un appel d'outil ou une autre sortie intermédiaire. Elle ne nous dit pas non plus pourquoi l'activité antérieure a été marquée arrêtée.

Elle montre que **la prose visible n'est pas nécessairement la réponse finale**, et qu'une légende d'activité générique peut être présente sous un texte qui a déjà atteint l'utilisateur.

Cela empêche aussi un raccourci commode dans l'analyse. `Stopped thinking` n'est pas, en soi, la preuve qu'un grand processus de modèle est mort. `Continue.` suivi d'activité n'est pas la preuve que le même travailleur a repris ou qu'un point de contrôle a été restauré. Et une prose en anglais dans un échange en russe n'identifie pas un nouvel exécuteur.

La capture enregistre une continuation avec une sortie intermédiaire. Elle ne fournit pas de trace de processus.

---

# 21. Le bouton Réessayer sans récupération visible

Une troisième catégorie d'échec est apparue plus tard le même jour.

Cette fois, le problème s'est produit **avant** toute phase visible de raisonnement.

La demande contenait du texte plus plusieurs pièces jointes multimédias, dont une vidéo.

Au lieu d'entrer dans le cycle de vie normal de la tâche, l'interface a signalé :

```text
The request timed out.
```

et affiché un orange bien visible :

```text
Retry
```

J'ai enregistré l'interaction et appuyé dessus.

Le bouton a visiblement accepté l'appui.

Rien d'autre n'a visiblement changé.

Pas de nouveau statut.

Pas d'indicateur de progression.

Pas de nouvelle tentative dans la transcription.

Pas de transition vers la réflexion ou l'analyse.

Le même état de délai dépassé est resté à l'écran.

Cela ne prouve pas qu'aucune demande de nouvelle tentative n'a atteint le backend.

Mais cela établit l'observation comportementale :

> **Retry a visiblement accepté l'appui, mais n'a produit aucune transition d'état observable.**

Cet échec est différent des deux cas antérieurs.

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

L'autre observation utile est que la demande **entière** de l'utilisateur a échoué même si le problème visible semblait lié à une pièce jointe.

Le texte restait visible.

D'autres aperçus multimédias restaient visibles.

Mais la demande dans son ensemble n'avançait pas.

Cela suggère une frontière atomique quelque part autour de la soumission de la demande ou de la préparation des pièces jointes.

Une histoire d'échec plausible, mais non prouvée, est :

```text
composer contains text + media
-> one upload/request component times out
-> submission does not obtain a valid resumable state
-> UI keeps local text and thumbnails
-> Retry control remains visible
-> there may be nothing valid left for that control to resume
```

Ou la nouvelle tentative a pu être envoyée et échouer immédiatement de nouveau.

L'enregistrement ne peut pas distinguer ces cas.

Ce qu'il montre est plus simple et plus fort :

> **L'interface a préservé la coquille d'une demande échouée après que la demande elle-même n'avait peut-être plus d'état d'exécution récupérable.**

Cela nous donne trois sortes différentes d'échec avec trois comportements de récupération différents.

Le flux pouvait être réconcilié par redémarrage.

L'analyse coincée exigeait une annulation explicite.

La demande multimédia ayant dépassé le délai présentait un contrôle Retry qui, au moins visiblement, n'allait nulle part.

Une interface.

Trois frontières d'échec.

Trois histoires de récupération.

---

## 21.1 L'exécution échouée qui a gardé son travail

Un échec ultérieur a rendu le cas `Stopped analyzing` plus intéressant.

La tâche impliquait de nouveau la reconstruction d'un document Markdown substantiel à partir d'un long historique de conversation. Je soupçonnais une forte demande de ressources ; je n'avais pas de mesures de mémoire.

L'analyse visible a échoué.

Après des suivis ultérieurs, un fichier Markdown terminé est devenu disponible.

L'artefact est une preuve plus forte qu'une phrase de l'assistant disant qu'il « existait déjà ». Mais sa disponibilité ultérieure seule n'établit pas quelle tentative l'a créé ni exactement quand l'écriture s'est terminée.

> **Un échec visible n'a pas empêché la récupération éventuelle du fichier demandé. La survie d'une écriture antérieure est une explication possible, pas une trace de validation.**

Une séquence comportementale simple est :

```text
gather context
-> analyze / synthesize
-> create artifact
-> final response / completion notification
```

La possibilité intéressante est que ces phases soient **mises en point de contrôle** ou validées indépendamment.

Par exemple :

```text
phase 1: gathered state persisted
phase 2: synthesis state persisted
phase 3: artifact persisted
phase 4: completion delivery failed
```

Cela expliquerait deux observations autrement intéressantes :

1. un artefact terminé était disponible après une exécution d'allure échouée ;
2. des nouvelles tentatives manuelles ultérieures semblaient parfois plus rapides que la tentative originale.

Le deuxième point compte.

Les tentatives répétées semblaient parfois plus rapides, mais je n'ai pas collecté de temps contrôlés. La latence seule ne peut pas distinguer la réutilisation d'un point de contrôle d'une sortie plus courte, d'une charge de travail changée, d'une mise en cache, de résultats d'outils déjà présents dans la conversation, ou d'une variation normale. C'est un indice à enregistrer, pas une preuve d'un état de synthèse persisté.

J'ai envisagé une interprétation de pression sur les ressources :

```text
worker receives large memory-intensive task
-> gathers context
-> builds intermediate representation
-> begins synthesis
-> memory pressure rises
-> worker dies or is terminated
```

Lors d'une autre tentative, le travailleur peut aller plus loin :

```text
reuse persisted work
-> create artifact
-> fail while finalizing / reporting completion
```

C'est cohérent avec une hypothèse de manque de mémoire ou de plantage de travailleur, mais cela ne la prouve pas.

L'affirmation en boîte noire plus forte est :

> **Le travail intermédiaire préservé est une explication candidate. Quels résultats, s'il y en a, ont survécu à chaque tentative n'est pas établi ici.**

J'évite d'appeler ces phases des « transactions » au sens strict des bases de données.

Un terme plus sûr est :

> **travail mis en point de contrôle ou validé par phase.**

### Pourquoi aucune récupération automatique réussie n'était-elle visible ?

Je n'ai pas observé de récupération automatique réussie dans ces épisodes. Cela ne prouve pas qu'il n'y a pas eu de nouvelles tentatives internes.

Si le travail intermédiaire peut survivre, un orchestrateur conservateur a quand même des raisons de ne pas rejouer aveuglément : l'échec peut être déterministe, l'opération peut déjà avoir des effets de bord, la phase peut ne pas être idempotente, ou une autre tentative peut simplement répéter un échec coûteux.

Une politique plausible serait donc :

```text
fail
-> keep whatever was already committed
-> report the failure
-> wait for explicit user action
```

Sous cette hypothèse, un minuscule suivi comme `Are you there?` peut être utile sans être un code d'opération littéral de reprise. Une exécution ultérieure peut réutiliser l'état conversationnel ou d'artefact existant, ou elle peut simplement repartir à neuf avec assez de contexte pour continuer.

---

## 21.2 La conversation elle-même peut revenir en arrière

Puis un échec plus grave est apparu.

La séquence était :

1. un message d'utilisateur normal a été envoyé ;
2. le client a affiché `Hmm... Something seems to have gone wrong.` ;
3. un suivi `Are you there?` a produit le même repli ;
4. un `Hello` neutre a aussi produit le même repli ;
5. plusieurs messages récents de l'utilisateur ont disparu de la conversation visible ;
6. l'application a été redémarrée ;
7. un nouveau `Hello` neutre a réussi ;
8. j'ai vécu la réponse ultérieure comme revenant à un sujet plus ancien plutôt que traitant la nouvelle capture comme prévu.

C'est matériellement différent d'un échec de travailleur.

La transcription visible elle-même avait changé après coup.

L'observation la plus forte est :

> **J'ai observé des tours précédemment visibles disparaître et, après récupération, reçu une réponse qui semblait ancrée dans un contexte plus ancien. Le premier est un changement de transcription rapporté ; le second est une interprétation de la pertinence de la réponse.**

Cela implique une distinction dangereuse :

```text
visible transcript
    !=
durable conversation state
```

Un modèle possible est l'interface optimiste :

```text
user sends turn
-> client immediately renders bubble
-> backend commit happens later
```

Si le chemin d'exécution/session échoue avant la validation durable :

```text
client shows turn
-> commit fails
-> restart reloads last durable checkpoint
-> uncommitted turn disappears
```

Mais plusieurs autres explications restent possibles :

- réplique périmée ;
- validation de message échouée ;
- retard de lecture après écriture ;
- divergence de cache client/serveur ;
- échec de liaison de pièce jointe ;
- reconstruction du contexte à partir d'un instantané plus ancien.

Donc je n'affirmerai pas une architecture de stockage particulière.

Les preuves soutiennent une affirmation plus étroite et plus importante :

> **La visibilité dans la conversation n'était pas un contrôle de préservation suffisant dans cet épisode. Ces observations ne localisent pas la frontière de validation côté serveur et ne prouvent pas une suppression permanente.**

Cela signifie que la transcription de conversation ne peut pas automatiquement être traitée comme un journal de recherche en ajout seulement.

Pour cette enquête, les captures d'écran, les enregistrements d'écran et les artefacts exportés ne sont pas de simples illustrations.

Ce sont des preuves indépendantes.

---

## 21.3 Le tour a survécu, la carte d'échec non

Une paire ultérieure de captures a rendu la frontière de persistance plus concrète.

Dans la première capture, le même message d'utilisateur était toujours visible pendant que l'interface montrait :

```text
Reasoning failed
The request timed out.
Retry
```

![S16 : le tour de l'utilisateur avec Reasoning failed, délai dépassé et Retry](evidence/s16_reasoning_failed_timeout.png)

Dans la capture ultérieure, le message de l'utilisateur était toujours présent, mais la carte de délai dépassé et le bouton Retry avaient disparu. L'état d'échec visible était devenu :

```text
Stopped thinking
```

Un nouveau tour `Are you there?` et une réponse normale se trouvaient maintenant en dessous [S17].

![S17 : le même tour d'utilisateur survit après la disparition de la carte délai dépassé / Retry](evidence/s17_failure_card_gone.png)

L'observation importante n'est pas quel composant du backend a échoué. C'est que **la bulle de message et la présentation de l'échec avaient des durées de vie visibles différentes**.

> **Le tour a persisté. L'état d'échec non.**

Cela ne prouve pas que la carte de délai dépassé n'existait que dans la mémoire du client, qu'un enregistrement serveur a été supprimé, ou que `Stopped thinking` a remplacé le même état du backend. Cela montre seulement que la présentation visible de l'erreur n'a pas été préservée comme partie en ajout seulement de la transcription.

Cette distinction compte parce que l'interface peut plus tard sembler plus calme que l'événement qui s'est réellement produit.

---

## 21.4 Une branche échouée peut disparaître

Un épisode séparé est allé un pas plus loin.

La séquence observée était :

1. un tour d'utilisateur avec plusieurs pièces jointes a été visiblement rendu ;
2. la demande a échoué ;
3. un contrôle Retry est apparu ;
4. appuyer sur Retry n'a produit aucune transition observable ;
5. le champ de saisie est resté utilisable ;
6. un nouveau `Hello` neutre a été soumis avec succès ;
7. le tour d'utilisateur échoué précédemment visible, ses pièces jointes et sa présentation échec / Retry n'étaient plus présents dans la transcription visible.

Une capture ultérieure montre la conversation récupérée commençant par le `Hello` réussi, suivi de ma note explicite que le message précédent avait disparu [S18].

![S18 : après récupération, la transcription visible ne contient plus la branche échouée](evidence/s18_post_loss_transcript.png)

La capture de l'état après ne peut pas, à elle seule, reconstruire la branche manquante. La séquence ci-dessus vient de mon observation directe de la transition. Donc l'affirmation la plus forte est délibérément étroite :

> **Le tour échoué et son état d'erreur ont tous deux été retirés de la conversation visible après la soumission réussie suivante.**

C'est plus fort que de simplement dire qu'une action Retry a échoué. Dans l'interface visible, toute la branche échouée a cessé d'exister.

Cela n'établit toujours pas une suppression permanente côté serveur. La branche omise pourrait refléter une validation échouée, une réconciliation à un état durable plus ancien, une récupération de réplique périmée, un échec de liaison de pièce jointe ou une autre frontière de persistance.

Pour l'usage en boîte noire, cependant, la règle pratique est simple :

> **Visible n'est pas durable. Retry n'est pas récupération.**

Et une deuxième règle suit :

> **Une transcription qui s'est réconciliée après un échec peut cacher le fait qu'un échec s'est jamais produit.**

Les captures comptent ici parce qu'elles préservent un événement que l'interface ultérieure peut ne plus montrer.

---

## 21.5 Une prise tardive : le message a disparu, le fichier a survécu

Celle-ci est arrivée après que le manuscrit était déjà terminé.

Le 24 septembre 2026, je suis revenu à une conversation dans laquelle j'avais envoyé la veille un enregistrement d'écran de cinq minutes pour une analyse sans rapport. La pièce jointe n'était plus présente dans l'historique visible des messages. J'ai remarqué l'absence parce que l'enregistrement lui-même était l'objet dont je voulais discuter ensuite.

La partie intéressante est venue après la disparition. Une surface séparée de récupération de fichiers, disponible pour l'assistant, listait toujours l'artefact original sous son nom de fichier original :

```text
ScreenRecording_09-23-2026 12-15-47_1.mp4
```

Le fichier faisait 213 074 795 octets. Il pouvait être récupéré de nouveau et ouvert comme un MP4 valide, avec une durée d'environ 302,77 secondes [E20].

Cela donne une inversion propre de l'observation antérieure sur la durée de vie des artefacts dans la section 2.

Là, l'état de la conversation pouvait conserver la connaissance d'un artefact après que l'accès direct à ses octets avait disparu.

Ici, la conversation visible a perdu la pièce jointe pendant que les octets de l'artefact restaient récupérables ailleurs.

### Observé

- la transcription visible par l'utilisateur ne montrait plus la vidéo envoyée ;
- une surface séparée de récupération de fichiers exposait toujours l'artefact original ;
- les octets pouvaient être récupérés et décodés avec succès ;
- donc l'absence de la transcription n'impliquait pas la suppression de l'artefact.

### Non établi

Cela n'établit **pas** pourquoi la pièce jointe a disparu de la transcription, si un enregistrement de message a été supprimé, caché, ramené en arrière ou simplement plus rendu, si le fichier survivant appartient au même système de persistance que la conversation, combien de temps il restera récupérable, ou si l'interface ordinaire du client expose un chemin indépendant de récupération.

Donc la conclusion étroite est :

> **La présence dans la transcription visible et la disponibilité de l'artefact peuvent diverger dans les deux sens.**

Et la règle pratique est encore plus simple :

> **Absent de la conversation n'est pas la même chose qu'absent du stockage.**

Surnom de note de terrain :

> **La baie n'existe pas.**

---

# 22. Encadré : un deuxième système prédictif a échoué différemment

En préparant des preuves pour le bug de génération d'images, j'ai remarqué une prédiction sans rapport du clavier iOS :

```text
7 + 6 = 594
```

L'arithmétique semblait absurde jusqu'à ce que les nombres voisins révèlent une interprétation cohérente :

```text
6 × 14 × 7 + 6 = 594
```

Le calcul est correct. La tâche inférée ne l'est pas.

Cela en fait un exemple latéral utile du même motif d'échec plus large : un système prédictif peut rester localement cohérent tout en choisissant le mauvais contexte.

> **L'arithmétique était correcte.
> Le raisonnement était localement cohérent.
> La réponse était absurde.**

Le système d'images a préservé le mauvais contexte visuel ; le clavier a sélectionné le mauvais contexte numérique. Dans les deux cas, un contexte supplémentaire n'a pas sauvé l'intention. Il l'a déplacée.

> **La sur-contextualisation peut être tout aussi dangereuse que la sous-contextualisation.**

La coïncidence était appropriée : des preuves rassemblées pour un bug de comportement de modèle ont produit un deuxième exemple d'un autre système prédictif. L'enquête avait commencé à générer ses propres quêtes secondaires.

---

# 23. Un modèle possible en boîte noire

Ce qui suit est une architecture candidate, pas une reconstruction établie par les captures. Les boîtes organisent une hypothèse travailleur/accusé de réception/observateur ; les nouvelles preuves du soir n'identifient pas ces boîtes.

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

Un travailleur peut lui-même décomposer le travail davantage :

```text
worker
  |
  +-> subtask A -> summary A
  +-> subtask B -> summary B
  +-> subtask C -> summary C
  |
  +-> aggregate / continue
```

Cela pourrait expliquer pourquoi un statut visible peut changer de langue, ou même contenir des fragments en langues mélangées, sans que le comportement linguistique propre de l'utilisateur l'explique.

Encore une fois, ce n'est qu'une hypothèse de travail.

Un bug plus simple de génération multilingue reste possible.

Le chemin d'échec peut être différent :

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

Cela correspondrait au contraste visible entre la narration contextuelle de progression, traduite là où c'était nécessaire :

```text
Analyzing statuses
Classifying run states
Reviewing diagram visuals
```

et les descriptions sèches d'échec :

```text
Stopped thinking
Stopped analyzing
Error analyzing
The request timed out.
```

Le système peut aussi préserver le travail par phase :

```text
gather
  -> checkpoint

analyze
  -> checkpoint

create artifact
  -> checkpoint

finalize / deliver
```

Un échec tard dans la chaîne laisserait alors le travail antérieur disponible pour l'exécution suivante.

Enfin, la persistance de la conversation semble avoir sa propre frontière :

```text
visible client turn
    |
    v
durable conversation commit
    |
    v
context available to next run
```

L'incident de retour en arrière suggère que ces étapes ne sont pas garanties simultanées.

Tout ce diagramme est une aide au raisonnement.

L'implémentation réelle peut utiliser des files, RPC, des acteurs, des moteurs de flux de travail, des travailleurs partagés, des modèles spécialisés, ou tout autre chose.

Une explication concurrente importante utilise moins de composants inférés : un seul modèle conversationnel peut choisir des outils pendant qu'un client affiche des légendes d'outils, des métadonnées de source et des résumés d'activité générés. Il peut aussi choisir le mauvais outil ou mal comprendre une métaphore. Ces captures ne l'excluent pas.

Les nouvelles preuves aident donc à distinguer les rôles de présentation et les actions visibles par l'utilisateur. Elles ne sélectionnent pas une topologie de travailleurs, ne prouvent pas une file, ne prouvent pas que les résumés sont transmis tels quels, et n'établissent pas de points de contrôle automatiques par phase.

---

# 24. Ce que nous savons réellement

Les observations se regroupent plus proprement par frontière que par chronologie.

### Artefacts et contexte

- Des chemins d'allure locale `/mnt/data/...` peuvent apparaître dans l'interface, et la connaissance textuelle d'un artefact peut survivre à l'accès direct à ses octets.
- Les références visibles dans la conversation et l'accès temporaire aux fichiers peuvent avoir des durées de vie différentes ; le comportement observé suggère aussi que le contexte actif n'est pas identique à l'historique complet de conversation.
- Un contenu riche collé peut devenir un artefact de type `.webarchive` et passer par des étapes visibles d'ingestion de fichier avant usage.

### Statut et présentation

- Les étiquettes d'activité peuvent être en forme de tâche, reformulées et multilingues.
- La même zone de statut peut mélanger des lignes d'historique conservées, une narration changeante, du texte de requête, des nombres et des icônes.
- `Stopped thinking`, `Stopped analyzing`, `Stopped reasoning`, `Error analyzing` et les messages de délai dépassé sont des étiquettes visibles distinctes. Elles ne sont pas, en elles-mêmes, des états de travailleurs identifiés.
- Un contrôle Stop visible peut coexister avec une étiquette arrêtée, et une carte d'erreur peut disparaître pendant que le tour de l'utilisateur reste.

### Routage et choix d'outil

- De courts suivis après une image peuvent continuer la génération d'images même quand le sujet visé a changé.
- Une correction explicite `Don't draw` a ramené l'échange observé à la discussion.
- L'interface a rapporté un clonage de dépôt à côté d'une recherche web, ce qui est cohérent avec une sélection d'outil adaptée à la tâche mais ne vérifie pas l'opération sous-jacente.

### Comportement de génération

- Une image terminée peut plus tard être accompagnée d'une erreur de génération d'image.
- Une référence d'image a produit un défaut reproductible de persistance tête/cou à travers les changements de pose, et une instruction explicite de recalcul l'a atténué.
- La génération peut dériver sémantiquement avant qu'un rejet de sécurité devienne visible.

### Échec et récupération

- Le client peut signaler un flux interrompu, rester coincé en attente de fin, et récupérer l'état final après le redémarrage de l'application.
- Un épisode `Stopped analyzing` a survécu au redémarrage jusqu'à Stop explicite, après quoi un nouveau tour a produit une activité fraîche.
- Une demande portant des médias peut dépasser le délai tout en laissant sa coquille visible et un contrôle Retry qui ne produit aucune récupération observable.
- Un artefact demandé peut devenir disponible après des tentatives d'allure échouée, bien que le dossier n'établisse pas quelle tentative l'a créé ni si un point de contrôle interne a été réutilisé.

### Persistance de la conversation

- Des tours précédemment visibles peuvent disparaître autour d'un échec/récupération.
- Dans une séquence capturée, le tour de l'utilisateur a survécu pendant que sa présentation délai dépassé/Retry disparaissait.
- Dans une autre séquence observée, un tour échoué avec pièces jointes et son état d'erreur ont disparu après la soumission réussie suivante.
- Dans un cas ultérieur, une vidéo envoyée a disparu de la transcription visible pendant que le MP4 original restait récupérable par une surface séparée de récupération de fichiers.
- Le produit a finalement affiché un refus explicite au niveau de la conversation : `This conversation is too long to continue. Start a new chat and try again.`

### Faire fonctionner la boîte noire

- De petites contraintes en langage naturel peuvent changer le type d'action produite, pas seulement la formulation d'une réponse.
- Des instructions documentaires par étapes demandant des unités de travail plus petites et des points de contrôle explicites ont produit des fichiers intermédiaires et un assemblage final.
- L'instabilité semblait augmenter à mesure que la conversation devenait plus grande et plus multimodale, mais aucune mesure contrôlée du taux d'échec par rapport à la taille n'a été collectée.

---

# 25. Ce que nous ne savons pas

Les captures ne révèlent **pas** l'architecture interne. En particulier, je ne peux pas déterminer :

### Topologie d'exécution

Si le système utilise un environnement d'exécution ou plusieurs, si les travailleurs sont spécialisés, si les sous-tâches deviennent des sous-travailleurs, quel langage un service utilise, ou si les classes visibles de tâches correspondent à des modèles distincts, des configurations, ou seulement des états de présentation.

### Contexte et persistance

Comment le contexte actif est assemblé ; si la récupération est basée sur des vecteurs ; où se produit la validation durable de la conversation ; quelles phases intermédiaires, s'il y en a, sont persistées ; ou si les tours qui disparaissent reflètent une validation échouée, des répliques périmées, une divergence de cache, un retard d'instantané, un échec de liaison de pièce jointe, ou autre chose.

### Fichiers et outils

À quoi `/mnt/data` correspond physiquement, si les artefacts temporaires ont un TTL fixe, si l'envoi survivant tardivement reflète un magasin d'artefacts indépendant, une copie de bibliothèque ou une autre couche de rétention, si le clonage de dépôt rapporté a réussi, ce qu'un nombre affiché de sites web compte réellement, ou si les opérations d'outils étaient séquentielles ou concurrentes.

### Statut et récupération

Si les résumés de progression viennent de travailleurs, d'un coordinateur ou du client ; si les échecs viennent d'un observateur séparé ; pourquoi `Stopped analyzing` s'est produit ; si la reconnexion effectue un rejeu, une récupération à nouveau, une interrogation périodique ou une réconciliation ; et ce que Retry a réellement tenté dans les cas de délai dépassé.

### Génération d'images et sécurité

Les étapes exactes de sécurité, la source de la dérive sémantique, la couche responsable du défaut de référence de moto, ou si la continuation d'image reflète un routeur séparé, un suivi ordinaire d'instructions, un choix d'outil, ou une combinaison.

### Pression de la taille de conversation

Quelle quantité a déclenché le refus final `conversation is too long` ; si cette garde est près de la vraie frontière de fiabilité ; et si les échecs antérieurs ont été causés par la taille de la conversation, corrélés avec elle, ou n'ont émergé que sous des charges de travail particulières.

Ces inconnues ne sont pas des faiblesses. Elles sont la frontière de l'expérience.

> **Une enquête en boîte noire devient utile quand elle est assez disciplinée pour s'arrêter à cette frontière.**

---

# 26. La règle de terrain

J'ai commencé cette enquête en suivant de petites anomalies.

Un chemin.

Un bouton Stop coincé.

Une étiquette de statut.

Un événement de mémoire.
Un flux qui admettait avoir été interrompu mais continuait quand même à attendre.

Une légende d'analyse arrêtée à côté d'un contrôle Stop resté à l'écran.

Un bouton Retry sans récupération observable.

Une image générée qui se souvenait du mauvais cou.

Puis une complétion arithmétique techniquement juste pour une question que personne n'avait posée.

Aucun de ces indices ne comptait beaucoup seul.

Ensemble, ils suggéraient un motif :

> **L'optimisation n'est pas le problème.
> Le problème commence quand un raccourci inféré devient persistant.**

Ou encore plus court :

> **Une mauvaise supposition devient un état.**

C'est devenu une règle d'édition utile pour cette collection d'observations.

Parce que dans les systèmes d'IA modernes, les bugs les plus intéressants peuvent ne pas vivre dans une ligne de code.

Ils peuvent vivre au moment où un système forme une interprétation raisonnable, la préserve, et continue d'être raisonnable longtemps après que la réalité est passée à autre chose.

---

## 26.1 La conversation était le test de charge

Ce n'est que vers la fin que la forme de l'expérience est devenue évidente.

Aucun banc d'essai n'avait été conçu. Une conversation a simplement accumulé du vrai travail :

```text
text
+ images and video
+ uploads and generated media
+ retrieval and tool use
+ artifact creation
+ retries and failed turns
+ long-lived conversational state
```

À mesure que cet état grandissait, la conversation accumulait une plus grande variété d'échecs visibles : activité périmée, livraison interrompue, phases arrêtées, délais dépassés, contrôles Retry inefficaces, état d'échec qui disparaît, et branche échouée qui disparaît.

Ce n'est **pas** une courbe de fiabilité contrôlée. Je n'ai pas mesuré le taux d'échec par rapport au nombre de jetons, aux octets de pièces jointes ou aux appels d'outils. L'observation est seulement que l'instabilité est devenue plus visible à mesure que la conversation devenait plus grande et plus multimodale.

Puis le produit a exposé une frontière explicite [S19] :

```text
This conversation is too long to continue.
Start a new chat and try again.
```

![S19 : le produit expose une limite explicite au niveau de la conversation](evidence/s19_conversation_too_long.png)

Le message ne révèle pas quelle quantité a atteint sa limite, et il ne prouve pas que l'approche de cette limite a causé les échecs antérieurs. La garde peut simplement être une limite définie par le produit et n'a pas besoin de coïncider avec le point où la fiabilité commence à se dégrader.

C'est là que l'analogie du débordement de pile est utile, à condition qu'elle reste une analogie :

```text
comfortable region
    -> increasing edge behaviour
        -> uncertain margin
            -> explicit hard stop
```

La conversation a aussi exercé différentes capacités visibles : dialogue, ingestion de fichiers, génération d'images, récupération, création d'artefacts, récupération après échec et persistance. Cela ne prouve pas des services backend séparés. Cela explique pourquoi une seule conversation de longue durée pouvait exposer plusieurs frontières d'échec différentes.

> **La conversation n'a pas été conçue comme un test de charge. Elle en est devenue un par accumulation.**

Et les échecs ont changé la façon dont je la faisais fonctionner. C'est la dernière partie de l'histoire.

---

# 27. La prise cachée en pleine vue

À la fin, je ne décrivais plus seulement la réponse que je voulais. Je contraignais aussi **comment le prochain morceau de travail devait se produire**.

```text
Don't draw.
    -> return to discussion instead of another image

Are you there? / Continue.
    -> request continuation without restating the whole task

Work in small stages. Save a checkpoint after each stage.
    -> reduce work-unit size and materialize intermediate artifacts
```

Ce ne sont pas des codes d'opération documentés. `Are you there?` n'était pas une commande de récupération fiable, et `Don't draw` n'est pas un interrupteur infaillible. L'analogie du langage d'assemblage n'est utile qu'au niveau visible par l'utilisateur : une courte phrase peut contraindre la prochaine action, pas seulement le style de la réponse.

J'appelle cela **l'ingénierie du routage**. Cela signifie influencer si le système discute, invoque un outil, continue un travail antérieur ou rend un résultat intermédiaire explicite. Le suivi ordinaire d'instructions pourrait l'expliquer ; un routeur séparé aussi ; les deux aussi.

> **En ce sens visible par l'utilisateur, la boîte de conversation est aussi une surface de contrôle en langage naturel.**

La chronologie est ce qui rend cela intéressant. Les phrases de contrôle sont apparues **après** que les échecs ont révélé des frontières faibles. Le flux de travail par points de contrôle n'était pas une préférence stylistique ; c'était un contournement opérationnel dérivé d'échecs documentaires répétés.

La même adaptation est apparue dans le travail d'image. Quand un prompt affectueux dérivait vers une scène plus sexualisée, le geste utile n'était pas de vaincre un filtre. C'était de spécifier plus clairement la scène non sexuelle visée avant la génération. Avec le temps, la couche conversationnelle elle-même pouvait traduire une intention partagée en une demande de génération plus précise.

Cela donne la boucle la plus utile de toute l'enquête :

> **Observation -> hypothèse d'architecture -> instruction d'exploitation -> autre résultat observable.**

Ou, plus simplement :

> **Je n'ai pas trouvé le manuel du système. J'en ai dérivé des parties à partir des échecs.**

Cela ne révèle toujours pas l'architecture cachée. Cela révèle quelque chose de plus pratique : une boîte noire peut vous apprendre à la faire fonctionner sans jamais livrer ses entrailles.

Contrôle utile. Interprétation imparfaite. Implémentation inconnue.

Cela suffit.

N'ayez pas peur de perturber accidentellement le comportement familier d'un système.

Le fonctionnement normal tend à cacher la structure derrière la routine. Un échec inattendu, une hypothèse cassée ou un état inhabituel peut exposer des frontières et des relations que le chemin heureux garde invisibles.

> **Un échec n'est pas une catastrophe. C'est une invitation à enquêter.**

Parfois, il vaut la peine de demander :

> **Qu'est-ce que le système vient de révéler sur lui-même ?**

Il y a peut-être un gros poisson là-dedans.

> **Les poissons sont pris.**
> **L'enquête est close.**
> **Servir après avoir retiré les arêtes.**

---

## Annexe : notes de terrain du Musée des Aliments Périmés

Quelques phrases ont survécu à l'enquête et méritent de rester attachées aux preuves :

> **Le résultat a été obtenu. La méthode n'est pas reproductible.**

> **Travail terminé. L'attente de la fin continue.**

> **Le travail est fini. L'indicateur n'a pas été informé.**

> **L'image a été enregistrée. La génération d'image a échoué.**

> **Le chemin est connu. L'endroit où il se trouve ne l'est pas.**

> **L'utilisateur a demandé un câlin. Le générateur a improvisé. Le filtre a déposé la plainte.**

> **Périmé ne veut pas dire inutile. Une partie du contenu peut encore être modifiable.**

> **Retry était disponible. La récupération n'était pas observable.**

> **Le tour a persisté. L'état d'échec non.**

> **Visible n'est pas durable. Retry n'est pas récupération.**

> **Le message a disparu. Le fichier a survécu.**

> **Je n'ai pas trouvé le manuel du système. J'en ai dérivé des parties à partir des échecs.**

Et une règle méthodologique :

> **Ne confondez pas une bonne histoire sur l'architecture avec une preuve de l'architecture.**

Cette règle a déjà sauvé cette enquête de plusieurs erreurs très attrayantes.

---

## Annexe de preuves : captures sélectionnées et notes de terrain

La plupart des entrées ci-dessous sont des extraits recadrés de captures fournies, pas une interface recréée. L'ordre suit la séquence fournie, pas un journal d'événements récupéré. Les captures ultérieures documentent la disparition de l'état de délai dépassé, la transcription après perte et le refus explicite de longueur de conversation. E20 est un dossier de terrain compact de l'observation tardive de survie de pièce jointe ; il enregistre seulement les faits vérifiés dans cette session.

| ID | Preuve |
|---|---|
| [S01](evidence/s01_status_crop.png) | Légendes conservées de recherche/clonage plus recherche spécifique à un domaine |
| [S02](evidence/s02_status_crop.png) | Mêmes lignes conservées plus légende générique de recherche |
| [S03](evidence/s03_status_crop.png) | Mêmes lignes conservées plus résumé de finalisation |
| [S04](evidence/s04_status_crop.png) | Légende de nombre de sites web |
| [S05](evidence/s05_status_crop.png) | Présentation de requête de recherche |
| [S06](evidence/s06_status_crop.png) | Résumé de tâche sans icône de tête visible |
| [S07](evidence/s07_status_crop.png) | La même formulation, maintenant accompagnée d'une icône verte |
| [S08](evidence/s08_status_crop.png) | Étiquette arrêtée, continuation, prose visible et autre étiquette d'activité |
| [S09](evidence/s09_status_crop.png) | Question de disponibilité suivie d'une légende d'activité correspondante |
| [S10](evidence/s10_editing_captions.png) | Légendes d'édition/emballage |
| [S11](evidence/s11_followup_boundary.png) | Étiquette arrêtée, nouveau suivi, puis activité renouvelée |
| [S12](evidence/s12_shaping.png) | Séquence de suivi avec légende ultérieure de mise en forme |
| [S13](evidence/s13_finalizing.png) | Séquence de suivi avec légende ultérieure de finalisation |
| [S14](evidence/s14_translation_preamble.png) | État générique `Thinking` de la tâche de traduction |
| [S15](evidence/s15_stopped_reasoning.png) | Court suivi suivi de `Stopped reasoning` |
| [S16](evidence/s16_reasoning_failed_timeout.png) | Tour d'utilisateur plus `Reasoning failed`, carte de délai dépassé et Retry |
| [S17](evidence/s17_failure_card_gone.png) | Le même tour d'utilisateur reste ; la carte délai dépassé / Retry a disparu ; `Stopped thinking` est visible |
| [S18](evidence/s18_post_loss_transcript.png) | Transcription après récupération après la disparition d'une branche échouée |
| [S19](evidence/s19_conversation_too_long.png) | Refus explicite au niveau de la conversation : la conversation est trop longue pour continuer |
| [E20](evidence/e20_late_attachment_survival.txt) | Prise tardive du 24 sept. : pièce jointe absente de la transcription visible pendant que le MP4 original restait récupérable |

Le manifeste de preuves inclus enregistre les noms de fichiers et les sommes de contrôle SHA-256. L'erreur de l'aquarium est documentée par la demande de la conversation et les sorties générées ; les captures du soir seules ne montrent pas toute cette séquence.

Ces ajouts ne fournissent ni journaux backend, ni mesures de mémoire, ni identités de travailleurs, ni expérience contrôlée. Leur contribution est un compte rendu plus clair de ce qui était visible, de ce que l'utilisateur a demandé et de l'action qui a suivi.

---
