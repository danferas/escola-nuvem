cadastro_ativo = True
permissao_admin = False

if cadastro_ativo == True:
  print("Usuário localizado no sistema.")

  if permissao_admin == True:
    print("Acesso concedido ao console AWS com privilégios totais!")
  else:
    print("Acesso concedido apenas para leitura de instâncias.")

else:
  print("Usuário bloqueado. Procure o Administrador da Nuvem.")