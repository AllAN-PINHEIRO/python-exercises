# Compilado de Exercícios - Curso de Python

## Ficheiro: `.\gerarmd.py`

```python
import os

# O ponto "." significa "procurar nesta mesma pasta onde este script está"
pasta_origem = "." 
arquivo_saida = "curso_completo.md"

with open(arquivo_saida, "w", encoding="utf-8") as f_out:
    f_out.write("# Compilado de Exercícios - Curso de Python\n\n")
    
    # Percorre todas as pastas e subpastas
    for root, dirs, files in os.walk(pasta_origem):
        # Ignora a pasta __pycache__ e o próprio ficheiro gerado
        if "__pycache__" in root or ".git" in root:
            continue
            
        for file in files:
            if file.endswith(".py") and file != "gerar_md.py": # Pega apenas ficheiros Python
                caminho_completo = os.path.join(root, file)
                
                # Escreve o nome do ficheiro no Markdown
                f_out.write(f"## Ficheiro: `{caminho_completo}`\n\n")
                f_out.write("```python\n")
                
                # Lê o conteúdo do ficheiro e escreve no Markdown
                try:
                    with open(caminho_completo, "r", encoding="utf-8") as f_in:
                        conteudo = f_in.read()
                        f_out.write(conteudo)
                        if not conteudo.endswith("\n"):
                            f_out.write("\n")
                except Exception as e:
                    f_out.write(f"# Erro ao ler o ficheiro: {e}\n")
                
                f_out.write("```\n\n---\n\n")

print(f"Pronto! Ficheiro '{arquivo_saida}' gerado com sucesso!")
```

---

## Ficheiro: `.\modulo01\a1.py`

```python
nome = input("digite seu nome: ")
idade = int(input ("idade"))

print(f"olá {nome}, sua idade é {idade} você nasceu em {2026-idade}")
```

---

## Ficheiro: `.\modulo01\a2.py`

```python
#Par ou ímpar: Peça um número e diga se é par ou ímpar (use %).

numero = int(input("numero: "))
if numero % 2 == 0:
    print("seu numero é par")
else:
    print("seu numero é impa")
```

---

## Ficheiro: `.\modulo01\a3.py`

```python
#Classificador de IMC: Peça peso e altura, calcule o IMC (peso / altura**2) e diga a classificação (abaixo do peso, normal, sobrepeso, obesidade) usando if/elif/else.

peso_usuario = float(input("insira seu peso: "))
altura_usuario = float(input("insira sua altura: "))
imc = (peso_usuario / altura_usuario**2)

if imc < 18.5:
    print(" abaixo do peso")
elif imc >= 18.5 and imc < 24.9:
    print("saudavel")
elif imc >= 25.0 and imc < 29.9:
    print ("sobrepeso")
else:
    print("obesidade")
```

---

## Ficheiro: `.\modulo01\a4.py`

```python
#Tabuada: Peça um número e imprima a tabuada dele de 1 a 10, usando for

numero = int(input("numero: "))

for i in range(1,11):
    print(f"{numero} x {i} = {numero*i}")
```

---

## Ficheiro: `.\modulo01\a5.py`

```python
#Contador regressivo: Use while para contar de 10 até 1 e depois imprimir "Fogo!".

contador = 10
while contador >0 :
    print(contador)
    contador -= 1
print("fogo!")
```

---

## Ficheiro: `.\modulo01\a6.py`

```python
#Maior de uma lista: Dada a lista numeros = [4, 8, 15, 16, 23, 42], encontre e imprima o maior valor sem usar a função max() (o objetivo é treinar a lógica de comparação).

lista = [4, 8, 15, 16, 23, 42]

maior_numero = lista[0]
for i in lista:
    
    if maior_numero < i:
        maior_numero = i

print(maior_numero)
```

---

## Ficheiro: `.\modulo01\a7.py`

```python
#FizzBuzz (clássico de entrevista): Para os números de 1 a 30: se for múltiplo de 3, imprima "Fizz"; se for múltiplo de 5, imprima "Buzz"; se for múltiplo de 3 e 5, imprima "FizzBuzz"; senão, imprima o número.

for i in range (1,31):
    if i % 3 == 0 and i%5 != 0:
        print("Fizz")
    elif i %5 == 0 and  i%3 != 0:
        print("Buzz")
    elif i%3 == 0 and i%5 == 0:
        print("FizzBuzz")
    else:
        print(i)
```

---

## Ficheiro: `.\modulo01\a8.py`

```python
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
```

---

## Ficheiro: `.\modulo01\a9.py`

```python
#Menu simples (desafio, integra tudo): Crie um programa com while True que mostra um menu:



def somar_numeros():
    numero1 = float(input("numero: "))
    numero2 = float(input("outro numero: "))
    print(numero1+numero2)

def numero_primo():
    numero = int(input("digite um número: "))
    if numero <= 1:
            print("Seu número precisa ser maior que 1")
            return
    primo = True
    for i in range(2, numero):
        if numero % i == 0:
            primo = False
            break  

    if primo:
        print("Seu número é primo")
    else:
        print("Seu número não é primo")           



def menu():
    while True:
        opcao = input(" 1- Somar dois números \n 2- Verificar se um número é primo \n Sair \n")
        if opcao == "1":
            somar_numeros()
        elif opcao == "2":
            numero_primo()
        elif opcao == "3":
            break

menu()
```

---

## Ficheiro: `.\modulo01\prova\inverter.py`

```python
#Escreva um programa que inverta uma string sem usar [::-1] nem funções prontas (use um for ou while e vá construindo o resultado).


texto = input("Digite uma texto para inverter: ")
texto_invertido = ""

for caractere in texto:
    # Adiciona o caractere atual na FRENTE do resultado acumulado
    texto_invertido = caractere + texto_invertido
    #s -> n=s -> i+ns
    
print(f"Resultado: {texto_invertido}")
```

---

## Ficheiro: `.\modulo01\prova\media.py`

```python
#Escreva um programa que peça 5 notas de um aluno (uma por vez, com input), calcule a média e diga se ele foi aprovado (média >= 6).

def media_notas(lista):
    soma = 0
    for i in lista:
        soma += i

    aprovado = "aprovado"
    media = soma/len(lista)
    if media <6:
        aprovado = "reprovado"

    return aprovado


def adicionar_notas():
    lista = []
    while len(lista) < 5:
        nota = int(input("insira as notas uma a uma: "))
        lista.append(nota)
    return media_notas(lista)

    """
    alternativamente podemos usar apenas input
    nota1 = input("insira sua nota )
    nota2 = input("insira sua nota )
    nota3 = input("insira sua nota )
    nota4 = input("insira sua nota )
    nota5 = input("insira sua nota )
    """


print(adicionar_notas())
    
        
    
```

---

## Ficheiro: `.\modulo01\prova\primo.py`

```python
#Escreva uma função eh_primo(numero) que retorna True ou False.

def eh_primo(numero):
    if numero <= 1:
        return False

    primo = True
    for i in range(2,numero):
        if numero % i == 0:
            primo = False
            break
    return primo


print(eh_primo(5))
```

---

## Ficheiro: `.\modulo02\exercicios\b1.py`

```python
#Lista de compras: Crie uma lista vazia. Em loop, peça itens ao usuário até ele digitar "sair". Ao final, imprima a lista completa e quantos itens foram adicionados (len()).


lista = []

def adicionar_lista():
    while True :
        novo_item = input("digite para adicionar um novo item ou digite sair para encerrar ")
        if novo_item != "sair":
            lista.append(novo_item)
        else:
            print(F"Lista: {lista} \n Foram adicionados {len(lista)} itens")
            break


adicionar_lista()
```

---

## Ficheiro: `.\modulo02\exercicios\b2.py`

```python
#Remover duplicados mantendo a lógica: Dada numeros = [1, 3, 3, 5, 5, 5, 7], 
#use um set para descobrir quantos valores únicos existem, sem usar len(set(numeros)) diretamente — primeiro converta, guarde numa variável, depois calcule o tamanho.


numeros = [1, 3, 3, 5, 5, 5, 7]

unico = set(numeros)
valores_unicos = 0
for i in unico:
    valores_unicos+= 1

print(f"existem {valores_unicos} na lista")
```

---

## Ficheiro: `.\modulo02\exercicios\b3.py`

```python
#Agenda de contatos (dicionário): Crie um dicionário vazio agenda = {}. 
# Faça um menu com opções: adicionar contato (nome: telefone), buscar contato por nome (use .get() com valor padrão "não encontrado"), listar todos os contatos, sair.

agenda ={}

def adicionar_contato():
    nome = input("nome do contato: ")
    telefone = input("numero do contato")
    agenda[nome] = telefone

def buscar_contato():
    nome = input("buscar contato: ")
    print(agenda.get(nome,"contato não encontrato"))

def lista_contatos():
    for chave, valor in agenda.items():
        print(f"{chave}: {valor}")

def menu():
    while True:
        opcao = input(" 1- adicione um contato \n 2-buscar contato \n 3-Listar todos os contatos \n 4-Sair\n")
        if opcao == "1":
            adicionar_contato()
        elif opcao == "2":
            buscar_contato()
        elif opcao == "3":
            lista_contatos()
        elif opcao == "4":
            print("processo encerrado...")
            break
        else:
            print("opção invalida")

menu()
```

---

## Ficheiro: `.\modulo02\exercicios\b4.py`

```python
#Contador de palavras: Peça um texto ao usuário (input()), e usando .split() e um dicionário, conte quantas vezes cada palavra aparece — igual ao exemplo da teoria, mas você escreve do zero.

texto = input()
dicionario_de_apalavras = {}
lista = texto.strip().split(" ")
for i in lista :
    if i in dicionario_de_apalavras:
        dicionario_de_apalavras[i] += 1
    else:
        dicionario_de_apalavras [i] = 1 

print(dicionario_de_apalavras)



```

---

## Ficheiro: `.\modulo02\exercicios\b5.py`

```python
#Notas de alunos (combinando estruturas): Crie um dicionário onde a chave é o nome do aluno e o valor é uma lista de notas. 
# Ex: {"Allan": [8, 7, 9]}. Peça 3 alunos com 3 notas cada, depois imprima a média de cada um.


adicionario_aluno = {}


def adicionar_aluno():
    nome_aluno = input("nome aluno: ")
    notas_aluno = []
    while len(notas_aluno) < 3:
        notas_aluno.append(int(input("nota: ")))

    adicionario_aluno[nome_aluno] = notas_aluno

def media():
    
    for chave, valor in adicionario_aluno.items():
        soma = 0
        for i in valor:
            soma += i
        media = soma/len(valor)
        print(f"aluno {chave}, media {media}")
        



def menu():
    while True:
        opcao = input(" 1-Adcionar alune e nota \n 2- media \n 3- encerrar")
        if opcao == "1":
            adicionar_aluno()
        elif opcao == "2":
            media()
        elif opcao == "3":
            break

menu()
```

---

## Ficheiro: `.\modulo02\exercicios\b6.py`

```python
#Palíndromo: Escreva uma função eh_palindromo(palavra) que retorna True se a palavra é igual a ela mesma invertida (ex: "arara", "ovo").
#Ignore maiúsculas/minúsculas e espaços (use .lower() e .replace(" ", "")).



def eh_palindromo(palavra):
    palavra_tratada = palavra.lower().replace(" ", "")

    palavra_invertida =  palavra_tratada[::-1]
    if palavra_invertida == palavra_tratada:
        return True
    else:
        return False

print(eh_palindromo("Arara"))
```

---

## Ficheiro: `.\modulo02\exercicios\b7.py`

```python
#Interseção de listas: Dadas duas listas de nomes de alunos matriculados em duas disciplinas diferentes, 
# descubra quais alunos estão matriculados nas duas (dica: use set e o operador &).

alunos_matematica = ["Ana", "Bruno", "Carla", "Diego", "Elisa", "Fábio"]
alunos_fisica = ["Carla", "Diego", "Gustavo", "Helena", "Elisa"]


intersecao = set(alunos_matematica) & set(alunos_fisica)
print(intersecao)
```

---

## Ficheiro: `.\modulo02\exercicios\b8.py`

```python
#Desafio (integra tudo): Crie um "cadastro de produtos" onde cada produto é um dicionário com nome, preco e quantidade, todos guardados numa lista de dicionários. Exemplo de item: {"nome": "Mouse", "preco": 59.9, "quantidade": 3}. 
# Faça um menu que permita: adicionar produto, listar todos (formatando o preço com :.2f), e calcular o valor total do estoque (soma de preco * quantidade de todos os produtos).


