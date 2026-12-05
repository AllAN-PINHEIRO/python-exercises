#Dada a lista vendas = [{"produto": "Mouse", "valor": 50}, {"produto": "Teclado", "valor": 120}, {"produto": "Monitor", "valor": 800}], 
# escreva um código que calcule e imprima o valor total de todas as vendas, e também qual foi o produto de maior valor (sem usar max()).

vendas = [{"produto": "Mouse", "valor": 50}, {"produto": "Teclado", "valor": 120}, {"produto": "Monitor", "valor": 800}]

def valor_total():
    total_de_vendas = 0
    produto = vendas[0]["produto"]
    valor_atual = vendas[0]["valor"]
    for i in vendas:
        total_de_vendas+= i["valor"]
        if i["valor"] > valor_atual:
            produto = i["produto"]
            valor_atual = i["valor"]
        else:
            continue

    return total_de_vendas, produto
    


total_venda, produto = valor_total()
print(f"total de venda foi de {total_venda} \no produto de maior valor foi {produto}")