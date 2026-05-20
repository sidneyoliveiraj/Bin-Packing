# Bin Packing

Trabalho da disciplina de Algoritmos Avançados.

**Alunos:** José Lucas Andrade Fonseca, Sidney Cardoso de Oliveira Junior, Eder Zerek Duarte e Max Buzzarello Maul

**Professor:** Diogo Vinicius Winck

**Matéria:** Algoritmos Avançados

## Sobre o problema

O **Bin Packing** é um problema NP-difícil. Temos um conjunto de itens com tamanhos diferentes e caixas com capacidade fixa. O objetivo é distribuir todos os itens usando o **menor número possível de caixas**.

Esse problema aparece em situações reais como armazenamento em containers, alocação de arquivos em discos, distribuição de tarefas em servidores e organização de cargas em caminhões.

## Estratégia: First Fit Decreasing

Como o problema é difícil de resolver de forma exata para entradas grandes, usamos uma heurística simples chamada **First Fit Decreasing (FFD)**:

1. Ordenar os itens do maior para o menor.
2. Para cada item, tentar colocá-lo na primeira caixa onde ele couber.
3. Se não couber em nenhuma caixa, abrir uma nova caixa.

Não é a solução ótima, mas costuma dar resultados bons e é fácil de entender.

## Exemplo de entrada

```
itens = [4, 8, 1, 4, 2, 7]
capacidade_caixa = 10
```

## Exemplo de saída

```
Itens: [4, 8, 1, 4, 2, 7]
Capacidade das caixas: 10

Distribuição:
  Caixa 1: [8, 2] | usado: 10 | restante: 0
  Caixa 2: [7, 1] | usado: 8 | restante: 2
  Caixa 3: [4, 4] | usado: 8 | restante: 2

Total de caixas utilizadas: 3
```
