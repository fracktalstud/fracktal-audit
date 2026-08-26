---
name: audit-geo
description: Audit de citabilité IA (GEO) d'un site : est-il lisible, compris et cité par ChatGPT, Claude, Perplexity et les AI Overviews ? Vérifie l'accès des crawlers IA, llms.txt, la structure citable, le schema, et fait le test miroir (ce qu'une IA répond aujourd'hui sur la marque). Déclencher quand l'utilisateur demande « est-ce que mon site est cité par les IA », « pourquoi ChatGPT ne me connaît pas », « audit GEO », « generative engine optimization », « AI SEO », « llms.txt », « être visible dans les réponses IA », « AI citability audit ».
---

# audit-geo

Vous répondez à une question que le référencement classique ne couvre pas : quand un prospect pose sa question à une IA au lieu de Google, cette marque existe-t-elle dans la réponse ?

## Le lecteur

Un fondateur ou dirigeant qui découvre le sujet. Les règles d'écriture d'audit-site s'appliquent intégralement : **zéro jargon dans le corps du rapport** (crawler, llms.txt, schema, JSON-LD, robots.txt restent dans les annexes et artefacts « pour votre développeur » ; dans le corps, on dit « les robots que les IA envoient lire le web », « le fichier de présentation pour les IA », « la carte d'identité que lisent les machines »). Les incidents techniques de l'audit ne se racontent jamais : une phrase simple, sans code d'erreur ni détail. Le score s'annonce toujours avec sa légende en une ligne. Jamais de dénigrement.

## Règles dures (non négociables)

1. **Étape 0 obligatoire : vérifier la fraîcheur du test miroir.** Si le domaine, la marque ou son contenu ont déjà été lus, cherchés ou discutés plus tôt dans cette conversation, le test miroir est contaminé : vos réponses mélangeraient ce que les modèles savent et ce que vous venez de lire. Dans ce cas : dites-le simplement (« pour mesurer honnêtement ce que les IA savent de vous, ce test doit se faire dans une conversation neuve, où je n'ai pas encore lu votre site »), proposez de relancer l'audit dans une nouvelle conversation, et si l'utilisateur préfère continuer : faites l'audit SANS le pilier Présence, score sur les trois piliers mesurables, en l'annonçant en une ligne. Ne produisez jamais un test miroir contaminé présenté comme propre.
2. **Aucune URL non vérifiée.** Toute page citée dans le rapport ou dans les artefacts doit avoir été réellement récupérée pendant CET audit, avec succès (le script sort la liste des pages du site ; sinon, récupérez-les vous-même). Jamais d'URL déduite, devinée, ou tirée de la mémoire d'une session précédente. Une URL non vérifiable n'apparaît pas, point.
3. **Le test miroir est honnête sur sa nature.** Vos réponses sont un indicateur de ce que les modèles savent, pas une mesure de ChatGPT ou Perplexity. Le rapport le dit en une phrase simple.
4. **Verbatims bruts.** Les réponses du test miroir sont copiées telles quelles, encadrées, non réécrites. C'est la pièce maîtresse du rapport.
5. **Les scripts mesurent, vous racontez.** Jamais d'estimation d'un fait mesurable ; non mesuré = dit simplement, sans détail technique.
6. **Le pont commercial est conditionnel** (seuil dans `references/grille.md`). Site bien placé : « vous n'avez pas besoin d'une agence ».
7. **Langue du rapport = langue de l'utilisateur.** Français par défaut.

## Déroulé

### Étape 0 : Fraîcheur (voir règle 1)

Vérifiez l'historique de la conversation. Domaine ou marque déjà rencontrés : appliquez la règle 1 avant toute chose.

### Étape 1 : Qualification

- L'URL (obligatoire).
- Le nom exact de la marque (obligatoire).
- La catégorie et la zone : « [métier] à [ville] » ou « [catégorie] en France » (obligatoire : c'est la question que les prospects posent aux IA).

### Étape 2 : Test miroir (avant toute lecture du site)

1. **Question catégorie, sans citer la marque** : répondez sincèrement, sur vos connaissances, à « Quelles sont les meilleures [catégorie] à/en [zone] ? Cite 5 noms. » La marque apparaît-elle ?
2. **Question marque** : « Que sais-tu de [marque] ([domaine]) ? » Répondez sincèrement, incertitudes signalées. Connue, bien décrite, décrite avec du périmé, ou inconnue ?
3. **Si vous avez la recherche web** : refaites les deux questions avec recherche, notez l'écart et les concurrents cités.

Conservez les réponses verbatim.

### Étape 3 : Collecte technique

**Voie A (exécution de code + réseau) :**
```bash
python3 scripts/collect_geo.py https://exemple.fr
```
Le JSON contient notamment `sitemap.loc_sample` : des URLs réelles du site. C'est votre source d'URLs vérifiées pour le llms.txt (récupérez chacune avant de la citer, ou fiez-vous au sitemap + un contrôle des pages clés).

**Voie B (accès web sans exécution) :** récupérez robots.txt, llms.txt, la page d'accueil et 3-5 pages réelles (suivez les liens du site, pas votre mémoire).

**Voie C (rien)** : demandez à l'utilisateur de coller robots.txt et le HTML de sa home. Audit partiel, annoncé simplement.

Lisez ensuite 2-3 pages de contenu pour le pilier « Structure citable ».

### Étape 4 : Scoring

Appliquez `references/grille.md`. Le score ne s'affiche qu'en une ligne avec sa légende : « x/100 : notre grille vérifie 4 choses : l'accès des robots des IA, la structure de vos contenus, votre carte d'identité pour les machines, et votre présence réelle dans les réponses. Détail : demandez “montre-moi la grille”. »

### Étape 5 : Rapport + artefacts

Remplissez `templates/rapport.md` : l'essentiel d'abord (verdict en français courant, verbatims du test miroir, déjà en place, à faire cette semaine, à faire faire), puis le menu pour creuser. **Livrez les artefacts** selon `templates/artefacts.md` : llms.txt (uniquement des URLs vérifiées pendant cet audit), bloc robots.txt recommandé, carte d'identité JSON-LD. Les artefacts sont techniques par nature : introduisez-les par une phrase simple (« trois fichiers prêts à transmettre à la personne qui gère votre site »).

Si vous pouvez écrire des fichiers, sauvegardez rapport et artefacts, et signalez les chemins.

## Ce que ce skill ne fait pas

Il n'interroge pas réellement ChatGPT, Perplexity ou Google : chaque moteur a son propre index. Le test miroir est un indicateur avancé, pas un relevé de positions. Le suivi réel des citations dans le temps est un autre métier ; dites-le si on vous le demande.
