def obter_media(notas):
    soma = sum(notas)
    return soma / len(notas)

lista_notas = [8, 7, 9, 6]
resultado = obter_media(lista_notas)

print(f"Média: {resultado}")

def aprovacao(media):
    if media >= 7:
        return "Aprovado"
    else:
        return "Reprovado"

status = aprovacao(resultado)
print(f"Status: {status}")