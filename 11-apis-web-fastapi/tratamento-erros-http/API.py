from typing import Annotated
from fastapi import FastAPI, HTTPException, status, Depends, Header
from BD import selectProduto, atualizarEstoque

app = FastAPI()

def parametro_paginacao(skip: int = 0, limit: int = 10):
    if skip < 0:
        raise HTTPException(
            status_code= status.HTTP_400_BAD_REQUEST,
            detail=f"o parametro 'skip' não pode ser negativo"
        )

    if limit <= 0 or limit >50:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"o parametro 'limit' deve está entre 1 e 50"
        )

    return {
        "skip": skip,
        "limit": limit
    }





@app.get("/produtos/{nome}")
def buscarProduto(nome: str):
    produto = selectProduto(nome)
    if not produto:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail=f"produto {nome} não encontrado"
        )
    return {"produto": produto }

@app.patch("/produtos/{nome}/baixar")
def retiradaEstoque(nome: str, quantidade: int ):
    produto = selectProduto(nome)
    if not produto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produto '{nome}' não encontrado",
        )
    estoque_atual = produto[0][1]
    if quantidade > estoque_atual:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Quantidade indisponível. Estoque atual: {estoque_atual}",
        )
    novo_estoque = estoque_atual - quantidade
    atualizarEstoque(nome, novo_estoque)
    return{
            "mensagem": "produto alterado com sucesso",
            "produto": nome,
            "estoque": novo_estoque}


@app.get("/itens")
def obter_itens(paginacao: dict = Depends (parametro_paginacao)):
    todos_os_itens = list(range(1, 101))
    skip = paginacao["skip"]
    limit = paginacao["limit"]

    itens_paginados = todos_os_itens[skip : skip + limit]

    return {
        "total": len(todos_os_itens),
        "skip": skip,
        "limit": limit,
        "itens": itens_paginados,
    }