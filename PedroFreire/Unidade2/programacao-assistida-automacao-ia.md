# Programação Assistida e Automação com IA

## Identificação

- Nome: Pedro Freire de Farias
- RGM: 38300699
- Turma: Tendências em Ciência da Computação – 2026/2
- Data: 15/12/2026
- Ferramenta de IA utilizada: ChatGPT
- Declaração de uso: o ChatGPT gerou o código e apoiou a redação das análises e reflexões, com revisão do estudante. O Claude (Anthropic) foi utilizado na revisão da atividade e na execução dos testes, conferidos pelo estudante.

## 1. Problema

Automatizar o processamento de notas de estudantes, calculando indicadores de desempenho de uma turma sem precisar realizar os cálculos manualmente.

## 2. Entrada

Uma lista contendo notas numéricas de estudantes, com valores esperados entre 0 e 10.

## 3. Processamento

O programa deverá calcular a média das notas, identificar a maior e a menor nota e contar quantos estudantes obtiveram nota igual ou superior a 7, considerando-os aprovados.

## 4. Saída esperada

Apresentar a média da turma, a maior nota, a menor nota e a quantidade de estudantes aprovados.

## 5. Prompt utilizado

```text
PAPEL:
Atue como um desenvolvedor Python experiente e professor de programação, com capacidade de explicar soluções para estudantes iniciantes de Ciência da Computação.

CONTEXTO:
Estou desenvolvendo uma atividade acadêmica sobre programação assistida por Inteligência Artificial e automação. Preciso criar um programa simples que automatize o processamento de notas de estudantes.

PROBLEMA:
Desenvolva um programa que receba uma lista de notas de estudantes e calcule automaticamente a média da turma, a maior nota, a menor nota e a quantidade de estudantes aprovados.

ENTRADA:
Uma lista Python contendo notas numéricas de 0 a 10.

SAÍDA ESPERADA:
O programa deverá apresentar:
- Média da turma;
- Maior nota;
- Menor nota;
- Quantidade de estudantes aprovados.
Considere nota igual ou superior a 7 como aprovação.

LINGUAGEM:
Python 3.

RESTRIÇÕES:
- Não utilizar bibliotecas externas.
- Utilizar apenas recursos nativos do Python.
- Não alterar os valores recebidos.
- Manter o código simples e adequado a um estudante iniciante.

CRITÉRIOS DE QUALIDADE:
- Código funcional e organizado.
- Nomes de variáveis claros.
- Utilização adequada de funções.
- Boa legibilidade.
- Apresentação dos resultados de maneira compreensível.

CASOS DE TESTE:
1. Caso normal: [7, 5, 9, 4].
2. Caso limite: lista vazia [].
3. Caso de erro: [7, "abc", 11].

Apresente uma explicação da estratégia utilizada antes de mostrar o código. Depois, apresente o código completo e explique seu funcionamento.
```

## 6. Código inicial

A primeira versão foi elaborada com o auxílio do ChatGPT, utilizando funções e operações básicas do Python. Arquivo: `notas_inicial.py` (com os três casos de teste no final).

```python
def processar_notas(notas):
    media = sum(notas) / len(notas)
    maior = max(notas)
    menor = min(notas)

    aprovados = 0

    for nota in notas:
        if nota >= 7:
            aprovados += 1

    return media, maior, menor, aprovados


notas = [7, 5, 9, 4]

media, maior, menor, aprovados = processar_notas(notas)

print("RESULTADO DA TURMA")
print(f"Média: {media:.2f}")
print(f"Maior nota: {maior}")
print(f"Menor nota: {menor}")
print(f"Quantidade de aprovados: {aprovados}")
```

## 7. Análise crítica

A primeira versão apresenta uma estrutura simples e utiliza corretamente funções, estruturas de repetição e condicionais.

O código atende ao objetivo principal quando recebe uma lista válida e não vazia de notas numéricas.

Entretanto, durante a análise, foram identificadas algumas limitações:

