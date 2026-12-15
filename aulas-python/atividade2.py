#Crie um programa que verifique se um usuário possui saldo suficiente para realizar uma compra. Considere:
#o Saldo mínimo necessário: 100. Implemente as estruturas que achar necessário; input( ), if-elif-else, match-case etc.

#versao 1
saldo = float(input("Digite o seu saldo: "))

if saldo >= 100:
    print("Saldo suficiente para realizar a compra!")
else:
    print("Saldo insuficiente para realizar a compra.")