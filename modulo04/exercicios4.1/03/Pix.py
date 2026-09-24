from Pagamentos import MetodoPagamento

# Crie duas subclasses, Pix e CartaoCredito, cada uma implementando processar(valor) de forma diferente (pode ser só um print diferente para cada). 
# Tente instanciar MetodoPagamento diretamente e confirme que dá erro.

class Pix(MetodoPagamento):
    def __init__(self,valor):
        super().__init__(valor)

    def processar(self):
        return f"pagamento em PIX no valor de {self.valor}"


pagamento1 = Pix(10)
print(pagamento1.processar())