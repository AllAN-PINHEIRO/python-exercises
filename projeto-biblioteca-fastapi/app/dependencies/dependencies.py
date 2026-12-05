from fastapi import Depends, Header, HTTPException, status

def parametros_paginacao(skip:int = 0, limit:int = 10) -> dict:
    if skip <0 :
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="o paramento 'skip' não pode ser negativo"
        )

    if limit <= 0 or limit > 50:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="o parametro 'limit' deve ser maior que 0 e menor que 50"
        )

    return {
        "skip": skip,
        "limit": limit
    }

def obter_usuario_logado(x_user_role: str = Header(...)) -> str:
    perfis_validos = ("admin", "leitor")

    if x_user_role not in perfis_validos:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="sem acesso autorizado"
        )
    return x_user_role

def exigir_adm(role:str = Depends(obter_usuario_logado)) ->str:

    if role !="admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="acesso restrito a administradores"
        )

    return role