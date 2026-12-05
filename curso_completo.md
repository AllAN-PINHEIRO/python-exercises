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

## Ficheiro: `.\01-fundamentos\classificador_imc.py`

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

## Ficheiro: `.\01-fundamentos\contador_regressivo.py`

```python
#Contador regressivo: Use while para contar de 10 até 1 e depois imprimir "Fogo!".

contador = 10
while contador >0 :
    print(contador)
    contador -= 1
print("fogo!")
```

---

## Ficheiro: `.\01-fundamentos\fizzbuzz.py`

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

## Ficheiro: `.\01-fundamentos\idade_ano_nascimento.py`

```python
nome = input("digite seu nome: ")
idade = int(input ("idade"))

print(f"olá {nome}, sua idade é {idade} você nasceu em {2026-idade}")
```

---

## Ficheiro: `.\01-fundamentos\maior_da_lista.py`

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

## Ficheiro: `.\01-fundamentos\menu_simples.py`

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

## Ficheiro: `.\01-fundamentos\par_ou_impar.py`

```python
#Par ou ímpar: Peça um número e diga se é par ou ímpar (use %).

numero = int(input("numero: "))
if numero % 2 == 0:
    print("seu numero é par")
else:
    print("seu numero é impa")
```

---

## Ficheiro: `.\01-fundamentos\tabuada.py`

```python
#Tabuada: Peça um número e imprima a tabuada dele de 1 a 10, usando for

numero = int(input("numero: "))

for i in range(1,11):
    print(f"{numero} x {i} = {numero*i}")
```

---

## Ficheiro: `.\01-fundamentos\validacao_senha.py`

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

## Ficheiro: `.\01-fundamentos\prova\inverter.py`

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

## Ficheiro: `.\01-fundamentos\prova\media.py`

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

## Ficheiro: `.\01-fundamentos\prova\primo.py`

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

## Ficheiro: `.\02-estruturas-de-dados\exercicios\agenda_contatos.py`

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

## Ficheiro: `.\02-estruturas-de-dados\exercicios\cadastro_produtos.py`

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

## Ficheiro: `.\02-estruturas-de-dados\exercicios\contador_palavras.py`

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

## Ficheiro: `.\02-estruturas-de-dados\exercicios\intersecao_listas.py`

```python
#Interseção de listas: Dadas duas listas de nomes de alunos matriculados em duas disciplinas diferentes, 
# descubra quais alunos estão matriculados nas duas (dica: use set e o operador &).

alunos_matematica = ["Ana", "Bruno", "Carla", "Diego", "Elisa", "Fábio"]
alunos_fisica = ["Carla", "Diego", "Gustavo", "Helena", "Elisa"]


intersecao = set(alunos_matematica) & set(alunos_fisica)
print(intersecao)
```

---

## Ficheiro: `.\02-estruturas-de-dados\exercicios\lista_de_compras.py`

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

## Ficheiro: `.\02-estruturas-de-dados\exercicios\notas_alunos.py`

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

## Ficheiro: `.\02-estruturas-de-dados\exercicios\palindromo.py`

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

## Ficheiro: `.\02-estruturas-de-dados\exercicios\remover_duplicados.py`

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

## Ficheiro: `.\02-estruturas-de-dados\prova\contar_vogais.py`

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

## Ficheiro: `.\02-estruturas-de-dados\prova\maior_transacao.py`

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

## Ficheiro: `.\02-estruturas-de-dados\prova\remover_duplicados_prova.py`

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

## Ficheiro: `.\02-estruturas-de-dados\prova\tem_repetido.py`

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

## Ficheiro: `.\02-estruturas-de-dados\prova\total_vendas.py`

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

## Ficheiro: `.\03-funcoes-e-modularizacao\exercicios\args_media.py`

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

## Ficheiro: `.\03-funcoes-e-modularizacao\exercicios\escopo_variaveis.py`

```python
#Escopo: Escreva um pequeno programa que demonstre (com prints) a diferença entre uma variável local e uma global — sem usar global, resolvendo com parâmetro + retorno.
x =2
def demonstracao():
    x = 0
    return x

print(f" essa é a varavel x global {x} \n e esta é a varivael x local {demonstracao()}")
```

---

## Ficheiro: `.\03-funcoes-e-modularizacao\exercicios\kwargs_ficha.py`

```python
#**kwargs na prática: Crie montar_ficha(**info) que recebe dados de um funcionário (nome, cargo, salário, etc — quantidade variável) e imprime tudo formatado, um por linha.

def montar_ficha(**info):
    for chave, valor in info.items():
        print(chave,valor)


montar_ficha(nome= "Allan", funcao ="Dev junior", salario= 2000, tempo = "novo contratado")
```

---

## Ficheiro: `.\03-funcoes-e-modularizacao\exercicios\parametro_padrao.py`

```python
#Função com padrão: Crie criar_pedido(item, quantidade=1) que imprime "Pedido: {quantidade}x {item}". Chame uma vez só com item, outra vez com item e quantidade.


def criar_pedido(item, quantidade=1):
    print (f"Pedido: {quantidade} x {item}")

criar_pedido("almondegas")
criar_pedido("pasteis", 4)
```

---

## Ficheiro: `.\03-funcoes-e-modularizacao\exercicios\recursao_contagem.py`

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

## Ficheiro: `.\03-funcoes-e-modularizacao\exercicios\recursao_soma.py`

```python
#Recursão — soma: Escreva uma função recursiva soma_ate(n) que soma todos os números de 1 até n (ex: soma_ate(5) = 1+2+3+4+5 = 15). Não use for/while.

def soma(n):
    if n <= 1:
        return n
    return n + soma(n-1)

print(soma(5))

```

---

## Ficheiro: `.\03-funcoes-e-modularizacao\exercicios\recursao_vs_iteracao.py`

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

## Ficheiro: `.\03-funcoes-e-modularizacao\modulacao\main.py`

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

## Ficheiro: `.\03-funcoes-e-modularizacao\modulacao\validadores.py`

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

## Ficheiro: `.\03-funcoes-e-modularizacao\prova\main.py`

```python
from matematica import eh_primo

for numero in range(1, 51):
    if eh_primo(numero):
        print(numero)
```

---

## Ficheiro: `.\03-funcoes-e-modularizacao\prova\matematica.py`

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

## Ficheiro: `.\03-funcoes-e-modularizacao\prova\potencia.py`

```python
def potenciacao(base, expoente):
    if expoente == 0:
        return 1
    return base * potenciacao(base, expoente - 1)


print(potenciacao(2,4))
```

---

## Ficheiro: `.\03-funcoes-e-modularizacao\prova\soma_pares.py`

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

## Ficheiro: `.\04-poo\classes-basico\classeSimples.py`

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

## Ficheiro: `.\04-poo\classes-basico\ContaBancaria.py`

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

## Ficheiro: `.\04-poo\classes-basico\Produto.py`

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

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\01-veiculos\Carro.py`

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

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\01-veiculos\Garagem.py`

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

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\01-veiculos\Moto.py`

```python
from Veiculo import Veiculo


class Moto(Veiculo):

    def emitir_som(self):
        print("som de moto")
```

---

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\01-veiculos\Veiculo.py`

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

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\02-funcionario\Funcionario.py`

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

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\02-funcionario\Gerente.py`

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

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\03-abstracao-pagamentos\CartaoCredito.py`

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

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\03-abstracao-pagamentos\Pagamentos.py`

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

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\03-abstracao-pagamentos\Pix.py`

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

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\04-polimorfismo-salarios\Estagiario.py`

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

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\04-polimorfismo-salarios\Funcionario.py`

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

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\04-polimorfismo-salarios\Gerente.py`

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

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\04-polimorfismo-salarios\salariosFuncionarios.py`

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

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\04-polimorfismo-salarios\Vendedor.py`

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

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\prova\ContaBancaria.py`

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

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\prova\ContaPoupanca.py`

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

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\prova\EnvioNotificacao.py`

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

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\prova\Notificacao.py`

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

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\prova\NotificacaoEmail.py`

```python
from Notificacao import Notificacao

# Crie três subclasses: NotificacaoEmail, NotificacaoSMS e NotificacaoPush, cada uma implementando enviar de forma diferente (print descrevendo o envio).

class NotificacaoEmail(Notificacao):

    def enviar(self, mensagem):
        return f"{mensagem} enviado por email"
    

    


```

---

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\prova\NotificacaoPush.py`

```python
from Notificacao import Notificacao

# Crie três subclasses: NotificacaoEmail, NotificacaoSMS e NotificacaoPush, cada uma implementando enviar de forma diferente (print descrevendo o envio).

class NotificacaoPush(Notificacao):

    def enviar(self,mensagem):
        return f"{mensagem} foi  enviado por Push"
    

    
```

---

## Ficheiro: `.\04-poo\heranca-e-polimorfismo\prova\NotificacaoSMS.py`

```python
from Notificacao import Notificacao

# Crie três subclasses: NotificacaoEmail, NotificacaoSMS e NotificacaoPush, cada uma implementando enviar de forma diferente (print descrevendo o envio).

class NotificacaoSMS(Notificacao):

    def enviar(self,mensagem):
        return f"{mensagem}  enviado por SMS"
    
```

---

## Ficheiro: `.\04-poo\prova\fila.py`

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

## Ficheiro: `.\04-poo\prova\Livro.py`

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

## Ficheiro: `.\04-poo\prova\retangulo.py`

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

## Ficheiro: `.\05-erros-e-testes\Asserts.py`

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

## Ficheiro: `.\05-erros-e-testes\ClasseErros.py`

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

## Ficheiro: `.\05-erros-e-testes\excecao_personalizada.py`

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

## Ficheiro: `.\05-erros-e-testes\multiplas_excecoes.py`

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

## Ficheiro: `.\05-erros-e-testes\Raise.py`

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

## Ficheiro: `.\05-erros-e-testes\refatoracao_clean_code.py`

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

## Ficheiro: `.\05-erros-e-testes\TratamentoBasico.py`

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

## Ficheiro: `.\05-erros-e-testes\prova\Calcular.py`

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

## Ficheiro: `.\05-erros-e-testes\prova\SenhaInvalida.py`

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

## Ficheiro: `.\05-erros-e-testes\prova\teste_calcular_media.py`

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

## Ficheiro: `.\06-arquivos-e-json\adicionar_chave_dicionario.py`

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

## Ficheiro: `.\06-arquivos-e-json\arquivo_ausente.py`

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

## Ficheiro: `.\06-arquivos-e-json\debug01.py`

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

## Ficheiro: `.\06-arquivos-e-json\EscritaELeitura.py`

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

## Ficheiro: `.\06-arquivos-e-json\lendo_json.py`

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

## Ficheiro: `.\06-arquivos-e-json\ListaObj.py`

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

## Ficheiro: `.\06-arquivos-e-json\ListaTarefas.py`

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

## Ficheiro: `.\06-arquivos-e-json\SalvarDicionario.py`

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

## Ficheiro: `.\06-arquivos-e-json\prova\linhas.py`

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

## Ficheiro: `.\06-arquivos-e-json\prova\NotasAulas.py`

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

## Ficheiro: `.\07-revisao-estruturas\agenda_contatos.py`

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

## Ficheiro: `.\07-revisao-estruturas\lista_de_compras.py`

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

## Ficheiro: `.\07-revisao-estruturas\valores_unicos.py`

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

## Ficheiro: `.\08-banco-de-dados-sqlite\agregacao.py`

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

## Ficheiro: `.\08-banco-de-dados-sqlite\atualizar_e_remover.py`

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

## Ficheiro: `.\08-banco-de-dados-sqlite\Consultas.py`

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

## Ficheiro: `.\08-banco-de-dados-sqlite\criando_banco.py`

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

## Ficheiro: `.\08-banco-de-dados-sqlite\herdado.py`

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

## Ficheiro: `.\08-banco-de-dados-sqlite\Join.py`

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

## Ficheiro: `.\08-banco-de-dados-sqlite\desafio\bd.py`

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

