from fastapi import FastAPI, status
from pydantic import BaseModel, Field

app = FastAPI()
LIVROS: list[dict] = []

class livroSchame(BaseModel):
    titulo: str = Field(min_length=2)
    autor: str


class livroOutSchemae(BaseModel):
    id: int
    titulo: str
    autor: str


@app.post("/livro", status_code=status.HTTP_201_CREATED, response_model=livroOutSchemae)
def add(d: livroSchame):
    novo_livro = {"id":len(LIVROS)+1, **d.model_dump()}
    LIVROS.append(novo_livro)
    return novo_livro