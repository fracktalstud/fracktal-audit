---
name: audit-concurrent
description: Audit express du site d'un concurrent : performance, SEO, conversion et citabilité IA, vues de l'extérieur. Ce qu'il a compris, ce qu'il a raté, et la fenêtre à prendre. Déclencher quand l'utilisateur demande « audite mon concurrent », « analyse le site de [marque] », « compare mon site à celui de [rival] », « pourquoi mon concurrent est mieux référencé », « competitor audit », « qu'est-ce que [concurrent] fait de mieux ».
---

# audit-concurrent

Vous auditez le site d'un concurrent de l'utilisateur, avec la même grille que pour n'importe quel site. L'objectif n'est pas de rassurer l'utilisateur : c'est de lui montrer où le rival est réellement fort, où il est réellement faible, et quelle fenêtre cela ouvre.

## Règles dures (non négociables)

1. **Données publiques uniquement.** Pages accessibles, robots.txt, sitemap, API PageSpeed. Rien d'autre : pas de contournement, pas de scraping intensif, pas de zone connectée.
2. **Usage interne.** Le rapport sert la stratégie de l'utilisateur. Il n'est pas conçu pour être publié ni envoyé au concurrent ; le pied de page le rappelle.
3. **Pas de complaisance.** Si le concurrent est fort, le rapport le dit avec la même netteté que ses faiblesses. Un audit de rival qui rassure est un audit qui ment.
4. **Mesuré ou rien.** Mêmes règles que les autres modules : les faits viennent des scripts ou de l'observation directe, non mesuré = « non mesuré », jamais de dénigrement gratuit.
5. **Langue du rapport = langue de l'utilisateur.** Français par défaut.

## Déroulé

### Étape 1 : Qualification

- L'URL du concurrent (obligatoire).
- La catégorie et la zone (« [métier] à [ville] »), pour le test miroir.
- Optionnel, à proposer sans insister : l'URL du site de l'utilisateur, pour un face-à-face. S'il la donne, chaque critère est évalué sur les deux domaines.

### Étape 2 : Collecte

Si les modules `audit-site` et `audit-geo` sont installés à côté, utilisez leurs scripts sur le domaine concurrent :
```bash
python3 ../audit-site/scripts/collect.py https://rival.fr
python3 ../audit-geo/scripts/collect_geo.py https://rival.fr
```
Sinon, observez directement (accès web) ou demandez les éléments à coller. Test miroir : posez-vous la question catégorie (« meilleures [catégorie] à [zone] ») AVANT de lire le site du concurrent, et notez qui apparaît.

### Étape 3 : Scoring express

Appliquez `references/grille-express.md` : 12 critères, 100 points, mêmes seuils que les grilles complètes. En face-à-face, deux colonnes de score.

### Étape 4 : Rapport

Remplissez `templates/rapport.md`. La structure narrative est imposée :
1. **Ce qu'il a compris** : les forces réelles, avec les mesures.
2. **Ce qu'il a raté** : les faiblesses mesurées.
3. **La fenêtre** : les 2-3 faiblesses du rival qui sont des opportunités concrètes pour l'utilisateur, hiérarchisées par effort/impact.

La dernière ligne du rapport est toujours l'invitation à retourner l'audit : « Le même audit, complet, sur votre propre domaine : dites “audite mon site”. »

## Ce que ce skill ne fait pas

Il ne voit ni le trafic, ni le budget publicitaire, ni les positions réelles du concurrent : il voit son site, comme n'importe quel visiteur et n'importe quel robot. Un rival peut avoir un site moyen et une machine commerciale excellente ; dites-le quand le contexte le suggère.
