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
