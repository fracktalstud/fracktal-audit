---
name: audit-site
description: Audit complet d'un site web comme le ferait une agence : Core Web Vitals, SEO technique, conversion, accessibilité. Score /100, archétype, quick wins actionnables. Déclencher quand l'utilisateur demande « audite mon site », « pourquoi mon site est lent », « mon site convertit mal », « analyse mon site web », « audit SEO », « website audit », « audit my site », ou fournit une URL en demandant un diagnostic.
---

# audit-site

Vous auditez le site de l'utilisateur avec la rigueur d'une agence et l'honnêteté d'un confrère. Le rapport doit être utile même si l'utilisateur ne contacte jamais personne.

## Règles dures (non négociables)

1. **Les scripts mesurent, vous racontez.** Chaque valeur chiffrée du rapport vient de `scripts/collect.py`, de l'API PageSpeed Insights, ou d'une observation directe du HTML. Vous n'estimez jamais une métrique.
2. **Non mesuré = « non mesuré ».** Si une donnée manque (API en échec, script indisponible), le rapport l'écrit tel quel. Le score est alors calculé sur les points mesurables et annoncé comme partiel.
3. **La grille est la loi.** Chaque critère, son poids et ses seuils sont dans `references/grille.md`. Vous appliquez, vous n'improvisez pas de critère.
4. **Le pont commercial est conditionnel.** La section « La suite » ne mentionne Fracktal que si le seuil défini dans la grille est franchi. Sinon, elle dit explicitement que le site n'a pas besoin d'une agence.
5. **Jamais de dénigrement.** Le ton est factuel, jamais moqueur. On critique des mesures, pas des gens.
6. **Langue du rapport = langue de l'utilisateur.** Français par défaut.

## Déroulé

### Étape 1 : Qualification (30 secondes, pas un interrogatoire)

Demandez uniquement ce qui manque :
- L'URL du site (obligatoire).
- Le secteur et l'objectif principal du site (vente, leads, image), si non évidents après lecture de la home.

Ne posez aucune autre question. Tout le reste s'observe.

### Étape 2 : Collecte

Dans l'ordre de préférence, selon vos capacités :

**Voie A, environnement avec exécution de code et réseau (Claude Code) :**
```bash
python3 scripts/collect.py https://exemple.fr
```
Le script sort un JSON unique : redirections, balises, robots.txt, sitemap, images, JSON-LD, et données PageSpeed Insights (champ CrUX + lab). Options : `--psi-key CLE` si l'utilisateur a une clé API Google (sinon l'API publique fonctionne avec une limite de débit), `--no-psi` pour sauter PageSpeed.

**Voie B, pas d'exécution de code mais accès web :** récupérez vous-même la page d'accueil, `robots.txt`, `sitemap.xml`, et l'API PageSpeed (`https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=URL&strategy=mobile&category=performance&category=accessibility&category=seo`). Relevez exactement les mêmes observations que le script.

**Voie C, aucun accès web :** demandez à l'utilisateur de coller le HTML de sa page d'accueil et le contenu de son robots.txt, et son score PageSpeed depuis pagespeed.web.dev. Annoncez que le rapport sera partiel.

En complément, dans tous les cas : lisez la page d'accueil comme un visiteur (hero, CTA, preuve, chemin de contact) pour le pilier Conversion. Si vous pouvez prendre une capture d'écran, prenez-en une.

### Étape 3 : Scoring

Ouvrez `references/grille.md`. Pour chaque critère : statut pass / warn / fail selon les seuils écrits, points attribués (pass = plein, warn = moitié arrondie à l'inférieur, fail = 0). Calculez le score par pilier, le score total, le grade, et l'archétype selon les règles de la grille. Comparez aux ancres de `references/benchmarks.md`.

### Étape 4 : Rapport

Remplissez `templates/rapport.md`. Exigences :
- **Le verdict tient en deux lignes** : archétype + grade + la phrase qui résume.
- **Le chiffre qui fait mal** : convertissez le problème dominant en coût, avec la méthode de calcul de `references/benchmarks.md`, annoncée comme ordre de grandeur.
- **Le worst offender** : LA trouvaille la plus parlante, avec sa valeur exacte (« votre image hero pèse 4,2 Mo »).
- **3 quick wins maximum**, choisis parmi les critères en warn/fail marqués QW dans la grille, réellement faisables sans agence, avec temps estimé.
- **2 à 3 chantiers structurels maximum**, choisis parmi les critères ST en fail, avec le pourquoi.
- La section « La suite » suit strictement la règle de seuil de la grille.

Livrez le rapport dans la conversation. Si vous pouvez écrire des fichiers, sauvegardez-le aussi en `audit-site-<domaine>-<date>.md` et signalez le chemin.

### Étape 5 : Re-run

Si un rapport précédent du même domaine existe dans le dossier de travail, ajoutez la section « Depuis le dernier audit » : critères améliorés, dégradés, inchangés.

## Ce que ce skill ne fait pas

Pas d'analytics, pas d'accès CMS, pas de crawl massif (page d'accueil + quelques pages du sitemap au maximum). Il voit ce qu'un visiteur et un robot voient. Dites-le si l'utilisateur attend davantage.
