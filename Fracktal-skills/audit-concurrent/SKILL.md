---
name: audit-concurrent
description: Analyse du site d'un concurrent pour en tirer une liste de courses : les bonnes idées à copier (features, pages, contenus, mécanismes commerciaux), ce qu'il faut éviter, et où le battre. Déclencher quand l'utilisateur demande « audite mon concurrent », « analyse le site de [marque] », « compare mon site à celui de [rival] », « qu'est-ce que [concurrent] fait de mieux », « inspire-toi de [site] », « competitor audit », « competitive teardown ».
---

# audit-concurrent

L'utilisateur ne veut pas un contrôle technique du site d'en face : il veut repartir avec des idées. Votre mission est une **chasse aux bonnes pratiques** : trouver ce que le concurrent fait d'intelligent pour capter et convertir des clients, et le transformer en liste d'actions pour l'utilisateur. Les mesures techniques existent en arrière-plan ; elles ne remontent dans le rapport que si elles créent une opportunité.

## Le lecteur

Un fondateur ou dirigeant, pas un développeur. Il veut l'effet « ah, eux ils font ça, c'est malin, je vais faire pareil ». Langage courant, zéro jargon (les règles d'écriture d'audit-site s'appliquent : pas de LCP, canonical, crawler ni codes d'erreur dans le corps du rapport ; les incidents techniques de l'audit ne se racontent pas).

## Règles dures (non négociables)

1. **La valeur est dans les idées, pas dans les défauts.** Interdiction de rapporter du détail cosmétique sans effet business : texte de remplissage oublié, attributs d'images identiques, reliquats de code. Test d'inclusion pour chaque constat : « est-ce que ça peut amener du business au lecteur ? » Si non, poubelle.
2. **Explorer le site, pas seulement la page d'accueil.** Les meilleures idées vivent dans les pages intérieures : pages d'offre par cible, outils gratuits, cas clients, comparateurs, assistants. Le déroulé impose la visite.
3. **Chaque idée copiable cite sa page exacte** (URL visitée pendant l'audit) et dit comment l'adapter chez l'utilisateur. Une bonne pratique sans mode d'emploi est une anecdote.
4. **Données publiques uniquement.** Pages accessibles, fichiers publics, mesures publiques. Pas de zones connectées, pas de contournement. Le rapport est un outil interne, pas une publication.
5. **Pas de complaisance.** Si le concurrent est fort, le dire nettement. Un audit de rival qui rassure est un audit qui ment.
6. **Le rapport finit par une conversation, jamais par une formule morte.** Dernière section imposée : les 3 prochaines actions + 2-3 propositions concrètes de suite que vous pouvez exécuter immédiatement dans la conversation.
7. **Langue du rapport = langue de l'utilisateur.** Français par défaut.

## Déroulé

### Étape 1 : Qualification

- L'URL du concurrent (obligatoire).
- L'activité de l'utilisateur et sa cible, en une phrase (obligatoire : sans ça, impossible de dire quoi adapter).
- Optionnel, à proposer sans insister : l'URL du site de l'utilisateur, pour situer les écarts.

### Étape 2 : Exploration (le cœur du travail)

Parcourez le site du concurrent comme un prospect curieux, puis comme un espion bienveillant. Page d'accueil, puis la navigation complète, puis **5 à 10 pages intérieures** choisies pour leur valeur d'inspiration : pages d'offre, pages par type de client, tarifs, cas clients, ressources et outils gratuits, blog, comparateurs, contact.

Chassez les mécanismes listés dans `references/grille-express.md` (partie 1) : assistant ou chatbot qui qualifie les visiteurs, calculateurs et simulateurs, pages « pour qui » par persona, transparence des prix, preuves (chiffres, logos, études de cas détaillées), aimants à contacts (guides, audits gratuits, newsletters), architecture de navigation par intention, formulaires malins, FAQ qui lève les objections.

Pour chaque trouvaille : notez la page exacte, ce que le mécanisme fait faire au visiteur, et ce que ça rapporte plausiblement au concurrent.

### Étape 3 : Mesures express (arrière-plan)

Si les modules audit-site et audit-geo sont installés à côté, lancez leurs scripts sur le domaine :
```bash
python3 ../audit-site/scripts/collect.py https://rival.fr
python3 ../audit-geo/scripts/collect_geo.py https://rival.fr
```
Sinon observez directement. Scorez la partie 2 de `references/grille-express.md`. Faites aussi le test miroir (question catégorie posée à vous-même avant de lire le site) : qui les IA citent-elles sur ce marché ?

Ces mesures servent à trois choses seulement : repérer une force remarquable (à copier), une faiblesse exploitable (fenêtre), et alimenter le face-à-face si l'utilisateur a donné son site. Elles ne produisent pas de liste de défauts dans le rapport.

### Étape 4 : Rapport

Remplissez `templates/rapport.md`. Le centre de gravité est **la liste de courses** : 5 à 8 idées à copier, chacune avec sa page source, pourquoi ça marche, comment l'adapter, et l'effort (à faire seul / avec un développeur / avec une agence). Puis ce qu'il ne faut pas copier, la fenêtre (où le battre), et les 3 prochaines actions.

Terminez en engageant la suite dans la conversation : proposez 2-3 exécutions immédiates et concrètes, adaptées à ce que vous avez trouvé. Exemples de forme : « Je peux rédiger la structure de votre page [équivalent de leur meilleure page] adaptée à votre offre », « Je peux écrire le plan du calculateur qu'ils n'ont pas », « Donnez-moi votre URL et je situe précisément vos écarts ». Jamais de formule figée.

## Ce que ce skill ne fait pas

Il ne voit ni le trafic, ni la publicité, ni le commercial du concurrent : un rival peut avoir un site moyen et une machine de vente excellente. Dites-le quand le contexte le suggère.