- Não existe tratamento para listas vazias.
- Não há validação para impedir notas fora do intervalo de 0 a 10.
- Valores que não sejam numéricos podem provocar erros durante o processamento.
- A função não apresenta mensagens explicativas quando recebe dados inválidos.

Essas limitações demonstram que um código aparentemente funcional ainda precisa ser testado em diferentes situações antes de ser utilizado.

## 8. Casos de teste

Execução: `python3 notas_inicial.py`

### Teste 1 — Caso normal

Entrada:

```python
[7, 5, 9, 4]
```

Resultado esperado:

- Média: 6.25
- Maior nota: 9
- Menor nota: 4
- Quantidade de aprovados: 2 (notas 7 e 9)

Resultado obtido:

```text
Média: 6.25
Maior nota: 9
Menor nota: 4
Quantidade de aprovados: 2
```

O resultado está correto. Na primeira versão deste registro, o resultado esperado indicava 1 aprovado, mas a regra é nota igual ou superior a 7, então o 7 também conta. O teste serviu para corrigir o meu próprio raciocínio, e não apenas para verificar o código.

### Teste 2 — Caso limite

Entrada:

```python
[]
```

Resultado esperado:

O programa deveria identificar que não existem notas para processar e apresentar uma mensagem informativa.

Resultado obtido:

```text
ERRO: ZeroDivisionError: division by zero
```

O programa falhou: tentou dividir a soma por `len(notas)`, que é 0.

### Teste 3 — Caso de erro

Entrada:

```python
[7, "abc", 11]
```

Resultado esperado:

O programa deveria identificar os dados inválidos e informar o problema, sem apresentar um resultado incorreto.

Resultado obtido:

```text
ERRO: TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

O programa falhou ao somar um número com o texto `"abc"`. Como parou nesse ponto, nem chegou a avaliar a nota 11. Uma lista como `[7, 11]` seria processada normalmente, sem nenhum aviso de que 11 está fora do intervalo.

## 9. Problemas encontrados

A primeira versão não possui mecanismos suficientes de validação.

Na lista vazia, a divisão pela quantidade de elementos gera um erro de divisão por zero (`ZeroDivisionError`).

Na presença de texto entre as notas, a soma gera um erro de tipo (`TypeError`).

Também não existe uma verificação para notas inferiores a 0 ou superiores a 10.

Esses pontos serão considerados na etapa de refatoração.

## 10. Prompt de refatoração

```text
Revise o código Python abaixo.

O programa já realiza o processamento de notas, mas precisa de melhorias.

Analise os seguintes critérios:
- Clareza e legibilidade;
- Organização do código;
- Nomes de variáveis e funções;
- Tratamento de erros;
- Validação das notas;
- Facilidade de manutenção.

Não altere o objetivo principal da aplicação.

Implemente as seguintes melhorias:
1. Verificar se a lista está vazia.
2. Validar se as notas são numéricas.
3. Verificar se todas as notas estão entre 0 e 10.
4. Apresentar mensagens de erro compreensíveis.
5. Manter os cálculos de média, maior nota, menor nota e quantidade de aprovados.

Apresente:
- Problemas encontrados;
- Sugestões de melhoria;
- Código refatorado completo;
- Justificativa das principais alterações.

Explique as alterações considerando um estudante iniciante de Ciência da Computação.

[CÓDIGO INICIAL]
```

## 11. Código refatorado

Arquivo: `notas_refatorado.py` (com os mesmos três casos de teste no final). Execução: `python3 notas_refatorado.py`

```python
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
```

Principais alterações apontadas pelo ChatGPT:

- Verificação de lista vazia antes dos cálculos.
- Validação dos tipos de dados.
- Verificação do intervalo permitido de 0 a 10.
- Mensagens explicativas para dados inválidos.
- Separação entre validação e processamento.
- Manutenção das quatro operações solicitadas originalmente.

### Resultado dos testes na versão refatorada

```text
Caso normal
Média: 6.25
Maior nota: 9
Menor nota: 4
Quantidade de aprovados: 2

Caso limite
ERRO: A lista de notas está vazia.

