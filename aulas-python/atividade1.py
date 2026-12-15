#Crie um programa que verifique se um número armazenado ou digitado em uma variável é maior que 20. Caso seja, exiba uma mensagem apropriada.

#versao 1
numero = 20

if numero > 20:
    print("O número é maior que 20")
else:
    print("O número é menor que 20")

#versao 2
numero = int(input("Digite um número: "))

if numero > 20:
    print("O número é maior que 20")
elif numero == 20:
    print("O número é igual a 20")
else:
    print("O número é menor que 20")

#versao 3
numero = int(input("Digite um número: "))

if numero > 20:
    print(f"O número {numero} é maior que 20")
elif numero == 20:
    print(f"O número {numero} é igual a 20")
else:
    print(f"O número {numero} é menor que 20")