## Ficheiro: `.\08-banco-de-dados-sqlite\desafio\Cadastro.py`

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

## Ficheiro: `.\08-banco-de-dados-sqlite\prova\bd.py`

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

## Ficheiro: `.\09-cliente-servidor-flask\api_crud_tarefas.py`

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

## Ficheiro: `.\09-cliente-servidor-flask\api_saudacao.py`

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

## Ficheiro: `.\09-cliente-servidor-flask\api_tarefas_post.py`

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

## Ficheiro: `.\09-cliente-servidor-flask\cliente_consome_crud.py`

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

## Ficheiro: `.\09-cliente-servidor-flask\consumo_api_users.py`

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

## Ficheiro: `.\09-cliente-servidor-flask\criando_banco_tarefas.py`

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

## Ficheiro: `.\09-cliente-servidor-flask\erro_requisicao.py`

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

## Ficheiro: `.\09-cliente-servidor-flask\exercicios_extras\cliente_cadastro.py`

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

## Ficheiro: `.\09-cliente-servidor-flask\exercicios_extras\cliente_recados.py`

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

## Ficheiro: `.\09-cliente-servidor-flask\exercicios_extras\comentarios_de_post.py`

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

## Ficheiro: `.\09-cliente-servidor-flask\exercicios_extras\get_com_status.py`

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

## Ficheiro: `.\09-cliente-servidor-flask\exercicios_extras\get_filtrando_posts.py`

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

## Ficheiro: `.\09-cliente-servidor-flask\exercicios_extras\get_post_recados.py`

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

## Ficheiro: `.\09-cliente-servidor-flask\exercicios_extras\post_cadastro.py`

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

## Ficheiro: `.\09-cliente-servidor-flask\exercicios_extras\post_simples.py`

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

## Ficheiro: `.\09-cliente-servidor-flask\exercicios_extras\rota_dobro.py`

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

## Ficheiro: `.\09-cliente-servidor-flask\exercicios_extras\rota_soma.py`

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

## Ficheiro: `.\09-cliente-servidor-flask\exercicios_extras\tratando_erros_get.py`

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

## Ficheiro: `.\09-cliente-servidor-flask\prova\cliente.py`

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

## Ficheiro: `.\09-cliente-servidor-flask\prova\servidor.py`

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

## Ficheiro: `.\10-tipagem-e-pydantic\pydantic_intro.py`

```python
from pydantic import BaseModel, Field, EmailStr
from typing import Optional

class ProdutoSchema(BaseModel):
    # Field(...) permite adicionar regras extras além do tipo.
    # ... significa que é obrigatório. min_length=3 impede nomes muito curtos.
    nome: str = Field(..., min_length=3, description="Nome do produto")
    
    # ge=0 (Greater than or Equal) garante que não teremos preços negativos.
    preco: float = Field(..., ge=0)
    
    # Optional significa que o cliente pode não enviar a categoria. Se não enviar, será None.
    categoria: Optional[str] = None 

# Vamos testar o Pydantic na prática:
dados_da_internet = {
    "nome": "Mouse",
    "preco": "59.90", # Repare: veio como string!
    # categoria foi esquecida
}

# Ao instanciar a classe, o Pydantic faz a mágica:
produto = ProdutoSchema(**dados_da_internet)

print(produto.nome) # Imprime: Mouse
print(type(produto.preco)) # Imprime: <class 'float'>. Ele converteu a string "59.90" para float sozinho!
```

---

## Ficheiro: `.\10-tipagem-e-pydantic\atividades\AnalisarNota.py`

```python
#exercicio 3

def analisar_nota(notas: list[float]) -> tuple[float, float]:
    media = sum(notas) / len(notas)
    maior_nota = max(notas)
    return media, maior_nota
```

---

## Ficheiro: `.\10-tipagem-e-pydantic\atividades\exercicios_modulo11_p2.py`

```python
"""
Módulo 11 — Tipagem Estática, Pydantic v2 e FastAPI
Arquivo de Exercícios Práticos (#4 e #5)

Instruções:
- Abra este arquivo no seu VS Code.
- Complete o código nos locais indicados com '# TODO'.
- Execute o arquivo com `python exercicios_modulo11_p2.py` para testar suas validações!
"""

from typing import Any
from pydantic import BaseModel, Field


# ==============================================================================
# EXERCÍCIO #4: Schema de Usuário com Pydantic v2
# ==============================================================================
# Crie uma classe 'UsuarioSchema' herdeira de BaseModel contendo:
# 1. 'id': inteiro positivo (dica: use Field(gt=0))
# 2. 'nome': string com pelo menos 3 caracteres (dica: Field(min_length=3))
# 3. 'email': string
# 4. 'idade': inteiro opcional (padrão None)
# 5. 'ativo': booleano com valor padrão True

class UsuarioSchema(BaseModel):
    # TODO: Defina os campos tipados e com as validações requeridas aqui
    pass


# ==============================================================================
# EXERCÍCIO #5: Schemas Aninhados (Nested Models) para E-commerce
# ==============================================================================
# 1. Crie o schema 'ItemSchema':
#    - 'nome': str
#    - 'preco': float maior que zero (gt=0)
#    - 'quantidade': int maior que zero (gt=0)
#
# 2. Crie o schema 'PedidoSchema':
#    - 'id_pedido': int
#    - 'cliente': str
#    - 'itens': lista de ItemSchema (list[ItemSchema])
#    - Adicione um método 'calcular_total(self) -> float' que soma (preco * quantidade) de cada item.

class ItemSchema(BaseModel):
    # TODO: Defina os campos do item
    pass


class PedidoSchema(BaseModel):
    # TODO: Defina os campos do pedido e o método calcular_total
    pass


# ==============================================================================
# ÁREA DE TESTES (Rode este arquivo para verificar suas implementações!)
# ==============================================================================
if __name__ == "__main__":
    print("--- Testando Exercício 4 ---")
    try:
        user = UsuarioSchema(id=1, nome="Ana", email="ana@email.com")
        print("✅ Usuário criado com sucesso:", user.model_dump())
    except Exception as e:
        print("❌ Erro no Exercício 4:", e)

    print("\n--- Testando Exercício 5 ---")
    try:
        item1 = ItemSchema(nome="Teclado", preco=150.0, quantidade=2)
        item2 = ItemSchema(nome="Mouse", preco=80.0, quantidade=1)
        pedido = PedidoSchema(id_pedido=101, cliente="Carlos", itens=[item1, item2])
        print(f"✅ Pedido de {pedido.cliente} criado. Total: R$ {pedido.calcular_total():.2f}")
    except Exception as e:
        print("❌ Erro no Exercício 5:", e)
```

---

## Ficheiro: `.\10-tipagem-e-pydantic\atividades\Produtos.py`

```python
from typing import Union, Optional
#exercicio 2

def buscar_produto(produtos: list[dict[str, any]], produto_id: Union[int, str]) -> Optional[dict[str, any]]:
    for produto in produtos:
        if produto["id"] == produto_id:
            return produto
    return None
```

---

## Ficheiro: `.\10-tipagem-e-pydantic\codigo-legado\anotacoes_de_tipos.py`

```python
from typing import Any

def processar_pedidos(pedidos: list[dict[str, Any]], desconto_padrao: float =0.0) -> list[float]:
    pedidos_processados: list[float] = []
    for pedido in pedidos:
        valor_final: float = pedido["valor"] - (pedido["valor"] * desconto_padrao)
        pedidos_processados.append(valor_final)
    return pedidos_processados
```

---

## Ficheiro: `.\11-apis-web-fastapi\fastapi-intro\main.py`

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

@app.get("/livros/{livro_id}")
def buscar_livro(livro_id: int, detalhado: bool = False):
    return {
        "mensagem": "Livro encontrado", 
        "livro_id": livro_id, 
        "modo_detalhado": detalhado,
    }


class LivroSchema(BaseModel):
    titulo: str = Field(min_length=2)
    autor: str
    paginas: int = Field(gt=0)

@app.post("/livros", status_code=201)
def criar_livro(livro: LivroSchema):
    return{
        "mensagem": "livro cadastrado",
        "dados": livro.model_dump()
    }
```

---

## Ficheiro: `.\11-apis-web-fastapi\fastapi-intro\prova.py`

```python
"""
* Liste pelo menos **3 problemas graves de engenharia e más práticas** presentes no código acima.
* Refatore o código reescrevendo-o com as melhores práticas de mercado: utilize um **Schema Pydantic v2**, **Type Hints**, o **código de status HTTP correto (201)** e tratamento adequado de validação.
from fastapi import FastAPI

app = FastAPI()

# Banco de dados simulado em memória
BANCO_DE_DADOS = []

@app.post("/cadastrar")
def cadastrar(nome, preco, estoque=10):
    if nome == "" or len(nome) < 3:
        return {"erro": "Nome invalido", "status": 200}
        
    if preco <= 0:
        return {"erro": "Preco deve ser maior que zero", "status": 200}
        
    produto = {"id": len(BANCO_DE_DADOS) + 1, "nome": nome, "preco": preco, "estoque": estoque}
    BANCO_DE_DADOS.append(produto)
    
    return {"mensagem": "Criado", "produto": produto}"""

from fastapi import FastAPI
from pydantic import BaseModel, Field



app = FastAPI()

# Banco de dados simulado em memória
BANCO_DE_DADOS = []
class ProdutoCreate(BaseModel):
    nome: str = Field(min_length=3)
    preco: float = Field(ge=0)
    estoque: int = Field(default=0)


@app.post("/cadastrar")
def cadastrar(produto: ProdutoCreate):
    novo_produto = produto.model_dump()
    
    novo_produto["id"] = len(BANCO_DE_DADOS) + 1
    BANCO_DE_DADOS.append(novo_produto)
    
    return {"mensagem": "Criado", "produto": novo_produto}
```

---

## Ficheiro: `.\11-apis-web-fastapi\herdado\SistemaBancario.py`

```python
from fastapi import FastAPI, HTTPException, status, Depends, Header
from pydantic import  BaseModel, Field

app = FastAPI()

SALDOS = {"conta_a": 1000.0, "conta_b": 200.0}


class contaBacaria(BaseModel):
    origem : str
    destino: str
    valor: float = Field(...,gt=0, description="valor deve ser maior que zero")

def valida_token(token_valido: str = Header(...)) -> str:
    if token_valido !="token-secret-xyz":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token invalido"
        )
def valida_contas(conta_origem: str,  conta_destino: str) ->None:
    if conta_origem not in  SALDOS or conta_destino not in SALDOS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="conta de origem ou destino não existem"
        )
def valida_valor(valor: float, origem: str) -> None:
    if SALDOS[origem]< valor:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Saldo insuficiente"
        )
    

@app.post("/transferir_legado",dependencies=[Depends(valida_token)], status_code=status.HTTP_200_OK)
def transferir_legado(dados: contaBacaria):

    valida_contas(dados.origem, dados.destino)
    valida_valor(dados.valor, dados.origem)

    SALDOS[dados.origem] -= dados.valor
    SALDOS[dados.destino] += dados.valor



    return {
        "sucesso": True,
        "mensagem": "Transferencia realizada",
        "saldo_origem": SALDOS[dados.origem],
    }


```

---

## Ficheiro: `.\11-apis-web-fastapi\injecao-dependencias\paginacao.py`

```python
from fastapi import FastAPI, Depends, Header, status, HTTPException


app = FastAPI()
ITENS_BANCO = list(range(1, 101))

def parametros_paginacao( skip: int = 0, limit: int = 10) -> dict :
    if skip < 0 :
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="O parâmetro 'skip' não pode ser negativo"
        )
    if limit <= 0 or limit >50:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="O parâmetro 'limit' deve estar entre 1 e 50"
        )

    return {"skip": skip,
            "limit": limit}


@app.get("/itens")
def busca_itens(paginacao: dict = Depends(parametros_paginacao)):
    

    skip = paginacao["skip"]
    limit = paginacao["limit"]

    itens_fatiados = ITENS_BANCO[skip : skip+limit]

    return {
        "total": len(ITENS_BANCO),
        "skip": skip,
        "limit": limit,
        "itens": itens_fatiados
    }


