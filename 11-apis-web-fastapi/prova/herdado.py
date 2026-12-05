"""from fastapi import FastAPI, Header

app = FastAPI()

ASSINATURAS = {101: {"status": "ativa", "plano": "premium"}}


@app.delete("/assinaturas/{id_assinatura}")
def cancelar_assinatura(id_assinatura: int, token: str = Header(None)):
    if token is None or token != "secret-token-123":
        return {"erro": "Nao autorizado", "code": 401}

    if id_assinatura not in ASSINATURAS:
        return {"erro": "Assinatura nao encontrada", "code": 404}

    if ASSINATURAS[id_assinatura]["status"] == "cancelada":
        return {"erro": "Assinatura ja cancelada anteriormente", "code": 400}

    ASSINATURAS[id_assinatura]["status"] = "cancelada"

    return {"mensagem": "Assinatura cancelada com sucesso"}"""


from fastapi import FastAPI, Header, HTTPException, status, Depends

app = FastAPI()

ASSINATURAS = {101: {"status": "ativa", "plano": "premium"}}


def validar_token(token: str = Header(...)) -> str:
    if token is None or token != "secret-token-123":
        raise HTTPException(
            status_code= status.HTTP_401_UNAUTHORIZED,
            detail="não autorizado"
        )

def validacao_assinatura_cancelamento(id_assinatura):
    if id_assinatura not in ASSINATURAS:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Assinatura não encontrada"
        )
    if ASSINATURAS[id_assinatura]["status"] == "cancelada":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Assinatura já cancelada"
        )
    


@app.delete("/assinaturas/{id_assinatura}",dependencies= [Depends(validar_token)], status_code=status.HTTP_200_OK)

def cancelar_assinatura(id_assinatura: int):
    validacao_assinatura_cancelamento(id_assinatura)
    ASSINATURAS[id_assinatura]["status"] = "cancelada"
    return {
        "sucesso": True,
        "mensagem": "Assinatura cancelada com sucesso"}