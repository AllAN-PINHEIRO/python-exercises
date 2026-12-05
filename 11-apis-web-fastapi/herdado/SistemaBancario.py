from fastapi import FastAPI, HTTPException, status, Depends, Header
from pydantic import  BaseModel, Field

app = FastAPI()

SALDOS = {"conta_a": 1000.0, "conta_b": 200.0}


class contaBacaria(BaseModel):
    origem : str
    destino: str
    valor: float = Field(...,gt=0, description="valor deve ser maior que zero")

def valida_token(token_valido: str = Header(...)) -> str:
    if token_valido !="token-secret-xyz":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token invalido"
        )
def valida_contas(conta_origem: str,  conta_destino: str) ->None:
    if conta_origem not in  SALDOS or conta_destino not in SALDOS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="conta de origem ou destino não existem"
        )
def valida_valor(valor: float, origem: str) -> None:
    if SALDOS[origem]< valor:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Saldo insuficiente"
        )
    

@app.post("/transferir_legado",dependencies=[Depends(valida_token)], status_code=status.HTTP_200_OK)
def transferir_legado(dados: contaBacaria):

    valida_contas(dados.origem, dados.destino)
    valida_valor(dados.valor, dados.origem)

    SALDOS[dados.origem] -= dados.valor
    SALDOS[dados.destino] += dados.valor



    return {
        "sucesso": True,
        "mensagem": "Transferencia realizada",
        "saldo_origem": SALDOS[dados.origem],
    }