```

---

## Ficheiro: `.\11-apis-web-fastapi\injecao-dependencias\encadeadas\permissoes.py`

```python
from fastapi import FastAPI, status, HTTPException, Depends, Header


app = FastAPI()


def obter_usuario_logado( x_user_role: str = Header(...)) -> str:
    if x_user_role != "admin" and x_user_role != "operador":
        raise HTTPException(
            status_code= status.HTTP_401_UNAUTHORIZED,
            detail="Perfil de acesso não reconhecido"
        ) 

    return x_user_role

def exigir_admin(role : str = Depends(obter_usuario_logado)):
    if role != "admin":
        raise HTTPException(
            status_code= status.HTTP_403_FORBIDDEN,
            detail="Acesso restrito a administradores"
        )

    return role


@app.delete("/sistema/resetar")
def resetar_sistema(usuario: str = Depends (obter_usuario_logado)):
    return {
        "mensagem": "Sistema resetado com suscesso"
    }
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\atividades-1\atividade.py`

```python
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase
from sqlalchemy import create_engine, String
from typing import Optional
from datetime import datetime

engine = create_engine("sqlite:///cliente.db", echo=True)

class Base (DeclarativeBase):
    pass

class Cliente(Base):
    __tablename__="cliente"

    id:Mapped[int] =mapped_column(primary_key=True)
    nome: Mapped[str] =mapped_column(String(100))
    email: Mapped[str] =mapped_column(String(120), unique=True)
    telefone: Mapped[Optional[str]]
    ativo: Mapped[bool] =mapped_column(default=True)
    cadastro_em: Mapped[datetime] =mapped_column(default=datetime.now)

    
    def __repr__(self) -> str:
        return f"Cliente(id={self.id}, nome={self.nome!r})"

Base.metadata.create_all(engine)
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\atividades-1\corrigido.py`

```python
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import create_engine,Numeric
from datetime import datetime
from decimal import Decimal

class Base(DeclarativeBase):
    pass

class Cliente(Base):
    __tablename__ = "cliente"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)
    saldo: Mapped[Decimal] = mapped_column(Numeric(12,2), default=Decimal("0.00"))
    idade: Mapped[int]
    cadastrado_em: Mapped[datetime] = mapped_column(default=datetime.now)
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\atividades-1\models.py`

```python
from sqlalchemy import ForeignKey, String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session


class Base(DeclarativeBase):
    pass

class Autor(Base):
    __tablename__ = "autor"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(unique=True)
    livros: Mapped[list["Livro"]] = relationship(back_populates="autor")


class Livro(Base):
    __tablename__ = "livro"

    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(100))
    paginas: Mapped[int]
    autor_id: Mapped[int] = mapped_column(ForeignKey("autor.id"))
    autor: Mapped["Autor"] = relationship(back_populates="livros")


engine = create_engine("sqlite:///biblioteca_orm.db")
Base.metadata.create_all(engine)

with Session(engine) as session:
    autor = Autor(nome="teste")

    livro1 = Livro(titulo="tituloteste", paginas=202, autor=autor)
    livro2 = Livro(titulo="testedois", paginas=150, autor=autor)

    session.add(autor)
    session.commit()





print(Base.metadata.tables.keys())
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\atividades-2\database.py`

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


engine = create_engine("sqlite:///lojaAula2.db", echo=True)

SessionLocal = sessionmaker(bind=engine)
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\atividades-2\main.py`

```python
from decimal import Decimal

from database import SessionLocal, engine
from models import Base, Cliente
from operacoes import criar_cliente, creditar_saldo, transferir


def mostrar_saldos(rotulo: str, ana_id: int, bia_id: int) -> None:
    with SessionLocal() as session:
        ana = session.get(Cliente, ana_id)
        bia = session.get(Cliente, bia_id)
        print(f"{rotulo} Ana: {ana.saldo} | Bia: {bia.saldo}")


if __name__ == "__main__":
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    # ETAPA 1: criar Ana e Bia (ids guardados DENTRO do with)
    with SessionLocal() as session:
        ana = criar_cliente(session=session, nome="Ana", email="ana@x.com", idade=22)
        bia = criar_cliente(session=session, nome="Bia", email="bia@x.com", idade=20)
        ana_id, bia_id = ana.id, bia.id
    print("ETAPA 1: ids", ana_id, bia_id)

    # ETAPA 2: e-mail duplicado
    with SessionLocal() as session:
        try:
            criar_cliente(session=session, nome="Dudu", email="ana@x.com", idade=23)
        except ValueError as erro:
            print("ETAPA 2:", erro)

    # ETAPA 3: creditar
    with SessionLocal() as session:
        cliente = creditar_saldo(session=session, cliente_id=ana_id, valor=Decimal("100.00"))
        print("ETAPA 3: saldo da Ana", cliente.saldo)

    # ETAPA 4: transferência que funciona
    with SessionLocal() as session:
        transferir(session=session, origem_id=ana_id, destino_id=bia_id, valor=Decimal("30.00"))
    mostrar_saldos("ETAPA 4:", ana_id, bia_id)

    # ETAPA 5: transferência que deve falhar
    print("ETAPA 5: tentando transferir 500...")
    with SessionLocal() as session:
        try:
            transferir(session=session, origem_id=ana_id, destino_id=bia_id, valor=Decimal("500.00"))
        except ValueError as erro:
            print("ETAPA 5: recusada ->", erro)

    # ETAPA 6: a prova, numa sessão nova
    mostrar_saldos("ETAPA 6:", ana_id, bia_id)
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\atividades-2\models.py`

```python
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Numeric
from datetime import datetime
from decimal import Decimal

class Base(DeclarativeBase):
    pass

class Cliente(Base):
    __tablename__ = "cliente"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)
    saldo: Mapped[Decimal] = mapped_column(Numeric(12,2), default=Decimal("0.00"))
    idade: Mapped[int]
    cadastrado_em: Mapped[datetime] = mapped_column(default=datetime.now)
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\atividades-2\operacoes.py`

```python
from decimal import Decimal

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models import Cliente


def criar_cliente(session: Session, nome: str, email: str, idade: int) -> Cliente:
    cliente = Cliente(nome=nome, email=email, idade=idade)
    session.add(cliente)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise ValueError(f"E-mail já cadastrado: {email}")
    return cliente


def creditar_saldo(session: Session, cliente_id: int, valor: Decimal) -> Cliente:
    cliente = session.get(Cliente, cliente_id)
    if cliente is None:
        raise ValueError(f"Cliente {cliente_id} inexistente")

    cliente.saldo += valor
    try:
        session.commit()
    except Exception:
        session.rollback()
        raise
    return cliente


def transferir(session: Session, origem_id: int, destino_id: int, valor: Decimal) -> None:
    origem = session.get(Cliente, origem_id)
    destino = session.get(Cliente, destino_id)

    if origem is None:
        raise ValueError(f"Conta de origem {origem_id} inexistente")
    if destino is None:
        raise ValueError(f"Conta de destino {destino_id} inexistente")
    if origem.saldo < valor:
        raise ValueError(f"Saldo insuficiente: saldo atual {origem.saldo}, valor pedido {valor}")

    origem.saldo -= valor
    destino.saldo += valor
    try:
        session.commit()
    except Exception:
        session.rollback()
        raise
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\aula-3\consultas.py`

```python
from sqlalchemy import select, func, desc
from sqlalchemy.orm import Session
from models import Livro, Leitor, Emprestimo

def listar_livros_disponiveis(session:Session) -> list[Livro]:

    query = select(Livro).where(Livro.copias_disponiveis >0).order_by(Livro.titulo)
    resultado = session.scalars(query)
    livros = resultado.all()

    return list(livros)

def buscar_livros_por_titulo(session: Session, trecho: str) -> list[Livro]:

    query = select(Livro).where(Livro.titulo.ilike(f"%{trecho}%"))
    resultado = session.scalars(query)
    livros = resultado.all()

    return list(livros)

def buscar_leitor_por_email(session:Session, email: str) -> Leitor | None:

    query = select(Leitor).where(Leitor.email == email)
    resultado = session.scalars(query)
    leitor_email = resultado.one_or_none()

    return leitor_email

def listar_livros_pagina(session: Session, pagina: int, tamanho: int) -> list[Livro]:
    if pagina <= 0:
        raise ValueError(f"pagina {pagina} não valida")
    if tamanho <= 0:
        raise ValueError(f"tamanho {tamanho} é invalido")

    pular = (pagina - 1) * tamanho

    query = (
        select(Livro)
        .order_by(Livro.titulo)
        .limit(tamanho)
        .offset(pular)
    )
    return list(session.scalars(query).all())




def contar_emprestimos_ativos(session:Session) -> int:
    query = select(func.count(Emprestimo.id)).where(Emprestimo.devolvido_em.is_(None))
    resultado = session.scalar(query)

    return resultado or 0

def listar_emprestimos_ativos(session:Session) -> list[tuple]: #(título, nome do leitor, data do empréstimo) com join, ordenado por título e depois por nome.
    query = (select (Livro.titulo, Leitor.nome, Emprestimo.emprestado_em)
             .select_from(Emprestimo)
             .join(Livro, Emprestimo.livro_id == Livro.id)
             .join(Leitor, Emprestimo.leitor_id == Leitor.id)
             .where(Emprestimo.devolvido_em==None)
             .order_by(Livro.titulo, Leitor.nome))

    return session.execute(query).all()

def emprestimos_por_livro(session:Session) -> list[tuple[str, int]]: #(título, total de empréstimos), incluindo livros sem nenhum empréstimo (total 0), ordenado por total decrescente e depois por título.

    total_emprestimos = func.count(Emprestimo.id).label("total")

    query = (select(Livro.titulo, total_emprestimos)
             .outerjoin(Emprestimo, Livro.id == Emprestimo.livro_id)
             .group_by(Livro.id, Livro.titulo)
             .order_by(desc(total_emprestimos), Livro.titulo)
             )

    return session.execute(query).all()
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\aula-3\consulta_legada.py`

```python
from sqlalchemy import func, select,desc
from sqlalchemy.orm import Session

from models import Emprestimo, Leitor, Livro
#não que seja obregatorio mas por boa pratica seria bom definir o tipo de retorno na função, não irei definir aqui por ser muitas funções

def livros_disponiveis(session: Session):
    return session.scalars(select(Livro).where(Livro.copias_disponiveis > 0)).all()


def buscar_leitor(session: Session, email: str):
    return session.scalars(select(Leitor).where(Leitor.email == email)).one_or_none()  # é usar .one, .one_or_none é melhor, talvez caberia aqui também um scalar ao inves de scalars


def buscar_livros(session: Session, trecho: str):
    stmt = select(Livro).where(Livro.titulo.ilike(f"%{trecho}%"))  #temos dois erros aqui, primeiro que ele não defini % para o trecho, ou seja ele espera que a str já tenha ele, o que é um erro se não foi tratado antes da chamada, seria melhor usar ilike também
    return session.scalars(stmt).all()


def livros_raros(session: Session):
    stmt = select(Livro).where(Livro.copias_disponiveis > 0, Livro.copias_disponiveis < 2)  #novamente utilizando parametros sem necessidade, o and é subentendido no select
    return session.scalars(stmt).all()


def total_de_livros(session: Session) -> int:   #observe que neste ele defini o retorno e nos demais não, demonstra uma falta de padrão
    return session.scalars(select(Livro)).all()


def pagina_de_livros(session: Session, pagina: int, tamanho: int):
    stmt = select(Livro).limit(tamanho).offset((pagina-1) * tamanho).order_by(Livro.titulo)  #tem um erro na conta aqui, pela matematica ele precisa subtrarir por 1 antes de multiplicar, nem rodei e já vi o erro aqui, talvez porque acabei de fazer o exercicio e ta fresco na mentre
    return session.scalars(stmt).all()


def emprestimos_ativos(session: Session):
    stmt = select(Emprestimo).where(Emprestimo.devolvido_em.is_(None))  #is none? quando fiz o meu fiz == none, se for usar is None melhor que seja .is_(None)
    return session.scalars(stmt).all()


def emprestimos_por_livro(session: Session):
    stmt = (
        select(Livro.titulo, func.count(Emprestimo.livro_id))  #count o que? ta vazia, vai contar o vento? hahahah
        .join(Emprestimo, Emprestimo.livro_id == Livro.id, isouter=True)  #conheço esse isouter não, coisa de doido, vou pesquisar, descobrir que é equivalente ao left join
        .group_by(Livro.id, Livro.titulo)  #se estiver seguindo a mesma regas das atividades está faltando ordenar por descrevente e o calculo do total oiu seja, faltando coisa, não vo corrigir porque já fiz na outra atividade
    )
    return session.execute(stmt).all()


def emprestimos_com_titulo(session: Session):  #erro conceitual, esse arquive deve apenas realizar consultas, por mais que o get faça apenas capturas está acessando diretamente o banco, tem formas melhores de fazer isso do que com get e laço, mas funciona
    total_emprestimos = func.count(Emprestimo.id).label("total")

    query = (select(Livro.titulo, total_emprestimos)
             .outerjoin(Emprestimo, Livro.id == Emprestimo.livro_id)
             .group_by(Livro.id, Livro.titulo)
             .order_by(desc(total_emprestimos), Livro.titulo)
             )

    return session.execute(query).all()
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\aula-3\database.py`

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine("sqlite:///biblioteca.db", echo=False)