produtos = [
    {
        "nome": "Notebook",
        "preco": 3500.00,
        "quantidade": 5
    },
    {
        "nome": "Mouse sem fio",
        "preco": 89.90,
        "quantidade": 15
    }
]

def adicionarProduto():
    nomeProduto = input("nome do produto: ")
    precoProduto = float (input("insira o preço do produto: "))
    quantidadeProduto = float (input("insira a quantidade do produto: "))
    dadosProduto = {}
    dadosProduto.update({"nome": nomeProduto,
                         "preco": precoProduto,
                         "quantidade": quantidadeProduto})
    produtos.append(dadosProduto)

def listar_produtos():
    for i in produtos:
        for chave, valor in i.items():
            print(f"{chave}: {valor}")
        print(4*"-")

def relaotrioEstoque():
    total = 0
    for produto in produtos:
        total += produto["preco"] * produto["quantidade"]
    return total


def menu():
    while True:

        opcao = input(" 1- Adicionar produto \n 2-Listar Produtos \n 3- total de valor em estoque\n")
        if opcao == "1":
          adicionarProduto()
        elif opcao == "2":
            listar_produtos()
        elif opcao =="3":
            print(f"total em estoque de {relaotrioEstoque()}")
        else:
            print("programa encerrado")
            break

menu()
```

---

## Ficheiro: `.\modulo02\prova\provab1.py`

```python
#Escreva uma função contar_vogais(texto) que retorna quantas vogais existem em um texto (use um dicionário para contar cada vogal separadamente, não só o total).



def contarVogais(texto):
    texto_tratado = texto.lower().strip(" ")
    contagem_vogais = {}
    letras_separadas = list(texto_tratado)
    vogais = ["a","e","i","o","u"]
    for i in letras_separadas:
        if i in vogais:
            if i in contagem_vogais:
                contagem_vogais[i] +=1
            else:
                contagem_vogais[i] = 1

        else: 
            continue
    return contagem_vogais


print(contarVogais("texto em cima da mesa"))
```

---

## Ficheiro: `.\modulo02\prova\provab2.py`

```python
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
```

---

## Ficheiro: `.\modulo02\prova\provab3.py`

```python
#Escreva uma função remover_duplicados(lista) que recebe uma lista e retorna uma nova lista sem valores repetidos, 
# mantendo a ordem original (atenção: só usar set() direto perde a ordem — pense em como resolver com um for e um set auxiliar para checagem).


def remover_duplicados(lista):
    vistos = set()
    nova_lista = []
    for item in lista:
        if item not in vistos:
            vistos.add(item)
            nova_lista.append(item)
    return nova_lista

lista = [2,2,1,56,66,56,3,4,1,34,4]
print (remover_duplicados(lista))
```

---

## Ficheiro: `.\modulo02\prova\repescagem01.py`

```python
transacoes = [{"tipo": "estorno", "valor": -30}, {"tipo": "compra", "valor": -80}, {"tipo": "compra", "valor": -15}]




def transa():
    maior_valor = transacoes[0]["valor"]
    maior_transacao = transacoes[0]
    for i in transacoes:
        if i["valor"] > maior_valor:
          maior_transacao = i
    return maior_transacao

print(transa())
```

---

## Ficheiro: `.\modulo02\prova\repescagem02.py`

```python
#Escreva uma função tem_repetido(lista) que retorna True se algum valor aparece mais de uma vez na lista, False caso contrário. 
#Use um set para a checagem (não use .count() nem compare a lista com ela mesma). Teste com [1, 2, 3, 4] (deve dar False) e [1, 2, 3, 2] (deve dar True).


def tem_repetido(lista):
    vistos = set()
    for item in lista:
        if item in vistos:
            return True
        vistos.add(item)
    return False

print(tem_repetido([1, 2, 3, 4])) 
print(tem_repetido([1, 2, 3, 2]))  
```

---

## Ficheiro: `.\modulo03\exercicios\c1.py`

```python
#Função com padrão: Crie criar_pedido(item, quantidade=1) que imprime "Pedido: {quantidade}x {item}". Chame uma vez só com item, outra vez com item e quantidade.


def criar_pedido(item, quantidade=1):
    print (f"Pedido: {quantidade} x {item}")

criar_pedido("almondegas")
criar_pedido("pasteis", 4)
```

---

## Ficheiro: `.\modulo03\exercicios\c2.py`

```python
#*args na prática: Crie media(*notas) que recebe qualquer quantidade de notas e retorna a média. Teste com 2 notas, depois com 5 notas.

def media(*notas):
    print(notas)
    total = 0
    for i in notas:
        total += i
    nota_media = total/len(notas)
    return nota_media

print(media(5,4))
print(media(4,6,5,8,7))
```

---

## Ficheiro: `.\modulo03\exercicios\c3.py`

```python
#**kwargs na prática: Crie montar_ficha(**info) que recebe dados de um funcionário (nome, cargo, salário, etc — quantidade variável) e imprime tudo formatado, um por linha.

def montar_ficha(**info):
    for chave, valor in info.items():
        print(chave,valor)


montar_ficha(nome= "Allan", funcao ="Dev junior", salario= 2000, tempo = "novo contratado")
```

---

## Ficheiro: `.\modulo03\exercicios\c4.py`

```python
#Escopo: Escreva um pequeno programa que demonstre (com prints) a diferença entre uma variável local e uma global — sem usar global, resolvendo com parâmetro + retorno.
x =2
def demonstracao():
    x = 0
    return x

print(f" essa é a varavel x global {x} \n e esta é a varivael x local {demonstracao()}")
```

---

## Ficheiro: `.\modulo03\exercicios\c5.py`

```python
#Recursão — soma: Escreva uma função recursiva soma_ate(n) que soma todos os números de 1 até n (ex: soma_ate(5) = 1+2+3+4+5 = 15). Não use for/while.

def soma(n):
    if n <= 1:
        return n
    return n + soma(n-1)

print(soma(5))

```

---

## Ficheiro: `.\modulo03\exercicios\c6.py`

```python
#Recursão — contagem regressiva: Escreva uma função recursiva contagem_regressiva(n) que imprime de n até 1 e depois "Fogo!" (mesmo resultado do exercício do Módulo 1, mas agora sem while).

def contagem_regressiva(n):
    print(n)
    if n >1:
        contagem_regressiva(n-1)
    else:
        print("Fogo!")

contagem_regressiva(5)
```

---

## Ficheiro: `.\modulo03\exercicios\c7.py`

```python
#Recursão vs Iteração: Escreva o fatorial(n) das duas formas — uma recursiva, outra com for/while — e confirme que os resultados batem para fatorial(6)

def fatorial(n):
    if n <= 1:
        return 1
    return n * fatorial(n-1)


def fatorial_iterativo(n):
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado

print(fatorial(6))  # 720
print(fatorial_iterativo(6))
```

---

## Ficheiro: `.\modulo03\modulacao\main.py`

```python
import validadores



senha = validadores.senha_forte("Babdaa11")
if senha == True:
    print("sua senha é adequada")
else:
    print("sua senha é fraca")


numero_primo = validadores.numero_primo(3)
if numero_primo == True:
    print("seu numero é primo")
else:
    print('seu numero não é primo')


palindromo, palavra = validadores.eh_palindromo("Arara")
if palindromo == True:
    print("é um palidromo -- ", palavra)
else:
    print("não é um palidromo", )
```

---

## Ficheiro: `.\modulo03\modulacao\validadores.py`

```python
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

def numero_primo(numero):
    if numero <= 1:
            return False
    primo = True
    for i in range(2, numero):
        if numero % i == 0:
            primo = False
            break  

    if primo:
       return True
    else:
        return False        


def eh_palindromo(palavra):
    palavra_tratada = palavra.lower().replace(" ", "")

    palavra_invertida =  palavra_tratada[::-1]
    if palavra_invertida == palavra_tratada:
        return True, palavra_invertida
    else:
        return False, palavra_invertida

if __name__ == "__main__":
    print(senha_forte("213123qwedwqd"))
    print(eh_palindromo("Arara"))
```

---

## Ficheiro: `.\modulo03\prova\main.py`

```python
from matematica import eh_primo

for numero in range(1, 51):
    if eh_primo(numero):
        print(numero)
```

---

## Ficheiro: `.\modulo03\prova\matematica.py`

```python
#Crie dois arquivos: matematica.py com uma função eh_primo(numero), e main.py que importa essa função e a usa para imprimir todos os números primos entre 1 e 50.

def eh_primo(numero):
    if numero <= 1:
        return False
    for i in range(2, numero):
        if numero % i == 0:
            return False
    return True
```

---

## Ficheiro: `.\modulo03\prova\poterncia.py`

```python
def potenciacao(base, expoente):
    if expoente == 0:
        return 1
    return base * potenciacao(base, expoente - 1)


print(potenciacao(2,4))
```

---

## Ficheiro: `.\modulo03\prova\soma_pares.py`

```python
#Escreva uma função soma_pares(*numeros) que recebe uma quantidade variável de números e retorna a soma apenas dos valores pares.

def soma_pares(*numeros):
    soma = 0
    for i in numeros:
        if i % 2 == 0:
            soma += i
    return soma

print(soma_pares(2,3,4,1,2,6,2,3,3))
```

---

## Ficheiro: `.\modulo04\exercicio4\classeSimples.py`

```python
#Classe simples: Crie uma classe Pessoa com __init__ recebendo nome e idade. Crie dois objetos diferentes e imprima os atributos de cada um, confirmando que são independentes.
#Métodos básicos: Adicione à classe Pessoa um método aniversario() que soma 1 à idade do objeto, e um método apresentar() que retorna uma frase tipo "Olá, meu nome é {nome} e tenho {idade} anos".
#__str__: Adicione um método __str__ à classe Pessoa para que print(pessoa) mostre a apresentação formatada automaticamente.


class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade


    def aniversario(self):
        self.idade += 1
        

    def __str__(self):
        return f"Olá, meu nome é {self.nome} e tenho {self.idade} anos "



pessoa1 = Pessoa("Allan", 25)
pessoa2 = Pessoa("Samantha", 26)
pessoa1.aniversario()
print(pessoa1)
```

---

## Ficheiro: `.\modulo04\exercicio4\ContaBancaria.py`

```python
#Classe com lógica de negócio: Crie uma classe ContaBancaria (pode usar como base o exemplo da teoria) com depositar, sacar e consultar_saldo, usando _saldo como atributo protegido por convenção. Teste tentando sacar mais do que o saldo disponível.

class ContaBancaria:


    def __init__(self, saldo_inicial):
        self._saldo = saldo_inicial

    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor

    def sacar(self, valor):
        if valor < self._saldo:
            self._saldo -= valor
        else:
            print (f"O valor de {valor} não pode ser sacado pois ultrapassa o saldo atual")

    def consultar_saldo(self):
        return self._saldo


conta1 = ContaBancaria(100)
"""print(conta1.consultar_saldo())
conta1.depositar(20)
print(conta1.consultar_saldo())
conta1.sacar(10)
print(conta1.consultar_saldo())
"""
conta1.sacar(150)
```

---

## Ficheiro: `.\modulo04\exercicio4\Produto.py`

```python
#Classe Produto (retomando o Módulo 2): Crie uma classe Produto com nome, preco, quantidade, e métodos valor_total_em_estoque() e repor_estoque(quantidade). 
# Crie uma lista de 3 objetos Produto diferentes e, usando um for, calcule a soma do valor total de todos eles.

class Produto:

    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    def valor_total_em_estoque(self):
        return self.preco * self.quantidade

    def repor_estoque(self, quantidade_adicional):
        if quantidade_adicional > 0:
            self.quantidade += quantidade_adicional

    def __str__(self):
        return self.nome


"""produto1 = Produto("mouse", 23.99, 20)
produto2 = Produto("teclado", 35.00, 10)
produto3 = Produto("monitor", 800.00, 30)

lista = [produto1,produto2,produto3]
valor_total = 0
for i in lista:
    valor_total += i.preco*i.quantidade

print(valor_total)
"""


#Desafio (integra tudo): Crie uma classe CarrinhoDeCompras que guarda uma lista de objetos Produto internamente (não uma lista de dicionários). 
# Métodos: adicionar_produto(produto), remover_produto(nome) (remove pelo nome), valor_total() (soma o valor de todos os produtos do carrinho, considerando quantidade de cada um),
# e __str__ (lista os produtos do carrinho de forma legível).


