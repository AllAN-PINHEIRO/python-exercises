from pydantic import BaseModel,Field, ConfigDict
from datetime import datetime


class AutorCreate(BaseModel):
    nome: str = Field(min_length=2, max_length=200)

class AutorResponse(AutorCreate):
    id: int 
    model_config = ConfigDict(from_attributes=True)


class LivroCreate(BaseModel):
    titulo: str = Field(min_length=2, max_length=120)
    copias_disponiveis: int = Field(ge=1)

class LivroUpdate(BaseModel):
    titulo: str | None = Field(default=None, min_length=2, max_length=120)
    copias_disponiveis: int| None = Field(default=None, ge=0)

class LivroResponse(BaseModel):
    id: int
    titulo: str
    copias_disponiveis: int
    autores: list[AutorResponse] = []
    model_config = ConfigDict(from_attributes=True)

class LeitorCreate(BaseModel):
    nome: str = Field(min_length=2)
    email: str = Field(min_length=5)

class LeitorUpdate(BaseModel):
    nome: str | None = Field(default=None, min_length=2)
    email: str | None = Field(default=None, min_length=5)

class LeitorResponse(LeitorCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)

class EmprestimoCreate(BaseModel):
    livro_id: int = Field(gt=0)
    leitor_id: int = Field(gt=0)

class EmprestimoResponse(EmprestimoCreate):
    emprestado_em: datetime
    devolvido_em: datetime | None = None
    model_config = ConfigDict(from_attributes=True)