SessionLocal = sessionmaker(bind=engine) # estava Session, o correto é sessionmaker
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\aula-3\main.py`

```python
import time
from datetime import datetime
import consultas
from database import SessionLocal, engine
from models import Base, Livro
from operacoes import criar_leitor, criar_livro, devolver_livro, emprestar_livro


def hora(momento: datetime.now) -> str:
    return momento.strftime("%H:%M:%S")


def mostrar_copias(rotulo: str, livro_id: int) -> None:
    with SessionLocal() as session:
        livro = session.get(Livro, livro_id)
        print(f"{rotulo} cópias de '{livro.titulo}': {livro.copias_disponiveis}")


def livros_disponiveis(session) -> list:
    livro_disponivel = consultas.listar_livros_disponiveis(session)
    return livro_disponivel

def buscar_livro(session, trecho:str) -> Livro:
    livro = consultas.buscar_livros_por_titulo(session, trecho)
    return livro

def buscar_leitor(session, email) -> Leitor:
    buscar= consultas.buscar_leitor_por_email(session, email)
    return buscar

def listar_livros(session, pagina:int, tamanho:int) -> list[Livro]:
    lista = consultas.listar_livros_pagina(session, pagina,tamanho)
    return lista

def emprestimos_ativos(session) -> int:
    emprestimos = consultas.contar_emprestimos_ativos(session)
    return emprestimos

def listar_emprestimos(session) ->list[tuple]:
    return consultas.listar_emprestimos_ativos(session)

def emprestimo_livro(session) -> list[tuple[str,int]]:
    return print(consultas.emprestimos_por_livro(session))


if __name__ == "__main__":
    with SessionLocal() as session:
        #livros_disponiveis(session)
        #buscar_livro(session,"vidas")
        #buscar_leitor(session, "bruno@x.com")
        #listar_livros(session, 2,2)
        #emprestimos_ativos(session)
        #listar_emprestimos(session)
        emprestimo_livro(session)



#abaico já foi feito a população do banco dedos, deixei aqui apenas por exercicio
"""    # ETAPA 1: cadastros iniciais
    with SessionLocal() as session:
        livro1 = criar_livro(session=session, titulo="Dom Casmurro", copias_disponiveis=3)
        livro2 = criar_livro(session=session, titulo="Memórias Póstumas", copias_disponiveis=2)
        livro3 = criar_livro(session=session, titulo="O Cortiço", copias_disponiveis=1)
        livro4 = criar_livro(session=session, titulo="Vidas Secas", copias_disponiveis=4)
        livro5 = criar_livro(session=session, titulo="Capitães da Areia", copias_disponiveis=2)
        livro6 = criar_livro(session=session, titulo="Iracema", copias_disponiveis=1)
        leitor1 = criar_leitor(session=session, nome="Ana", email="ana@x.com")
        leitor2 = criar_leitor(session=session, nome="Bruno", email="bruno@x.com")
        leitor3 = criar_leitor(session=session, nome="Carla", email="Carla@x.com")
        leitor4 = criar_leitor(session=session, nome="Diego", email="Diego@x.com")
        livro1_id, livro2_id, livro3_id, livro4_id, livro5_id,livro6_id = livro1.id, livro2.id, livro3.id, livro4.id, livro5.id, livro6.id
        leitor1_id, leitor2_id, leitor3_id, leitor4_id = leitor1.id, leitor2.id, leitor3.id, leitor4.id
    print("ETAPA 1: cadastros feitos")

    # ETAPA 3: primeiro empréstimo
    with SessionLocal() as session:
        emp1 = emprestar_livro(session=session, livro_id=livro1_id, leitor_id=leitor1_id)
        emp2 = emprestar_livro(session=session, livro_id=livro3_id, leitor_id=leitor1_id)
        emp3 = emprestar_livro(session=session, livro_id=livro1_id, leitor_id=leitor2_id)
        emp4 = emprestar_livro(session=session, livro_id=livro4_id, leitor_id=leitor2_id)
        emp5 = emprestar_livro(session=session, livro_id=livro1_id, leitor_id=leitor3_id)
        emp5 = emprestar_livro(session=session, livro_id=livro6_id, leitor_id=leitor3_id)
        emp5 = emprestar_livro(session=session, livro_id=livro2_id, leitor_id=leitor4_id)
        emp5 = emprestar_livro(session=session, livro_id=livro4_id, leitor_id=leitor4_id)
        print(f"ETAPA 3: emprestado às {hora(emp1.emprestado_em)} (agora são {hora(datetime.now())})")
        emp1_id = emp1.id
"""
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\aula-3\models.py`

```python
from datetime import datetime
from typing import Optional

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Livro(Base):
    __tablename__ = "livro"

    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(120), unique=True)
    copias_disponiveis: Mapped[int]


    def __repr__(self) -> str:
        return (
            f"Livro(id={self.id}, titulo={self.titulo!r}, "
            f"copias_disponiveis={self.copias_disponiveis})"
        )


class Leitor(Base):
    __tablename__ = "leitor"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)

    def __repr__(self):
        return (
            f"Leitor id={self.id}, nome {self.nome}, email {self.email})"
        )


class Emprestimo(Base):
    __tablename__ = "emprestimo"

    id: Mapped[int] = mapped_column(primary_key=True)
    livro_id: Mapped[int] = mapped_column(ForeignKey("livro.id"))
    leitor_id: Mapped[int] = mapped_column(ForeignKey("leitor.id")) #nome da tabela estava incorreta com "leitores" 
    emprestado_em: Mapped[datetime] = mapped_column(default=datetime.now) #a função estava com () no datetime.now() capturando o momento que o sistema abriu e não a hora atual
    devolvido_em: Mapped[Optional[datetime]]
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\aula-3\operacoes.py`

```python
from datetime import datetime

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models import Emprestimo, Leitor, Livro


def criar_livro(session: Session, titulo: str, copias_disponiveis: int) -> Livro:
    if copias_disponiveis < 1:
        raise ValueError("É necessário pelo menos uma cópia")

    livro = Livro(titulo=titulo, copias_disponiveis=copias_disponiveis)
    session.add(livro)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise ValueError(f"Título já cadastrado: {titulo}")
    return livro


def criar_leitor(session: Session, nome: str, email: str) -> Leitor:
    leitor = Leitor(nome=nome, email=email)
    session.add(leitor)
    try:
        session.commit()
    except IntegrityError:
        session.rollback() #faltou os parentes do rollback
        raise ValueError(f"E-mail já cadastrado: {email}")
    return leitor


def emprestar_livro(session: Session, livro_id: int, leitor_id: int) -> Emprestimo:
    livro = session.get(Livro, livro_id)
    leitor = session.get(Leitor, leitor_id)
    if leitor is None:
        raise ValueError(f"leitor {leitor_id} não existe")
    if livro is None:
        raise ValueError(f"Livro {livro_id} não encontrado")
    if livro.copias_disponiveis < 1:
        raise ValueError(f"Livro {livro_id} sem cópias disponíveis")
    

    livro.copias_disponiveis -= 1
    emprestimo = Emprestimo(livro_id=livro_id, leitor_id=leitor_id)
    session.add(emprestimo)
    try:
        session.commit()
    except Exception:
        session.rollback()
        raise
    return emprestimo


def devolver_livro(session: Session, emprestimo_id: int) -> None:
    emprestimo = session.get(Emprestimo, emprestimo_id)
    if emprestimo is None:
        raise ValueError(f"Empréstimo {emprestimo_id} não encontrado")

    livro = session.get(Livro, emprestimo.livro_id)
    if emprestimo.devolvido_em is not None: #estava faltando a verificação se o campo de devolução já estava preenchido para aquela operação, então adicinei a verificação
        raise ValueError(f"devolução já efetuada")
    emprestimo.devolvido_em = datetime.now()
    livro.copias_disponiveis += 1
    try:
        session.commit()
    except Exception:
        session.rollback()
        raise
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\aula-4\consultas.py`

```python
from sqlalchemy import select, func, desc
from sqlalchemy.orm import Session,selectinload,joinedload
from models import Livro, Leitor, Emprestimo, livro_autor, Autor

def listar_livros_disponiveis(session:Session) -> list[Livro]:

    query = select(Livro).where(Livro.copias_disponiveis >0).order_by(Livro.titulo)
    resultado = session.scalars(query)
    livros = resultado.all()

    return list(livros)

def buscar_livros_por_titulo(session: Session, trecho: str) -> list[Livro]:

    query = select(Livro).where(Livro.titulo.ilike(f"%{trecho}%"))
    resultado = session.scalars(query)
    livros = resultado.all()

    return list(livros)

def buscar_leitor_por_email(session:Session, email: str) -> Leitor | None:

    query = select(Leitor).where(Leitor.email == email)
    resultado = session.scalars(query)
    leitor_email = resultado.one_or_none()

    return leitor_email

def listar_livros_pagina(session: Session, pagina: int, tamanho: int) -> list[Livro]:
    if pagina <= 0:
        raise ValueError(f"pagina {pagina} não valida")
    if tamanho <= 0:
        raise ValueError(f"tamanho {tamanho} é invalido")

    pular = (pagina - 1) * tamanho

    query = (
        select(Livro)
        .order_by(Livro.titulo)
        .limit(tamanho)
        .offset(pular)
    )
    return list(session.scalars(query).all())




def contar_emprestimos_ativos(session:Session) -> int:
    query = select(func.count(Emprestimo.id)).where(Emprestimo.devolvido_em.is_(None))
    resultado = session.scalar(query)

    return resultado or 0

def listar_emprestimos_ativos(session:Session) -> list[tuple]: #(título, nome do leitor, data do empréstimo) com join, ordenado por título e depois por nome.
    query = (select (Livro.titulo, Leitor.nome, Emprestimo.emprestado_em)
             .select_from(Emprestimo)
             .join(Livro, Emprestimo.livro_id == Livro.id)
             .join(Leitor, Emprestimo.leitor_id == Leitor.id)
             .where(Emprestimo.devolvido_em==None)
             .order_by(Livro.titulo, Leitor.nome))

    return session.execute(query).all()

def emprestimos_por_livro(session:Session) -> list[tuple[str, int]]: #(título, total de empréstimos), incluindo livros sem nenhum empréstimo (total 0), ordenado por total decrescente e depois por título.

    total_emprestimos = func.count(Emprestimo.id).label("total")

    query = (select(Livro.titulo, total_emprestimos)
             .outerjoin(Emprestimo, Livro.id == Emprestimo.livro_id)
             .group_by(Livro.id, Livro.titulo)
             .order_by(desc(total_emprestimos), Livro.titulo)
             )

    return session.execute(query).all()


