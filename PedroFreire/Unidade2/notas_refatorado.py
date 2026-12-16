# Versão refatorada com apoio do ChatGPT (Unidade 2)
import math


def processar_notas(notas):
    # Verifica se a lista está vazia
    if not notas:
        raise ValueError("A lista de notas está vazia.")

    # Valida todas as notas antes de realizar os cálculos
    erros = []

    for indice, nota in enumerate(notas, start=1):
        if isinstance(nota, bool) or not isinstance(nota, (int, float)):
            erros.append(f"Nota na posição {indice} não é numérica.")
        elif not math.isfinite(nota):
            erros.append(f"Nota na posição {indice} não é um número válido.")
        elif nota < 0 or nota > 10:
            erros.append(f"Nota na posição {indice} está fora do intervalo de 0 a 10.")

    if erros:
        raise ValueError("\n".join(erros))

    # Realiza os cálculos
    media = sum(notas) / len(notas)
    maior = max(notas)
    menor = min(notas)

    aprovados = 0

    for nota in notas:
        if nota >= 7:
            aprovados += 1

    return media, maior, menor, aprovados


# Casos de teste
casos_de_teste = [
    ("Caso normal", [7, 5, 9, 4]),
    ("Caso limite", []),
    ("Caso de erro", [7, "abc", 11])
]

for nome, notas in casos_de_teste:
    print(f"\n{nome}")

    try:
        media, maior, menor, aprovados = processar_notas(notas)

        print(f"Média: {media:.2f}")
        print(f"Maior nota: {maior}")
        print(f"Menor nota: {menor}")
        print(f"Quantidade de aprovados: {aprovados}")

    except ValueError as erro:
        print(f"ERRO: {erro}")
