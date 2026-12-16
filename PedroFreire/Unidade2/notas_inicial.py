# Versão inicial gerada com apoio do ChatGPT (Unidade 2)
def processar_notas(notas):
    media = sum(notas) / len(notas)
    maior = max(notas)
    menor = min(notas)

    aprovados = 0

    for nota in notas:
        if nota >= 7:
            aprovados += 1

    return media, maior, menor, aprovados


# Casos de teste da atividade
casos = [
    ("Teste 1 - caso normal", [7, 5, 9, 4]),
    ("Teste 2 - caso limite", []),
    ("Teste 3 - caso de erro", [7, "abc", 11]),
]

for nome, notas in casos:
    print(f"\n{nome}: {notas}")
    try:
        media, maior, menor, aprovados = processar_notas(notas)
        print(f"Média: {media:.2f}")
        print(f"Maior nota: {maior}")
        print(f"Menor nota: {menor}")
        print(f"Quantidade de aprovados: {aprovados}")
    except Exception as erro:
        print(f"ERRO: {type(erro).__name__}: {erro}")