def livros_com_emprestimos(session: Session) -> list[Livro]:
    query = (
        select(Livro)
        .where(Livro.emprestimos.any()) 
        .options(selectinload(Livro.emprestimos)) # Já carrega os empréstimos em 1 query extra (evita N+1)
        .order_by(Livro.titulo)
    )
    return list(session.scalars(query).all())

def listar_emprestimo_do_leitor(session:Session, id_leitor: int) -> list[tuple]:  #(título do livro, emprestado_em, devolvido_em), usando joinedload no livro.
    query = select(Emprestimo).where(Emprestimo.leitor_id == id_leitor).options(joinedload(Emprestimo.livro))

    emprestimos = session.scalars(query).all()

    return [
        (emp.livro.titulo, emp.emprestado_em, emp.devolvido_em)
        for emp in emprestimos
    ]

def historico_do_livro(session: Session, livro_id: int) -> list[tuple]:
    query = (
        select(Emprestimo)
        .where(Emprestimo.livro_id == livro_id)
        .options(joinedload(Emprestimo.leitor))
        .order_by(Emprestimo.id)
    )
    historico = session.scalars(query).all()

    return [
        (his.leitor.nome, his.emprestado_em, his.devolvido_em)
        for his in historico
    ]

def livros_do_autor(session:Session, nome_autor: str) -> list[Livro]:
    query = select(Livro).where(Livro.autores.any(Autor.nome == nome_autor,)).order_by(Livro.id)

    livros = session.scalars(query).all()
    return list(livros)


def listar_autores(session:Session) -> list[Autor]:
    query = select(Autor).order_by(Autor.nome)
    autores = session.scalars(query).all()
    return list(autores)

def livros_com_autores(session:Session) ->list[Livro]:
    query = select(Livro).options(selectinload(Livro.autores)).order_by(Livro.titulo)
    lista = session.scalars(query).all()
    return list(lista)
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\aula-4\consultas_com_heranca.py`

```python
from datetime import datetime

from sqlalchemy import func, select
from sqlalchemy.orm import Session, joinedload,selectinload

from database import SessionLocal
from models import Autor, Emprestimo, Leitor, Livro


def listar_emprestimos_detalhe(session: Session) -> list[tuple]:
    query = select(Emprestimo).options(
        joinedload(Emprestimo.livro),
        joinedload(Emprestimo.leitor))
    lista = session.scalars(query).all()
                                                            
    return [
        (lis.livro.titulo, lis.leitor.nome, lis.devolvido_em) for lis in lista 
    ]


def livros_para_relatorio(session: Session) -> list[Livro]:
    query = (
        select(Livro)
        .options(selectinload(Livro.emprestimos))
        .order_by(Livro.titulo)
    )
    return list(session.scalars(query).all())

def adicionar_autor(session: Session, livro_id: int, autor_id: int) -> None:
    livro = session.get(Livro, livro_id)
    if livro is None:
        raise ValueError(f"O livro de id {livro_id} não encontrado")

    autor = session.get(Autor, autor_id)
    if autor is None:
        raise ValueError(f"autor de id {autor_id} não encontrado")

    if autor in livro.autores:
        raise ValueError("autor ja assosciado")
    livro.autores.append(autor)

    try:
        session.commit()
    except Exception:
        session.rollback()
        raise 



def livros_do_autor(session: Session, nome: str) -> list[Livro]:
    query = (
        select(Livro).where(Livro.autores.any(Autor.nome == nome)).options(selectinload(Livro.autores)).order_by(Livro.titulo)
    )
    livros = list(session.scalars(query).all())
    return livros


def remover_leitor(session: Session, leitor_id: int) -> None:
    leitor = session.get(Leitor, leitor_id)
    if leitor is None:
        raise ValueError(f"Leitor {leitor_id} não existe")

    tem_emprestimo = session.scalar(
        select(Emprestimo.id).where(Emprestimo.leitor_id == leitor_id).limit(1)
    )
    if tem_emprestimo is not None:
        raise ValueError(
            f"Não é possível excluir '{leitor.nome}': leitor possui empréstimos registrados"
        )

    session.delete(leitor)
    try:
        session.commit()
    except Exception:
        session.rollback()
        raise

def total_emprestimos_do_leitor(session: Session, leitor_id: int) -> int:
    leitor = session.get(Leitor, leitor_id)
    if leitor is None:
        raise ValueError(f" leitor {leitor_id} não encontrado")
    query = select(func.count(Emprestimo.id)).where(Emprestimo.leitor_id == leitor_id)
    return session.scalar(query) or 0


def devolver_todos_do_leitor(session: Session, leitor_id: int) -> None:
    leitor = session.get(Leitor, leitor_id)
    if leitor is None:
        raise ValueError(f"leitor {leitor_id} inexistente")
    for emp in leitor.emprestimos:
        if emp.devolvido_em is None:
            emp.devolvido_em = datetime.now()
            emp.livro.copias_disponiveis += 1
    try:
        session.commit()
    except Exception:
        session.rollback()
        raise

def listar_autores(session:Session) -> list[Autor]:
    query = select(Autor).order_by(Autor.nome)
    autores = session.scalars(query).all()
    return list(autores)


def listar_leitores(session:Session) -> list[Leitor]:
    return session.scalars(select(Leitor)).all()


if __name__=="__main__":
    with SessionLocal() as session:
        #print(listar_emprestimos_detalhe(session))
        #print(livros_para_relatorio(session))
        #print(adicionar_autor(session,1,3))
        #print(livros_do_autor(session, "Machado de Assis"))
        #print(listar_leitores(session))
        #print(remover_leitor(session, 3))
        #print(listar_leitores(session))
        #print(total_emprestimos_do_leitor(session, 1))
        print(livros_para_relatorio(session))
        devolver_todos_do_leitor(session, 2)
        #print(listar_emprestimos_detalhe(session))

      
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\aula-4\database.py`

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine("sqlite:///biblioteca.db", echo=False)

SessionLocal = sessionmaker(bind=engine) # estava Session, o correto é sessionmaker

```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\aula-4\main.py`

```python
import time
from datetime import datetime
import consultas
from database import SessionLocal, engine
from models import Base, Livro
import operacoes as op


def hora(momento: datetime.now) -> str:
    return momento.strftime("%H:%M:%S")


def mostrar_copias(rotulo: str, livro_id: int) -> None:
    with SessionLocal() as session:
        livro = session.get(Livro, livro_id)
        print(f"{rotulo} cópias de '{livro.titulo}': {livro.copias_disponiveis}")


def livros_disponiveis(session) -> list:
    livro_disponivel = consultas.listar_livros_disponiveis(session)
    return livro_disponivel

def buscar_livro(session, trecho:str) -> Livro:
    livro = consultas.buscar_livros_por_titulo(session, trecho)
    return livro

def buscar_leitor(session, email) -> Leitor:
    buscar= consultas.buscar_leitor_por_email(session, email)
    return buscar

def listar_livros(session, pagina:int, tamanho:int) -> list[Livro]:
    lista = consultas.listar_livros_pagina(session, pagina,tamanho)
    return lista

def emprestimos_ativos(session) -> int:
    emprestimos = consultas.contar_emprestimos_ativos(session)
    return emprestimos

def listar_emprestimos(session) ->list[tuple]:
    return consultas.listar_emprestimos_ativos(session)

def emprestimo_livro(session) -> list[tuple[str,int]]:
    return print(consultas.emprestimos_por_livro(session))

def emprestimo_livro(session, livro_id, leitor_id) -> Emprestimo:
    emprestimo = op.emprestar_livro(session,livro_id, leitor_id)
    print(emprestimo)

def consultar_emprestimo_livros(session):
    livros = consultas.livros_com_emprestimos(session)
    
    for livro in livros:
        print(f"{livro.titulo}: {len(livro.emprestimos)}")


def emprestimos_do_leitor(session, leitor_id):
    emprestimos = consultas.listar_emprestimo_do_leitor(session, leitor_id)
        
    for titulo, emprestado_em, devolvido_em in emprestimos:
        data_emp = emprestado_em.strftime("%d/%m/%Y %H:%M")
        data_dev = devolvido_em.strftime("%d/%m/%Y %H:%M") if devolvido_em else "Em aberto"
        
        print(f"Livro: {titulo} | Emprestado em: {data_emp} | Devolução: {data_dev}")


def historico(session, leitor_id):
    historico_livro = consultas.historico_do_livro(session, leitor_id)
    for nome, emprestado_em, devolvido_em in historico_livro:
        data_emp = emprestado_em.strftime("%d/%m/%Y %H:%M")
        data_dev = devolvido_em.strftime("%d/%m/%Y %H:%M") if devolvido_em else "Em aberto"

        print(f"nome {nome}, data de emprestimo {data_emp}, devolvido em {data_dev}")

def livros_autores(session, nome_autor: str) -> None:
    livros = consultas.livros_do_autor(session, nome_autor)
    print(livros)


def listar_autores(session) -> None:
    autores = consultas.listar_autores(session)
    print(autores)

def lista_de_livros_com_autores(session) ->None:
    for livro in consultas.livros_com_autores(session):
        print(livro.titulo)
        for autor in livro.autores:
            print(" -", autor.nome)

if __name__ == "__main__":
    with SessionLocal() as session:
        #print(livros_disponiveis(session))
        #buscar_livro(session,"vidas")
        #buscar_leitor(session, "bruno@x.com")
        #print(listar_livros(session, 2,2))
        #emprestimos_ativos(session)
        #listar_emprestimos(session)
        #emprestimo_livro(session)
        #Base.metadata.create_all(engine)
        #emprestimo_livro(session, 2,1)
        #consultar_emprestimo_livros(session)
        #emprestimos_do_leitor(session, 2)
        #historico(session, 4)
        #livros_autores(session, "Machado de Assis")
        #listar_autores(session)
        lista_de_livros_com_autores(session)
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\aula-4\models.py`

```python
from datetime import datetime
from typing import Optional

from sqlalchemy import ForeignKey, String,  Column, Table
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship




class Base(DeclarativeBase):
    pass





livro_autor = Table(
    "livro_autor",
    Base.metadata,
    Column("livro_id", ForeignKey("livro.id"), primary_key=True),
    Column("autor_id", ForeignKey("autor.id"), primary_key=True)
    
)



class Autor(Base):
    __tablename__= "autor"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome:Mapped[str] = mapped_column(String(100), unique=True)
    livros: Mapped[list["Livro"]] = relationship(secondary=livro_autor, back_populates="autores")

    def __repr__(self):
        return (
            f"id: {self.id}"
            f"autro: {self.nome},"
        )


class Livro(Base):
    __tablename__ = "livro"

    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(120), unique=True)
    copias_disponiveis: Mapped[int]
    emprestimos: Mapped[list["Emprestimo"]] = relationship(back_populates="livro")
    autores: Mapped[list["Autor"]] = relationship(secondary=livro_autor, back_populates="livros")



    def __repr__(self) -> str:
        return (
            f"Livro(id={self.id}, titulo={self.titulo!r}, "
            f"copias_disponiveis={self.copias_disponiveis})"
        )


class Leitor(Base):
    __tablename__ = "leitor"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)
    emprestimos: Mapped[list["Emprestimo"]] = relationship(back_populates="leitor")



    def __repr__(self):
        return (
            f"Leitor id={self.id}, nome {self.nome}, email {self.email}"
        )
    


class Emprestimo(Base):
    __tablename__ = "emprestimo"

    id: Mapped[int] = mapped_column(primary_key=True)
    livro_id: Mapped[int] = mapped_column(ForeignKey("livro.id"))
    leitor_id: Mapped[int] = mapped_column(ForeignKey("leitor.id")) #nome da tabela estava incorreta com "leitores" 
    emprestado_em: Mapped[datetime] = mapped_column(default=datetime.now) #a função estava com () no datetime.now() capturando o momento que o sistema abriu e não a hora atual
    devolvido_em: Mapped[Optional[datetime]] = mapped_column(default=None)    
    livro: Mapped["Livro"] = relationship(back_populates="emprestimos")
    leitor: Mapped["Leitor"] = relationship(back_populates="emprestimos")

    def __repr__(self):
        return (
            f"data de emprestimo={self.emprestado_em}, para {self.leitor}"
        )

