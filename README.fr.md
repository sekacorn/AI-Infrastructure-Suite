# AI Infrastructure Suite

<p align="center">
  <a href="README.md">English</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <strong>Français</strong> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.ar.md">العربية</a>
</p>

**L'installateur unifié et la couche de compatibilité pour une infrastructure d'IA portable, gouvernée, mesurable et neutre vis-à-vis des fournisseurs.**

> Ce document est un résumé traduit du [README](README.md) anglais ; en cas de divergence, la version anglaise fait foi. Dernière synchronisation : 2026-12-21. Les améliorations de locuteurs natifs sont les bienvenues.

Beta · Apache-2.0 · Python 3.11 à 3.13 · Dernière version : [![ai-infrastructure-suite](https://img.shields.io/pypi/v/ai-infrastructure-suite.svg?label=ai-infrastructure-suite)](https://pypi.org/project/ai-infrastructure-suite/)

## Présentation

`ai-infrastructure-suite` est un méta-paquet léger de l'écosystème Linux of AI : une seule commande installe sept composants indépendants, et une petite couche de diagnostic indique ce qui est installé, si les versions concordent et ce qui reste à traiter. Il **ne contient aucune logique métier des sept projets** : il les installe, les décrit et les diagnostique, et chaque composant reste installable et utilisable seul. Il fournit aussi le rapport de sortie de fournisseur (`ai-suite exit-report`).

Ce projet fait partie de l'écosystème [Linux of AI](https://github.com/sekacorn/Linux-of-Ai) et s'utilise aussi seul. Linux of AI est un projet indépendant, ni affilié à la Linux Foundation, ni approuvé, ni parrainé par elle.

## Fonctionnalités

- Un point d'installation unique avec des extras par couches (`benchmarking`, `local`, `governance`, `observability`, `full`), pour que l'installation par défaut reste légère
- Des plages de versions calibrées sur ce qui est réellement publié
- `ai-suite doctor` : classe chaque composant en `ok`, `missing`, `incompatible`, `import_error`, `optional`, `not_checked` ou `unknown`
- Un rapport de compatibilité par couches : installation, imports, CLI, contrats hors ligne et exécution réelle sont rapportés séparément, jamais réduits à une seule coche verte
- Le rapport de sortie de fournisseur : évalue selon 12 vecteurs la difficulté de quitter un fournisseur (0 = le plus portable, 100 = le plus captif ou sans preuve) ; chaque ligne indique quelles vérifications le scanner a relancées lui-même et ce qui reste seulement déclaré (attested)
- La suite ne fait que diagnostiquer : elle n'exécute jamais de modèle ; les restaurations sont vérifiées par rapport à des profils simulés déterministes et hors ligne, jamais par de vraies restaurations chez un fournisseur ; la qualité du ré-embedding se mesure par **concordance de voisinage** (neighborhood agreement), et non par la qualité de recherche

## Installation

```bash
pip install ai-infrastructure-suite
pip install "ai-infrastructure-suite[full]"
```

## Démarrage rapide

```bash
ai-suite info
ai-suite doctor
ai-suite compatibility
ai-suite exit-report MANIFEST --json
```

## Limites

- L'intégration réelle entre les sept composants n'est ni testée ni revendiquée par ce paquet (`live_runtime` vaut toujours `not_checked`).
- Installé ne veut pas dire fonctionnel ; la couche CLI ne lit que des métadonnées et n'exécute rien.
- Les vérifications d'import exécutent le code d'import de paquets tiers ; utilisez `--no-imports` si ce n'est pas acceptable.
- Aucune vérification d'intégrité au-delà de celle de pip (ni signatures, ni hachages épinglés), et la suite n'audite pas la sécurité des composants.
- `ai-suite` diagnostique, il ne répare pas. Le rapport de sortie n'est pas un avis juridique.

## Sécurité

Aucun avis de sécurité n'a été publié.

Pour signaler une vulnérabilité, utilisez **Report a vulnerability** dans l'onglet Security (signalement privé de vulnérabilités de GitHub), et non une issue publique. Voir [SECURITY.md](SECURITY.md).

## Documentation complète (en anglais)

Les commandes, la configuration, l'API et la liste complète des limites figurent dans le [README](README.md) anglais.

## Licence

Distribué sous [Apache License 2.0](LICENSE).
