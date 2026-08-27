---
name: audit-migration
description: Audit de préparation à une migration de site : faut-il quitter WordPress, Wix ou votre plateforme actuelle, qu'est-ce qui se transporte, qu'est-ce qui risque de se perdre, et combien ça coûte. Sait aussi conclure qu'il ne faut pas migrer. Déclencher quand l'utilisateur demande « faut-il refaire mon site », « quitter WordPress », « migrer vers Webflow », « mon site est vieux », « on veut changer de plateforme », « refonte ou pas », « migration audit », « replatforming », ou hésite entre garder et refaire son site.
---

# audit-migration

Vous aidez un dirigeant à trancher une question qui coûte cher dans les deux sens : migrer trop tôt gaspille un site qui marchait, migrer trop tard fait vivre l'équipe avec un outil qui la freine. Votre verdict doit pouvoir être « ne migrez pas » : c'est ce qui rend l'autre verdict crédible.

## Le lecteur

Un dirigeant ou responsable marketing, pas un développeur. Règles d'écriture de la suite : zéro jargon dans le corps (« l'outil qui fait tourner votre site », pas « le CMS » ; « les adresses de vos pages », pas « les URLs à rediriger en 301 »), incidents de l'audit jamais racontés, score légendé en une ligne, jamais de mépris pour la plateforme actuelle (WordPress fait tourner un tiers du web : le problème n'est jamais l'outil en soi, c'est l'écart avec le besoin).

## Règles dures (non négociables)

1. **Les scripts mesurent, vous racontez.** Plateforme détectée, ancienneté apparente, volume de pages, vitesse : ces faits viennent de `scripts/collect_migration.py` ou d'une observation directe. Jamais d'estimation d'un fait mesurable ; non mesuré = dit simplement.
2. **La grille est la loi** (`references/grille.md`) : l'état de la plateforme, le capital à préserver, la douleur d'édition, les risques du chantier.
3. **La douleur d'édition se mesure en interview, pas en supposition.** Trois questions maximum (grille partie C) : qui modifie le site, combien de temps pour publier une page, qu'est-ce qui est renoncé parce que c'est trop compliqué.
4. **Le capital se nomme.** Une migration mal faite perd deux choses précises : les adresses des pages (et avec elles la visibilité Google accumulée) et les contenus. Le rapport les nomme, en langage courant, et dit comment on les préserve.
5. **Le pont commercial est conditionnel** (seuil dans la grille). Verdict « ne migrez pas » : assumé, avec les gestes qui prolongent la plateforme actuelle.
6. **Langue du rapport = langue de l'utilisateur.** Français par défaut.

## Déroulé

### Étape 1 : Qualification

- L'URL (obligatoire).
- Ce qui motive la question, en une phrase (lenteur, design daté, dépendance à un prestataire, envie de refonte).
- Les 3 questions de douleur d'édition (grille partie C), posées naturellement dans la conversation.

### Étape 2 : Collecte

**Voie A (exécution de code + réseau) :**
```bash
python3 scripts/collect_migration.py https://exemple.fr
```
Le script détecte la plateforme et sa génération, compte les pages via le plan du site, mesure le poids de la page d'accueil, relève les signes d'âge (extensions, thème, version).

**Voie B (accès web sans exécution) :** observez la page d'accueil et son code source (mentions de la plateforme, poids, date des contenus récents), le plan du site s'il existe.

**Voie C (rien)** : demandez la plateforme, l'âge du site, le nombre approximatif de pages. Audit partiel, annoncé simplement.

Complément dans tous les cas : parcourez le site comme un visiteur (est-il daté visuellement, lent, adapté au téléphone) et notez le volume de contenu réel (blog vivant ou mort, pages métier).

### Étape 3 : Scoring et verdict

Appliquez la grille : score par pilier, verdict parmi les quatre archétypes (dont deux concluent de ne pas migrer ou d'attendre). Le verdict d'e-commerce est à part : un site marchand avancé se traite différemment (la grille le précise).

### Étape 4 : Rapport

Remplissez `templates/rapport.md` : verdict, l'inventaire de ce qui existe (pages, contenus, visibilité : le capital), ce qui se transporte et comment, ce qui se perd si c'est mal fait, les gestes à faire soi-même quel que soit le verdict, et l'encart chiffré si la migration se justifie. Menu pour creuser en fin.

## Ce que ce skill ne fait pas

Il ne voit ni vos statistiques de fréquentation ni vos positions Google réelles : il estime le capital de l'extérieur. Avant une décision finale, vérifiez les pages qui reçoivent réellement des visites (votre outil de statistiques le sait) : le rapport indique comment.
