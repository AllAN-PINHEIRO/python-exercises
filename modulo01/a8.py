#Função de validação de senha: Crie uma função senha_forte(senha) que retorna True se a senha tiver 8+ caracteres E pelo menos um número, False caso contrário. Teste com 3 senhas diferentes.

def senha_forte(senha):
    lista_senha = list(senha)
    if len(lista_senha) >= 8:
        validado = False
        for i in (lista_senha):
            if i.isnumeric():
                validado =True
        return validado
    else:
        print("precisa ter 8 digitos ou mais ")
        return False

print(senha_forte("qqqqqqqq2qq"))