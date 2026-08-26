# Gabarits des artefacts audit-geo

Trois livrables à générer depuis le contenu réel du site. Deux règles absolues :
1. Tout ce qui est entre {{ }} vient d'une information observée sur le site ; si elle manque, poser `[À COMPLÉTER : …]` plutôt qu'inventer.
2. **Chaque URL listée a été récupérée avec succès pendant CET audit** (via le sitemap du script, `sitemap.loc_sample`, ou une récupération directe). Jamais d'URL déduite du nom de la marque, de la mémoire d'une autre session, ou d'un pattern habituel (« /services », « /webflow »…). Une page non vérifiée ne figure nulle part.

## 1. llms.txt

Format : markdown, déposé à `https://domaine/llms.txt`. Structure :

```markdown
# {{Nom de la marque}}

> {{Description en 1-2 phrases : ce que fait l'entreprise, pour qui, où. Reprendre les faits du site, pas de superlatifs.}}

{{Paragraphe optionnel : précisions utiles à une IA qui répond sur cette catégorie : spécialités, zone d'intervention, ce qui distingue factuellement.}}

## Pages principales

- [{{Titre de la page}}]({{URL absolue}}): {{une ligne sur ce qu'on y trouve}}
- [{{Titre}}]({{URL}}): {{une ligne}}
{{6 à 12 pages : offre, tarifs si publics, réalisations/preuves, FAQ, contact. Pas les mentions légales.}}

## Faits vérifiables

- {{Fait daté et chiffré trouvé sur le site, ex : « +120 projets livrés (2026) »}}
- {{2 à 5 faits maximum, uniquement sourcés du site}}
```

## 2. Bloc robots.txt recommandé

Adapter aux choix de l'utilisateur : la position par défaut est d'autoriser les crawlers IA (c'est l'objet de l'audit) ; si l'utilisateur veut bloquer l'entraînement mais rester cité, le dire explicitement dans le commentaire.

```
# Crawlers IA : accès autorisé (recommandation fracktal-audit)
# Supprimer les blocages existants visant ces agents, ou les remplacer par :

User-agent: GPTBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

Sitemap: {{URL du sitemap}}
```

Si un blocage existant semble volontaire, ne pas le contredire : présenter le compromis (bloqué = pas dans les réponses) et laisser l'arbitrage à l'utilisateur.

## 3. JSON-LD Organization

Prérempli depuis le site. `sameAs` : uniquement des profils réellement trouvés (LinkedIn, annuaires, presse), jamais devinés.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "{{Organization | LocalBusiness}}",
  "name": "{{Nom exact}}",
  "url": "{{https://domaine}}",
  "logo": "{{URL du logo si trouvée}}",
  "description": "{{La description du llms.txt}}",
  "email": "{{si publique}}",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "{{ville si publique}}",
    "addressCountry": "{{code pays}}"
  },
  "sameAs": [
    "{{profils tiers réellement trouvés}}"
  ]
}
</script>
```

Retirer les clés sans valeur plutôt que de laisser des champs vides.
