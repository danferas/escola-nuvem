def calcular_media(notas):
    total = sum(notas)
    return total / len(notas)

def verificar_aprovacao(media):
    if media >= 7:
        return "Aprovado"
    else:
        return "Reprovado"

notas_aluno = [8, 7, 9, 6]
media = calcular_media(notas_aluno)
status = verificar_aprovacao(media)

print(f"Média: {media}")
print(f"Status: {status}")