```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\aula-4\operacoes.py`

```python
from datetime import datetime

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models import Emprestimo, Leitor, Livro, Autor


def criar_livro(session: Session, titulo: str, copias_disponiveis: int) -> Livro:
    if copias_disponiveis < 1:
        raise ValueError("É necessário pelo menos uma cópia")

    livro = Livro(titulo=titulo, copias_disponiveis=copias_disponiveis)
    session.add(livro)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise ValueError(f"Título já cadastrado: {titulo}")
    return livro


def criar_leitor(session: Session, nome: str, email: str) -> Leitor:
    leitor = Leitor(nome=nome, email=email)
    session.add(leitor)
    try:
        session.commit()
    except IntegrityError:
        session.rollback() #faltou os parentes do rollback
        raise ValueError(f"E-mail já cadastrado: {email}")
    return leitor


def emprestar_livro(session: Session, livro_id: int, leitor_id: int) -> Emprestimo:
    livro = session.get(Livro, livro_id)
    leitor = session.get(Leitor, leitor_id)
    if leitor is None:
        raise ValueError(f"leitor {leitor_id} não existe")
    if livro is None:
        raise ValueError(f"Livro {livro_id} não encontrado")
    if livro.copias_disponiveis < 1:
        raise ValueError(f"Livro {livro_id} sem cópias disponíveis")
    

    livro.copias_disponiveis -= 1
    emprestimo = Emprestimo(livro=livro, leitor=leitor)
    session.add(emprestimo)
    try:
        session.commit()
    except Exception:
        session.rollback()
        raise
    return emprestimo


def devolver_livro(session: Session, emprestimo_id: int) -> None:
    emprestimo = session.get(Emprestimo, emprestimo_id)
    if emprestimo is None:
        raise ValueError(f"Empréstimo {emprestimo_id} não encontrado")

    livro = session.get(Livro, emprestimo.livro_id)
    if emprestimo.devolvido_em is not None: #estava faltando a verificação se o campo de devolução já estava preenchido para aquela operação, então adicinei a verificação
        raise ValueError(f"devolução já efetuada")
    emprestimo.devolvido_em = datetime.now()
    livro.copias_disponiveis += 1
    try:
        session.commit()
    except Exception:
        session.rollback()
        raise

def remover_livro(session: Session, livro_id: int) -> None:
    livro = session.get(Livro, livro_id)
    if livro is None:
        raise ValueError(f"O livro {livro_id} não existe nos cadastrados.")

    emprestimo_existente = session.scalars(
        select(Emprestimo).where(Emprestimo.livro_id == livro_id)
    ).first()

    if emprestimo_existente is not None:
        raise ValueError("Esse livro já teve empréstimos e não pode ser removido.")

    try:
        session.delete(livro)
        session.commit()
    except Exception:
        session.rollback()
        raise


def criar_autor(session: Session, nome: str) -> Autor:
    autor = Autor(nome=nome)
    session.add(autor)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise
    return autor


def associar_autor(session: Session, titulo_livro: str, nome_autor: str) -> None:
    livro = session.execute(
        select(Livro).where(Livro.titulo == titulo_livro)
    ).scalar_one_or_none()

    autor = session.execute(
        select(Autor).where(Autor.nome == nome_autor)
    ).scalar_one_or_none()

    if livro is None or autor is None:
        raise ValueError("Autor ou livro inexistente")

    if autor not in livro.autores:
        livro.autores.append(autor)
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
            raise
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\aula-4\popular.py`

```python
# popular.py
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import Base
from operacoes import (
    associar_autor,
    criar_autor,
    criar_leitor,
    criar_livro,
    emprestar_livro,
)

Base.metadata.create_all(engine)


def popular_autores_e_livros(session: Session) -> None:
    criar_livro(session=session, titulo="Antologia de Contos", copias_disponiveis=2)

    dados_autores = {
        "Machado de Assis": ["Dom Casmurro", "Memórias Póstumas", "Antologia de Contos"],
        "Aluísio Azevedo": ["O Cortiço"],
        "Graciliano Ramos": ["Vidas Secas", "Antologia de Contos"],
        "Jorge Amado": ["Capitães da Areia"],
        "José de Alencar": ["Iracema"],
    }

    for nome_autor, livros in dados_autores.items():
        criar_autor(session, nome_autor)
        for titulo_livro in livros:
            associar_autor(session, titulo_livro, nome_autor)


with SessionLocal() as session:
    livro1 = criar_livro(session=session, titulo="Dom Casmurro", copias_disponiveis=3)
    livro2 = criar_livro(session=session, titulo="Memórias Póstumas", copias_disponiveis=2)
    livro3 = criar_livro(session=session, titulo="O Cortiço", copias_disponiveis=1)
    livro4 = criar_livro(session=session, titulo="Vidas Secas", copias_disponiveis=4)
    livro5 = criar_livro(session=session, titulo="Capitães da Areia", copias_disponiveis=2)
    livro6 = criar_livro(session=session, titulo="Iracema", copias_disponiveis=1)

    leitor1 = criar_leitor(session=session, nome="Ana", email="ana@x.com")
    leitor2 = criar_leitor(session=session, nome="Bruno", email="bruno@x.com")
    leitor3 = criar_leitor(session=session, nome="Carla", email="Carla@x.com")
    leitor4 = criar_leitor(session=session, nome="Diego", email="Diego@x.com")

    emprestar_livro(session=session, livro_id=livro1.id, leitor_id=leitor1.id)
    emprestar_livro(session=session, livro_id=livro3.id, leitor_id=leitor1.id)
    emprestar_livro(session=session, livro_id=livro1.id, leitor_id=leitor2.id)
    emprestar_livro(session=session, livro_id=livro4.id, leitor_id=leitor2.id)
    emprestar_livro(session=session, livro_id=livro1.id, leitor_id=leitor3.id)
    emprestar_livro(session=session, livro_id=livro6.id, leitor_id=leitor3.id)
    emprestar_livro(session=session, livro_id=livro2.id, leitor_id=leitor4.id)
    emprestar_livro(session=session, livro_id=livro4.id, leitor_id=leitor4.id)

    popular_autores_e_livros(session)

print("Banco populado com sucesso!")
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\aula-4\seed.py`

```python
from requests import Session

import operacoes as op


def popular_autores_e_livros(session: Session) -> None:
    # 1. Acrescenta o novo livro (ajuste o nome do parâmetro de cópias se necessário)
    op.criar_livro(session, titulo="Antologia de Contos", copias=2)

    # 2. Mapeia autores e seus livros conforme o enunciado
    dados_autores = {
        "Machado de Assis": ["Dom Casmurro", "Memórias Póstumas", "Antologia de Contos"],
        "Aluísio Azevedo": ["O Cortiço"],
        "Graciliano Ramos": ["Vidas Secas", "Antologia de Contos"],
        "Jorge Amado": ["Capitães da Areia"],
        "José de Alencar": ["Iracema"],
    }

    # 3. Cria cada autor e associa aos livros
    for nome_autor, livros in dados_autores.items():
        op.criar_autor(session, nome_autor)
        for titulo_livro in livros:
            op.associar_autor(session, titulo_livro, nome_autor)
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\projeto-biblioteca\database.py`

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine("sqlite:///biblioteca.db", echo=True)

SessionLocal = sessionmaker(bind=engine)
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\projeto-biblioteca\main.py`

```python
from database import SessionLocal, engine
from models import Base, Livro
from operacoes import criar_livro, criar_leitor, emprestar_livro, devolver_livro


def mostrar_copias(rotulo: str, livro_id: int) -> None:
    with SessionLocal() as session:
        livro = session.get(Livro, livro_id)                    
        print(f"{rotulo} cópias: {livro.copias_disponiveis}")


if __name__ == "__main__":
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    # ETAPA 1: criar 1 livro (2 cópias) e 2 leitores
    with SessionLocal() as session:
        livro = criar_livro(session=session, titulo="mochileiro", copias_disponiveis=2)
        leitor1 = criar_leitor(session=session, nome="allan", email="allan@x.com")
        leitor2 = criar_leitor(session=session, nome="claud", email="claud@x.com")
        livro_id, leitor1_id, leitor2_id = livro.id, leitor1.id, leitor2.id     # ids DENTRO do with
    print("ETAPA 1: ids", livro_id,leitor1_id,leitor2_id)

    # ETAPA 2: título repetido
    with SessionLocal() as session:
        try:
            criar_livro(session=session, titulo="mochileiro", copias_disponiveis=1)
        except ValueError as erro:
            print("ETAPA 2:", erro)

    with SessionLocal() as session:
        try:
            criar_livro(session=session, titulo="teste de copia", copias_disponiveis=0)
        except ValueError as erro:
            print("ETAPA 3", erro)

    # ETAPA 3: livro com 0 cópias
    # ETAPA 4: emprestar ao leitor 1 e mostrar_copias(...)
    # ETAPA 5: emprestar para leitor 999 e mostrar_copias(...)
    # ETAPA 6: emprestar ao leitor 2 e tentar um terceiro empréstimo
    # ETAPA 7: devolver o primeiro empréstimo e mostrar_copias(...)
    # ETAPA 8: devolver o mesmo de novo e mostrar_copias(...)
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\projeto-biblioteca\models.py`

```python
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, ForeignKey
from datetime import datetime
from typing import Optional


class Base (DeclarativeBase):
    pass

class Livro(Base):
    __tablename__="livro"
    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(120), unique=True)
    copias_disponiveis: Mapped[int]

class Leitor(Base):
    __tablename__="leitor"
    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)

class Emprestimo(Base):
    __tablename__="emprestimo"
    id: Mapped[int] = mapped_column(primary_key=True)
    livro_id: Mapped[int] = mapped_column(ForeignKey("livro.id"))
    leitor_id: Mapped[int] = mapped_column(ForeignKey("leitor.id"))
    emprestado_em: Mapped[datetime] = mapped_column(default=datetime.now)
    devolvido_em: Mapped[Optional[datetime]]

```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\projeto-biblioteca\operacoes.py`

```python
from sqlalchemy.orm import Session
from models import Livro, Leitor, Emprestimo
from datetime import datetime
from sqlalchemy.exc import IntegrityError

def criar_livro(session: Session, titulo: str, copias_disponiveis: int) -> Livro:
    if  copias_disponiveis <1 :
        raise ValueError("é necessário pelo menos uma copia")
    
    livro = Livro(titulo=titulo, copias_disponiveis=copias_disponiveis)
    session.add(livro)
    try:
        session.commit()
        return livro
    except IntegrityError:
        session.rollback()
        raise ValueError(f"titulo {titulo} já existente")
    

def criar_leitor(session: Session, nome:str, email:str) -> Leitor:
    leitor = Leitor(nome=nome, email=email)
    session.add(leitor)
    try:
        session.commit()
        return leitor
    except IntegrityError:
        session.rollback()
        raise ValueError(f"email {email} já cadastrado")
    

def emprestar_livro(session:Session, livro_id: int, leitor_id:int) -> Emprestimo:
   
    livro = session.get(Livro, livro_id)
    leitor = session.get(Leitor, leitor_id)

    if livro is None:
        raise ValueError(f"Livro {livro_id}não encontrado")
    if leitor is None:
        raise ValueError(f"Leitor {leitor_id} não encontrado")
    if livro.copias_disponiveis < 1:
        raise ValueError(f"O livro {livro_id} não tem copias disponíveis")

    livro.copias_disponiveis -= 1
    emprestimo = Emprestimo(livro_id=livro_id, leitor_id=leitor_id)
    session.add(emprestimo)
    try:
        session.commit()
    except Exception:
        session.rollback()
        raise
    return emprestimo

     

def devolver_livro(session: Session, emprestimo_id: int) -> None:
    emprestimo = session.get(Emprestimo, emprestimo_id)
    if emprestimo is None:
        raise ValueError(f"emprestimo {emprestimo_id} não existe")
    if emprestimo.devolvido_em is not None:
        raise ValueError(f"emprestimo {emprestimo_id} já devolvido")

    livro = session.get(Livro, emprestimo.livro_id)
    emprestimo.devolvido_em = datetime.now()
    livro.copias_disponiveis += 1

    try:
        session.commit()
    except Exception:
        session.rollback()
        raise



```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\projeto-biblioteca\atividade-b\database.py`

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine("sqlite:///biblioteca.db", echo=False)

SessionLocal = sessionmaker(bind=engine) # estava Session, o correto é sessionmaker
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\projeto-biblioteca\atividade-b\main.py`

