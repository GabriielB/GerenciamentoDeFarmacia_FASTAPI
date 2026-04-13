from pydantic import BaseModel, Field
from typing import Optional

# base
class RemedioBase(BaseModel):
    nome: str = Field(..., example="Paracetamol")
    descricao: Optional[str] = Field(None, example="Analgésico");
    preco: float = Field(..., gt= 0 ,example=9.50)
    quantidade_estoque: int = Field(..., example=50)

# entrada (post)
class RemedioCreate(RemedioBase):
    pass

# resposta (get)
class RemedioResponse(RemedioBase):
    id: int
    # converte o objeto json pra leitura do pydantic
    class Config:
         from_attributes = True  