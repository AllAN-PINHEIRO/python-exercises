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