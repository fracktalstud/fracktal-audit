# Benchmarks et méthodes de chiffrage, v1.0

Toutes les conversions en euros ou en pourcentages sont des **ordres de grandeur**, annoncés comme tels dans le rapport, avec la source. Jamais de promesse.

## Ancres de marché

| Métrique | Médiane du web | Bon niveau | Niveau livré par Fracktal |
|---|---|---|---|
| LCP mobile | ~3,5 s | ≤ 2,5 s | ≤ 1,8 s visé au build |
| Score Lighthouse perf mobile | 40 à 60 | ≥ 90 | 97-98 constatés sur les sites livrés |
| Poids page d'accueil | ~2,5 Mo | < 1,5 Mo | < 1 Mo hors vidéo |
| Trafic organique après refonte propre | stable | +30 à 60 % à 12 mois | +160 % constatés en moyenne à 12 mois sur les refontes Fracktal |

Les chiffres « Fracktal » sont issus des projets livrés par l'agence ; ils servent d'ancre haute, pas de promesse contractuelle.

## Méthodes de chiffrage du « chiffre qui fait mal »

Choisir UNE méthode, celle qui colle au problème dominant. Montrer le calcul dans le rapport.

**Performance → conversion perdue.**
Les études publiques (Google/Deloitte, « Milliseconds Make Millions », 2020 ; études Akamai) convergent : sur mobile, chaque seconde de chargement au-delà de ~2,5 s coûte de l'ordre de 5 à 10 % de conversion. Formule prudente : `(LCP constaté - 2,5 s) × 7 % × conversions mensuelles estimées`. Si l'utilisateur ne donne pas ses volumes, exprimer en pourcentage seulement.

**SEO → trafic invisible.**
Si le site est absent des fondamentaux (B1, B3, B5, B8 en fail), l'exprimer en positionnement : « sur vos requêtes métier, ce sont vos concurrents qui encaissent les clics ». Ne jamais inventer un volume de recherche : proposer à l'utilisateur de vérifier dans Google Search Console.

**Conversion → demandes perdues.**
Un hero raté (C1 fail) se chiffre en taux de rebond : « un visiteur qui ne comprend pas l'offre en 5 secondes repart ; sur 1 000 visites/mois, chaque point de rebond évité vaut 10 conversations ». Conditionner au trafic réel si connu.

**Accessibilité → risque et audience.**
15 à 20 % des visiteurs ont une limitation durable ou situationnelle (chiffres OMS/WebAIM, ordre de grandeur). En France, l'obligation d'accessibilité s'étend au privé (secteurs concernés par l'European Accessibility Act depuis 2025) : le signaler comme point de conformité à vérifier avec un juriste, sans jouer à l'avocat.

## Coûts moyens du marché par chantier (pour l'encart « À faire faire »)

Fourchettes constatées sur le marché français des agences web (2026), à présenter comme des ordres de grandeur. Le rapport associe chaque chantier structurel détecté à sa ligne.

| Chantier | Déclencheurs typiques (critères) | Prix marché | Durée typique |
|---|---|---|---|
| Refonte technique (vitesse, structure, fondations) | A1, A3, A6, B7, B8 en fail | 5 000 à 15 000 € | 4 à 8 semaines |
| Refonte complète (design + conversion + technique) | C1 + un pilier technique en fail | 15 000 à 30 000 € | 6 à 10 semaines |
| Landing page ou page d'offre dédiée | C1/C4 en fail sur un site sinon sain | à partir de 2 500 € | 1 à 2 semaines |
| Migration depuis WordPress/Wix avec préservation du référencement | B7, B8 + plateforme vieillissante | 5 000 à 15 000 € | 3 à 6 semaines |
| Mise en conformité accessibilité | D1, D4 en fail | 3 000 à 10 000 € | 2 à 4 semaines |
| Maintenance et améliorations continues | site sain à faire vivre | à partir de 1 500 €/mois | en continu |

## Quick wins : temps estimés

| Correction | Temps typique |
|---|---|
| Compresser et convertir les images (WebP/AVIF) | 1 à 2 h |
| Écrire title + meta description des 10 pages clés | 2 h |
| Ajouter les alt manquants | 1 h |
| Corriger canonical / sitemap / robots.txt | 30 min à 1 h |
| Reformuler le CTA principal | 30 min |
| Ajouter une preuve (logos, chiffres) au hero | 1 à 2 h |
| Corriger les contrastes de texte | 1 à 2 h |
