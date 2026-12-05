from fastapi import FastAPI, Header, Depends, status, HTTPException
from pydantic import BaseModel, Field


app = FastAPI()


class NovoPedidoSchema(BaseModel):
    produto: str = Field(min_length=3)
    valor: float = Field(gt=0)

CLIENTES = {1: "Ana", 2: "Bruno"}
CREDITOS = {1: 500.0, 2: 0.0}


def obter_cliente_autenticado(x_cliente_id: int = Header(...)):
    if x_cliente_id not in CLIENTES:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="cliente não identificado"
        )

    return x_cliente_id


    
def verificar_limite_credito(cliente_id: int = Depends(obter_cliente_autenticado)):
    if CREDITOS[cliente_id] <=0:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="cliente sem limite de credito para novos pedidos"
        )

    return cliente_id


@app.post("/pedidos", status_code=status.HTTP_201_CREATED)
def criando_pedido(
    pedido: NovoPedidoSchema,
    cliente_id: int = Depends(verificar_limite_credito)
):
    return {
        "mensagem": "Pedido criado com sucesso",
        "cliente_id": cliente_id,
        "produto": pedido.produto,
        "valor": pedido.valor
    }