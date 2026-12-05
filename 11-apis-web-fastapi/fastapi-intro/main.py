from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

@app.get("/livros/{livro_id}")
def buscar_livro(livro_id: int, detalhado: bool = False):
    return {
        "mensagem": "Livro encontrado", 
        "livro_id": livro_id, 
        "modo_detalhado": detalhado,
    }


class LivroSchema(BaseModel):
    titulo: str = Field(min_length=2)
    autor: str
    paginas: int = Field(gt=0)

@app.post("/livros", status_code=201)
def criar_livro(livro: LivroSchema):
    return{
        "mensagem": "livro cadastrado",
        "dados": livro.model_dump()
    }