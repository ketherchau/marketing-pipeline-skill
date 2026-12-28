<p align="center"><img src="banner.jpg" alt="Marketing Pipeline : un ruban rose fait passer une idée par les règles de marque, la recherche, le script, la vidéo, les posts, le tampon de validation et les résultats, puis revient au début" width="860"></p>

<h1 align="center">Marketing Pipeline</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.zh-TW.md">繁體中文</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <b>Français</b> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.vi.md">Tiếng Việt</a>
</p>

<p align="center"><b>Une idée entre. Une semaine de posts en sort. Rien n'est publié sans votre accord.</b></p>

<p align="center">Un skill qui apprend à votre assistant IA à gérer votre marketing du début à la fin : règles de marque, recherche, scripts, vidéo, posts, publication et leçons à tirer des résultats.</p>

<p align="center">
  <a href="#quick-start">Démarrage rapide</a> ·
  <a href="#see-it-work">Voir le résultat</a> ·
  <a href="tutorials.fr.md">Tutoriels</a> ·
  <a href="../skills/marketing-pipeline/SKILL.md">Le skill</a> ·
  <a href="#limits">Limites</a>
</p>

<p align="center"><a href="https://ketherchau.github.io/marketing-pipeline-skill/watch/fr.html#stages"><img src="hero.gif" alt="Petit film : la demande de transformer une dégustation de thé en une semaine de posts traverse les sept étapes et reçoit le tampon de validation" width="720"></a></p>

## Pourquoi l'utiliser ?

Demandez un post à votre assistant, vous en obtenez un. Le lendemain, il a oublié vos couleurs, votre ton et ce qui avait marché.

- **Il se souvient de votre marque.** Un seul fichier contient votre style, votre ton et les affirmations approuvées, et chaque étape le respecte.
- **Il part de faits.** Il cherche les posts qui dépassent les vues habituelles de leur propre compte, pas seulement les gros comptes.
- **Il vérifie son travail.** De petits scripts mesurent la longueur des textes, la durée des vidéos et le son, sans deviner.
- **Vous pouvez arrêter puis reprendre.** Chaque étape laisse un fichier, et n'importe quelle conversation peut continuer.

## Sept étapes

| Étape | Ce que vous obtenez |
| --- | --- |
| 1. **Marque** | Vos règles dans un fichier, `design.md` |
| 2. **Recherche** | Les posts qui dépassent leur niveau habituel, et pourquoi |
| 3. **Script** | Jusqu'à trois scripts dans votre ton, avec une liste de plans |
| 4. **Vidéo** | Vos images montées, ou une vidéo créée, puis vérifiée |
| 5. **Posts** | Un contenu long transformé en une semaine de posts |
| 6. **Publication** | Un post prêt, qui attend votre accord |
| 7. **Mesure** | Vos résultats face à votre niveau habituel, gardés pour la suite |

Commencez à l'étape de votre choix. Vous avez déjà une vidéo ? Passez directement aux posts.

<a id="quick-start"></a>
## Démarrage rapide

