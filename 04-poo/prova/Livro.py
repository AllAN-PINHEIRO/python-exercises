#Crie uma classe Livro com titulo, autor, paginas_totais e paginas_lidas (iniciando em 0). 
# Adicione um método ler(quantidade_paginas) que soma páginas lidas (sem ultrapassar o total), e um método progresso() que retorna a porcentagem lida (ex: "45.0% lido").

class Livro:

    def __init__(self, titulo, autor, paginas_totais):
        self.titulo = titulo
        self.autor = autor
        self.paginas_totais = paginas_totais
        self.paginas_lidas = 0


    def ler(self, quantidade_de_paginas):
        if self.paginas_lidas + quantidade_de_paginas <= self.paginas_totais:
            self.paginas_lidas += quantidade_de_paginas
        

    def progresso(self):
        progresso = (self.paginas_lidas/self.paginas_totais)*100
        return f"{progresso}% lido"


livro1 = Livro("andorinha", "Allan", 200)
livro1.ler(20)
print(livro1.progresso())
        
