total_convidados = 0
total_festa = 0.0

while True:
    nome = input("Nome do convidado: ").strip()
    valor = float(input(f"Valor de kit de {nome} (R$): "))

    total_convidados += 1
    total_festa += valor

    while True:
        resposta = input("Deseja adicionar mais convidados (s/n): ").strip().lower()
        if resposta in ("s", "sim", "n", "nao", "não"):
            break
        print("Resposta inválida. Digite 's' ou 'n'.")

    if resposta in ("n", "nao", "não"):
        break

# Regra de desconto
desconto = 0.0
if total_festa > 500:
    desconto = total_festa * 0.10

total_a_pagar = total_festa - desconto

print("\n===== RESUMO DA FESTA =====")
print(f"Convidados cadastrados: {total_convidados}")
print(f"Subtotal: R$ {total_festa:.2f}")
if desconto > 0:
    print(f"Desconto de 10%: -R$ {desconto:.2f}")
print(f"Total a pagar: R$ {total_a_pagar:.2f}")