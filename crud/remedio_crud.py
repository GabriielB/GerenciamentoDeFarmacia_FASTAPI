from models.remedio import Remedio
from sqlalchemy.orm import Session
from schemas import RemedioCreate


# criar remédio
def criar_remedio(db: Session, remedio: RemedioCreate):
    db_remedio = Remedio(
        nome=remedio.nome,
        descricao=remedio.descricao,
        preco=remedio.preco,
        quantidade_estoque=remedio.quantidade_estoque
    )

    db.add(db_remedio)
    # manda pra o banco de forma manual
    db.commit()
    # atualiza o banco com oq foi adicionado
    db.refresh(db_remedio)

    return db_remedio

# buscar remédios
def buscar_remedios(db: Session):
    return db.query(Remedio).all()

# buscar remédio pelo id
def buscar_remedio_por_id(db: Session, id: int):
    return db.get(Remedio, id)

# deletar remédio
def deletar_remedio(db: Session, id: int):
    remedio = db.get(Remedio, id)
    if not remedio:
        return None
    db.delete(remedio)
    db.commit()
    return True