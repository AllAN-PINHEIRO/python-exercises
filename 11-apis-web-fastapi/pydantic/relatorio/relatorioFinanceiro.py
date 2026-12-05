from pydantic import BaseModel, Field
from fastapi import FastAPI, HTTPException, status

app = FastAPI()



class FiltroRelatorioSchema(BaseModel):
    data_inicial: str
    data_fim: str
    valor_minimo: float = Field(default=0.0, ge=0)


@app.post("/relatorios/financeiro")
def relatorio_financeiro(filtro: FiltroRelatorioSchema):
    if filtro.data_inicial >= filtro.data_fim :
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A data inicial deve ser menor que a data final"
        )

    return {
        "mensagem": "Relatório financeiro gerado com sucesso", 
        "dados_filtro": filtro.model_dump(),
    }
    