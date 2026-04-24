import os
from sqlalchemy.orm import sessionmaker
from database import engine, Base

DB_FILE = "./pizza.db"

def init_database():
    """Verifica se o banco existe, se não, cria o banco e as tabelas."""
    db_exists = os.path.exists(DB_FILE)
    
    if not db_exists:
        print("Banco de dados não encontrado. Criando...")
        Base.metadata.create_all(bind=engine)
        print(f"Banco de dados criado: {DB_FILE}")
    else:
        print(f"Banco de dados já existe: {DB_FILE}")
    
    return engine

def get_session():
    """Retorna uma nova sessão do banco de dados."""
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    return SessionLocal()

if __name__ == "__main__":
    init_database()

