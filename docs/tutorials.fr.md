# Tutoriels

[English](tutorials.md) · [繁體中文](tutorials.zh-TW.md) · [简体中文](tutorials.zh-CN.md) · [日本語](tutorials.ja.md) · [한국어](tutorials.ko.md) · [Español](tutorials.es.md) · **Français** · [Deutsch](tutorials.de.md) · [Português (Brasil)](tutorials.pt-BR.md) · [Tiếng Việt](tutorials.vi.md)

[Retour au README](README.fr.md)

Six courts guides. Commencez par le premier, puis suivez l'ordre que vous voulez. « Kettle & Fog » est une boutique de thé fictive et ses chiffres sont des exemples.

1. [Définir votre marque](#brand)
2. [Transformer un succès en votre propre script](#research)
3. [Transformer un long enregistrement en une semaine de posts](#week)
4. [Créer une courte vidéo et la vérifier](#video)
5. [Publier, puis en tirer des leçons](#publish)
6. [L'utiliser dans Meta Muse](#muse)

<a id="brand"></a>
## 1. Définir votre marque

**Il vous faut :** votre site, ou cinq à dix anciens posts que vous aimez.

1. Dites : « Lis mon site et écris mon design.md. Mon site est... »
2. Votre assistant relève les couleurs et les polices dans le code du site, et votre ton dans vos propres phrases.
3. Il ne demande que ce qu'il ne trouve pas : à qui vous parlez, la seule chose à retenir, les affirmations approuvées et ce que vous ne voulez jamais dire.
4. Lisez le résultat. Changez ce qui ne va pas, puis dites oui. Toutes les étapes suivantes respectent ce fichier.

Une règle utile est une règle qu'on peut enfreindre. « Ne jamais dire détox » fonctionne. « Être sympathique » ne fonctionne pas.

**Vous obtenez :** `marketing/<brand>/design.md`.

<a id="research"></a>
## 2. Transformer un succès en votre propre script

Le million de vues d'un gros compte peut être une journée ordinaire. Cherchez les posts qui dépassent les vues habituelles **de leur propre compte**.

1. Rassemblez une dizaine de posts récents par compte, y compris les plus ordinaires, dans un fichier nommé `posts.csv` :

   ```csv
   account,url,views
   teashop,p5,980
   teashop,p6,4700
   teashop,p7,1000
   ```

2. Dites : « Trouve les posts qui sortent du lot dans posts.csv et propose-moi trois scripts. » Avec dix posts de la boutique d'exemple, la vérification affiche :

   ```text
     4.5x       4,700 vs usual 1,035  teashop  p6
   ```

3. Votre assistant explique pourquoi ce post a sans doute marché : sa première ligne, sa promesse, son ordre.
4. Il propose jusqu'à trois scripts qui empruntent le schéma, pas les mots. Choisissez-en un.

| Temps | Texte dit | Commence sur le mot | Texte à l'écran |
|---|---|---|---|
| 0-2 s | Vous brûlez votre thé vert. | Vous | Thé brûlé ? |
| 2-9 s | L'eau bouillante le rend amer. | L'eau | Trop chaud = amer |
| 9-16 s | Coupez le feu. Attendez trois minutes, puis versez. | Coupez | Attendre 3 minutes |
| fin | Essayez ce soir. | Essayez | Ce soir |

**Vous obtenez :** `content/<name>/script.md`. Les temps ne figurent que dans ce tableau : images, sous-titres et son restent donc ensemble.

<a id="week"></a>
## 3. Transformer un long enregistrement en une semaine de posts

**Il vous faut :** un podcast, une conférence, un direct ou une longue vidéo, ou sa transcription.

1. Dites : « Transforme ça en une semaine de posts. »
2. Votre assistant liste les moments qui se comprennent seuls, avec leur minutage.
3. Chaque moment reçoit **un** seul format, le meilleur : courte vidéo, carrousel, fil ou article de blog. S'il n'y a que trois moments forts, vous obtenez trois contenus, pas quinze.
4. Chaque contenu est réécrit selon la façon dont on lit à cet endroit, puis sa longueur est vérifiée :

   ```text
   ok   threads.md [58]
   ok   x.md [58]
   ```

5. La semaine est notée dans `calendar.md`, le plus fort en premier.

Compter à l'œil ne marche pas : sur X, un caractère chinois compte pour deux et un lien pour 23.

<a id="video"></a>
## 4. Créer une courte vidéo et la vérifier

Trois possibilités :

- **Vous filmez.** Votre assistant vous donne une liste de plans, propose le montage et attend votre accord.
- **Votre assistant la crée avec du code,** de préférence avec [HyperFrames](https://github.com/heygen-com/hyperframes).
- **Du texte et des images seulement.** Le skill contient un petit outil de secours. Il a besoin de `ffmpeg` et du paquet Python Pillow.

[Voir la vidéo d'exemple](https://ketherchau.github.io/marketing-pipeline-skill/watch/fr.html#backup) (11 secondes, sans son). Elle vient de l'outil de secours, avec ces quatre lignes :

```python
SHOTS = [                         # secondes, titre, petite ligne, image ou None
    (2.5, "You're burning your green tea", "", None),
    (3.0, "Boiling water turns it bitter", "", None),
    (3.0, "Kettle off. Wait 3 minutes.", "Then pour", None),
    (2.5, "Try it tonight", "Kettle & Fog", None),
]
```

Chaque vidéo passe ensuite la même vérification :

```text
ok   final.mp4 1080x1920 30/1 fps 11.00s
     note: no sound track
     look at sheet.jpg, left to right: 0.5s, 1.9s, 3.4s, 4.8s, 6.2s, 7.6s, 9.1s, 10.5s
```

<img src="images/video-check.jpg" alt="Huit images de la vidéo d'exemple réunies en une" width="620">

La vérification échoue si la durée est mauvaise, si le son n'a pas la même durée que l'image, ou si le son est muet ou saturé. L'image unique sert à juger ce qu'un chiffre ne dit pas : l'accroche est-elle lisible, les sous-titres sont-ils clairs, est-ce que cela ressemble à votre marque ? Votre assistant n'entend pas : écoutez la vidéo une fois vous-même.

<a id="publish"></a>
## 5. Publier, puis en tirer des leçons

<img src="images/approval.png" alt="Une conversation où l'assistant montre un post terminé et attend un oui" width="620">

1. Dites : « Prépare le post sur le thé. » Vous voyez le texte exact, le média, le compte, l'heure et l'étiquette IA.
2. Dites oui, ou demandez une modification. Si quelque chose change, la question est reposée.
3. Publiez à la main, ou par une connexion officielle que vous avez déjà configurée. Le skill ne clique jamais à votre place sur Facebook, Instagram ou Threads, car des comptes sont restreints pour cela.
4. Environ deux jours plus tard, puis au bout d'une semaine, dites : « Voici les chiffres. »
5. Votre assistant compare chaque post à **votre propre** niveau habituel, écrit une ligne dans `playbook.md` et propose une seule chose à changer.

Si des posts bien faits sur un sujet ne prennent toujours pas, changez de sujet avant de changer le montage.

<a id="muse"></a>
## 6. L'utiliser dans Meta Muse

> Le guide Muse est nouveau et n'a pas encore été testé dans Muse. Si quelque chose ne marche pas, [ouvrez un ticket](https://github.com/ketherchau/marketing-pipeline-skill/issues).

Muse n'a pas de bouton pour installer un skill : vous le lui transmettez dans la conversation.

1. Envoyez ceci à Muse, en indiquant votre marque :

   ```text
   Lis https://github.com/ketherchau/marketing-pipeline-skill, y compris skills/marketing-pipeline/SKILL.md et references/muse.md. Enregistre le dossier skills/marketing-pipeline comme skill de l'espace de travail, sous le nom marketing-pipeline. Configure-le ensuite pour ma marque, [nom et site], et crée le Space marketing qu'il décrit. Ne publie rien.
   ```

   Si Muse ne peut pas ouvrir le lien, [téléchargez le zip](https://github.com/ketherchau/marketing-pipeline-skill/archive/refs/heads/main.zip) et joignez-le.

2. Ouvrez le Space. Ajoutez une idée, fermez-le, puis rouvrez-le pour vérifier qu'elle est enregistrée.
3. Ensuite, dites « utilise mon skill marketing-pipeline » dans n'importe quelle conversation.

<img src="images/space.png" alt="Deux écrans de téléphone : la liste du jour et un post avec son texte, sa longueur et ses boutons" width="620">

Cette image est une esquisse du plan que le skill donne à Muse. Le vôtre sera différent.

- « Mark ready » signifie que le brouillon est bon. Rien n'est publié.
- Pour montrer le Space à quelqu'un, invitez cette personne en privé. Un lien public copierait aussi vos posts non publiés.

Le guide complet se trouve dans [muse.md](../skills/marketing-pipeline/references/muse.md) (en anglais).
