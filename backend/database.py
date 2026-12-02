from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# ---------------------------------------------------------
# PostgreSQL connection string
# ---------------------------------------------------------
# Example:
# postgresql://username:password@localhost:5432/dental_ai
# Replace with your actual credentials.
DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/dental_ai"

engine = create_engine(
    DATABASE_URL,
    echo=False,            # set True for debugging SQL
    future=True
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    future=True
)

Base = declarative_base()

# ---------------------------------------------------------
# Dependency for FastAPI
# ---------------------------------------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
