from NotificacaoEmail import NotificacaoEmail
from NotificacaoPush import NotificacaoPush
from NotificacaoSMS import NotificacaoSMS

#Usando as classes da questão 1, crie uma lista com uma instância de cada tipo de notificação, e use um for para enviar a mesma mensagem "Sua encomenda foi enviada!" através de todas elas (deve funcionar sem if/isinstance).
class EnvioNotificacao():

    def __init__(self):
        self.listaEnvios = [NotificacaoSMS(), NotificacaoPush(), NotificacaoEmail()]

    def enviando(self,mensagem):
        for enviando_mensagem in self.listaEnvios:
            print(enviando_mensagem.enviar(mensagem))


\
mensagem = "sua encomenda foi enviada"
gerenciador = EnvioNotificacao()

gerenciador.enviando(mensagem)