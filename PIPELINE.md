# Pipeline CI/CD — TicketDesk

## Schéma annoté : commit -> test -> déploiement

    [Développeur : code local]
             |
             v  git commit & git push (vers main ou Pull Request)
    [Dépôt GitHub (origin)]
             |
             v  déclenchement automatique (GitHub Actions)
    [Runner ubuntu-latest (permissions: contents: read)]
      |- 1. Récupération du code (actions/checkout@v7)
      |- 2. Installation de Python 3.13 (actions/setup-python@v7)
      |- 3. Tests unitaires (python -m unittest discover -s tests -v)
             |
             v  [À venir : Lint -> Build Docker -> Scan sécurité -> Déploiement -> Supervision]
    [Environnement Staging / Production] (pas encore en place)

## Tableau d'avancement du pipeline

| Étape | Automatisée aujourd'hui ? | Outil ou séance où on l'ajoutera |
| :--- | :--- | :--- |
| Commit et push | Non (action manuelle du développeur) | Git / GitHub (Séance 01) |
| Lint (style, syntaxe) | Non | Ruff ou Flake8 (prochaine séance) |
| Tests unitaires | Oui | `unittest` via GitHub Actions (Séance 01) |
| Build d'une image | Non | Docker (prochaine séance) |
| Scan de sécurité | Non | Bandit / pip-audit / Trivy (prochaine séance) |
| Déploiement staging / prod | Non | GitHub Actions CD / VPS ou PaaS (prochaine séance) |
| Supervision | Non | Healthcheck / Logs / Prometheus & Grafana (prochaine séance) |
