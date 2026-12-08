# Suivi d'utilisation de l'IA — TP 01

## 1. Usage de l'IA pendant le TP
- **Outil utilisé :** Gemini (Google)
- **Usages :** Accompagnement pas à pas sur Git Bash sous Windows, création des fichiers du projet, résolution de l'erreur sur le dossier `tests/`, vérification du workflow GitHub Actions et aide à la compréhension des concepts Git/CI.

## 2. Activité IA (Partie G)
- **Prompt posé :** « Propose une architecture CI/CD pour une petite API de tickets. »
- **Résumé de la réponse obtenue :** L'IA propose un pipeline GitHub Actions exécutant `pytest`, une analyse SonarQube, un build Docker vers AWS ECR, puis un déploiement continu sur un cluster Kubernetes (AWS EKS) via Terraform et ArgoCD, avec une base AWS RDS et du monitoring Datadog.

### Hypothèses non justifiées relevées et alternatives proposées

1. **Coût et surdimensionnement (AWS EKS, RDS, Datadog, SonarQube) :**
   - *Hypothèse :* L'IA suppose un budget cloud important et un trafic massif nécessitant Kubernetes et des services payants.
   - *Alternative :* Pour une petite API pédagogique, un simple conteneur Docker sur un VPS léger (ou un PaaS gratuit/peu coûteux) avec une base SQLite ou PostgreSQL simple et des logs standards suffit largement.

2. **Outils incompatibles avec les contraintes du labo (`pytest`, cloud AWS) :**
   - *Hypothèse :* L'IA suppose qu'on utilise `pytest` et qu'on dispose d'un compte AWS avec des clés configurées.
   - *Alternative :* Conserver `unittest` (déjà intégré à Python sans dépendance) et des outils gratuits/open-source intégrés à GitHub Actions (`ruff` pour le lint, `pip-audit`/`bandit` pour la sécurité).

3. **Déploiement direct sans garde-fous de sécurité :**
   - *Hypothèse :* L'IA déclenche un déploiement continu sur chaque `push` sans validation humaine ni restriction explicite des permissions du token CI.
   - *Alternative :* Exiger une Pull Request avec tests au vert avant de fusionner sur `main`, limiter le workflow avec `permissions: contents: read`, et garder une validation manuelle avant la mise en production.

4. **Complexité de maintenance :**
   - *Hypothèse :* L'IA suppose une équipe DevOps dédiée capable de maintenir Terraform, ArgoCD et Kubernetes.
   - *Alternative :* Un seul fichier `.github/workflows/ci.yml` clair et progressif, adapté à la taille de l'équipe et du projet.