class carrinho_de_compra:

    def __init__(self):
        self.lista = []

    def adicionar_produto(self):
        
        nome = input("nome do produto: ")
        preco = float(input ("preco: "))
        quantidade = int(input("quantidade: "))

        produto = Produto(nome,preco,quantidade)
        self.lista.append(produto)

    def remover_produto(self,nome):
        for i in self.lista:
            if i.nome == nome:
                self.lista.remove(i)
                break


    def soma_valor_carrinho(self):
        valor_total = 0
        for i in self.lista:
            valor_total += i.preco*i.quantidade

        return valor_total
    def __str__(self):
        itens_formatados = [
        f"{produto.nome} {produto.preco} {produto.quantidade}" for produto in self.lista
        ]
        return ",".join(itens_formatados)
        

"""carrinho = carrinho_de_compra()
carrinho.adicionar_produto()
carrinho.adicionar_produto()

carrinho.remover_produto("a")
valorcompra = carrinho.soma_valor_carrinho()

if valorcompra > 1000:
    valorcompra *= 0.90
    print("desconto aplicado automaticamente")"""
```

---

## Ficheiro: `.\modulo04\exercicios4.1\01\Carro.py`

```python
from Veiculo import Veiculo

# Crie uma subclasse Carro que herda de Veiculo e adiciona um atributo numero_portas. Use super().__init__() no construtor da subclasse.


class Carro(Veiculo):

    def __init__(self,marca,modelo,numero_portas):
        super().__init__(marca,modelo)
        self.numero_portas = numero_portas

    def emitir_som(self):
        print(f"som de Carro")



```

---

## Ficheiro: `.\modulo04\exercicios4.1\01\Garagem.py`

```python
from Carro import Carro
from Moto import Moto

#Polimorfismo na prática: Crie uma lista contendo objetos Carro e Moto (da questão anterior) misturados. 
# Use um único for para chamar emitir_som() em cada um, sem usar if/isinstance para diferenciar os tipos.
class Garagem:

    def __init__(self):
        self.lista_veiculos = []

    def adicionar_veiculo(self, veiculo):
        self.lista_veiculos.append(veiculo)

    def imprimir_veiculos(self):
        if not self.lista_veiculos:
            print("A garagem está vazia.")
        
        for veiculo in self.lista_veiculos:
            veiculo.emitir_som()

minha_garagem = Garagem()

carro1 = Carro("Fiate","fusca", 2)
moto1 = Moto("honda", "CG 160")

minha_garagem.adicionar_veiculo(carro1)
minha_garagem.adicionar_veiculo(moto1)

minha_garagem.imprimir_veiculos()
```

---

## Ficheiro: `.\modulo04\exercicios4.1\01\Moto.py`

```python
from Veiculo import Veiculo


class Moto(Veiculo):

    def emitir_som(self):
        print("som de moto")
```

---

## Ficheiro: `.\modulo04\exercicios4.1\01\Veiculo.py`

```python
#Herança básica: Crie uma classe Veiculo com marca, modelo e um método descricao() que retorna uma string com os dois. 
# Crie uma subclasse Carro que herda de Veiculo e adiciona um atributo numero_portas. Use super().__init__() no construtor da subclasse.

#Sobrescrita de método: Adicione a Veiculo um método emitir_som() que imprime "Som genérico de veículo". 
# Crie duas subclasses, Carro e Moto, cada uma sobrescrevendo emitir_som() com um som próprio.

class Veiculo:

    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def descricao(self):
        return f"marca {self.marca} \nmodelo {self.modelo}"

    def emitir_som(self):
        print(f"Som generico de veiculo")




```

---

## Ficheiro: `.\modulo04\exercicios4.1\02\Funcionario.py`

```python
#Herança com lógica própria: Crie uma classe Funcionario com nome e salario_base, e um método calcular_salario() que simplesmente retorna salario_base. 
# Crie uma subclasse Gerente que sobrescreve calcular_salario() para retornar salario_base + 1000 (um bônus fixo de gerência).

class Funcionario:

    def __init__(self, nome,salario_base):
        self.nome = nome
        self.salario_base = salario_base


    def calcular_salario(self):
        return self.salario_base

```

---

## Ficheiro: `.\modulo04\exercicios4.1\02\Gerente.py`

```python
from Funcionario import Funcionario

#Crie uma subclasse Gerente que sobrescreve calcular_salario() para retornar salario_base + 1000 (um bônus fixo de gerência).
class Gerente(Funcionario):

    def calcular_salario(self):
        return self.salario_base + 1000




gerente = Gerente("maria",2000)
print(gerente.calcular_salario())
```

---

## Ficheiro: `.\modulo04\exercicios4.1\03\CartaoCredito.py`

```python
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
        
```

---

## Ficheiro: `.\modulo04\exercicios4.1\03\Pagamentos.py`

```python
#Abstração: Crie uma classe abstrata MetodoPagamento com um método abstrato processar(valor). 
# Crie duas subclasses, Pix e CartaoCredito, cada uma implementando processar(valor) de forma diferente (pode ser só um print diferente para cada). 
# Tente instanciar MetodoPagamento diretamente e confirme que dá erro.
from abc import ABC, abstractmethod

class MetodoPagamento(ABC):

    def __init__(self, valor):
        self.valor = valor

    @abstractmethod
    def processar(self, valor):
        pass

```

---

## Ficheiro: `.\modulo04\exercicios4.1\03\Pix.py`

```python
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
```

---

## Ficheiro: `.\modulo04\exercicios4.1\04\Estagiario.py`

```python
from Funcionario import Funcionario

# Crie três subclasses: Vendedor (salário base + comissão, que é um atributo próprio dele), Gerente (salário base + bônus fixo) e Estagiario (recebe só uma bolsa fixa, ignorando o salario_base). 

class Estagiario(Funcionario):

    def __init__(self, nome):
        super().__init__(nome)
        self.bolsa = 800

    def calcular_salario(self):
        return self.bolsa

```

---

## Ficheiro: `.\modulo04\exercicios4.1\04\Funcionario.py`

```python
#Desafio (integra tudo): Crie uma classe abstrata Funcionario com atributos nome e salario_base, e um método abstrato calcular_salario(). 
# Crie três subclasses: Vendedor (salário base + comissão, que é um atributo próprio dele), Gerente (salário base + bônus fixo) e Estagiario (recebe só uma bolsa fixa, ignorando o salario_base). 
# Crie uma lista com um objeto de cada tipo e, usando um único for (polimorfismo), imprima o salário calculado de cada um.
from abc import ABC, abstractmethod

class Funcionario(ABC):

  
    def __init__(self, nome):
        self.nome = nome
        self.salario_base = 1800.00

    @abstractmethod
    def calcular_salario(self):
        pass
```

---

## Ficheiro: `.\modulo04\exercicios4.1\04\Gerente.py`

```python
from Funcionario import Funcionario
# Crie três subclasses: Vendedor (salário base + comissão, que é um atributo próprio dele), Gerente (salário base + bônus fixo) e Estagiario (recebe só uma bolsa fixa, ignorando o salario_base). 

class Gerente(Funcionario):

    def __init__(self, nome):
        super().__init__(nome)
        self.bonus_fixo = 500

    def calcular_salario(self):
        return self.salario_base + self.bonus_fixo

```

---

## Ficheiro: `.\modulo04\exercicios4.1\04\salariosFuncionarios.py`

```python
from Gerente import Gerente
from Vendedor import Vendedor
from Estagiario import Estagiario

class salariosFuncionario:
    def __init__(self):
        self.Lista_salarios = []


    def inclui_funcionario(self, funcionario):
        self.Lista_salarios.append(funcionario)


    def imprimir_salarios(self):
        for funcionario in self.Lista_salarios:
            print(funcionario.calcular_salario())

lista = salariosFuncionario()
gerente1 = Gerente("algusto")
Vendedor1 = Vendedor("pedro", 200)
estagiario1 = Estagiario("João")

lista.inclui_funcionario(gerente1)
lista.inclui_funcionario(Vendedor1)
lista.inclui_funcionario(estagiario1)

lista.imprimir_salarios()


```

---

## Ficheiro: `.\modulo04\exercicios4.1\04\Vendedor.py`

```python
from Funcionario import Funcionario

# Crie três subclasses: Vendedor (salário base + comissão, que é um atributo próprio dele), Gerente (salário base + bônus fixo) e Estagiario (recebe só uma bolsa fixa, ignorando o salario_base). 

class Vendedor(Funcionario):
    def __init__(self, nome, comissao):
        super().__init__(nome)
        self.comissao = comissao

    def calcular_salario(self):
        return self.salario_base + self.comissao


```

---

## Ficheiro: `.\modulo04\exercicios4.1\prova\ContaBancaria.py`

```python
#Classe com lógica de negócio: Crie uma classe ContaBancaria (pode usar como base o exemplo da teoria) com depositar, sacar e consultar_saldo, usando _saldo como atributo protegido por convenção. Teste tentando sacar mais do que o saldo disponível.

class ContaBancaria:


    def __init__(self, saldo_inicial):
        self._saldo = saldo_inicial

    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor

    def sacar(self, valor):
        if valor <= self._saldo:
            self._saldo -= valor
        else:
            print (f"O valor de {valor} não pode ser sacado pois ultrapassa o saldo atual")

    def consultar_saldo(self):
        return self._saldo


#conta1 = ContaBancaria(100)
"""print(conta1.consultar_saldo())
conta1.depositar(20)
print(conta1.consultar_saldo())
conta1.sacar(10)
print(conta1.consultar_saldo())
"""
#conta1.sacar(150)
```

---

## Ficheiro: `.\modulo04\exercicios4.1\prova\ContaPoupanca.py`

```python
#Crie uma classe ContaBancaria (pode reaproveitar a lógica do Módulo 4) e uma subclasse ContaPoupanca que sobrescreve o método de depósito para, 
# além de depositar o valor, aplicar automaticamente 1% de rendimento sobre o saldo total logo após o depósito.
from ContaBancaria import ContaBancaria

class ContaPoupanca(ContaBancaria):

    def depositar(self, valor):
        super().depositar(valor)
        self._saldo *= 1.01


contapoupanca1 = ContaPoupanca(20)
contapoupanca1.depositar(100)
print(contapoupanca1.consultar_saldo())


```

---

## Ficheiro: `.\modulo04\exercicios4.1\prova\EnvioNotificacao.py`

```python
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
```

---

## Ficheiro: `.\modulo04\exercicios4.1\prova\Notificacao.py`

```python
#Crie uma classe abstrata Notificacao com o método abstrato enviar(mensagem). 
# Crie três subclasses: NotificacaoEmail, NotificacaoSMS e NotificacaoPush, cada uma implementando enviar de forma diferente (print descrevendo o envio).

from abc import ABC, abstractmethod

class Notificacao(ABC):

    @abstractmethod
    def enviar(self, mensagem):
        pass
```

---

## Ficheiro: `.\modulo04\exercicios4.1\prova\NotificacaoEmail.py`

```python
from Notificacao import Notificacao

# Crie três subclasses: NotificacaoEmail, NotificacaoSMS e NotificacaoPush, cada uma implementando enviar de forma diferente (print descrevendo o envio).

class NotificacaoEmail(Notificacao):

    def enviar(self, mensagem):
        return f"{mensagem} enviado por email"
    

    


```

---

## Ficheiro: `.\modulo04\exercicios4.1\prova\NotificacaoPush.py`

```python
from Notificacao import Notificacao

# Crie três subclasses: NotificacaoEmail, NotificacaoSMS e NotificacaoPush, cada uma implementando enviar de forma diferente (print descrevendo o envio).

class NotificacaoPush(Notificacao):

    def enviar(self,mensagem):
        return f"{mensagem} foi  enviado por Push"
    

    
```

---

## Ficheiro: `.\modulo04\exercicios4.1\prova\NotificacaoSMS.py`

```python
from Notificacao import Notificacao

# Crie três subclasses: NotificacaoEmail, NotificacaoSMS e NotificacaoPush, cada uma implementando enviar de forma diferente (print descrevendo o envio).

class NotificacaoSMS(Notificacao):

    def enviar(self,mensagem):
        return f"{mensagem}  enviado por SMS"
    
```

---

## Ficheiro: `.\modulo04\prova\fila.py`

```python
#Crie uma classe Fila que simula uma fila de atendimento (use uma lista internamente, mas encapsulada com _). 
# Métodos: entrar(nome) (adiciona ao final), chamar_proximo() (remove e retorna o primeiro da fila — cuidado com fila vazia), tamanho() (retorna quantas pessoas estão esperando).

class Fila:

    def __init__(self):
        self._fila = []


    def entrar(self, nome):
        self._fila.append(nome)

    def chamar_proximo(self):
        if not self._fila:
                return None
        return self._fila.pop(0)

    def tamanho(self):
        return len(self._fila)