Caso de erro
ERRO: Nota na posição 2 não é numérica.
Nota na posição 3 está fora do intervalo de 0 a 10.
```

Os três casos passaram a ter o comportamento esperado. No caso de erro, o programa agora aponta os dois problemas (o texto na posição 2 e a nota 11 na posição 3) antes de tentar calcular.

Também testei a lista `[7, 11]`, que a versão inicial processava sem aviso. A versão refatorada retornou `ERRO: Nota na posição 2 está fora do intervalo de 0 a 10.`

Observação: o ChatGPT informou que havia executado os testes, mas uma ferramenta de chat não garante isso. Por isso, os testes foram executados novamente no meu computador, e os resultados acima são dessa execução.

## 12. Comparação

| Critério | Inicial | Refatorado |
|---|---:|---:|
| Funcionamento | 3 | 5 |
| Clareza | 4 | 4 |
| Organização | 3 | 4 |
| Legibilidade | 4 | 4 |
| Tratamento de erros | 1 | 5 |
| Facilidade de manutenção | 3 | 4 |
| **Total** | **18** | **26** |

A versão inicial funcionava apenas para listas válidas, por isso recebeu nota 3 em funcionamento e 1 em tratamento de erros. A clareza e a legibilidade ficaram praticamente iguais: a versão refatorada é mais segura, mas também mais longa e usa recursos (`isinstance`, `enumerate`, `math.isfinite`) que exigem mais conhecimento de um estudante iniciante.

## 13. Reflexão

1. **Em qual etapa a IA foi mais útil?**

A IA foi mais útil na geração inicial do código e na identificação de melhorias durante a análise e a refatoração. Ela permitiu desenvolver uma solução inicial rapidamente e identificar pontos que precisavam de atenção.

2. **Qual parte exigiu mais raciocínio humano?**

A definição dos requisitos, a escolha dos casos de teste e a análise dos resultados exigiram maior participação humana, pois foi necessário compreender o problema e verificar se a solução realmente atendia ao que foi solicitado.

3. **A primeira solução gerada funcionou?**

A primeira solução atende ao caso normal, mas falhou com a lista vazia (divisão por zero) e com dados inválidos (erro de tipo). Isso demonstra a importância de testar o código antes de considerá-lo concluído.

4. **O que mudou após a refatoração?**

Após a refatoração, o programa passou a apresentar um tratamento de erros mais adequado. Foram implementadas verificações para identificar listas vazias, valores que não são numéricos e notas fora do intervalo permitido de 0 a 10.

Outra melhoria foi a organização do processamento, separando a etapa de validação dos cálculos. Com isso, o programa passou a apresentar mensagens mais claras quando recebe dados inválidos, em vez de simplesmente interromper a execução com erros inesperados.

Os três casos de teste foram executados novamente e apresentaram os resultados esperados. A refatoração tornou o código mais confiável e fácil de manter, mas também um pouco mais complexo para quem está começando.

5. **Consigo explicar o programa sem consultar a IA?**

O objetivo é conseguir explicar que o programa recebe uma lista, utiliza operações matemáticas para calcular os indicadores e percorre os valores para identificar a quantidade de aprovados.

6. **Qual foi o principal risco identificado no uso da IA?**

O principal risco é confiar no código gerado sem compreender seu funcionamento e sem realizar testes. A IA pode produzir soluções que parecem corretas, mas que apresentam falhas em situações específicas.

## 14. Take Away

> Programar com IA não significa deixar a IA programar por mim. Significa utilizar a tecnologia como ferramenta de apoio para desenvolver soluções, compreender o código, identificar problemas, testar resultados e assumir a responsabilidade pelas decisões tomadas.

### Cinco regras para usar IA de maneira responsável

1. Sempre compreender o código antes de utilizá-lo.
2. Nunca confiar cegamente nas respostas geradas pela IA.
3. Testar diferentes cenários, incluindo situações de erro.
4. Não compartilhar senhas, dados pessoais ou informações confidenciais nos prompts.
5. Revisar e validar o código antes de utilizá-lo em situações reais.
