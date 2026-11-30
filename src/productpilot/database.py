
"""PostgreSQL connection management for ProductPilot AI."""

import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError(
        "DATABASE_URL is missing. Check your project .env file."
    )


def get_engine() -> Engine:
    """Create a reusable SQLAlchemy database engine."""
    return create_engine(
        DATABASE_URL,
        pool_pre_ping=True,
        echo=False,
    )


def test_connection() -> None:
    """Verify PostgreSQL connectivity."""
    engine = get_engine()

    try:
        with engine.connect() as connection:
            result = connection.execute(
                text(
                    """
                    SELECT
                        current_database(),
                        current_user,
                        version()
                    """
                )
            )

            database, user, version = result.fetchone()

            print("\nPRODUCTPILOT DATABASE CONNECTION")
            print("=" * 45)
            print(f"Database: {database}")
            print(f"User: {user}")
            print(f"Version: {version}")
            print("\nConnection successful!")

    finally:
        engine.dispose()


if __name__ == "__main__":
    test_connection()
