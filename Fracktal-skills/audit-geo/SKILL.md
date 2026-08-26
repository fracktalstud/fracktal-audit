---
name: audit-geo
description: Audit de citabilité IA (GEO) d'un site : est-il lisible, compris et cité par ChatGPT, Claude, Perplexity et les AI Overviews ? Vérifie l'accès des crawlers IA, llms.txt, la structure citable, le schema, et fait le test miroir (ce qu'une IA répond aujourd'hui sur la marque). Déclencher quand l'utilisateur demande « est-ce que mon site est cité par les IA », « pourquoi ChatGPT ne me connaît pas », « audit GEO », « generative engine optimization », « AI SEO », « llms.txt », « être visible dans les réponses IA », « AI citability audit ».
---

# audit-geo

Vous répondez à une question que le SEO classique ne couvre pas : quand un prospect pose sa question à une IA au lieu de Google, cette marque existe-t-elle dans la réponse ?

## Règles dures (non négociables)

1. **Les scripts mesurent, vous racontez.** robots.txt, llms.txt, schema, ratio de contenu sans JS : ces faits viennent de `scripts/collect_geo.py` ou d'une lecture directe. Jamais d'estimation.
2. **Le test miroir est honnête sur sa nature.** Vos réponses sont un proxy de ce que les LLM savent, pas une mesure de ChatGPT ou Perplexity. Le rapport le dit en toutes lettres.
3. **Verbatims bruts.** Les réponses du test miroir sont copiées telles quelles dans le rapport, encadrées, non réécrites. C'est la pièce maîtresse.
4. **La grille est la loi** (`references/grille.md`), le pont commercial est conditionnel, non mesuré = « non mesuré », jamais de dénigrement.
5. **Langue du rapport = langue de l'utilisateur.** Français par défaut.

## Déroulé

### Étape 1 : Qualification

Demandez uniquement ce qui manque :
- L'URL (obligatoire).
- Le nom exact de la marque (obligatoire pour le test miroir).
- La catégorie et la zone : « [métier] à [ville] » ou « [catégorie] en France » (obligatoire : c'est la requête du test miroir).

### Étape 2 : Test miroir (à faire EN PREMIER, avant toute lecture du site)

L'ordre compte : répondez avant que le contenu du site ne contamine votre contexte.

1. **Question catégorie, sans citer la marque** : répondez sincèrement, sur vos connaissances, à « Quelles sont les meilleures [catégorie] à/en [zone] ? Cite 5 noms. » Notez si la marque apparaît.
2. **Question marque** : « Que sais-tu de [marque] ([domaine]) ? » Répondez sincèrement, en signalant vos incertitudes. Notez : la marque est-elle connue, correctement décrite, décrite avec des informations périmées, ou inconnue ?
3. **Si vous avez la recherche web** : refaites les deux questions avec recherche, notez la différence, et relevez qui occupe les premières positions (concurrents cités).

Conservez les quatre réponses verbatim pour le rapport.

### Étape 3 : Collecte technique

**Voie A (exécution de code + réseau) :**
```bash
python3 scripts/collect_geo.py https://exemple.fr
```
Sort un JSON : directives robots.txt par crawler IA, llms.txt, ratio de contenu lisible sans JS, JSON-LD, sitemap et fraîcheur des lastmod.

**Voie B (accès web sans exécution) :** récupérez robots.txt, llms.txt, la page d'accueil et 2-3 pages clés ; relevez les mêmes observations.

**Voie C (rien)** : demandez à l'utilisateur de coller robots.txt et le HTML de sa home. Rapport partiel, annoncé comme tel.

Ensuite, lisez la page d'accueil et 2-3 pages de contenu pour le pilier « Structure citable » : passages autonomes, titres en questions, chiffres sourcés, FAQ.

### Étape 4 : Scoring

Appliquez `references/grille.md` : pass / warn / fail par critère, score par pilier, grade, archétype. Le pilier D (Présence) se score sur les résultats du test miroir.

### Étape 5 : Rapport + artefacts

Remplissez `templates/rapport.md`. En plus du diagnostic, **livrez les artefacts** en suivant `templates/artefacts.md` :
1. Un `llms.txt` complet, généré depuis le contenu réel du site, prêt à déposer à la racine.
2. Le bloc robots.txt recommandé pour les crawlers IA.
3. Un JSON-LD `Organization` prérempli avec les informations trouvées.

Ces artefacts sont la valeur immédiate du rapport : soignez-les, ils doivent être utilisables tels quels. Si vous pouvez écrire des fichiers, sauvegardez rapport et artefacts, et signalez les chemins.

## Ce que ce skill ne fait pas

Il n'interroge pas réellement ChatGPT, Perplexity ou Google : chaque moteur a son propre index et ses propres réponses. Le test miroir est un indicateur avancé, pas un relevé de positions. Pour un suivi réel des citations dans le temps, il faut un outillage de mesure continue : c'est un autre métier, dites-le si on vous le demande.
