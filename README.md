# Fracktal Audit

**Free Claude skills that audit your website the way an agency would: performance, technical SEO, conversion, and AI citability (GEO). Built by [Fracktal Studio](https://fracktal.io), a French web agency & AI studio.**

Trois skills Claude gratuits pour auditer un site comme le ferait une agence : performance, SEO technique, conversion, et citabilité par les IA (GEO). Le rapport est complet, les seuils sont publics, et si votre site est sain, il vous le dira.

## Les modules

| Module | Ce qu'il audite | Entrée |
|---|---|---|
| `audit-site` | Core Web Vitals, SEO technique, conversion, accessibilité. Score /100, archétype, quick wins. | Une URL |
| `audit-geo` | Votre site est-il lisible et cité par ChatGPT, Claude, Perplexity ? Accès crawlers, structure citable, schema, test miroir. Livre un `llms.txt` généré. | Une URL + le nom de la marque |
| `audit-concurrent` | Le même audit, pointé sur le domaine d'un concurrent. Ce qu'il a compris, ce qu'il a raté, la fenêtre. | L'URL du rival |

## Installation

### Claude Code (recommandé : mesures réelles via scripts)

```bash
git clone https://github.com/fracktalstud/fracktal-audit.git
cp -r fracktal-audit/Fracktal-skills/* ~/.claude/skills/
```

Ou via le marketplace de plugins :

```
/plugin marketplace add fracktalstud/fracktal-audit
/plugin install fracktal-audit
```

### claude.ai / application Claude (sans terminal)

Un .zip = un skill : ils s'installent un par un.

1. Téléchargez le .zip du skill voulu (dernière version) :
   [audit-site.zip](https://github.com/fracktalstud/fracktal-audit/releases/latest/download/audit-site.zip) ·
   [audit-geo.zip](https://github.com/fracktalstud/fracktal-audit/releases/latest/download/audit-geo.zip) ·
   [audit-concurrent.zip](https://github.com/fracktalstud/fracktal-audit/releases/latest/download/audit-concurrent.zip). Ne les décompressez pas.
2. Dans Claude : **Personnaliser → Compétences → Ajouter → Téléverser une compétence**, puis sélectionnez le .zip.
3. Répétez pour chaque skill, puis ouvrez une nouvelle conversation : « Audite mon site https://votresite.fr ».

Le guide pas à pas pour non-développeurs : [fracktal.io/ressources/skills](https://fracktal.io/ressources/skills).

## Utilisation

Dans une conversation Claude :

```
Audite mon site https://votresite.fr
```

```
Est-ce que mon site est cité par les IA ? https://votresite.fr, marque « VotreMarque »
```

```
Audite mon concurrent https://rival.fr
```

## Les règles du jeu

1. **Les scripts mesurent, le modèle raconte.** Tout ce qui est mesurable (Core Web Vitals, balises, robots.txt, schema) passe par des scripts déterministes ou des seuils publics écrits dans `references/grille.md`. Deux personnes qui auditent le même site obtiennent le même score.
2. **Rien n'est envoyé à Fracktal.** L'audit tourne entièrement chez vous. Les seules requêtes sortantes vont vers le site audité et l'API publique PageSpeed Insights de Google.
3. **Le pont commercial est conditionnel.** La section « la suite » ne propose Fracktal que si un seuil objectif est franchi. Un site sain reçoit : « vous n'avez pas besoin d'une agence ».
4. **Jamais d'invention.** Une valeur non mesurée est marquée « non mesuré », jamais estimée. Une page non visitée pendant l'audit n'est jamais citée.
5. **Le rapport parle business, pas technique.** Il est écrit pour un dirigeant : l'essentiel en une page, en langage courant. Le détail technique existe, sur demande : « rédige le message pour mon développeur ».

## Limites avouées

Un skill ne remplace pas un audit d'agence : il ne voit ni vos analytics, ni votre CMS, ni vos utilisateurs. Il voit ce qu'un visiteur et un robot voient. C'est déjà beaucoup, ce n'est pas tout. Le volet conversion repose sur une grille appliquée par le modèle : il est reproductible dans ses critères, pas au point près.

## Second avis gratuit

Envoyez votre rapport à **romain@fracktal.io** : 30 minutes de relecture par l'équipe, gratuites, sans engagement. Nous vous dirons ce que le skill n'a pas pu voir.

## Licence

MIT. Utilisation commerciale autorisée, y compris par des agences, attribution « Audit réalisé avec fracktal-audit (Fracktal Studio) » exigée dans les rapports transmis à des tiers.

---

Fracktal Studio, agence web & studio IA. Webflow Partner, Framer Expert. +120 projets livrés. [fracktal.io](https://fracktal.io?utm_source=github&utm_medium=readme&utm_campaign=fracktal-audit)
