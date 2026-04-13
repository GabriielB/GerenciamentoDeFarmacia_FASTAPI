from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# engine para conexão com o banco
engine = create_engine(
    "sqlite:///./farmacia.db",
    connect_args={"check_same_thread": False}  
)

# sessão ativa pro banco
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# base dos modelos
Base = declarative_base()