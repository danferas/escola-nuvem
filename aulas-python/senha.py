senha_correta = "escola_nuvem"
tentativas = 0

while tentativas < 3:
    #for tentativas in range(3):
        senha_digitada = input("Digite a senha: ")
        
        if senha_digitada == senha_correta:
            print("Acesso concedido! Bem-vindo(a)!")
            break
        
        else:
            tentativas += 1
            if tentativas < 3:
                print("Senha incorreta. Tente novamente.")

if tentativas == 3:
   print("Acesso bloqueado.")
