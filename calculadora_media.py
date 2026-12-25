# Primeiro projeto prático - Análise e Desenvolvimento de Sistemas
def calcular_media(notas):
    return sum(notas) / len(notas)

notas_semestre = [8.5, 9.0, 9.5]
media_final = calcular_media(notas_semestre)
print(f"Média do semestre: {media_final:.2f}")