fila1 = Fila()
fila1.entrar("julia")
fila1.entrar("Allan")
fila1.entrar("samantha")
fila1.entrar("alfredo")
print(fila1.chamar_proximo())
print(fila1.tamanho())

```

---

## Ficheiro: `.\modulo04\prova\Livro.py`

```python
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
        
```

---

## Ficheiro: `.\modulo04\prova\retangulo.py`

```python
#Crie uma classe Retangulo com largura e altura, com métodos area() e perimetro(). 
# Adicione __str__ mostrando algo como "Retângulo 4x5 - Área: 20, Perímetro: 18".

class Retangulo:

    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura


    def area(self):
        area = self.largura * self.altura
        return area

    def perimentro(self):
        perimento = 2*(self.largura + self.altura)
        return perimento

    def __str__(self):
       return f"Retângulo {self.largura}x{self.altura} - Área: {self.area()}, Perímetro: {self.perimentro()}"


retangulo1 = Retangulo(4,5)
print(retangulo1)
```

---

## Ficheiro: `.\modulo05\5.py`

```python
#Refatoração para Clean Code: Pegue uma das suas próprias funções de módulos anteriores que originalmente misturava cálculo com print (por exemplo, o soma_valor_carrinho que você escreveu no Módulo 4) e 
# reescreva aplicando o princípio de responsabilidade única — a função só calcula e retorna; um trecho separado decide o que fazer com o resultado (imprimir, comparar, etc.).
class carrinho_de_compra:
    def soma_valor_carrinho(self):
        valor_total = 0
        for i in self.lista:
            valor_total += i.preco*i.quantidade

        return valor_total


carrinho = carrinho_de_compra()
carrinho.adicionar_produto()
carrinho.adicionar_produto()

carrinho.remover_produto("a")
valorcompra = carrinho.soma_valor_carrinho()

if valorcompra > 1000:
    valorcompra *= 0.90
    print("desconto de 10zão aplicado automaticamente")
```

---

## Ficheiro: `.\modulo05\Asserts.py`

```python
#Testes com assert: Escreva 3 funções simples (podem ser reaproveitadas de módulos anteriores: eh_primo, eh_palindromo, fatorial) e, para cada uma, 
# escreva pelo menos 3 asserts testando casos diferentes — incluindo pelo menos um caso de borda (como eh_primo(1), eh_palindromo(""), fatorial(0)).

def eh_primo(numero):
    if numero <= 1:
        return False

    primo = True
    for i in range(2,numero):
        if numero % i == 0:
            primo = False
            break
    return primo

def eh_palindromo(palavra):
    palavra_tratada = palavra.lower().replace(" ", "")

    palavra_invertida =  palavra_tratada[::-1]
    if palavra_invertida == palavra_tratada:
        return True
    else:
        return False

def fatorial(n):
    if n <= 1:
        return 1
    return n * fatorial(n-1)


assert eh_primo(1) == False
assert eh_primo(2) == True
assert eh_primo(9) == False   # caso adicional: número ímpar não-primo

assert eh_palindromo("arara") == True
assert eh_palindromo("banana") == False
assert eh_palindromo("") == True   # string vazia é palíndromo por definição — caso de borda real

assert fatorial(0) == 1
assert fatorial(1) == 1
assert fatorial(5) == 120
```

---

## Ficheiro: `.\modulo05\ClasseErros.py`

```python
#Desafio (testes com unittest): Pegue a função eh_primo do exercício anterior e escreva uma classe de teste usando unittest.TestCase, 
# com pelo menos 4 métodos de teste diferentes (números primos, números não-primos, casos de borda como 0, 1 e números negativos). Rode o arquivo e confirme que todos os testes passam.

import unittest

def eh_primo(numero):
    if numero <= 1:
        return False

    primo = True
    for i in range(2,numero):
        if numero % i == 0:
            primo = False
            break
    return primo

class testar_primo(unittest.TestCase):
    def test_numeros_primos(self):
        self.assertTrue(eh_primo(3))

    def test_numero_nao_primo(self):
        self.assertFalse(eh_primo(4))

    def test_borda(self):
        self.assertFalse(eh_primo(0))

    def test_numeros_negativos(self):
        self.assertFalse(eh_primo(-2))



if __name__ == "__main__":
    unittest.main()
```

---

## Ficheiro: `.\modulo05\Execessaopersonalizada.py`

```python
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
```

---

## Ficheiro: `.\modulo05\MultiplosExececoes.py`

```python
#Múltiplos except: Escreva uma função dividir(a, b) que recebe dois números via input() e imprime o resultado da divisão. 
# Trate especificamente ValueError (entrada não numérica) e ZeroDivisionError (divisão por zero), cada um com uma mensagem diferente.

class MultiplosExececoes:

    def dividir(self,a,b):
        try:
            return int(a)/int(b)
        except ZeroDivisionError:
            return f"não existe divisão por zero"
        except ValueError:
             return f"{a} ou {b} não é um numero"


teste1 = MultiplosExececoes()

a = input("Insira o primeiro número: ")
b = input("Insira o segundo número: ")


print(teste1.dividir(a,b))
```

---

## Ficheiro: `.\modulo05\Raise.py`

```python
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
```

---

## Ficheiro: `.\modulo05\TratamentoBasico.py`

```python
#try/except básico: Peça um número ao usuário e imprima seu quadrado. Trate o caso de o usuário digitar algo que não seja número, mostrando uma mensagem amigável em vez de deixar o programa quebrar.

class TratamentoBasico:

    def quadrado(self, numero):
        try:
            numero = int(numero)
            return numero*numero
        except TypeError:
            return f"{numero} não é um número valido"

teste1 = TratamentoBasico()
print(teste1.quadrado("a"))
```

---

## Ficheiro: `.\modulo05\prova\Calcular.py`

```python
#Escreva uma função calcular_media(notas) que recebe uma lista de notas e retorna a média — 
# mas lança um ValueError com uma mensagem clara se a lista estiver vazia (evitando a divisão por zero que aconteceria naturalmente). 
# Teste os dois cenários (lista com notas, lista vazia) usando try/except

class Calcular:
    pass

def calcular_media(notas):
    if not notas:
       raise ValueError (f"lista está vazia")
   
    soma = 0
    for nota in notas:
        soma += nota
    return soma / len(notas)
       
    

try:
    print(calcular_media([]))
except ValueError as erro:
    print(erro)

```

---

## Ficheiro: `.\modulo05\prova\SenhaInvalida.py`

```python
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
```

---

## Ficheiro: `.\modulo05\prova\Teste.py`

```python
#Escreva uma classe de teste unittest.TestCase para a função calcular_media da questão anterior, com pelo menos 3 métodos de teste (incluindo o caso da lista vazia lançando exceção — 
# pesquise sobre assertRaises, que é usado exatamente para testar se uma exceção é lançada corretamente).
import unittest
from Calcular import calcular_media

class teste(unittest.TestCase):

    def test_lista_vazia(self):
        with self.assertRaises(ValueError):
            calcular_media([])

        
    def test_nao_numerico(self):
        with self.assertRaises(TypeError):
            calcular_media(["1,2,3,4"])


    def test_media_correta(self):
        self.assertEqual(calcular_media([2, 4, 6]), 4)

if __name__ == "__main__":
    unittest.main()

```

---

## Ficheiro: `.\modulo06\ArquivoAuesente.py`

```python
#Tratamento de arquivo ausente: Escreva uma função ler_arquivo(caminho) que tenta ler e retornar o conteúdo de um arquivo, 
# mas captura FileNotFoundError e retorna uma mensagem amigável em vez de deixar o programa quebrar. Teste com um arquivo que existe e outro que não existe.
import json

def ler_arquivo(caminho):
    try:
        with open(caminho, "r") as arquivo:
            return arquivo.read()
    except FileNotFoundError:
        return f"arquivo não encontrado"

print(ler_arquivo(caminho="nomes.txt"))
print(ler_arquivo(caminho="teste.txt"))
```

---

## Ficheiro: `.\modulo06\debug01.py`

```python
#"quando eu abro o sistema pela primeira vez, sem nenhuma tarefa salva ainda, ele quebra com um erro."
import json

def carregar_tarefas():
    try:
        with open("tarefas.json", "r") as arquivo:
            dados = json.load(arquivo)
            return dados
    except FileNotFoundError:
        with open ("tarefas.json", "w") as arquivo:
            json.dump([],arquivo)
        return []


def adicionar_tarefa(descricao):
    tarefas = carregar_tarefas()
    tarefas.append(descricao)
    try:
        with open("tarefas.json", "w") as arquivo:
            json.dump(tarefas, arquivo)
    except ValueError:
        return f"ocorreu um erro"

adicionar_tarefa("Estudar Python")



#"erro" identificados, os arquivos estavão sendo abertos mais não estavam sendo fechados
# outra coisa é que ele estava tentando adicionar um em um arquivo que não existia ou não criava antes, 
#alterações, adicionei o with open para que p arquivo seja fechado automaticamente, adicionei algumas execções de erro também para caso o arquivo não exista ele seja criado e retorne uma lista vazia inicalmente assim o sistema não quebra e salva a solicitação do usuario
```

---

## Ficheiro: `.\modulo06\EscritaELeitura.py`

```python
#Escrita e leitura básica: Crie um programa que peça 5 nomes ao usuário e salve cada um em uma linha de um arquivo nomes.txt. Depois, leia o arquivo e imprima todos os nomes, numerados (1. Nome, 2. Nome, etc.).
import json

def salvar_nomes(lista_nomes, caminho="nomes.txt"):
    with open (caminho, "w") as arquivo:
        for nome in lista_nomes:
            arquivo.write(nome + "\n")

def carregar_nomes(caminho="nomes.txt"):
    try:
        with open(caminho, "r") as arquivo:
            return [linha.strip() for linha in arquivo]
    except FileNotFoundError:
        return []
                
    except FileNotFoundError:
        return []

def solicita_nomes():
    lista_nomes = []
    for i in range(5):
        nome = input("insira um nome:")
        lista_nomes.append(nome)
    return lista_nomes

lista = solicita_nomes()
salvar_nomes(lista)
nomes_carregados = carregar_nomes()
for posicao, nome in enumerate(nomes_carregados, start=1):
    print(f"{posicao}. {nome}")
```

---

## Ficheiro: `.\modulo06\Lendoson.py`

```python
#Lendo JSON de volta: Carregue o usuario.json do exercício anterior, imprima os dados, e altere um dos valores (ex: a idade), salvando de volta no mesmo arquivo.
import json

def carregar_usuario(caminho="usuario.json"):
    with open (caminho,"r") as arquivo:
        usuario = json.load(arquivo)
    return usuario

def alterar_usuario(usuario, caminho="usuario.json"):
    with open (caminho, "w") as arquivo:
        usuario["idade"] = 26
        json.dump(usuario, arquivo, indent=4)
    


usuario =carregar_usuario()
print(usuario)
"""
usuario["idade"] = 26
print(usuario)"""

alterar_usuario(usuario)

```

---

## Ficheiro: `.\modulo06\ListaObj.py`

```python
#Lista de objetos em JSON: Reaproveitando a classe Produto do Módulo 4, crie 3 produtos, converta cada um para dicionário 
# (dica: você pode usar produto.__dict__ para converter um objeto em dicionário automaticamente, ou escrever um método próprio) e salve a lista inteira como produtos.json.
import sys
import os

caminho_a1 = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(caminho_a1)
from blocoD.exercicio4.Produto import Produto
import json

class arquivoJson():

    @staticmethod
    def convertendo_produto(lista_produto):
        return [produto.__dict__ for produto in lista_produto]

    @staticmethod
    def salvando_produto(produtos, caminho="produtos.json"):
        with open (caminho, "w") as arquivo:
            json.dump(produtos, arquivo, indent=4)


