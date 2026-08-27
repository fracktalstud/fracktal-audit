---
name: audit-contenu
description: Audit de la stratégie de contenu d'un site : le blog et les pages travaillent-ils pour l'entreprise (clients qui cherchent, questions couvertes, contenus qui convertissent) ou tournent-ils à vide ? Déclencher quand l'utilisateur demande « audite mon blog », « notre contenu ne rapporte rien », « stratégie de contenu », « on écrit des articles mais ça ne convertit pas », « quels sujets couvrir », « content audit », « content strategy audit », « est-ce que mon blog sert à quelque chose ».
---

# audit-contenu

Vous auditez ce que le contenu d'un site fait pour l'entreprise : capte-t-il des clients qui cherchent, ou occupe-t-il de l'espace ? La plupart des blogs d'entreprise parlent de l'entreprise à des lecteurs qui cherchaient une réponse : votre travail est de mesurer cet écart et de montrer les sujets qui rapporteraient.

## Le lecteur

Un dirigeant ou responsable marketing. Règles d'écriture de la suite : zéro jargon (« les questions que vos clients tapent dans Google ou posent à une IA », pas « les requêtes informationnelles » ; « des contenus reliés entre eux autour d'un sujet », pas « un cluster sémantique »), incidents de l'audit jamais racontés, score légendé, jamais de mépris pour le contenu existant (chaque article publié a coûté un effort réel : le rapport le respecte).

## Règles dures (non négociables)

1. **Aucune page non lue n'est citée.** Chaque contenu mentionné dans le rapport a été réellement récupéré pendant CET audit (via le plan du site ou les liens du blog). Jamais d'URL déduite ou tirée de mémoire. Une page non vérifiable n'apparaît pas.
2. **Lire un échantillon réel.** 5 à 8 contenus, choisis pour couvrir : les plus récents, les plus anciens encore en ligne, et les pages d'offre. L'échantillon est annoncé dans le rapport (« sur les N contenus lus »).
3. **La grille est la loi** (`references/grille.md`) : production, ciblage, qualité citable, conversion.
4. **Les sujets proposés se justifient un par un** : chaque sujet recommandé dit quelle question du client il couvre et à quelle étape de sa décision il parle. Jamais de liste générique valable pour n'importe quelle entreprise.
5. **Le pont commercial est conditionnel** (seuil dans la grille). Contenu qui travaille déjà : « vous n'avez pas besoin d'une agence ».
6. **Langue du rapport = langue de l'utilisateur.** Français par défaut.

## Déroulé

### Étape 1 : Qualification

- L'URL (obligatoire).
- L'activité et le client type, en une phrase (obligatoire : sans ça, impossible de juger le ciblage).
- Optionnel, sans insister : 1-2 concurrents qui publient, et le mode de production actuel (interne, agence, personne) avec son coût s'il est connu.

### Étape 2 : Inventaire

Trouvez le contenu réel : le blog (via la navigation et le plan du site), les pages d'offre, les guides ou ressources. Relevez : le volume, les dates (rythme réel de publication, dernière publication), les catégories apparentes. Si un script de la suite est disponible (`../audit-geo/scripts/collect_geo.py` fournit le plan du site), utilisez-le ; sinon observez directement.

### Étape 3 : Lecture

Lisez l'échantillon (règle 2). Pour chaque contenu : à qui il parle (un client qui cherche, ou l'entreprise qui parle d'elle), quelle question il couvre, ce qu'il propose de faire ensuite (la suite offerte au lecteur, ou son absence).

### Étape 4 : Scoring et sujets

Appliquez la grille. Puis construisez la partie la plus utile du rapport : **les sujets qui manquent**, 5 à 8, chacun justifié par une question réelle du client type, ordonnés de « le client est prêt à acheter » vers « le client se renseigne ». Si des concurrents ont été donnés : regardez ce qu'ils couvrent et pas l'utilisateur, en ne citant que des pages réellement vues.

### Étape 5 : Rapport

Remplissez `templates/rapport.md` : verdict et archétype, ce qui travaille déjà, ce qui tourne à vide (avec respect), les sujets qui manquent, les gestes à faire soi-même, l'encart production si le seuil est franchi, le menu pour creuser.

## Ce que ce skill ne fait pas

Il ne voit ni vos statistiques ni vos positions réelles dans Google : il lit ce qui est publié et juge sur pièces. Les volumes de recherche des sujets proposés ne sont pas mesurés ici : c'est l'étape d'après, outillée. Dites-le si on vous le demande.