```python
import time
from datetime import datetime

from database import SessionLocal, engine
from models import Base, Livro
from operacoes import criar_leitor, criar_livro, devolver_livro, emprestar_livro


def hora(momento: datetime.now) -> str:
    return momento.strftime("%H:%M:%S")


def mostrar_copias(rotulo: str, livro_id: int) -> None:
    with SessionLocal() as session:
        livro = session.get(Livro, livro_id)
        print(f"{rotulo} cópias de '{livro.titulo}': {livro.copias_disponiveis}")


if __name__ == "__main__":
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    # ETAPA 1: cadastros iniciais
    with SessionLocal() as session:
        livro1 = criar_livro(session=session, titulo="Dom Casmurro", copias_disponiveis=2)
        livro2 = criar_livro(session=session, titulo="Memórias Póstumas", copias_disponiveis=3)
        leitor1 = criar_leitor(session=session, nome="Ana", email="ana@x.com")
        leitor2 = criar_leitor(session=session, nome="Bruno", email="bruno@x.com")
        livro1_id, livro2_id = livro1.id, livro2.id
        leitor1_id, leitor2_id = leitor1.id, leitor2.id
    print("ETAPA 1: cadastros feitos")

    # ETAPA 2: novo leitor, depois de uma tentativa com e-mail repetido
    with SessionLocal() as session:
        try:
            criar_leitor(session=session, nome="Intruso", email="ana@x.com")
        except ValueError as erro:
            print("ETAPA 2: cadastro recusado ->", erro)
        carla = criar_leitor(session=session, nome="Carla", email="carla@x.com")
        print("ETAPA 2: leitora cadastrada ->", carla.nome)

    # ETAPA 3: primeiro empréstimo
    with SessionLocal() as session:
        emp1 = emprestar_livro(session=session, livro_id=livro1_id, leitor_id=leitor1_id)
        print(f"ETAPA 3: emprestado às {hora(emp1.emprestado_em)} (agora são {hora(datetime.now())})")
    emp1_id = emp1.id

    time.sleep(2)

    # ETAPA 4: segundo empréstimo, 2 segundos depois
    with SessionLocal() as session:
        emp2 = emprestar_livro(session=session, livro_id=livro1_id, leitor_id=leitor2_id)
        print(f"ETAPA 4: emprestado às {hora(emp2.emprestado_em)} (agora são {hora(datetime.now())})")
    mostrar_copias("ETAPA 4:", livro1_id)

    # ETAPA 5: terceiro empréstimo do mesmo livro (que só tinha 2 cópias)
    with SessionLocal() as session:
        try:
            emprestar_livro(session=session, livro_id=livro1_id, leitor_id=leitor1_id)
            print("ETAPA 5: empréstimo realizado")
        except ValueError as erro:
            print("ETAPA 5: empréstimo recusado ->", erro)

    # ETAPA 6: empréstimo para o leitor número 999
    with SessionLocal() as session:
        try:
            emprestar_livro(session=session, livro_id=livro2_id, leitor_id=999)
            print("ETAPA 6: empréstimo realizado para o leitor 999")
        except ValueError as erro:
            print("ETAPA 6: empréstimo recusado ->", erro)
    mostrar_copias("ETAPA 6:", livro2_id)

    # ETAPA 7: devolução, registrada duas vezes por engano
    with SessionLocal() as session:
        devolver_livro(session=session, emprestimo_id=emp1_id)
        print("ETAPA 7: primeira devolução registrada")
    mostrar_copias("ETAPA 7:", livro1_id)

    with SessionLocal() as session:
        try:
            devolver_livro(session=session, emprestimo_id=emp1_id)
            print("ETAPA 7: segunda devolução registrada")
        except ValueError as erro:
            print("ETAPA 7: devolução recusada ->", erro)
    mostrar_copias("ETAPA 7:", livro1_id)
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\projeto-biblioteca\atividade-b\models.py`

```python
from datetime import datetime
from typing import Optional

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Livro(Base):
    __tablename__ = "livro"

    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(120), unique=True)
    copias_disponiveis: Mapped[int]


class Leitor(Base):
    __tablename__ = "leitor"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)


class Emprestimo(Base):
    __tablename__ = "emprestimo"

    id: Mapped[int] = mapped_column(primary_key=True)
    livro_id: Mapped[int] = mapped_column(ForeignKey("livro.id"))
    leitor_id: Mapped[int] = mapped_column(ForeignKey("leitor.id")) #nome da tabela estava incorreta com "leitores" 
    emprestado_em: Mapped[datetime] = mapped_column(default=datetime.now) #a função estava com () no datetime.now() capturando o momento que o sistema abriu e não a hora atual
    devolvido_em: Mapped[Optional[datetime]]
```

---

## Ficheiro: `.\11-apis-web-fastapi\orm-sqlalchemy\projeto-biblioteca\atividade-b\operacoes.py`

```python
from datetime import datetime

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models import Emprestimo, Leitor, Livro


def criar_livro(session: Session, titulo: str, copias_disponiveis: int) -> Livro:
    if copias_disponiveis < 1:
        raise ValueError("É necessário pelo menos uma cópia")

    livro = Livro(titulo=titulo, copias_disponiveis=copias_disponiveis)
    session.add(livro)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise ValueError(f"Título já cadastrado: {titulo}")
    return livro


def criar_leitor(session: Session, nome: str, email: str) -> Leitor:
    leitor = Leitor(nome=nome, email=email)
    session.add(leitor)
    try:
        session.commit()
    except IntegrityError:
        session.rollback() #faltou os parentes do rollback
        raise ValueError(f"E-mail já cadastrado: {email}")
    return leitor


def emprestar_livro(session: Session, livro_id: int, leitor_id: int) -> Emprestimo:
    livro = session.get(Livro, livro_id)
    leitor = session.get(Leitor, leitor_id)
    if leitor is None:
        raise ValueError(f"leitor {leitor_id} não existe")
    if livro is None:
        raise ValueError(f"Livro {livro_id} não encontrado")
    if livro.copias_disponiveis < 1:
        raise ValueError(f"Livro {livro_id} sem cópias disponíveis")
    

    livro.copias_disponiveis -= 1
    emprestimo = Emprestimo(livro_id=livro_id, leitor_id=leitor_id)
    session.add(emprestimo)
    try:
        session.commit()
    except Exception:
        session.rollback()
        raise
    return emprestimo


def devolver_livro(session: Session, emprestimo_id: int) -> None:
    emprestimo = session.get(Emprestimo, emprestimo_id)
    if emprestimo is None:
        raise ValueError(f"Empréstimo {emprestimo_id} não encontrado")

    livro = session.get(Livro, emprestimo.livro_id)
    if emprestimo.devolvido_em is not None: #estava faltando a verificação se o campo de devolução já estava preenchido para aquela operação, então adicinei a verificação
        raise ValueError(f"devolução já efetuada")
    emprestimo.devolvido_em = datetime.now()
    livro.copias_disponiveis += 1
    try:
        session.commit()
    except Exception:
        session.rollback()
        raise
```

---

## Ficheiro: `.\11-apis-web-fastapi\prova\desafio.py`

```python
from fastapi import FastAPI, Header, Depends, status, HTTPException
from pydantic import BaseModel, Field


app = FastAPI()


class NovoPedidoSchema(BaseModel):
    produto: str = Field(min_length=3)
    valor: float = Field(gt=0)

CLIENTES = {1: "Ana", 2: "Bruno"}
CREDITOS = {1: 500.0, 2: 0.0}


def obter_cliente_autenticado(x_cliente_id: int = Header(...)):
    if x_cliente_id not in CLIENTES:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="cliente não identificado"
        )

    return x_cliente_id


    
def verificar_limite_credito(cliente_id: int = Depends(obter_cliente_autenticado)):
    if CREDITOS[cliente_id] <=0:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="cliente sem limite de credito para novos pedidos"
        )

    return cliente_id


@app.post("/pedidos", status_code=status.HTTP_201_CREATED)
def criando_pedido(
    pedido: NovoPedidoSchema,
    cliente_id: int = Depends(verificar_limite_credito)
):
    return {
        "mensagem": "Pedido criado com sucesso",
        "cliente_id": cliente_id,
        "produto": pedido.produto,
        "valor": pedido.valor
    }
```

---

## Ficheiro: `.\11-apis-web-fastapi\prova\herdado.py`

```python
"""from fastapi import FastAPI, Header

app = FastAPI()

ASSINATURAS = {101: {"status": "ativa", "plano": "premium"}}


@app.delete("/assinaturas/{id_assinatura}")
def cancelar_assinatura(id_assinatura: int, token: str = Header(None)):
    if token is None or token != "secret-token-123":
        return {"erro": "Nao autorizado", "code": 401}

    if id_assinatura not in ASSINATURAS:
        return {"erro": "Assinatura nao encontrada", "code": 404}

    if ASSINATURAS[id_assinatura]["status"] == "cancelada":
        return {"erro": "Assinatura ja cancelada anteriormente", "code": 400}

    ASSINATURAS[id_assinatura]["status"] = "cancelada"

    return {"mensagem": "Assinatura cancelada com sucesso"}"""


from fastapi import FastAPI, Header, HTTPException, status, Depends

app = FastAPI()

ASSINATURAS = {101: {"status": "ativa", "plano": "premium"}}


def validar_token(token: str = Header(...)) -> str:
    if token is None or token != "secret-token-123":
        raise HTTPException(
            status_code= status.HTTP_401_UNAUTHORIZED,
            detail="não autorizado"
        )

def validacao_assinatura_cancelamento(id_assinatura):
    if id_assinatura not in ASSINATURAS:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Assinatura não encontrada"
        )
    if ASSINATURAS[id_assinatura]["status"] == "cancelada":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Assinatura já cancelada"
        )
    


@app.delete("/assinaturas/{id_assinatura}",dependencies= [Depends(validar_token)], status_code=status.HTTP_200_OK)

def cancelar_assinatura(id_assinatura: int):
    validacao_assinatura_cancelamento(id_assinatura)
    ASSINATURAS[id_assinatura]["status"] = "cancelada"
    return {
        "sucesso": True,
        "mensagem": "Assinatura cancelada com sucesso"}
```

---

## Ficheiro: `.\11-apis-web-fastapi\pydantic\itemSchema.py`

```python
from pydantic import BaseModel, Field

class ItemSchema(BaseModel):
    nome: str
    preco: float = Field(gt=0)
    quantidade: int = Field(ge=1)

class PedidoSchema(BaseModel):
    id: int
    itens: list[ItemSchema]


    def calcular_total(self) -> float:
        return sum(item.quantidade * item.preco for item in self.itens)



if __name__ == "__main__":
    item1 = ItemSchema(nome="Teclado", preco=150.0, quantidade=2)
    item2 = ItemSchema(nome="Mouse", preco=80.0, quantidade=1)
    
    pedido = PedidoSchema(id=1001, itens=[item1, item2])
    print(f"Pedido #{pedido.id} | Total: R$ {pedido.calcular_total():.2f}")
```

---

## Ficheiro: `.\11-apis-web-fastapi\pydantic\prova2.py`

