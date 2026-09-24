from Pagamentos import MetodoPagamento

# Crie duas subclasses, Pix e CartaoCredito, cada uma implementando processar(valor) de forma diferente (pode ser só um print diferente para cada). 
# Tente instanciar MetodoPagamento diretamente e confirme que dá erro.

class CartaoCredito(MetodoPagamento):
    def __init__(self, valor):
        super().__init__(valor)

    def processar(self):
        return f"pagamento em credito  no valor de {self.valor} total do pagammento {self.valor*1.1} inclui taxa"


pagamento1 = CartaoCredito(10)
print(pagamento1.processar())
        