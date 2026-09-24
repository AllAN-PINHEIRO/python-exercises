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