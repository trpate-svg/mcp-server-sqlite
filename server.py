import sqlite3
import sys
from pathlib import Path

from mcp.server.fastmcp import FastMCP

# Chemin vers la base de données
DB_PATH = Path(__file__).parent.parent / "2 - sql-agent" / "ecommerce.db"

# Initialisation du serveur FastMCP
mcp = FastMCP("mcp-server-sqlite")


@mcp.tool()
def query(sql: str) -> str:
    """Exécute une requête SELECT sur la base ecommerce et retourne les résultats.

    Args:
        sql: La requête SQL SELECT à exécuter
    """
    # Sécurité : uniquement les SELECT
    if not sql.strip().upper().startswith("SELECT"):
        return "Erreur : seules les requêtes SELECT sont autorisées."

    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute(sql)
        rows = cursor.fetchall()
        conn.close()

        if not rows:
            return "Aucun résultat."

        # Formatage lisible
        columns = rows[0].keys()
        result = " | ".join(columns) + "\n"
        result += "-" * 60 + "\n"
        for row in rows:
            result += " | ".join(str(v) for v in row) + "\n"
        return result

    except Exception as e:
        print(f"Erreur query : {e}", file=sys.stderr)
        return f"Erreur SQL : {e}"


@mcp.tool()
def schema(table: str = "") -> str:
    """Retourne le schéma de la base de données (CREATE TABLE).

    Args:
        table: Nom d'une table spécifique (optionnel). Si vide, retourne tout le schéma.
    """
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        if table:
            cursor.execute(
                "SELECT sql FROM sqlite_master WHERE type='table' AND name=?",
                (table,)
            )
            row = cursor.fetchone()
            conn.close()
            if not row:
                return f"Table '{table}' introuvable."
            return row[0]
        else:
            cursor.execute(
                "SELECT sql FROM sqlite_master WHERE type='table'"
            )
            rows = cursor.fetchall()
            conn.close()
            return "\n\n".join(row[0] for row in rows if row[0])

    except Exception as e:
        print(f"Erreur schema : {e}", file=sys.stderr)
        return f"Erreur : {e}"


@mcp.tool()
def sample(table: str, n: int = 5) -> str:
    """Retourne N lignes d'exemple d'une table.

    Args:
        table: Nom de la table à échantillonner
        n: Nombre de lignes à retourner (défaut : 5)
    """
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute(f"SELECT * FROM {table} LIMIT ?", (n,))
        rows = cursor.fetchall()
        conn.close()

        if not rows:
            return f"La table '{table}' est vide."

        columns = rows[0].keys()
        result = " | ".join(columns) + "\n"
        result += "-" * 60 + "\n"
        for row in rows:
            result += " | ".join(str(v) for v in row) + "\n"
        return result

    except Exception as e:
        print(f"Erreur sample : {e}", file=sys.stderr)
        return f"Erreur : {e}"


if __name__ == "__main__":
    mcp.run(transport="stdio")