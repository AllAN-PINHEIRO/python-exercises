from fastapi import FastAPI, Depends, Header, status, HTTPException


app = FastAPI()
ITENS_BANCO = list(range(1, 101))

def parametros_paginacao( skip: int = 0, limit: int = 10) -> dict :
    if skip < 0 :
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="O parâmetro 'skip' não pode ser negativo"
        )
    if limit <= 0 or limit >50:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="O parâmetro 'limit' deve estar entre 1 e 50"
        )

    return {"skip": skip,
            "limit": limit}


@app.get("/itens")
def busca_itens(paginacao: dict = Depends(parametros_paginacao)):
    

    skip = paginacao["skip"]
    limit = paginacao["limit"]

    itens_fatiados = ITENS_BANCO[skip : skip+limit]

    return {
        "total": len(ITENS_BANCO),
        "skip": skip,
        "limit": limit,
        "itens": itens_fatiados
    }


