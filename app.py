from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from database import SessionLocal, engine, Base
from schemas import RemedioCreate, RemedioResponse
from crud import (
    criar_remedio,
    buscar_remedios,
    buscar_remedio_por_id,
    deletar_remedio
)

# cria a tabela no banco

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title = "Api Farmácia",
    description = "api mvp pós graduação pra controle de farmácia",
    version = "1.0.0"
)

# cors pra permitir qualquer acesso
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# pegar a dependência do banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return {"message": "api farmacia mvp"}

# POST - Cadastrar remédio
@app.post("/cadastrar_remedio", response_model=RemedioResponse)
def cadastrar_remedio_rota(remedio: RemedioCreate, db: Session = Depends(get_db)):
    return criar_remedio(db, remedio)

# GET - buscar todos os remédios
@app.get("/buscar_remedios", response_model=list[RemedioResponse])
def buscar_remedios_rota(db: Session = Depends(get_db)):
    return buscar_remedios(db)

# GET - buscar por remédio por ID
@app.get("/buscar_remedio/{id}", response_model=RemedioResponse)
def buscar_remedio_por_id_rota(id: int, db: Session = Depends(get_db)):
    remedio = buscar_remedio_por_id(db, id)
    if not remedio:
        raise HTTPException(status_code=404, detail="Remédio não encontrado")
    return remedio

# DELETE - deletar remédio
@app.delete("/deletar_remedio/{id}")
def deletar_remedio_rota(id: int, db: Session = Depends(get_db)):
    remedio = deletar_remedio(db, id)

    if not remedio:
        raise HTTPException(status_code=404, detail="Remédio não encontrado")

    return {"message": "Remédio deletado com sucesso"}