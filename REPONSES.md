# Réponses — TP 1

## A1
L'option `--global` applique la configuration à tout mon compte utilisateur (donc à tous mes dépôts Git sur ce PC, pas seulement à un projet). Git enregistre cette configuration dans un fichier `.gitconfig` situé dans mon dossier utilisateur (`~/.gitconfig`, soit `C:\Users\HP\.gitconfig` sous Windows).

## B1
Dans `git status --short` :
- `??` indique un fichier **non suivi** (*untracked*) : il se trouve uniquement dans le **répertoire de travail** (*working directory*).
- `A` indique un fichier **ajouté** (*added / staged*) après `git add` : il est passé dans la **zone d'index** (*staging area*), prêt à être enregistré dans le prochain commit (vers le dépôt local).

## B2
Le fichier `.gitignore` indique à Git les fichiers ou dossiers qu'il ne doit jamais suivre ni ajouter aux commits (comme les fichiers temporaires Python `__pycache__/`). On y met `.env` parce que ce fichier contient généralement des informations sensibles (mots de passe, clés API, tokens) qui ne doivent jamais être publiées dans le dépôt.

## C1
« Fast-forward » (avance rapide) signifie que la branche `main` n'avait reçu aucun nouveau commit depuis la création de `feature/priorite-critique`. Git a donc simplement avancé le pointeur `main` jusqu'au dernier commit de la branche sans créer de commit supplémentaire.  
Git aurait créé un **commit de fusion** si `main` avait aussi reçu de nouveaux commits entre-temps (deux historiques divergents à réunir).

## D1
Git garde tout l'historique des commits. Même si on supprime le fichier au commit suivant, le secret reste toujours lisible dans le commit précédent (via `git log -p` ou dans l'historique sur GitHub). Un secret poussé même une fois doit donc être considéré comme compromis et immédiatement révoqué/changé.

## E1
- **Événement déclencheur :** un `push` sur la branche `main` (configuré avec `on: push: branches: [main]`).
- **Machine utilisée :** `ubuntu-latest` (un runner Linux hébergé par GitHub).
- **Durée d'exécution :** `8s`.

## E2
`permissions: contents: read` applique le principe du moindre privilège : le workflow n'a besoin que de lire le dépôt pour récupérer le code et exécuter les tests. Avec des droits plus larges (par exemple en écriture), une action ou dépendance compromise pourrait modifier le code du dépôt, pousser des commits malveillants ou altérer les workflows.

## F1
- **Ligne du journal qui explique l'échec :** `AssertionError: 3 != 5`
- **Pourquoi `git revert` est préférable :** `git revert` crée un **nouveau commit** qui annule proprement les modifications du commit fautif tout en conservant l'historique intact. Supprimer un commit déjà poussé (avec `git reset` + `push --force`) réécrit l'historique partagé, ce qui casse la synchronisation pour les autres membres de l'équipe et fait perdre la traçabilité.
