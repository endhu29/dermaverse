"""CLI entry point for creating and seeding the SQLite database.

Usage: python -m database.init_db
"""

from backend.app.core.database import init_db

if __name__ == "__main__":
    init_db()
    print("Database initialised.")
