# Atividade - Refinamento de Prompts

## Identificação
- **Nome:** Pedro Freire de Farias
- **RGM:** 38300699
- **Turma:** Tendências em Ciência da Computação
- **Data:** 15/12/2026
- **Ferramenta de IA utilizada:** ChatGPT
- **Declaração de uso:** O ChatGPT também foi utilizado como apoio na redação das análises e reflexões, com revisão do conteúdo pelo estudante. O Claude (Anthropic) foi utilizado na revisão da atividade e apontou o erro no exemplo do Prompt 1, conferido pelo estudante.

---

## Problema escolhido

### Contexto
Durante os estudos de algoritmos e estruturas de dados, a busca binária é apresentada como uma técnica eficiente para localizar elementos em listas ordenadas. Compreender seu funcionamento é importante para desenvolver soluções computacionais mais eficientes.

### Problema
Tenho dificuldade em compreender completamente como a busca binária funciona, principalmente como ocorre a divisão do intervalo de busca e como sua eficiência é superior à busca linear.

### Objetivo
Utilizar o ChatGPT para obter explicações progressivamente mais claras e completas sobre busca binária, comparando diferentes prompts e verificando se o refinamento das instruções melhora a qualidade das respostas.

---

## Prompt 1

### Prompt
Explique busca binária.

### Resultado
A busca binária é um algoritmo utilizado para encontrar um elemento em uma lista ordenada. Seu funcionamento consiste em dividir repetidamente a lista pela metade, verificando se o elemento procurado está na parte esquerda ou direita.

O algoritmo funciona da seguinte maneira:

1. Identifica o elemento que está no meio da lista.
2. Compara esse elemento com o valor procurado.
3. Se forem iguais, a busca termina.
4. Se o valor procurado for menor, continua a busca na metade esquerda.
5. Se for maior, continua na metade direita.
6. O processo se repete até encontrar o elemento ou concluir que ele não existe na lista.

Por exemplo, em uma lista [2, 4, 6, 8, 10, 12, 14], procurando o número 10, o algoritmo verifica inicialmente o elemento central, que é 8. Como 10 é maior que 8, descarta a metade esquerda e continua na direita. Em seguida, encontra o número 10.

A principal vantagem da busca binária é sua eficiência. Sua complexidade de tempo é O(log n), pois a cada etapa o espaço de busca é reduzido pela metade.

É importante lembrar que a lista precisa estar ordenada para que o algoritmo funcione corretamente.

### Análise
- **O que funcionou?** A resposta apresentou o conceito, o funcionamento básico e um exemplo.
- **O que faltou?** Uma comparação mais detalhada com a busca linear e uma demonstração de cada iteração.
- **O que ficou genérico?** Não houve adaptação ao nível de conhecimento do estudante.
- **O que poderia ser melhor?** Solicitar uma explicação mais estruturada, com comparação de eficiência e exemplo detalhado.

---

## Prompt 2

### Alterações realizadas
- **Papel:** Professor de Ciência da Computação.
- **Contexto:** Estudante de graduação aprendendo algoritmos de busca.
- **Objetivo:** Compreender o funcionamento da busca binária.
- **Público:** Estudantes iniciantes de graduação.
- **Formato:** Explicação organizada em tópicos, com exemplo prático.
- **Restrições:** Linguagem acessível, sem excesso de termos técnicos.
- **Critérios:** Explicação correta, clara e com demonstração passo a passo.

### Prompt
Atue como professor de Ciência da Computação.

Explique busca binária para um estudante iniciante de graduação que está aprendendo algoritmos.

Apresente:
1. O conceito de busca binária.
2. Como o algoritmo funciona.
3. Um exemplo prático passo a passo utilizando uma lista ordenada.
4. A diferença entre busca binária e busca linear.
5. A complexidade de tempo de cada algoritmo.

Utilize linguagem acessível, organize a resposta em tópicos e explique os termos técnicos utilizados.

### Resultado
A busca binária é um algoritmo utilizado para localizar um elemento em uma lista ordenada. Sua principal característica é dividir o espaço de busca pela metade a cada comparação, tornando a localização mais rápida.

**Como funciona:**

1. Define o início e o fim da lista.
2. Calcula a posição central.
3. Compara o elemento central com o valor procurado.
4. Se encontrar o valor, encerra a busca.
5. Se o valor procurado for menor, continua na metade esquerda.
6. Se for maior, continua na metade direita.

**Exemplo prático:**

Considere a lista:

[2, 5, 8, 12, 16, 23, 38, 56, 72, 91]

Procurando o número 23:

- Primeiro, o algoritmo verifica o elemento central, 16.
- Como 23 é maior que 16, descarta a metade esquerda.
- Depois, verifica 56.
- Como 23 é menor que 56, continua na metade esquerda desse intervalo.
- Encontra o número 23.

