from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Caminho do banco SQLite
DATABASE_URL = "sqlite:///biblioteca.db"

# Criação do engine
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# Sessão para interagir com o banco
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para os modelos
Base = declarative_base()

# Função para pegar sessão
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