| Méthode | Idéal pour | Comment commencer |
| --- | --- | --- |
| **Agents de code et de terminal** | Claude Code, Codex, Cursor | `npx skills add ketherchau/marketing-pipeline-skill` |
| **Meta Muse** | Un Space marketing sur votre téléphone (nouveau, pas encore testé dans Muse) | [Suivre le tutoriel Muse](tutorials.fr.md#muse) |
| **Grok Bot** | Une page marketing, des recherches sur X et des routines, sur l'ordinateur de votre Bot | `Save https://github.com/ketherchau/marketing-pipeline-skill as a private skill, with all its files` |
| **Applications qui acceptent un fichier de skill** | Utilisez le dossier `skills/marketing-pipeline` qu'il contient | [Télécharger le zip](https://github.com/ketherchau/marketing-pipeline-skill/archive/refs/heads/main.zip) |
| **À la main** | Copiez ou liez `skills/marketing-pipeline` dans votre dossier de skills | `git clone https://github.com/ketherchau/marketing-pipeline-skill.git` |

Le skill est gratuit, sans serveur, sans compte et sans suivi. **Ne collez jamais de mot de passe ni de clé dans une conversation.**

### Commencer pas à pas

1. **Installez le skill** avec l'une des méthodes ci-dessus.
2. **Définissez votre marque :** « Lis mon site et écris mon design.md. »
3. **Trouvez une idée :** « Cherche ce qui marche sur le café à la maison et propose-moi trois scripts. »
4. **Créez :** « Monte les clips de raw/ en un Reel de 45 secondes. »
5. **Déclinez :** « Transforme ça en une semaine de posts. »
6. **Validez :** regardez le texte, le média, le compte et l'heure, puis dites oui.
7. **Apprenez :** « Voici les chiffres de la semaine dernière. Et maintenant ? »

Ou collez ceci en une fois :

```text
Mets en place mon marketing avec le skill marketing-pipeline (https://github.com/ketherchau/marketing-pipeline-skill). Ma marque est [nom et site]. Écris d'abord mon design.md et montre-le-moi, puis propose trois idées pour cette semaine. Avance étape par étape et ne publie rien sans mon accord.
```

## Parlez simplement à votre assistant

| Vous dites | Votre assistant |
| --- | --- |
| « Transforme ce podcast en une semaine de posts » | Choisit les moments forts et les réécrit pour chaque plateforme |
| « Pourquoi ce post a-t-il marché ? » | Le compare au niveau habituel du compte et explique le schéma |
| « Écris un post pour “comment infuser du thé vert” » | Suit vos règles et vos meilleurs anciens posts |
| « Cette vidéo est-elle prête ? » | Vérifie la durée et le son, et regarde huit images réunies en une |
| « Prépare le post de mardi » | Montre exactement ce qui sera publié, puis attend |
| « Que devrais-je arrêter ? » | Lit vos résultats et propose un changement |
| « Je veux une pub réaliste avec des gens qui utilisent mon produit » | Indique les plans à filmer, puis écrit une liste de prises au téléphone ou des prompts pour le reste, en annonçant d'abord le prix |

<a id="see-it-work"></a>
## Voir le résultat

Quatre courts films réalisés avec le skill. Celui sur le thé est en anglais, ceux de Matcha en chinois traditionnel. Cliquez sur l'un d'eux pour le voir avec le son.

<p align="center">
  <a href="https://ketherchau.github.io/marketing-pipeline-skill/watch/fr.html#tea"><img src="sample.gif" alt="Vidéo d'exemple : l'eau bouillante gâche un thé vert, on éteint la bouilloire, un minuteur de trois minutes défile et une bonne tasse est servie" title="Vous brûlez votre thé vert" width="135"></a>
  <a href="https://ketherchau.github.io/marketing-pipeline-skill/watch/fr.html#matcha"><img src="matcha.gif" alt="Vidéo Matcha : un bol de matcha, quatre choix de A à D et un brouillon de message envoyé seulement après avoir touché Approuver" title="Matcha, en animation" width="135"></a>
  <a href="https://ketherchau.github.io/marketing-pipeline-skill/watch/fr.html#matcha-flow"><img src="matcha-flow.webp" alt="Vidéo Matcha réaliste : une femme hésite devant son téléphone à table, quatre choix de A à D apparaissent, puis un homme s'assoit sur la chaise vide devant deux tasses" title="Matcha, en images réalistes" width="135"></a>
  <a href="https://ketherchau.github.io/marketing-pipeline-skill/watch/fr.html#matcha-five"><img src="matcha-five.webp" alt="Vidéo Matcha réaliste : une flamme s'éteint, douze pierres s'allument, neuf blocs de bois se mettent en place, des planètes en laiton s'alignent et deux fils de lumière se rejoignent, puis le lait et le matcha tournoient dans un même bol" title="Matcha, cinq réponses à une question" width="135"></a>
</p>

| Film | Durée | Ce qu'il montre | Réalisé avec |
| --- | --- | --- | --- |
| 1. **Vous brûlez votre thé vert** | 15 s | Un processus complet, des règles de marque aux brouillons, pour une boutique fictive | HyperFrames |
| 2. **Matcha, en animation** | 21 s | Un vrai produit, dont chaque affirmation est vérifiée | HyperFrames |
| 3. **Matcha, en images réalistes** | 27 s | Des personnes et une pièce d'aspect réaliste | Google Flow (120 crédits) |
| 4. **Matcha, cinq réponses à une question** | 23 s | Une fonction expliquée avec des objets, sans personne | Google Flow (90 crédits) |

### Comment chacun a été réalisé

1. **Vous brûlez votre thé vert :** Cette vidéo de 15 secondes vient d'une vraie exécution du skill dans Claude Code, réalisée avec HyperFrames. Rien n'a été publié. « Kettle & Fog » est une boutique de thé fictive. Les chiffres sont des exemples.<br>[Règles de marque](../examples/kettle-and-fog/design.md) · [Script](../examples/kettle-and-fog/content/burnt-green-tea/script.md) · [Source de la vidéo](../examples/kettle-and-fog/content/burnt-green-tea/edit/index.html) · [Trois posts](../examples/kettle-and-fog/content/burnt-green-tea/posts) · [Tout le processus](../examples/kettle-and-fog/README.md)
2. **Matcha, en animation :** Un vrai produit : [Matcha](https://github.com/ketherchau/matcha-skill), une skill de rencontre pour assistants IA, du même auteur (18 ans et plus). La skill a repris les couleurs du site, vérifié chaque affirmation, proposé trois scripts et réalisé celui que l'auteur a choisi. Le film demande : « Si l'IA vous cherche quelqu'un, quelle étape ne lui confieriez-vous jamais ? »<br>[Script](../examples/matcha/script.md) · [Source de la vidéo](../examples/matcha/edit/index.html) · [Trois posts](../examples/matcha/posts) · [Tout le processus](../examples/matcha/README.md)
3. **Matcha, en images réalistes :** La même question, cette fois avec des images réalistes de Google Flow. Il a fallu cinq clips et 120 crédits, dont une reprise parce que la vapeur ressemblait à de la fumée. Le texte a été ajouté au montage, donc aucune lettre déformée.<br>[Script](../examples/matcha-flow/script.md) · [Source de la vidéo](../examples/matcha-flow/edit/index.html) · [Trois posts](../examples/matcha-flow/posts) · [Tout le processus](../examples/matcha-flow/README.md)
4. **Matcha, cinq réponses à une question :** Il présente une fonction par une question : êtes-vous compatibles ? Cinq gros plans représentent les cinq systèmes que Matcha compare, sans personne à l'image. Il a fallu sept clips et 90 crédits Google Flow, sans aucune reprise. Les lectures de Matcha sont là pour s'amuser, pas pour prédire.<br>[Script](../examples/matcha-five/script.md) · [Source de la vidéo](../examples/matcha-five/edit/index.html) · [Trois posts](../examples/matcha-five/posts) · [Tout le processus](../examples/matcha-five/README.md)

### Ce que vous voyez en cours de route

<p align="center"><img src="../examples/kettle-and-fog/content/burnt-green-tea/edit/sheet.jpg" alt="Huit images d'une courte vidéo sur le thé vert réunies en une" width="620"></p>
<p align="center"><sub>La vérification du film sur le thé par le skill : durée et son sont validés, et huit images sont réunies en une seule pour être examinées.</sub></p>

<p align="center"><img src="images/approval.png" alt="Une conversation : l'assistant montre un post terminé avec son compte, son heure et son étiquette IA, et attend un oui" width="620"></p>
<p align="center"><sub>Avant toute publication, vous voyez exactement quoi, où et quand. (Illustration)</sub></p>

<p align="center"><img src="images/space.png" alt="Deux écrans de téléphone : la liste de la semaine et un post avec son texte, sa longueur et ses boutons" width="620"></p>
<p align="center"><sub>Le Space que le skill demande à Meta Muse de créer. (Esquisse ; le vôtre sera différent)</sub></p>

## Tutoriels

De courts guides : quoi dire et ce que vous obtenez.

1. [Définir votre marque](tutorials.fr.md#brand)
2. [Transformer un succès en votre propre script](tutorials.fr.md#research)
3. [Transformer un long enregistrement en une semaine de posts](tutorials.fr.md#week)
4. [Créer une courte vidéo et la vérifier](tutorials.fr.md#video)
5. [Publier, puis en tirer des leçons](tutorials.fr.md#publish)
6. [L'utiliser dans Meta Muse](tutorials.fr.md#muse)

## Vous gardez la main

- **Chaque post demande son propre accord.** Si le texte, le média, le compte ou l'heure change, la question est reposée.
- **Il emprunte des schémas, jamais du contenu.** Aucune phrase, image, visage, voix ou musique copiés.
- **Rien n'est inventé.** Ni avis, ni résultats, ni prix, ni fausse rareté.
- **C'est vous qui ajoutez l'étiquette IA.** Le skill vous signale quand une plateforme la demande et où l'activer.
- **Il ne clique pas à votre place sur les réseaux.** Des comptes sont restreints pour cela. Vous publiez à la main ou par une connexion officielle.

<a id="limits"></a>
## Limites

- **Il ne peut pas promettre de portée.** Il compare vos résultats à votre propre niveau habituel, rien de plus.
- **Votre assistant n'entend pas.** Écoutez chaque vidéo une fois avant de la publier.
- **La vérification vidéo a besoin de `ffmpeg`.** Elle trouve les défauts techniques, pas les vidéos ennuyeuses.
- **Les règles des plateformes changent.** Les limites du skill ont été relevées en décembre 2026.
- **Votre fournisseur d'IA voit votre conversation** avec l'assistant.
- **Le guide Muse n'a pas encore été testé dans Muse.**

## Les sources

Elles ont inspiré ce skill. Aucun code ni texte n'en a été copié.

- [Aaron Chew, Ai Made Simple](https://www.facebook.com/reel/2817508855312720): le court reel qui a inspiré les étapes de création
- [NVIDIA nano-code2video](https://github.com/NVlabs/nanolize/tree/main/nano-code2video/skill): un seul tableau de plans, et la vérification des images en une seule
- [Nano Code2Video, YouTube](https://youtu.be/xcmsp6PqqwI): vidéo de présentation de films réalisés avec du code
- [Oil, My Pure AI Video Workflow](https://book.oiloil.org/en/blog/ai-video-automation-framework): la voix avant l'image, et pourquoi le sujet compte plus que la finition

Encore mieux avec ces outils. Tous sont facultatifs ; certains demandent un compte ou sont payants :

- [HyperFrames](https://github.com/heygen-com/hyperframes): vidéos créées avec du code
- [video-use](https://github.com/browser-use/video-use): montage de personnes face caméra
- [Klint](https://tryklint.ai): posts qui dépassent leur niveau habituel
- [Vitapia](https://www.vitapia.app): test de posts sur un public hongkongais simulé

## Licence

[MIT](../LICENSE)

---

<p align="center"><sub>La bannière, le film et les images ont été dessinés en HTML. <a href="src">Voir la source</a>.</sub></p>