**Busca binária x busca linear**

| Característica | Busca linear | Busca binária |
|---|---|---|
| Funcionamento | Verifica elemento por elemento | Divide a lista pela metade |
| Lista ordenada | Não precisa | Precisa |
| Eficiência | Menor em listas grandes | Maior em listas grandes |
| Complexidade | O(n) | O(log n) |

**Complexidade:**

A busca linear possui complexidade O(n), pois pode precisar verificar todos os elementos.

A busca binária possui complexidade O(log n), pois reduz o intervalo de busca pela metade a cada etapa.

Portanto, a busca binária é especialmente eficiente quando trabalhamos com listas grandes e ordenadas.

---

## Comparação

| Critério | Prompt 1 | Prompt 2 |
|---|---:|---:|
| Clareza | 4 | 5 |
| Precisão | 3 | 4 |
| Relevância | 4 | 5 |
| Organização | 3 | 4 |
| Adequação ao público | 3 | 5 |
| Atendimento ao objetivo | 3 | 5 |
| Utilidade prática | 3 | 4 |
| **Total** | **23** | **32** |

---

## Prompt 3

### O que ainda precisava melhorar?
Era necessário apresentar um exemplo ainda mais detalhado, explicar o que acontece em cada iteração e demonstrar como a busca binária reduz o espaço de busca. Também seria interessante verificar se realmente compreendi o conteúdo.

### Hipótese
Acredito que a resposta ficará melhor porque o terceiro prompt fornecerá mais contexto sobre meu conhecimento, estabelecerá critérios de qualidade e solicitará uma verificação da aprendizagem.

### Prompt
Atue como professor de Ciência da Computação especializado em algoritmos e estruturas de dados.

CONTEXTO:
Sou estudante de graduação e estou aprendendo algoritmos de busca. Já tenho conhecimento básico de lógica de programação, mas quero compreender melhor a execução da busca binária.

OBJETIVO:
Quero compreender como a busca binária funciona, por que ela é eficiente e em quais situações deve ser utilizada.

TAREFA:
Explique busca binária apresentando:
1. Uma definição simples.
2. Os pré-requisitos para utilizar o algoritmo.
3. O funcionamento passo a passo.
4. Um exemplo utilizando a lista [2, 5, 8, 12, 16, 23, 38, 56, 72, 91], procurando o número 23.
5. Uma explicação de como o intervalo de busca diminui a cada iteração.
6. A diferença entre busca linear e busca binária.
7. A complexidade de tempo O(n) e O(log n), explicando o significado dessas notações.

FORMATO:
Utilize subtítulos, listas e uma tabela comparativa. Apresente o exemplo de maneira didática, mostrando cada iteração.

RESTRIÇÕES:
- Utilize linguagem acessível.
- Não omita nenhuma etapa do exemplo.
- Evite explicações excessivamente técnicas.
- Não ultrapasse 700 palavras.

CRITÉRIO DE QUALIDADE:
A explicação deve permitir que um estudante iniciante consiga compreender o algoritmo e explicar seu funcionamento com as próprias palavras.

Ao final, apresente duas perguntas para verificar minha compreensão, sem mostrar as respostas imediatamente.

### Resultado
**1. O que é busca binária?**

Busca binária é um algoritmo utilizado para encontrar um elemento em uma lista ordenada. Seu funcionamento consiste em dividir repetidamente o intervalo de busca pela metade, eliminando as partes que não podem conter o elemento procurado.

**2. Pré-requisito**

A lista precisa estar ordenada. Isso permite que o algoritmo saiba qual metade pode ser descartada após cada comparação.

**3. Funcionamento passo a passo**

Considere a lista:

[2, 5, 8, 12, 16, 23, 38, 56, 72, 91]

Queremos encontrar o número 23.

| Iteração | Elemento central | Comparação |
|---|---:|---|
| 1 | 16 | 23 é maior que 16 |
| 2 | 56 | 23 é menor que 56 |
| 3 | 23 | Elemento encontrado! |

**Explicação:**

- Na primeira iteração, o algoritmo verifica 16 e elimina a metade esquerda.
- Na segunda, verifica 56 e elimina a metade direita.
- Na terceira, encontra o número 23.

Assim, o algoritmo encontra o elemento utilizando apenas três comparações.

**4. Como o intervalo diminui?**

A cada iteração, aproximadamente metade dos elementos restantes é eliminada. Isso faz com que o número de comparações cresça muito mais lentamente do que na busca linear.

**5. Comparação entre os algoritmos**

| Característica | Busca linear | Busca binária |
|---|---|---|
| Organização | Qualquer lista | Lista ordenada |
| Estratégia | Verificação sequencial | Divisão pela metade |
| Complexidade | O(n) | O(log n) |

