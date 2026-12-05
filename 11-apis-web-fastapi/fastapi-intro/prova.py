"""
* Liste pelo menos **3 problemas graves de engenharia e más práticas** presentes no código acima.
* Refatore o código reescrevendo-o com as melhores práticas de mercado: utilize um **Schema Pydantic v2**, **Type Hints**, o **código de status HTTP correto (201)** e tratamento adequado de validação.
from fastapi import FastAPI

app = FastAPI()

# Banco de dados simulado em memória
BANCO_DE_DADOS = []

@app.post("/cadastrar")
def cadastrar(nome, preco, estoque=10):
    if nome == "" or len(nome) < 3:
        return {"erro": "Nome invalido", "status": 200}
        
    if preco <= 0:
        return {"erro": "Preco deve ser maior que zero", "status": 200}
        
    produto = {"id": len(BANCO_DE_DADOS) + 1, "nome": nome, "preco": preco, "estoque": estoque}
    BANCO_DE_DADOS.append(produto)
    
    return {"mensagem": "Criado", "produto": produto}"""

from fastapi import FastAPI
from pydantic import BaseModel, Field



app = FastAPI()

# Banco de dados simulado em memória
BANCO_DE_DADOS = []
class ProdutoCreate(BaseModel):
    nome: str = Field(min_length=3)
    preco: float = Field(ge=0)
    estoque: int = Field(default=0)


@app.post("/cadastrar")
def cadastrar(produto: ProdutoCreate):
    novo_produto = produto.model_dump()
    
    novo_produto["id"] = len(BANCO_DE_DADOS) + 1
    BANCO_DE_DADOS.append(novo_produto)
    
    return {"mensagem": "Criado", "produto": novo_produto}