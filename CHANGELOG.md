# Changelog

## 0.4.0 (2026-08-27)

La suite passe de 3 à 8 skills : un par territoire de Fracktal.

- **audit-workflows** (nouveau) : interview guidée des processus internes, scoring d'automatisabilité sur 6 facteurs, coûts en heures/an avec calcul visible, recommandation au niveau le plus bas qui suffit.
- **audit-design-system** (nouveau) : les 7 erreurs qui tuent les systèmes d'interface + le test AI-ready (4 destinataires : équipes, code, IA, accessibilité), audit sur pièces (Figma, tokens, captures, code) ou en interview.
- **audit-memoire** (nouveau) : les 4 fuites de connaissance (décisions, départs, arrivées, conversations IA) + les 7 erreurs d'installation d'une mémoire d'entreprise ; sait dire qu'un dossier bien tenu suffit.
- **audit-migration** (nouveau) : faut-il quitter sa plateforme ? Script de détection (WordPress, Wix, Squarespace, Shopify, Webflow, Framer…), inventaire du capital, interview de douleur d'édition ; le verdict « ne migrez pas » est un archétype à part entière.
- **audit-contenu** (nouveau) : lecture réelle d'un échantillon du blog et des pages (aucune page non lue n'est citée), 4 familles (rythme, ciblage, qualité citable, conversion), et la liste justifiée des sujets qui manquent.
- Tous les nouveaux skills suivent le modèle v0.3 : langage business, incidents jamais racontés, scores légendés, signatures Romain Bedel en tête et pied, pont commercial conditionnel avec prix du marché, menu « Pour creuser » avec renvois croisés entre skills.

## 0.3.0 (2026-08-27)

- **Tous les rapports** : signature personnelle en tête et en pied (Romain Bedel, LinkedIn, fracktal.io), adaptée par skill ; invitation à suggérer des améliorations, discuter de l'audit, ou demander un skill sur mesure.
- **audit-site** : nouvelle section « Quelques idées pour aller encore plus loin » (2-4 idées inspirées de ce qui marche ailleurs, ton « voilà ce que font les meilleurs ») + suggestion de lancer audit-concurrent sur 2-3 sites du marché ; « Pour creuser » réordonné : compléter l'analyse avec audit-concurrent et audit-geo d'abord (audit-geo en conversation neuve).
- **audit-site/benchmarks** : retrait du chiffre « +160 % de trafic organique » des ancres de marché.
- **audit-concurrent** : ton ajusté (« je vais m'en inspirer »), règle du test d'inclusion resserrée, bandeau de version retiré du rapport.

## 0.2.0 (2026-08-26)

Refonte des rapports après tests réels : le lecteur cible est un dirigeant qui ne connaît pas le web.

- **Tous les skills** : jargon banni du corps des rapports (traduction en langage business, annexes techniques sur demande via « rédige le message pour mon développeur ») ; les incidents techniques de l'audit ne sont plus racontés (une phrase simple maximum, jamais de code d'erreur) ; tout score s'annonce avec sa légende en une ligne ; section « déjà en place » valorisant ce qui est bien fait ; rapport en deux temps : l'essentiel en une page + un menu de demandes à copier-coller pour creuser.
- **audit-site** : encart « À faire faire » avec fourchettes de prix du marché par chantier (table dans references/benchmarks.md).
- **audit-concurrent** : refonte complète en chasse aux bonnes pratiques. Exploration imposée de 5 à 10 pages intérieures, checklist des mécanismes commerciaux (assistants, calculateurs, pages par persona, comparateurs, preuves, transparence prix…), rapport centré sur la « liste de courses » à copier avec page source et mode d'adaptation, interdiction du détail cosmétique, fin conversationnelle (3 prochaines actions + propositions d'exécution immédiate).
- **audit-geo** : étape 0 de fraîcheur (si le domaine a déjà été lu dans la conversation, le test miroir est annoncé contaminé et retiré du score, relance en conversation neuve proposée) ; interdiction de citer une URL non récupérée pendant l'audit (anti-hallucination) ; le script sort `sitemap.loc_sample`, des URLs réelles du site pour construire le llms.txt.
- **Structure** : `skills/` renommé `Fracktal-skills/` ; les zips par skill vivent en assets de release uniquement.

## 0.1.0 (2026-08-26)

- Version initiale : `audit-site`, `audit-geo`, `audit-concurrent`.
- Grilles de scoring publiques (`references/grille.md` de chaque module).
- Scripts de collecte déterministes Python 3 stdlib (`collect.py`, `collect_geo.py`).
- Templates de rapport avec archétypes, worst offender, quick wins, pont conditionnel.
- Sites témoins de non-régression : à définir avant la release publique (5 domaines, re-testés à chaque version).