**6. Complexidade de tempo**

- **O(n):** o tempo de execução cresce proporcionalmente à quantidade de elementos. No pior caso, a busca linear verifica toda a lista.
- **O(log n):** o tempo cresce de maneira mais lenta, pois a busca binária reduz o intervalo pela metade em cada etapa.

**Conclusão**

A busca binária é uma técnica eficiente para encontrar elementos em listas ordenadas. Sua principal vantagem é reduzir significativamente a quantidade de comparações necessárias.

**Perguntas para verificar a compreensão:**

1. Por que a busca binária precisa que a lista esteja ordenada?
2. Qual é a principal diferença entre O(n) e O(log n)?

---

## Comparação final

| Critério | Prompt 1 | Prompt 2 | Prompt 3 |
|---|---:|---:|---:|
| Clareza | 4 | 5 | 5 |
| Precisão | 3 | 4 | 5 |
| Relevância | 4 | 5 | 5 |
| Organização | 3 | 4 | 5 |
| Adequação ao público | 3 | 5 | 5 |
| Atendimento ao objetivo | 3 | 5 | 5 |
| Utilidade | 3 | 4 | 4 |
| **Total** | **23** | **32** | **34** |

---

## Validação

A validação foi realizada manualmente, acompanhando as comparações da busca binária.

Lista utilizada:

[2, 5, 8, 12, 16, 23, 38, 56, 72, 91]

Elemento procurado: 23.

| Etapa | Intervalo considerado | Elemento verificado |
|---|---|---:|
| 1 | Posições 0 a 9 | 16 |
| 2 | Posições 5 a 9 | 56 |
| 3 | Posições 5 a 6 | 23 |

O ChatGPT apresentou corretamente a sequência de comparações: 16, 56 e 23. O elemento foi encontrado na terceira iteração, confirmando o funcionamento esperado do algoritmo para esse exemplo.

No Prompt 1, porém, o exemplo omitiu uma etapa. Procurando 10 em [2, 4, 6, 8, 10, 12, 14], a sequência correta é:

| Etapa | Intervalo considerado | Elemento verificado | Comparação |
|---|---|---:|---|
| 1 | Posições 0 a 6 | 8 | 10 é maior que 8 |
| 2 | Posições 4 a 6 | 12 | 10 é menor que 12 |
| 3 | Posição 4 | 10 | Elemento encontrado |

A resposta do ChatGPT passou direto do 8 para o 10, sem verificar o 12. Isso mostra que mesmo uma resposta bem escrita pode conter erro e reforça a necessidade de validar o conteúdo gerado pela IA.

---

## Reflexão

### 1. Qual foi a principal diferença entre os prompts?
O primeiro prompt era muito simples e não especificava como a explicação deveria ser apresentada. Os prompts seguintes forneceram mais contexto, objetivos e critérios para orientar a resposta.

### 2. Quais elementos tiveram maior impacto?
O contexto, a definição do público, a organização do conteúdo e a solicitação de exemplos passo a passo foram os elementos que mais contribuíram para melhorar as respostas.

### 3. Um prompt maior é necessariamente melhor?
Não. Um prompt maior pode continuar sendo genérico. O mais importante é apresentar instruções claras e informações relevantes para o objetivo.

### 4. O que ocorre quando o objetivo não é claro?
A inteligência artificial pode interpretar a solicitação de maneiras diferentes e produzir uma resposta que não atende exatamente ao que o usuário precisa.

### 5. Quais informações são indispensáveis?
Contexto, objetivo, público, tarefa e formato esperado são informações importantes para orientar a inteligência artificial.

### 6. Como essa habilidade pode ser utilizada profissionalmente?
Na área de desenvolvimento de software, o refinamento de prompts pode ajudar na compreensão de códigos, identificação de erros, criação de testes e documentação de sistemas.

### 7. Quais riscos existem ao confiar automaticamente na IA?
A IA pode apresentar informações incorretas, explicações incompletas ou códigos com erros. Por isso, é necessário verificar as respostas antes de utilizá-las.

---

## Take Away

> Um bom prompt não é simplesmente um prompt longo. Ele precisa apresentar contexto, objetivo e instruções claras para orientar a inteligência artificial a produzir uma resposta relevante, precisa e adequada à necessidade do usuário.

---

## Cinco recomendações

1. Defina claramente o objetivo antes de escrever o prompt.
2. Forneça contexto suficiente para a IA compreender a situação.
3. Especifique o público e o nível de conhecimento esperado.
4. Solicite exemplos práticos e um formato organizado.
5. Analise e valide as respostas antes de utilizá-las como verdadeiras.
