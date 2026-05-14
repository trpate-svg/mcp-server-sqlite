# MCP Server SQLite — ecommerce

## Objectif
Serveur MCP qui expose la base SQLite ecommerce du projet sql-agent via 3 outils.
Connecté à Cursor comme host MCP.

## Stack
- Python 3.12
- uv (gestionnaire de paquets)
- mcp[cli] avec FastMCP

## Base de données
Chemin : ../2 - sql-agent/ecommerce.db
Tables : clients, produits, commandes, lignes_commande

## Les 3 outils exposés
- `query` : exécute une requête SELECT et retourne les résultats
- `schema` : retourne le schéma complet de la base (CREATE TABLE)
- `sample` : retourne N lignes d'exemple d'une table donnée

## Règles importantes
- Jamais de print() dans le code (corrompt STDIO) — utiliser sys.stderr
- Uniquement des SELECT autorisés dans l'outil query
- Ne jamais modifier la base de données