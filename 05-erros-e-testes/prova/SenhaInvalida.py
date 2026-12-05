#Crie uma exceção personalizada SenhaInvalidaError(Exception). 
# Escreva uma função validar_senha(senha) que lança essa exceção se a senha tiver menos de 8 caracteres, e retorna True caso contrário. 
# Teste com try/except capturando o erro e imprimindo uma mensagem amigável.

class SenhaInvalidadeErro(Exception):
    pass

def validar_senha(senha):
    if len(senha) < 8:
        raise SenhaInvalidadeErro("senha menor que a permitida")
    return True
try:
    print(validar_senha("1232123"))
except SenhaInvalidadeErro as erro:
    print(erro)