produto1 = Produto("mouse", 23.99, 20)
produto2 = Produto("teclado", 35.00, 10)
produto3 = Produto("monitor", 800.00, 30)
lista_produtos = [produto1,produto2,produto3]
produto_dicionario1 = arquivoJson.convertendo_produto(lista_produtos)
arquivoJson.salvando_produto(produto_dicionario1)
```

---

## Ficheiro: `.\modulo06\ListaTarefas.py`

```python
#CRUD simples em arquivo (desafio): Crie um pequeno sistema de "lista de tarefas" que persiste em tarefas.json. 
# Funções: adicionar_tarefa(descricao), listar_tarefas(), remover_tarefa(indice), salvar() e carregar(). Cada operação deve carregar o estado atual do arquivo,
#  aplicar a mudança, e salvar de volta — simulando (de forma simplificada) como um sistema real mantém dados entre execuções.
import json
import unittest
from unittest.mock import patch, mock_open
class Tarefas:

    def __init__(self):
        self.lista_tarefas = []
        self.caminho = "lista_tarefas.json"

    def adicionar_tarefa(self, descricao_tarefa):
        try:
            with open (self.caminho,"r") as arquivo:
                self.lista_tarefas = json.load(arquivo)
        except FileNotFoundError:
            self.lista_tarefas =[]

        self.lista_tarefas.append(descricao_tarefa)
        self.salvar_tarefas()

    def listar_tarefas(self):
        try:
            with open (self.caminho, "r") as arquivo:
                lista_tarefas = json.load(arquivo)
                return lista_tarefas
        except (FileNotFoundError, FileExistsError):
            self.lista_tarefas = []
            return self.lista_tarefas

    def remover_tarefa(self, descricao):
        try:
            with open (self.caminho, "r")as arquivo:
                self.lista_tarefas = json.load(arquivo)
                self.lista_tarefas.remove(descricao)
        except ValueError:
            return f"item não encontrado"
        except FileNotFoundError:
            return f"arquivo não encontrado"

    def salvar_tarefas(self):
        with open (self.caminho, "w") as arquivo:
            json.dump(self.lista_tarefas, arquivo, indent=4)

    def carregar_tarefas(self):
        try:
            with open (self.caminho, "r") as arquivo:
                lista = json.load(arquivo)
            return lista
        except ValueError:
            return f"lista está vazia"
        
class testeLista (unittest.TestCase):
    @patch("builtins.open", new_callable=mock_open, read_data='["Estudar Python"]')
    def teste_adicionar_tarefa(self, mock_arquivo):
        tarefas = Tarefas()
        tarefas.adicionar_tarefa("Fazer exercícios de POO")
        self.assertIn("Estudar Python", tarefas.lista_tarefas)
        self.assertIn("Fazer exercícios de POO", tarefas.lista_tarefas)
        self.assertEqual(len(tarefas.lista_tarefas), 2)


    @patch("builtins.open", new_callable=mock_open, read_data='["Estudar Python"]')
    def teste_listar_taefas(self, mock_arquivo):
        tarefas = Tarefas()
        resultado = tarefas.listar_tarefas()
        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0], "Estudar Python")

    @patch("builtins.open", new_callable=mock_open, read_data='["Estudar Python"]')
    @patch.object(Tarefas, 'salvar_tarefas') # Simula o salvamento para isolar o teste
    def teste_remover_tarefas(self, mock_salvar, mock_arquivo):
        tarefas = Tarefas()
        tarefas.remover_tarefa("Estudar Python")
        self.assertEqual(len(tarefas.lista_tarefas), 0)
        self.assertNotIn("Estudar Python", tarefas.lista_tarefas)   


"""tarefas = Tarefas()
tarefas.adicionar_tarefa("arrumar a cama")
tarefas.salvar_tarefas()
print(tarefas.listar_tarefas())
tarefas.remover_tarefa("arrumar a cama")
tarefas.salvar_tarefas()
print(tarefas.listar_tarefas())
print(tarefas.carregar_tarefas())
"""
```

---

## Ficheiro: `.\modulo06\SalvarDicionario.py`

```python
#Salvando um dicionário como JSON: Crie um dicionário representando um usuário (nome, idade, email) 
# e salve como usuario.json usando json.dump com indent=4. Abra o arquivo gerado num editor de texto pra conferir a formatação.

import json

usuario = {
    "nome": "Allan",
    "idade": 25,
    "email": "allanEmail@allan.com"
}

def salvar_usuario(dic_usuario, caminho="usuario.json"):
    with open (caminho, "w") as arquivo:
        json.dump(dic_usuario, arquivo, indent=4)


salvar_usuario(usuario)
```

---

## Ficheiro: `.\modulo06\teste.py`

```python
nome = "hobbi"
lista = ["leitura", "natação", "cinema"]
pessoa = {
    "nome": "Ana",
    "idade": 28
}

# 1. Adicionando uma NOVA chave com uma NOVA lista
pessoa[nome] = lista

print(pessoa)
```

---

## Ficheiro: `.\modulo06\prova\linhas.py`

```python
#Escreva uma função contar_linhas(caminho) que lê um arquivo de texto e retorna quantas linhas ele tem, 
# tratando o caso de arquivo inexistente com uma exceção personalizada ArquivoNaoEncontradoError (reaproveitando o que você aprendeu no Módulo 5).

import json

class TratamentoDeErroArquivo(Exception):
    pass

class leitura:

    def __init__(self):
        self.caminho = "texto.txt"

    def contar_linhas(self):
        try:
            with open(self.caminho, "r") as arquivo:
                contador = 0
                for linha  in arquivo:
                    contador += 1

            return contador
        except FileNotFoundError:
            raise TratamentoDeErroArquivo (f"Arquivo {self.caminho} não encontrado")

ler = leitura()
try:
    print(ler.contar_linhas())
except TratamentoDeErroArquivo as erro:
    print(erro)
```

---

## Ficheiro: `.\modulo06\prova\NotasAulas.py`

```python
#Escreva um pequeno sistema de "notas de aula" que salva e carrega de um arquivo notas.json: uma função adicionar_nota(materia, nota) que guarda a nota associada à matéria 
# (uma matéria pode ter várias notas, use uma lista como valor), e uma função media_por_materia(materia) que retorna a média das notas daquela matéria. 
# Trate o caso do arquivo não existir ainda (comece com um dicionário vazio).

import json
class Erro(Exception):
    pass
class Nota:

    def __init__(self):
        self.dicionario = {}
        self.caminho = "notas.json"


    def arquivo_notas(self):
        try:
            with open (self.caminho,"r") as arquivo:
                self.dicionario = json.load(arquivo)
                return self.dicionario
        except FileNotFoundError:
            with open (self.caminho,"w") as arquivo:
                json.dump(self.dicionario, arquivo, indent=4)
                return self.dicionario

    def adicionar_nota(self, materia,notas):
        self.dicionario = self.arquivo_notas()
        if materia in self.dicionario:
            lista_notas = self.dicionario[materia]
            lista_notas.extend(notas)
            self.dicionario[materia] = lista_notas
        else:
            self.dicionario[materia] = list(notas)

        self.salvar_notas()

    def media_por_materia(self, materia):
        self.dicionario = self.arquivo_notas()
        print(self.dicionario)
        if materia not in self.dicionario:
            raise ValueError(f"Nenhuma nota registrada para a matéria {materia}")
        lista_notas = self.dicionario[materia]
        return sum(lista_notas) / len(lista_notas)
    
    def salvar_notas(self):
        try:
            with open(self.caminho, "w") as arquivo:
                json.dump(self.dicionario, arquivo, indent=4)
        except ValueError:
            self.dicionario = {}
            return self.dicionario

        

nota = Nota()

nota.adicionar_nota("matematica", [3, 4, 5])   

try:
    print(nota.media_por_materia("matematica"))  
except ValueError as erro:
    print(erro)

try:
    print(nota.media_por_materia("ingles"))         
except ValueError as erro:
    print(erro)
```

---

## Ficheiro: `.\modulo07\b1.py`

```python
#Lista de compras: Crie uma lista vazia. Em loop, peça itens ao usuário até ele digitar "sair". Ao final, imprima a lista completa e quantos itens foram adicionados (len()).


lista = []

def adicionar_lista():
    while True :
        novo_item = input("digite para adicionar um novo item ou digite sair para encerrar ")
        if novo_item != "sair":
            lista.append(novo_item)
        else:
            print(F"Lista: {lista} \n Foram adicionados {len(lista)} itens")
            break


adicionar_lista()
```

---

## Ficheiro: `.\modulo07\b2.py`

```python
#Remover duplicados mantendo a lógica: Dada numeros = [1, 3, 3, 5, 5, 5, 7], 
#use um set para descobrir quantos valores únicos existem, sem usar len(set(numeros)) diretamente — primeiro converta, guarde numa variável, depois calcule o tamanho.


numeros = [1, 3, 3, 5, 5, 5, 7]

unico = set(numeros)
valores_unicos = 0
for i in unico:
    valores_unicos+= 1

print(f"existem {valores_unicos} na lista")
```

---

## Ficheiro: `.\modulo07\b3.py`

```python
#self.agenda de contatos (dicionário): Crie um dicionário vazio self.agenda = {}. 
# Faça um menu com opções: adicionar contato (nome: telefone), buscar contato por nome (use .get() com valor padrão "não encontrado"), listar todos os contatos, sair.


class dicionario:

    def __init__(self):
        self.agenda = {}

    def adicionar_contato(self):
        nome = input("nome do contato: ")
        telefone = input("numero do contato")
        self.agenda[nome] = telefone

    def buscar_contato(self):
        nome = input("buscar contato: ")
        print(self.agenda.get(nome,"contato não encontrato"))

    def lista_contatos(self):
        for chave, valor in self.agenda.items():
            print(f"{chave}: {valor}")

    def menu(self):
        while True:
            opcao = input(" 1- adicione um contato \n 2-buscar contato \n 3-Listar todos os contatos \n 4-Sair\n")
            if opcao == "1":
                self.adicionar_contato()
            elif opcao == "2":
                self.buscar_contato()
            elif opcao == "3":
                self.lista_contatos()
            elif opcao == "4":
                print("processo encerrado...")
                break
            else:
                print("opção invalida. necessário informar um numero valido!!")

```

---

## Ficheiro: `.\modulo08\agregacao.py`

```python
#Agregação: Usando a tabela de alunos, escreva consultas com COUNT, AVG (média de idade) e GROUP BY curso (quantos alunos por curso).

import sqlite3

conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()

cursor.execute("select count(*) from alunos")
resultado = cursor.fetchall()
print(resultado)


cursor.execute("select avg(idade) from alunos")
resultado = cursor.fetchall()
print(resultado)


cursor.execute("select curso, count(*) from alunos group by curso")
resultado = cursor.fetchall()
print(resultado)
```

---

## Ficheiro: `.\modulo08\attEremove.py`

```python
#Atualizando e removendo: Atualize o curso de um aluno específico (usando WHERE pelo id, nunca por outro critério que possa ter ambiguidade). Remova um aluno específico. Confirme com um SELECT * antes e depois de cada operação.

import sqlite3

conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()

cursor.execute("UPDATE alunos SET curso = 'Mestrado Artes Marciais' WHERE id = 4 ")
conexao.commit()

cursor.execute("select * from alunos")
resultados = cursor.fetchall()
for linha in resultados:
    print(linha)


cursor.execute("delete from alunos where id = 1")
conexao.commit()

cursor.execute("select * from alunos")
resultados = cursor.fetchall()
for linha in resultados:
    print(linha)

```

---

## Ficheiro: `.\modulo08\Consultas.py`

```python
#Consultas com filtro: Escreva consultas SELECT para: todos os alunos de um curso específico; alunos com idade maior que 20; os 3 alunos mais novos (ORDER BY + LIMIT).

import sqlite3

conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()


cursor.execute("SELECT * FROM alunos WHERE curso = 'ADS' ")
resultados = cursor.fetchall()
for linhas in resultados:
    print(linhas)

print("-"*10)

cursor.execute("SELECT * FROM alunos WHERE idade > 20")
resultados = cursor.fetchall()
for linha in resultados:
    print(linha)
print("-"*10)

cursor.execute("SELECT * FROM alunos ORDER BY idade LIMIT 3")
resultados = cursor.fetchall()
for linha in resultados:
    print(linha)

cursor.close()
```

---

## Ficheiro: `.\modulo08\Criandobanco.py`

```python
import sqlite3

#Criando e populando uma tabela: Crie uma tabela alunos com id, nome, idade e curso. Insira pelo menos 5 alunos diferentes usando INSERT, com placeholders (nunca com f-string direta).

conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS alunos (
        id INTEGER  PRIMARY KEY,
        nome VARCHAR(25) NOT NULL,
        idade INT NOT NULL,
        curso VARCHAR(25) NOT NULL
    )
