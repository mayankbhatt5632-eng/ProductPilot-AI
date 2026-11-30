
"""Create ProductPilot AI database tables."""

from src.productpilot.database import get_engine
from src.productpilot.schema import Base


def create_tables():
    engine = get_engine()

    try:
        Base.metadata.create_all(bind=engine)

        print("ProductPilot database schema created!")
        print("\nTables created:")

        for table_name in Base.metadata.tables:
            print(f" - {table_name}")

    finally:
        engine.dispose()


if __name__ == "__main__":
    create_tables()
