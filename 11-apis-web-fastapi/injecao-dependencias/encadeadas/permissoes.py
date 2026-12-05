from fastapi import FastAPI, status, HTTPException, Depends, Header


app = FastAPI()


def obter_usuario_logado( x_user_role: str = Header(...)) -> str:
    if x_user_role != "admin" and x_user_role != "operador":
        raise HTTPException(
            status_code= status.HTTP_401_UNAUTHORIZED,
            detail="Perfil de acesso não reconhecido"
        ) 

    return x_user_role

def exigir_admin(role : str = Depends(obter_usuario_logado)):
    if role != "admin":
        raise HTTPException(
            status_code= status.HTTP_403_FORBIDDEN,
            detail="Acesso restrito a administradores"
        )

    return role


@app.delete("/sistema/resetar")
def resetar_sistema(usuario: str = Depends (obter_usuario_logado)):
    return {
        "mensagem": "Sistema resetado com suscesso"
    }