#raise com validação: Escreva uma função cadastrar_idade(idade) que lança um ValueError (com raise) se a idade for negativa ou maior que 120, e retorna a idade normalmente se for válida. 
# Teste chamando a função dentro de um try/except com um valor inválido.

class Raise:

    def cadastrar_idade(self,idade):
        if idade < 0 or idade > 120:
            raise ValueError("idade incompativel com a realidade")
        return idade

        
teste1 = Raise()

try:
    print(teste1.cadastrar_idade(125))
except ValueError as erro:
    print(erro)