""")

cursor.execute(" INSERT INTO alunos(nome,idade,curso) VALUES (?,?,?)", ("Allan", 25,"ADS"))
cursor.execute(" INSERT INTO alunos(nome,idade,curso) VALUES (?,?,?)", ("Sanji", 23,"culinaria"))
cursor.execute(" INSERT INTO alunos(nome,idade,curso) VALUES (?,?,?)", ("Ging", 33,"arqueologo"))
cursor.execute(" INSERT INTO alunos(nome,idade,curso) VALUES (?,?,?)", ("Goku", 35,"Educação fisica"))
cursor.execute(" INSERT INTO alunos(nome,idade,curso) VALUES (?,?,?)", ("Gohan", 25,"Ciencias"))
conexao.commit()


cursor.execute("SELECT * FROM alunos")
resultado = cursor.fetchall()
for linhas in resultado:
    print(linhas)



cursor.close()

```

---

## Ficheiro: `.\modulo08\herdado.py`

```python
#Contexto: você recebeu esta função de um sistema de login em produção, junto com um alerta de segurança informal de um colega: "acho que tem algo errado aqui, mas não sei exatamente o quê — dá uma olhada?"


import sqlite3

def autenticar_usuario(email, senha):
    conexao = sqlite3.connect("usuarios.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM usuarios WHERE email = ? AND senha = ?", (email,senha))
    resultado = cursor.fetchone()
    conexao.close()
    if resultado:
        return True
    return False
```

---

## Ficheiro: `.\modulo08\Join.py`

```python
#Duas tabelas relacionadas: Crie uma tabela matriculas com id, aluno_id (chave estrangeira referenciando alunos), e disciplina. Insira algumas matrículas. Escreva um JOIN que mostre o nome do aluno junto com a disciplina em que está matriculado.

import sqlite3

conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()
cursor.execute("PRAGMA foreign_keys = ON")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS matriculas(
        id INTEGER PRIMARY KEY,
        id_aluno INTEGER,
        disciplina VARCHAR(25),
        FOREIGN KEY (id_aluno) REFERENCES alunos(id)
    )
""")

cursor.execute("INSERT INTO matriculas (id_aluno, disciplina) VALUES (1, 'Lógica de Programação')")
cursor.execute("INSERT INTO matriculas (id_aluno, disciplina) VALUES (1, 'Banco de Dados')")
cursor.execute("INSERT INTO matriculas (id_aluno, disciplina) VALUES (2, 'culinaria estrangeira')")
cursor.execute("INSERT INTO matriculas (id_aluno, disciplina) VALUES (3, 'historia I')")
conexao.commit()


cursor.execute("select m.disciplina, a.nome from matriculas m join alunos a ON m.id_aluno = a.id ")
resultado= cursor.fetchall()
print(resultado)
```

---

## Ficheiro: `.\modulo08\desafio\bd.py`

```python
#Integração com Python (desafio): Escreva um pequeno sistema em Python (usando sqlite3) que simula um cadastro de clientes: funções adicionar_cliente(nome, email), 
# buscar_cliente_por_email(email), listar_clientes(), todas interagindo com o banco através de SQL parametrizado (sempre usando ?, nunca f-string).

import sqlite3



class banco_dados:

    def __init__(self):
        self.conexao = sqlite3.connect("cadastro_clientes.db")
        self.cursor = self.conexao.cursor()
        self.criando_banco()

    def criando_banco(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS cadastros (
            id integer primary key,
            nome varchar(25) not null,
            email varchar(45) not null
            )        
        """)
        self.conexao.commit()

    def insere_dados(self,nome, email):
        self.cursor.execute("INSERT INTO cadastros(nome,email) VALUES(?,?)", (nome, email))
        self.conexao.commit()

    def consultar_cadastro(self, email):
        self.cursor.execute("SELECT nome,email FROM cadastros WHERE email = ?", (email,))
        resultado = self.cursor.fetchone()
        return resultado
        

    def listar_clientes(self):
        self.cursor.execute("SELECT id, nome, email FROM cadastros")
        return self.cursor.fetchall()
        
        



```

---

## Ficheiro: `.\modulo08\desafio\Cadastro.py`

```python
#Integração com Python (desafio): Escreva um pequeno sistema em Python (usando sqlite3) que simula um cadastro de clientes: funções adicionar_cliente(nome, email), 
# buscar_cliente_por_email(email), listar_clientes(), todas interagindo com o banco através de SQL parametrizado (sempre usando ?, nunca f-string).

from bd import banco_dados

class Cadastro:

    def __init__(self, nome, email):
        self.nome = nome
        self.email = email
        self._banco = banco_dados()


    def adicionar_cliente(self):
        self._banco.insere_dados(self.nome, self.email)

    def buscar_cliente(self):
        return self._banco.consultar_cadastro(self.email)

    def listar_clientes(self):
        return self._banco.listar_clientes()


"""cliente2 = Cadastro("allan", "allan@allan")
cliente2.adicionar_cliente()"""



banco = banco_dados()
todos_clientes = banco.listar_clientes()
for cliente in todos_clientes:
    print(cliente)


```

---

## Ficheiro: `.\modulo08\prova\bd.py`

```python
#Crie duas tabelas relacionadas, autores (id, nome) e livros (id, titulo, autor_id). Insira 3 autores e pelo menos 5 livros distribuídos entre eles. Escreva um JOIN que liste todos os livros com o nome do autor correspondente.

import sqlite3

class banco_dados:

    def __init__(self):
        self.conexao = sqlite3.connect("biblioteca.db")
        self.cursor = self.conexao.cursor()
        self.cursor.execute("PRAGMA foreign_keys = ON")

        self.cria_tabela_autores()
        self.cria_tabela_livros()
        

    def cria_tabela_autores(self):
        self.cursor.execute(""" CREATE TABLE IF NOT EXISTS autores(
                id INTEGER PRIMARY KEY,
                nome VARCHAR(25)
                ) 
            """)

    def cria_tabela_livros(self):
        self.cursor.execute(""" CREATE TABLE IF NOT EXISTS livros(
            id INTEGER PRIMARY KEY,
            titulo VACHAR(45),
            autor_id INTEGER,
            FOREIGN KEY (autor_id) REFERENCES autores (id)
            )""")


    def inserir_dados(self):
        
        autores = [
            ('Machado de Assis',),
            ('J.K. Rowling',),
            ('J.R.R. Tolkien',)
        ]
        self.cursor.executemany("INSERT INTO autores (nome) VALUES (?)", autores)


        livros = [
            ('Dom Casmurro', 1),
            ('Memórias Póstumas de Brás Cubas', 1),
            ('Harry Potter e a Pedra Filosofal', 2),
            ('O Senhor dos Anéis: A Sociedade do Anel', 3),
            ('O Hobbit', 3)
        ]
        self.cursor.executemany("INSERT INTO livros (titulo, autor_id) VALUES (?, ?)", livros)
        
        self.conexao.commit()

    def lista_livros_autor(self):
        self.cursor.execute("SELECT a.nome, l.titulo from autores a join livros l ON a.id = l.autor_id")
        return self.cursor.fetchall()

#Usando a mesma estrutura, escreva uma consulta com GROUP BY que mostre quantos livros cada autor tem.

    def livros_autor(self):
        self.cursor.execute("SELECT a.nome, COUNT(*) FROM livros l join autores a ON l.autor_id = a.id  GROUP BY l.autor_id ")
        return self.cursor.fetchall()


#Escreva uma função Python buscar_livros_por_autor(nome_autor) que recebe o nome de um autor e retorna todos os livros dele, usando SQL parametrizado (nunca f-string direta na query).

    def buscar_livros_por_autor(self, autor):
        self.cursor.execute("SELECT l.titulo FROM livros l JOIN autores a ON l.autor_id = a.id WHERE a.nome = ?", (autor,))
        return self.cursor.fetchall()


banco = banco_dados()

#dados já inseridos
#banco.inserir_dados()

#print(banco.lista_livros_autor())
#print(banco.livros_autor())
print(banco.buscar_livros_por_autor("J.R.R. Tolkien"))


```

---

## Ficheiro: `.\modulo09\01.py`

```python
#Primeira API própria: Crie uma API Flask simples com um endpoint GET /saudacao/<nome> que retorna {"mensagem": f"Olá, {nome}!"}. Rode o servidor e teste acessando pelo navegador.

from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/saudacao/<string:nome>", methods=["GET"])
def saudacao(nome):
    return jsonify({"mensagem": f"Olá, {nome}"})



if __name__ == "__main__":
    app.run(debug=True)
```

---

## Ficheiro: `.\modulo09\02.py`

```python
#Tratando erro de requisição: Tente fazer um GET numa URL que não existe (ex: https://jsonplaceholder.typicode.com/isso-nao-existe) 
# e trate o caso usando try/except/raise_for_status(), mostrando uma mensagem amigável em vez de deixar o programa quebrar.

import requests


try:
    resposta = requests.get("https://jsonplaceholder.typicode.com/isso-nao-existe", timeout=5)
    resposta.raise_for_status()
    dados = resposta.json()
except requests.exceptions.Timeout:
    print("API demorou a responder")
except requests.exceptions.ConnectionError:
    print("não foi possivel conectar a API")
except requests.exceptions.HTTPError as erro:
    print(f" API retornou um erro: {erro}")
```

---

## Ficheiro: `.\modulo09\03.py`

```python
#Primeiro consumo de API: Use requests para fazer um GET na API pública gratuita https://jsonplaceholder.typicode.com/users (não exige nenhuma chave de acesso). Imprima o nome e o e-mail de cada usuário retornado.

import requests

resposta = requests.get("https://jsonplaceholder.typicode.com/users")

print(resposta.status_code)
dados = resposta.json()

for user in dados:
    print(user["name"], user["email"])
```

---

## Ficheiro: `.\modulo09\04.py`

```python
#CRUD completo com Flask: Crie uma API para gerenciar uma lista de tarefas (pode reaproveitar a lógica do Módulo 6), 
# com endpoints: GET /tarefas (lista todas), POST /tarefas (cria uma nova), DELETE /tarefas/<id> (remove uma). Pode usar uma lista em memória por enquanto (sem banco).
import sys
import os
from flask import Flask, jsonify, request
caminho_pai = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(caminho_pai)
from blocoF.ListaTarefas import Tarefas
import sqlite3
app = Flask(__name__)


class API:

    def __init__(self):
        self.tarefas = Tarefas()
        
    def listar_tarefas_banco(self):
        conexao = sqlite3.connect("banco_tarefas.db")
        cursor = conexao.cursor()
        
        
        cursor.execute("SELECT * FROM tarefas")
        resultado = cursor.fetchall()
        conexao.close()
        return resultado

    def adicionar_tarefas_banco(self,tarefa):
        conexao = sqlite3.connect("banco_tarefas.db")
        cursor = conexao.cursor()
        cursor.execute("INSERT INTO tarefas (descricao) VALUES (?)", (tarefa,))
        conexao.commit()
        conexao.close()


gerenciadoAPI = API()

@app.route("/tarefas", methods=["GET"])
def lista_tarefas():
    #utilizava o arquivo de tarefas para acessa e salvar em json, aqui bastaria devolver
    #tarefas = gerenciadoAPI.tarefas.listar_tarefas()
    lista_tarefas_do_banco = gerenciadoAPI.listar_tarefas_banco()
    return jsonify(lista_tarefas_do_banco)

@app.route("/inserir_tarefa", methods=["POST"])
def inserir_tarefa():
    nova_tarefa = request.get_json()
    #gerenciadoAPI.tarefas.adicionar_tarefa(nova_tarefa)
    gerenciadoAPI.adicionar_tarefas_banco(nova_tarefa)
    return jsonify({"mensagem": "Tarefa inserida com sucesso!"}), 201
    


if __name__ == "__main__":
    app.run(debug=True)
```

---

## Ficheiro: `.\modulo09\05.py`

```python
#Com a API do exercício 4 rodando, escreva um script Python separado que usa requests para: 
#listar as tarefas, criar uma nova, e listar de novo para confirmar que apareceu. Isso simula exatamente como um frontend (ou outro sistema) consumiria seu backend.
import requests

class COnsumindoAPI:
    url_listar = requests.get("http://127.0.0.1:5000/tarefas")
    url_adicionar_tarefa = "http://127.0.0.1:5000/inserir_tarefa"

    def listar_tarefas(url_listar):
        if url_listar.status_code == 200:

            resposta = url_listar.json()
            print(resposta)
        else:
            print("erro ao tentar listar as tarefas")


    def adicionar_tarefas(url_adicionar_tarefa):
        nova_tarefa = "tcc"
        url_adicionar_tarefa = requests.post(url_adicionar_tarefa, json=nova_tarefa)

    #adicionar_tarefas(url_adicionar_tarefa)
    listar_tarefas(url_listar)
```

---

## Ficheiro: `.\modulo09\criando.py`

```python
import sqlite3

conexao = sqlite3.connect("banco_tarefas.db")
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS tarefas(
    id INTEGER PRIMARY KEY,
    descricao VARCHAR(45)    )""")

tarefa = "teste"
cursor.execute("INSERT INTO tarefas (descricao) VALUES (?)", (tarefa,))
conexao.commit()

cursor.execute("SELECT * FROM  tarefas")
resultado = cursor.fetchall()
print(resultado)

