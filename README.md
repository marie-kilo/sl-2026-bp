# Bonnes pratiques de code et SQL sain

Application Python permettant d'effectuer plusieurs analyses sur une base PostgreSQL distante contenant des données de transport au format GTFS.

## Prérequis

* Python 3.12 ou supérieur
* PostgreSQL accessible à distance
* Git

## Installation

Cloner le projet puis se placer dans son dossier :

```bash
git clone <https://github.com/marie-kilo/sl-2026-bp.git>
cd sl-2026-bp
```

Créer un environnement virtuel :

```bash
python -m venv env
```

Activer l'environnement virtuel sous Windows :

```bash
env\Scripts\activate
```

Installer les dépendances :

```bash
pip install -r requirements.txt
```

## Configuration de la base de données

La connexion à PostgreSQL utilise la variable d'environnement `DATABASE_URL`.

Créer un fichier `.env` à la racine du projet :

```env
DATABASE_URL=postgresql://USER:PASSWORD@HOST:PORT/DATABASE
```

Le fichier `.env` contient les informations de connexion et ne doit jamais être versionné.

Un fichier `.env.example` est fourni dans le projet afin d'indiquer les variables nécessaires :

```env
DATABASE_URL=
```

Le fichier `.env` est ignoré par Git.

## Structure du projet

```text
sl-2026-bp/
├── .env
├── .env.example
├── .gitignore
├── README.md
├── main.py
├── pyproject.toml
├── requirements.txt
└── src/
    ├── __init__.py
    ├── connexion.py
    ├── requetes.py
    └── analyses.py
```

### Responsabilités des modules

* `connection.py` : gestion de la connexion à PostgreSQL.
* `requetes.py` : requêtes SQL utilisées pour les analyses.
* `analyses.py` : traitement et affichage des résultats.
* `main.py` : point d'entrée de l'application.

Le projet utilise `src` comme package Python et n'utilise pas `sys.path.append`

## Lancer l'application

Depuis la racine du projet :

```bash
python main.py
```

Les différentes analyses sont alors exécutées successivement.

## Analyses réalisées

L'application produit les analyses suivantes :

1. Nombre d'arrêts par mode de transport.
2. Top 10 des lignes desservant le plus d'arrêts.
3. Ligne ayant la plus grande amplitude horaire.
4. Nombre d'arrêts rattachés à chaque station.

## Bonnes pratiques SQL

### Sélection explicite des colonnes

Les requêtes sélectionnent uniquement les colonnes nécessaires.

`SELECT *` n'est pas utilisé afin de limiter les données récupérées et de rendre les requêtes plus explicites.

### `NOT EXISTS` plutôt que `NOT IN`

Lorsqu'une requête nécessite de vérifier l'absence d'une correspondance dans une sous-requête, `NOT EXISTS` est privilégié à `NOT IN`.

Cela permet notamment d'éviter les comportements problématiques liés aux valeurs `NULL`.

### Intervalles temporels

Pour filtrer des dates ou des horaires, les bornes sont exprimées avec :

```sql
>=
```

pour la borne inférieure et :

```sql
<
```

pour la borne supérieure.

Cela permet d'utiliser des intervalles semi-ouverts et d'éviter les ambiguïtés liées à `BETWEEN`.

### Nommage

Les tables, colonnes et alias utilisent la convention :

```text
minuscules_avec_underscores
```

Exemples :

```text
stop_times
route_id
route_short_name
```

## Gestion des connexions

La base PostgreSQL est distante et partagée entre les utilisateurs.

Les connexions sont donc systématiquement fermées après utilisation afin d'éviter de consommer inutilement les connexions disponibles sur le serveur.

Les informations sensibles de connexion sont également externalisées dans la variable d'environnement `DATABASE_URL`.

## Note de lecture

Les résultats donnent une vue synthétique du réseau de transport étudié.

Le nombre d'arrêts par mode permet de comparer la couverture du métro, du RER et du tram. Le classement des lignes permet d'identifier celles qui desservent le plus grand nombre d'arrêts. L'analyse de l'amplitude horaire permet d'identifier la ligne ayant la période de circulation la plus étendue. Enfin, le regroupement par `parent_station` permet d'identifier les stations auxquelles plusieurs arrêts sont rattachés.

L'interprétation des modes repose sur les valeurs `route_type` présentes dans le dataset utilisé pour ce projet.

## Qualité du code

Le projet utilise [Ruff](https://docs.astral.sh/ruff/) pour le formatage et l'analyse statique du code Python.

### Vérifier le code

Pour lancer Ruff et détecter les erreurs de linting :

```bash
ruff check .
```

Pour appliquer automatiquement les corrections disponibles :

```bash
ruff check . --fix
```

### Formater le code

Pour vérifier si les fichiers respectent le formatage Ruff :

```bash
ruff format --check .
```

Pour formater automatiquement le code :

```bash
ruff format .
```

### Vérification complète

Avant de versionner le code, il est recommandé d'exécuter :

```bash
ruff check .
ruff format --check .
```

Si les deux commandes se terminent sans erreur, le code respecte les règles de linting et de formatage configurées dans `pyproject.toml`.
