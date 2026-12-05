from pydantic import BaseModel, Field, ValidationError

class UsuarioSchema(BaseModel):
    nome: str = Field(min_length=3)
    idade: int = Field(gt=0)
    email: str
    ativo: bool = True




if __name__ == "__main__":
    print("--- Testando Exercício 1 ---")
    try:
        user = UsuarioSchema(nome="Alice", idade=25, email="alice@email.com")
        print("Usuário Válido:", user.model_dump())
        
        # Teste de falha:
        user_err = UsuarioSchema(nome="Al", idade=0, email="erro")
    except ValidationError as e:
        print("Erro de validação capturado corretamente!\n")