```

---

## Ficheiro: `.\modulo09\o7.py`

```python
from flask import Flask, jsonify, request

app = Flask(__name__)
tarefas = []

@app.route("/tarefas", methods=["POST"])
def criar_tarefa():
    dados = request.get_json()
    dados.raise_for_status()
    try:
        nova_tarefa = {
            "id": len(tarefas) + 1,
            "descricao": dados,
            "concluida": False
        }
        tarefas.append(nova_tarefa)
    except :
        print("dados faltantes")

        
    return jsonify(nova_tarefa), 201
```

---

## Ficheiro: `.\modulo09\exercicios_extras\1-2.py`

```python
#GET numa lista, filtrando com o que você já sabe: Faça um GET em /posts (retorna 100 posts). Sem usar nada novo deste módulo, use um for normal para contar quantos posts têm userId igual a 1.
import requests
resposta_url = requests.get("https://jsonplaceholder.typicode.com/posts")
dados = resposta_url.json()

total = 0
for posts in dados:
    if posts["userId"] == 1:
        total += 1
print(total)
```

---

## Ficheiro: `.\modulo09\exercicios_extras\1-3.py`

```python
#POST simples: Envie um novo post para /posts, com {"title": "meu post", "body": "conteudo", "userId": 1}. Imprima o status_code e o corpo da resposta. 
# (Essa API de teste não salva de verdade, mas simula a resposta como se tivesse salvo, geralmente devolvendo id: 101.)

import requests
url = "https://jsonplaceholder.typicode.com/posts"

novo_post = {
    "userId": 1,
    "title": "meu post",
    "body":"conteudo",
}

resposta = requests.post(url, json=novo_post)
print(resposta.status_code)
print(resposta.json())
```

---

## Ficheiro: `.\modulo09\exercicios_extras\1-4.py`

```python
#Tratando as duas categorias de erro separadamente: Escreva uma função buscar_usuario(id_usuario) que faz GET em /users/{id_usuario}, usando raise_for_status(). 
# Capture separadamente: Timeout, ConnectionError, e HTTPError, com uma mensagem diferente para cada. Teste com um id_usuario que não existe (ex: 9999) para forçar o HTTPError.

import requests

def buscar_usuario(id_usuario):
    try:
        resposta = requests.get(f"https://jsonplaceholder.typicode.com/users/{id_usuario}", timeout=5)
        resposta.raise_for_status()
        dados = resposta.json()
        return dados
    except requests.exceptions.HTTPError as erro:
       #poderia vim uma mensagem personalizada aqui mas como meio de boa pratico estou retornando o erro como
       #print(f"erro ao capturar os dados, {erro}") os outro sqguem o mesmo formato
       return erro
    except requests.exceptions.ConnectionError as erro:
         return erro
    except requests.exceptions.Timeout as erro:
        return erro

    
print(buscar_usuario(999))
```

---

## Ficheiro: `.\modulo09\exercicios_extras\1-5.py`

```python
#Função reutilizável (sem classe, sem Flask): Escreva uma função listar_todos_os_comentarios_de_um_post(post_id) que faz GET em /posts/{post_id}/comments e retorna (com return, não print) só uma lista com os e-mails de quem comentou. 
# Chame a função para 2 posts diferentes e imprima o resultado de cada chamada separadamente, fora da função.
import requests

def listar_todos_os_comentarios_de_um_post(post_id):
    requisicao = requests.get(f"https://jsonplaceholder.typicode.com/posts/{post_id}/comments")
    dados = requisicao.json()
    lista_email = []
    for comentario in dados:
        lista_email.append(comentario["email"])
    return lista_email
   
        

print(listar_todos_os_comentarios_de_um_post(1))
```

---

## Ficheiro: `.\modulo09\exercicios_extras\1_1.py`

```python
#GET simples, com verificação de status: Faça um GET em /users/3. Antes de acessar qualquer dado, confirme que status_code == 200. Imprima nome, e-mail e cidade (address["city"]) desse usuário
import requests

url = "https://jsonplaceholder.typicode.com/users/3"
resultado = requests.get(url)

if resultado.status_code == 200:
    dados =resultado.json()
    print(dados["name"], dados["email"], dados["address"]["city"])
else:
    print("não foi possível conectar")


```

---

## Ficheiro: `.\modulo09\exercicios_extras\2-1.py`

```python
#Rota simples com parâmetro de URL: Crie GET /dobro/<int:numero>, retornando {"numero": numero, "resultado": numero * 2}.
from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/dobro/<int:numero>", methods=["GET"])
def calcula_dobro(numero):
    return jsonify({"numero": numero, "resultado": numero * 2})

#Rota com múltiplos parâmetros: Crie GET /soma/<int:a>/<int:b>, retornando {"resultado": a + b}. Teste acessando pelo navegador com números diferentes.
@app.route("/soma/<int:a>/<int:b>")
def soma(a,b):
    return jsonify({"resultado": a+b})

if __name__ == "__main__":
    app.run(debug=True)
```

---

## Ficheiro: `.\modulo09\exercicios_extras\2-2.py`

```python
#Rota com múltiplos parâmetros: Crie GET /soma/<int:a>/<int:b>, retornando {"resultado": a + b}. Teste acessando pelo navegador com números diferentes.

from flask import Flask, jsonify, request

app = Flask(__name__)

#Rota com múltiplos parâmetros: Crie GET /soma/<int:a>/<int:b>, retornando {"resultado": a + b}. Teste acessando pelo navegador com números diferentes.
@app.route("/soma/<int:a>/<int:b>")
def soma(a,b):
    return jsonify({"resultado": a+b})
```

---

## Ficheiro: `.\modulo09\exercicios_extras\2-3-1.py`

```python
import requests

url = "http://127.0.0.1:5000/cadastro"

cadastro = {
    "nome": "Allan",
    "idade": 23
}

resposta = requests.post(url, json=cadastro)
print("Teste Sucesso:", resposta.status_code, resposta)
```

---

## Ficheiro: `.\modulo09\exercicios_extras\2-3.py`

```python
#POST com validação: Crie POST /cadastro, esperando um corpo {"nome": "...", "idade": ...}. 
# Se faltar nome ou idade, responda 400 com uma mensagem clara. Se os dois vierem, responda 201 com os dados recebidos.

from flask import Flask,request,jsonify

app = Flask(__name__)
cadastro = []


@app.route("/cadastro", methods=["POST"])
def criando_cadastro():
    dados = request.get_json()
    if not dados or "idade" not in dados or "nome" not in dados:
        return jsonify({"erro":"dados faltantes ou não preenchidos"}),400
    
    cadastro.append(dados)
    return jsonify(dados),201




if __name__ == "__main__":
    app.run(debug=True)
```

---

## Ficheiro: `.\modulo09\exercicios_extras\2-4-1.py`

```python
import requests

url = "http://127.0.0.1:5000/recado"

def lista_de_recados():
    dados_url = requests.get(url)
    dados = dados_url.json()
    print(dados)

def criando_recado():
    recado = {"texto": "tomar banho"}
    resultado = requests.post(url, json=recado)
    print(resultado, resultado.status_code)

def remover_recado(indice):
    resultado = requests.delete(f"http://127.0.0.1:5000/recado/{indice}")
    print(resultado, resultado.status_code)

criando_recado()
lista_de_recados()
remover_recado(1)
lista_de_recados()
remover_recado(4)
```

---

## Ficheiro: `.\modulo09\exercicios_extras\2-4.py`

```python
#GET + POST na mesma URL, com lista em memória: Crie uma pequena lista de "recados" em memória. 
#GET /recados lista todos. POST /recados adiciona um novo (validando que veio o campo texto).

from flask import Flask,request,jsonify

app = Flask(__name__)

recado = [
    "buscar seu amor"
]

@app.route("/recado", methods=["GET"])
def listar_recados():
    return jsonify(recado)


@app.route("/recado", methods=["POST"])
def inserir_recado():
    dados = request.get_json()
    if not dados or "texto" not in dados:
        return jsonify({"erro:": "dado vazio"}), 400
    recado.append(dados)
    return jsonify(recado)

#DELETE com tratamento de índice inválido: No mesmo sistema de recados do exercício 4, adicione DELETE /recados/<int:indice>. 
# Se o índice não existir na lista, responda 404 com mensagem clara, em vez de deixar o programa quebrar com IndexError.

@app.route("/recado/<int:indice>", methods=["DELETE"])
def deleta_recado(indice):
    if indice < 0 or indice >= len(recado):
        return ({"erro": "indice não encontrado"}), 404
    recado.pop(indice)
    return jsonify({"mensagem": "Deletado com sucesso", "removido": recado}), 200


if __name__ == "__main__":
    app.run(debug=True)
```

---

## Ficheiro: `.\modulo09\prova\cliente.py`

```python
#Escreva um script cliente (usando requests) que testa a API do item anterior com pelo menos 3 chamadas diferentes: uma soma, uma subtração, e uma com operação inválida — imprimindo o resultado de cada uma.
import requests

url_status = "http://127.0.0.1:5000/status"
url_calculo = "http://127.0.0.1:5000/status/calculadora"

def verificar_status():
    status = requests.get(url_status)
    dado_status = status.json()
    print(dado_status, status.status_code)

def calcula_soma():
    requisicao = requests.post(url_calculo, json=({"a": 2, "b": 4, "operacao": "soma"}))
    print(requisicao.json(),requisicao.status_code)

def calcula_subtracao():
    requisicao = requests.post(url_calculo, json=({"a": 2, "b": 4, "operacao": "subtracao"}))
    print(requisicao.json())

def calcula_invalido():
    requisicao = requests.post(url_calculo, json=({"a": 2, "b": 4, "operacao": "multiplicacao"}))
    print(requisicao.json())

verificar_status()
calcula_soma()
calcula_subtracao()
calcula_invalido()
```

---

## Ficheiro: `.\modulo09\prova\servidor.py`

```python
#Crie uma API Flask com GET /status, retornando {"status": "online"}.
from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/status", methods=["GET"])
def status():
    return jsonify({"status": "online"})

#Crie POST /calculadora, esperando {"a": ..., "b": ..., "operacao": "soma"|"subtracao"}. Retorne o resultado, e 400 se operacao não for uma das duas opções válidas.

@app.route("/status/calculadora", methods=["POST"])
def calculadora():
    dados = request.get_json()
    if not dados or "a" not in dados or "b" not in dados or "operacao" not in dados:
         return jsonify({"erro": "operação invalida"}),400
    a = dados["a"]
    b = dados["b"]
    operacao = dados["operacao"]
    if operacao == "subtracao":
        return jsonify({"resultado": a-b})
    elif operacao == "soma":
        return jsonify({"resultado": a+b})
    else:
        return jsonify({"erro": "valores invalidos"}), 400
       

if __name__=="__main__":
    app.run(debug=True)
```

---

## Ficheiro: `.\projeto\API.py`

```python
from flask import Flask, jsonify, request
from Proposta import Proposta, StatusProposta
from Pacote import Pacote # Não esqueça de importar a classe Pacote

app = Flask(__name__)

@app.route("/proposta", methods=["GET"])
def listar_proposta():
    proposta = Proposta()
    lista_proposta = proposta.listar_propostas()
    return jsonify(lista_proposta)

@app.route("/inserir_proposta", methods=["POST"])
def inserir_proposta_rota():
    dados = request.get_json()
    
    
    if not all(k in dados for k in ("id_cliente", "id_pacote", "data")):
        return jsonify({"erro": "Os campos 'id_cliente', 'id_pacote' e 'data' são obrigatórios."}), 400

    proposta = Proposta()
    try:
        proposta.criar_proposta(dados)
        return jsonify({"mensagem": "criada com sucesso!"}), 201
    except ValueError as e:
        return jsonify({"erro": str(e)}), 400

@app.route("/mudar_status/<int:id_proposta>", methods=["PUT"])
def alterar_status(id_proposta):
    dados = request.get_json()
    novo_status = dados.get("status")
    if novo_status is None:
        return jsonify({"Erro": "numero do status é obrigatorio"}), 400

    proposta = Proposta()

    try:
        status_enum = StatusProposta(novo_status)
        proposta.alterar_status(status_enum, id_proposta)
        return jsonify({"mensagem": f"Status da proposta {id_proposta} sucesso!"}), 200
    except ValueError as erro:
        return jsonify({"erro": str(erro)}), 400


