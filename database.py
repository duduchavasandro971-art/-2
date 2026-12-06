
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# PostgreSQL მონაცემთა ბაზასთან კავშირი
DATABASE_URL = "postgresql://postgres:YOUR_PASSWORD@localhost:5432/student_library"

engine = create_engine(DATABASE_URL)

# სესიის შექმნა
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# მოდელების საბაზისო კლასი
Base = declarative_base()
DATABASE_URL = "postgresql://postgres:12345@localhost:5432/student_library"