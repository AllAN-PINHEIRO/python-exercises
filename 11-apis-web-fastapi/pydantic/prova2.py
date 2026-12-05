from pydantic import BaseModel, Field, ValidationError
from typing import Literal
from fastapi import FastAPI


class TransacaoSchema(BaseModel):
    descricao: str = Field(min_length=3)
    valor: float = Field(gt=0)
    tipo : Literal["ENTRADA", "SAIDA"]


app = FastAPI()

@app.post("/transacao", status_code=201)
def nova_transacao(transacao: TransacaoSchema):
    if transacao.tipo == "SAIDA":
        return {"mensagem": "tranferencia bem sucedida",
                "taxa": transacao.valor *1.02}
    else:
        return {"mensagem": "Tranferencia Recebida",
                "valor": transacao.valor }

