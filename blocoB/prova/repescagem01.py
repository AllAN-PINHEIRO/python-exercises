transacoes = [{"tipo": "estorno", "valor": -30}, {"tipo": "compra", "valor": -80}, {"tipo": "compra", "valor": -15}]




def transa():
    maior_valor = transacoes[0]["valor"]
    maior_transacao = transacoes[0]
    for i in transacoes:
        if i["valor"] > maior_valor:
          maior_transacao = i
    return maior_transacao

print(transa())