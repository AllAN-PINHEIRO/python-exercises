#Exceção personalizada: Crie uma classe EstoqueInsuficienteError(Exception). Escreva uma função vender(estoque_atual, quantidade_pedida) que lança essa exceção personalizada se quantidade_pedida > estoque_atual, 
# e retorna o novo estoque (estoque_atual - quantidade_pedida) caso contrário. Teste os dois casos (sucesso e erro).

class EstoqueInsuficienteErro(Exception):
    pass

def vender(estoque_atual, quantidade_perdida):
    if quantidade_perdida > estoque_atual:
        raise EstoqueInsuficienteErro (f"a quantidade perdida não pode ser maior que o estoque atual")
    return estoque_atual - quantidade_perdida


try:
    print(vender(120,50))
except EstoqueInsuficienteErro as erro:
    print(erro)