```python
from pydantic import BaseModel, Field, ValidationError
from typing import Literal
from fastapi import FastAPI


class TransacaoSchema(BaseModel):
    descricao: str = Field(min_length=3)
    valor: float = Field(gt=0)
    tipo : Literal["ENTRADA", "SAIDA"]


app = FastAPI()

@app.post("/transacao", status_code=201)
def nova_transacao(transacao: TransacaoSchema):
    if transacao.tipo == "SAIDA":
        return {"mensagem": "tranferencia bem sucedida",
                "taxa": transacao.valor *1.02}
    else:
        return {"mensagem": "Tranferencia Recebida",
                "valor": transacao.valor }

```

---

## Ficheiro: `.\11-apis-web-fastapi\pydantic\UsuarioSchema.py`

```python
from pydantic import BaseModel, Field, ValidationError

class UsuarioSchema(BaseModel):
    nome: str = Field(min_length=3)
    idade: int = Field(gt=0)
    email: str
    ativo: bool = True




if __name__ == "__main__":
    print("--- Testando Exercício 1 ---")
    try:
        user = UsuarioSchema(nome="Alice", idade=25, email="alice@email.com")
        print("Usuário Válido:", user.model_dump())
        
        # Teste de falha:
        user_err = UsuarioSchema(nome="Al", idade=0, email="erro")
    except ValidationError as e:
        print("Erro de validação capturado corretamente!\n")
```

---

## Ficheiro: `.\11-apis-web-fastapi\pydantic\relatorio\relatorioFinanceiro.py`

```python
from pydantic import BaseModel, Field
from fastapi import FastAPI, HTTPException, status

app = FastAPI()



class FiltroRelatorioSchema(BaseModel):
    data_inicial: str
    data_fim: str
    valor_minimo: float = Field(default=0.0, ge=0)


@app.post("/relatorios/financeiro")
def relatorio_financeiro(filtro: FiltroRelatorioSchema):
    if filtro.data_inicial >= filtro.data_fim :
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A data inicial deve ser menor que a data final"
        )

    return {
        "mensagem": "Relatório financeiro gerado com sucesso", 
        "dados_filtro": filtro.model_dump(),
    }
    
```

---

## Ficheiro: `.\11-apis-web-fastapi\revisao\revisao.py`

```python
from fastapi import FastAPI, status
from pydantic import BaseModel, Field

app = FastAPI()
LIVROS: list[dict] = []

class livroSchame(BaseModel):
    titulo: str = Field(min_length=2)
    autor: str


class livroOutSchemae(BaseModel):
    id: int
    titulo: str
    autor: str


@app.post("/livro", status_code=status.HTTP_201_CREATED, response_model=livroOutSchemae)
def add(d: livroSchame):
    novo_livro = {"id":len(LIVROS)+1, **d.model_dump()}
    LIVROS.append(novo_livro)
    return novo_livro
```

---

## Ficheiro: `.\11-apis-web-fastapi\tratamento-erros-http\API.py`

```python
from typing import Annotated
from fastapi import FastAPI, HTTPException, status, Depends, Header
from BD import selectProduto, atualizarEstoque

app = FastAPI()

def parametro_paginacao(skip: int = 0, limit: int = 10):
    if skip < 0:
        raise HTTPException(
            status_code= status.HTTP_400_BAD_REQUEST,
            detail=f"o parametro 'skip' não pode ser negativo"
        )

    if limit <= 0 or limit >50:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"o parametro 'limit' deve está entre 1 e 50"
        )

    return {
        "skip": skip,
        "limit": limit
    }





@app.get("/produtos/{nome}")
def buscarProduto(nome: str):
    produto = selectProduto(nome)
    if not produto:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail=f"produto {nome} não encontrado"
        )
    return {"produto": produto }

@app.patch("/produtos/{nome}/baixar")
def retiradaEstoque(nome: str, quantidade: int ):
    produto = selectProduto(nome)
    if not produto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produto '{nome}' não encontrado",
        )
    estoque_atual = produto[0][1]
    if quantidade > estoque_atual:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Quantidade indisponível. Estoque atual: {estoque_atual}",
        )
    novo_estoque = estoque_atual - quantidade
    atualizarEstoque(nome, novo_estoque)
    return{
            "mensagem": "produto alterado com sucesso",
            "produto": nome,
            "estoque": novo_estoque}


@app.get("/itens")
def obter_itens(paginacao: dict = Depends (parametro_paginacao)):
    todos_os_itens = list(range(1, 101))
    skip = paginacao["skip"]
    limit = paginacao["limit"]

    itens_paginados = todos_os_itens[skip : skip + limit]

    return {
        "total": len(todos_os_itens),
        "skip": skip,
        "limit": limit,
        "itens": itens_paginados,
    }
```

---

## Ficheiro: `.\11-apis-web-fastapi\tratamento-erros-http\BD.py`

```python
import sqlite3

con = sqlite3.connect("bancoSimulado")
cur = con.cursor()

def criandotabela():
    cur.execute("CREATE TABLE IF NOT EXISTS estoque(nome, quantidade,preco)")

def inserindoDados():
    cur.execute("""INSERT INTO estoque VALUES ('Notebook',5,3500.0),('Mouse',20,80.00)""")
    con.commit()

def selectProduto(nome):
    res = cur.execute("SELECT * FROM estoque WHERE nome = ?",(nome,))
    return res.fetchall()
    
def atualizarEstoque(nome,quantidade):
    cur.execute("""UPDATE estoque SET quantidade = ? WHERE nome = ?""", (quantidade,nome))

atualizarEstoque("Notebook", 2)
print(selectProduto("Notebook"))
```

---

## Ficheiro: `.\projeto-biblioteca-fastapi\app\database.py`

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker, DeclarativeBase


SQLALCHEMY_DATABASE_URL = "sqlite:///./biblioteca.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

---

## Ficheiro: `.\projeto-biblioteca-fastapi\app\models.py`

```python
from datetime import datetime
from typing import Optional

from app.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String,Column, ForeignKey, Integer, Table

livro_autor = Table (
    "livro_autor",
    Base.metadata,
    Column("livro_id", Integer, ForeignKey("livro.id"), primary_key=True),
    Column("autor_id", Integer, ForeignKey("autor.id"), primary_key=True),
)

class Autor(Base):
    __tablename__="autor"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(100), unique=True)
    
    livro: Mapped[list["Livro"]] = relationship(secondary=livro_autor, back_populates="autores")


class Livro(Base):
    __tablename__="livro"
    id:Mapped[int] = mapped_column(primary_key=True)
    titulo:Mapped[str] = mapped_column(String(120), unique=True)
    copias_disponiveis:Mapped[int]
    emprestimo: Mapped[list["Emprestimo"]] = relationship(back_populates="livro")
    
    autores: Mapped[list["Autor"]] = relationship(secondary=livro_autor, back_populates="livro")


class Leitor(Base):
    __tablename__="leitor"
    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)
    emprestimo: Mapped[list["Emprestimo"]] =  relationship(back_populates="leitor")

class Emprestimo(Base):
    __tablename__="emprestimo"
    id: Mapped[int] = mapped_column(primary_key=True)
    livro_id: Mapped[int] = mapped_column(ForeignKey("livro.id"))
    leitor_id: Mapped[int] = mapped_column(ForeignKey("leitor.id"))
    emprestado_em: Mapped[datetime] = mapped_column(default=datetime.now)
    devolvido_em: Mapped[Optional[datetime]] = mapped_column(default=None)

    livro: Mapped["Livro"] =  relationship(back_populates="emprestimo")

    leitor: Mapped["Leitor"] =  relationship(back_populates="emprestimo")
```

---

## Ficheiro: `.\projeto-biblioteca-fastapi\app\schemas.py`

```python
from pydantic import BaseModel,Field, ConfigDict
from datetime import datetime


class AutorCreate(BaseModel):
    nome: str = Field(min_length=2, max_length=200)

class AutorResponse(AutorCreate):
    id: int 
    model_config = ConfigDict(from_attributes=True)


class LivroCreate(BaseModel):
    titulo: str = Field(min_length=2, max_length=120)
    copias_disponiveis: int = Field(ge=1)

class LivroUpdate(BaseModel):
    titulo: str | None = Field(default=None, min_length=2, max_length=120)
    copias_disponiveis: int| None = Field(default=None, ge=0)

class LivroResponse(BaseModel):
    id: int
    titulo: str
    copias_disponiveis: int
    autores: list[AutorResponse] = []
    model_config = ConfigDict(from_attributes=True)

class LeitorCreate(BaseModel):
    nome: str = Field(min_length=2)
    email: str = Field(min_length=5)

class LeitorUpdate(BaseModel):
    nome: str | None = Field(default=None, min_length=2)
    email: str | None = Field(default=None, min_length=5)

class LeitorResponse(LeitorCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)

class EmprestimoCreate(BaseModel):
    livro_id: int = Field(gt=0)
    leitor_id: int = Field(gt=0)

class EmprestimoResponse(EmprestimoCreate):
    emprestado_em: datetime
    devolvido_em: datetime | None = None
    model_config = ConfigDict(from_attributes=True)

```

---

## Ficheiro: `.\projeto-biblioteca-fastapi\app\service.py`

```python
from datetime import datetime
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload
from app.models import Autor, Leitor, Emprestimo,Livro
from app.schemas import AutorCreate, LeitorCreate, LeitorUpdate, LivroCreate, LivroUpdate


def criar_autor(db: Session, dados: AutorCreate) -> Autor:
    autor = Autor(nome = dados.nome)
    db.add(autor)
    try:
        db.commit()  
        return autor
    except Exception:
        db.rollback()
        raise ValueError("autor já cadastrado")


def listar_autores(db: Session, skip: int = 0, limit:int = 10 ) -> list[Autor]:
    query = select(Autor).order_by(Autor.nome).offset(skip).limit(limit)

    return (list(db.scalars(query).all))

def criar_livro(db: Session, dados: LivroCreate) -> Livro:
    livro = Livro(**dados.model_dump())
    db.add(livro)

    try:
        db.commit()
        return livro
    except IntegrityError:
        db.rollback()
        raise ValueError("livro já cadastrado")

def listar_livros(db:Session, skip: int = 0, limit:int = 10, apenas_disponiveis : bool = False) -> list[Livro]:
    query = select(Livro).options(selectinload(Livro.autores)).order_by(Livro.titulo).offset(skip).limit(limit)

    if apenas_disponiveis:
       query =  query.where(Livro.copias_disponiveis >0)

    return list(db.scalars(query).all())

def buscar_livro_por_id(db: Session, livro_id: int) -> Livro:
    query = select(Livro).where(Livro.id == livro_id).options(selectinload(Livro.autores))

    livro = db.scalar(query)

    if livro is None:
        raise ValueError(f"id do livro {livro_id} não encontrado")

    return livro 

def atualizar_livro(db:Session, livro_id, dados: LivroUpdate) -> Livro:
    livro = buscar_livro_por_id(db,livro_id)
    atualizar = dados.model_dump(exclude_unset=True)
```

---

## Ficheiro: `.\projeto-biblioteca-fastapi\app\__init__.py`

```python

```

---

## Ficheiro: `.\projeto-biblioteca-fastapi\app\routers\__init__.py`

```python

```

---

## Ficheiro: `.\projeto-final-api-flask\API.py`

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

## Ficheiro: `.\projeto-final-api-flask\Cliente.py`

```python
class Cliente:

    def __init__ (self,nome,email,telefone):
        self.nome = nome
        self.email = email
        self.telefone = telefone
```

---

## Ficheiro: `.\projeto-final-api-flask\DataBase.py`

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

## Ficheiro: `.\projeto-final-api-flask\Pacote.py`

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

## Ficheiro: `.\projeto-final-api-flask\Proposta.py`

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

## Ficheiro: `.\projeto-final-api-flask\requisicao.py`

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

## Ficheiro: `.\projeto-final-api-flask\teste_proposta.py`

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

## Ficheiro: `.\projeto-final-api-flask\herdado\APIHerdada.py`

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