@app.route("/pacote", methods=["POST"])
def criar_pacote_rota():
    dados = request.get_json()

    if not all(k in dados for k in ("nome", "descricao", "preco_base")):
        return jsonify({"erro": "Os campos 'nome', 'descricao' e 'preco_base' são obrigatórios."}), 400
        
    pacote = Pacote(nome=dados["nome"], descricao=dados["descricao"], preco_base=dados["preco_base"])
    res = pacote.criar_pacote()
    
    if res:
        return jsonify({"mensagem": "Pacote criado com sucesso!"}), 201
    return jsonify({"erro": "Falha interna ao criar pacote."}), 500

@app.route("/pacote/<int:id_pacote>", methods=["PUT", "PATCH"])
def editar_pacote_rota(id_pacote):
    dados = request.get_json()
    
    
    pacote = Pacote(nome=None, descricao=None, preco_base=None)
    sucesso = pacote.editar_pacote(id_pacote, dados)
    
    if sucesso:
        return jsonify({"mensagem": f"Pacote {id_pacote} atualizado com sucesso!"}), 200
    return jsonify({"erro": "Falha ao atualizar pacote ou pacote não encontrado no sistema."}), 400


if __name__ == "__main__":
    app.run(debug=True)
```

---

## Ficheiro: `.\projeto\Cliente.py`

```python
class Cliente:

    def __init__ (self,nome,email,telefone):
        self.nome = nome
        self.email = email
        self.telefone = telefone
```

---

## Ficheiro: `.\projeto\DataBase.py`

```python
import sqlite3


class Database:

    def __init__(self):
        self.conexao = sqlite3.connect("database.db")
        self.cursor =self. conexao.cursor()
        self.cursor.execute("PRAGMA foreign_keys = ON")

        self.cursor.execute("""CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY,
        nome VARCHAR(45),
        email VARCHAR(45) UNIQUE,
        telefone VARCHAR(11)
        )"""
        )

        self.cursor.execute("""CREATE TABLE IF NOT EXISTS pacote (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome VARCHAR(25),
        descricao VARCHAR(45),
        preco_base REAL
        )""")

        self.cursor.execute("""CREATE TABLE IF NOT EXISTS proposta (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_cliente INTEGER,
        status INTEGER,
        data DATETIME,
        FOREIGN KEY (id_cliente) REFERENCES clientes (id)
        )""")

        self.cursor.execute("""CREATE TABLE IF NOT EXISTS proposta_pacote(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        proposta_conjunta INTEGER,
        id_proposta INTEGER,
        id_pacote INTEGER,
        FOREIGN KEY(id_proposta) REFERENCES proposta(id),
        FOREIGN KEY(id_pacote) REFERENCES pacote(id))""")

        self.conexao.commit()

    def consultar_valor_proposta_cliente(self,id_proposta):
        self.cursor.execute("SELECT pacote.preco_base FROM proposta_pacote INNER JOIN pacote ON proposta_pacote.id_pacote = pacote.id WHERE proposta_pacote.id_proposta = ?", (id_proposta,))
        res = self.cursor.fetchall()
        return res

    def salvar_status(self, novo_status, id_proposta):
        self.cursor.execute("UPDATE proposta SET status = ? WHERE id = ? ", (novo_status, id_proposta))
        
        if self.cursor.rowcount == 0:
            raise ValueError(f"Proposta {id_proposta} não encontrada ou já cancelada.")

        self.conexao.commit()
        return True

    def listar_propostas(self, id_proposta=None):
        if id_proposta is not None:
            self.cursor.execute("SELECT * FROM proposta WHERE id = ?",(id_proposta,))
            res = self.cursor.fetchall()
            return res
        else:
            self.cursor.execute("SELECT * FROM proposta")
            res = self.cursor.fetchall()
            return res

    def criar_proposta(self, id_cliente, id_pacote, status, data):
        try:
           
            self.cursor.execute(
                "INSERT INTO proposta (id_cliente, status, data) VALUES (?, ?, ?)",
                (id_cliente, status, data)
            )
            id_nova_proposta = self.cursor.lastrowid
            self.cursor.execute(
                "INSERT INTO proposta_pacote (id_proposta, id_pacote) VALUES (?, ?)", 
                (id_nova_proposta, id_pacote)
            )
            self.conexao.commit()
            return True
        except Exception:
            self.conexao.rollback()
            return False

    def criar_pacote(self,nome, descricao, preco_base):
        try:
            self.cursor.execute("INSERT INTO pacote (nome,descricao,preco_base) VALUES (?,?,?) ",(nome,descricao,preco_base))
            self.conexao.commit()
            return True
        except Exception:
            self.conexao.rollback()
            return False

    def editar_pacote(self, id_pacote, dados_novos):
        try:
            self.cursor.execute("SELECT nome, descricao, preco_base FROM pacote WHERE id = ?", (id_pacote,))
            pacote_atual = self.cursor.fetchone()
            
        
            if not pacote_atual:
                print(f"Pacote {id_pacote} não encontrado.")
                return False
                
            nome_atual, desc_atual, preco_atual = pacote_atual

           
            
            nome_final = dados_novos.get("nome", nome_atual)
            desc_final = dados_novos.get("descricao", desc_atual)
            preco_final = dados_novos.get("preco_base", preco_atual)


            self.cursor.execute("""UPDATE pacote SET nome = ?, descricao = ?, preco_base = ? WHERE id = ?""", (nome_final, desc_final, preco_final, id_pacote))
            self.conexao.commit()
            return True
            
        except Exception as e:
            self.conexao.rollback()
            print(f"Erro ao editar pacote parcial: {e}")
            return False
```

---

## Ficheiro: `.\projeto\Pacote.py`

```python
from DataBase import Database
class Pacote:

    def __init__(self,nome, descricao, preco_base):
        self.nome = nome
        self.descricao = descricao
        self.preco_base = preco_base
        self.db = Database()

    def criar_pacote(self):
        res = self.db.criar_pacote(self.nome, self.descricao, self.preco_base)
        return res

    def editar_pacote(self, id_pacote, dados_novos):
        res = self.db.editar_pacote(id_pacote, dados_novos)
        return res


```

---

## Ficheiro: `.\projeto\Proposta.py`

```python
from enum import Enum
from DataBase import Database

class StatusProposta(Enum):
    RASCUNHO = 0
    ENVIADO = 1
    CONFIRMADO = 2
    CANCELADO = 3


class Proposta:

    def __init__(self, status: StatusProposta = StatusProposta.RASCUNHO, data=None):
        self.status = status 
        self.data = data
        self.db = Database()
    
    def calcular_valor_total_proposta(self,id_proposta):
        lista_pacote = self.db.consultar_valor_proposta_cliente(id_proposta)
        total_proposta = sum(item[0] for item in lista_pacote)
        return total_proposta
    
    def alterar_status(self, novo_status, id_proposta):
            busca = self.db.listar_propostas(id_proposta)
            if not busca:
                raise ValueError(f"A proposta ID {id_proposta} não foi encontrada no banco.")
                
           
            status_atual = busca[0][2] 
            
            if status_atual == StatusProposta.CANCELADO.value:
                raise ValueError("Um evento cancelado não pode ter seu status alterado")
            else:
                self.status = novo_status
                
                res = self.db.salvar_status(self.status.value, id_proposta)
                return res
       
    def listar_propostas(self,id_proposta=None):
        return self.db.listar_propostas(id_proposta)
   
    def criar_proposta(self, dados):
        campos_obrigatorios = ["id_cliente", "id_pacote", "data"]
        for campo in campos_obrigatorios:
            if campo not in dados:
                raise ValueError(f"O campo '{campo}' é obrigatório para criar a proposta.")

        resultado = self.db.criar_proposta(
            dados["id_cliente"], 
            dados["id_pacote"],
            self.status.value, 
            dados["data"]
        )
        return resultado
```

---

## Ficheiro: `.\projeto\requisicao.py`

```python
import requests

class RequisicaoAPI:
    def __init__(self, url_base="http://127.0.0.1:5000"):
        self.url_base = url_base

    def listar_propostas(self):
        url_completa = f"{self.url_base}/proposta"
        
        try:
            resposta = requests.get(url_completa, timeout=5)
            
            if resposta.status_code == 200:
                dados = resposta.json()
                print(dados)
                return dados
            else:
                print(f"Erro ao tentar listar as propostas. Status: {resposta.status_code}")
                return None
                
        except requests.exceptions.RequestException as erro:
            print(f"Falha na conexão com o servidor: {erro}")
            return None

    def inserir_proposta(self):
        url_completa = f"{self.url_base}/inserir_proposta"
        nova_proposta = {
            "id_cliente": 1, 
            "id_pacote": 2,
            "data": "2026/10/11"
        }
        resposta = requests.post(url_completa, json=nova_proposta)
        print(f"Status: {resposta.status_code}")
        return resposta.json()

    def alterar_status(self, id_proposta, novo_status):
        url_completa = f"{self.url_base}/mudar_status/{id_proposta}"
        dados_atualizacao = {
            "status": novo_status
        }
        resposta = requests.put(url_completa, json=dados_atualizacao)
        if resposta.status_code == 200:
            print("Sucesso:", resposta.json())
        else:
            print(f"Falha (Status {resposta.status_code}):", resposta.json())

api = RequisicaoAPI()
api.listar_propostas()
```

---

## Ficheiro: `.\projeto\teste_proposta.py`

```python
import unittest
from unittest.mock import patch

from Proposta import Proposta, StatusProposta

class TestProposta(unittest.TestCase):
    
    @patch('Proposta.Database')
    def setUp(self, MockDatabase):
        self.mock_db = MockDatabase.return_value
        self.proposta = Proposta()

    def test_calcular_valor_total_proposta(self):
        self.mock_db.consultar_valor_proposta_cliente.return_value = [(100.50,), (250.00,), (49.50,)]
        total = self.proposta.calcular_valor_total_proposta(1)
        self.assertEqual(total, 400.00)
        self.mock_db.consultar_valor_proposta_cliente.assert_called_once_with(1)

    def test_alterar_status_com_sucesso(self):
     
        self.mock_db.listar_propostas.return_value = [(101, 1, StatusProposta.RASCUNHO.value, "2026-10-01")]
        self.mock_db.salvar_status.return_value = True
        
        resultado = self.proposta.alterar_status(StatusProposta.ENVIADO, 101)
        
        self.assertEqual(self.proposta.status, StatusProposta.ENVIADO)
        self.assertTrue(resultado)
      
        self.mock_db.salvar_status.assert_called_once_with(StatusProposta.ENVIADO.value, 101)

    def test_deve_levantar_erro_ao_alterar_status_cancelado(self):
        
        self.mock_db.listar_propostas.return_value = [(101, 1, StatusProposta.CANCELADO.value, "2026-10-01")]
        
        with self.assertRaises(ValueError) as context:
             self.proposta.alterar_status(StatusProposta.ENVIADO, 101)
             
       
        self.assertEqual(str(context.exception), "Um evento cancelado não pode ter seu status alterado")
        
       
        self.mock_db.salvar_status.assert_not_called()

if __name__ == '__main__':
    unittest.main()
```

---

## Ficheiro: `.\projeto\herdado\APIHerdada.py`

```python
from flask import Flask, jsonify, request
import sqlite3

app = Flask(__name__)

def conectar():
    conexao = sqlite3.connect("tarefas.db")
    return conexao

@app.route("/tarefas", methods=["GET"])
def listar():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM tarefas")
    dados = cursor.fetchall()
    lista = []
    for linha in dados:
        lista.append({"id": linha[0], "descricao": linha[1], "prioridade": linha[2]})
    return jsonify(lista)

@app.route("/tarefas", methods=["POST"])
def criar():
    dados = request.get_json()
    conexao = conectar()
    cursor = conexao.cursor()
    descricao = dados.get("descricao")
    prioridade = dados.get("prioridade", "normal")
    if not descricao:
        return jsonify({"Erro": "descrição não preenchida"}),400
    try:
        query = "INSERT INTO tarefas (descricao, prioridade) VALUES (?,?)",(descricao, prioridade)
        cursor.execute(query)
        conexao.commit()
        return jsonify(dados), 201
    except Exception as erro:
        return jsonify({f"Erro:": str(erro)}),400

@app.route("/tarefas/<id>", methods=["DELETE"])
def deletar(id):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("DELETE FROM tarefas WHERE id = ?", (id))
    conexao.commit()
    return jsonify({"mensagem": "Tarefa removida"})

@app.route("/tarefas/prioridade/<nivel>", methods=["GET"])
def filtrar_por_prioridade(nivel):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM tarefas WHERE prioridade =  ?", (nivel))
    dados = cursor.fetchall()
    lista = [{"id": l[0], "descricao": l[1], "prioridade": l[2]} for l in dados]
    return jsonify(lista)

if __name__ == "__main__":
    app.run(debug=True)
```

---

