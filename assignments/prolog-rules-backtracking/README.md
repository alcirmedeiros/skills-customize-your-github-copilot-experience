# 📘 Atividade: Prolog Rules and Backtracking

## 🎯 Objetivo

Aprofundar o uso de regras em Prolog com recursão e backtracking para resolver consultas mais complexas.

## 📝 Tarefas

### 🛠️ Consultar Relações Derivadas

#### Descrição
Carregue o starter code e execute consultas que usam regras (não apenas fatos) para entender como Prolog deriva respostas.

#### Requisitos
O programa concluído deve:

- Carregar o arquivo `starter-code.pl` no interpretador Prolog.
- Executar ao menos 5 consultas com regras (`ancestor/2`, `sibling/2`, `has_common_ancestor/2`).
- Registrar em comentários quais consultas retornaram `true` e quais retornaram `false`.
- Incluir ao menos 2 consultas com variáveis (exemplo: `ancestor(alice, Who)`).


### 🛠️ Implementar Regra Recursiva

#### Descrição
Complete a regra `ancestor/2` para representar ancestralidade direta e indireta usando recursão.

#### Requisitos
O programa concluído deve:

- Implementar o caso base da recursão de `ancestor/2`.
- Implementar o caso recursivo de `ancestor/2`.
- Garantir que as consultas encontrem descendentes em múltiplos níveis da árvore familiar.
- Demonstrar em comentários pelo menos 3 exemplos de consultas válidas.


### 🛠️ Explorar Backtracking em Busca de Soluções

#### Descrição
Use Prolog para encontrar múltiplas soluções com backtracking e comparar resultados de consultas com e sem restrições.

#### Requisitos
O programa concluído deve:

- Completar a regra `has_common_ancestor/2` usando composição de regras já existentes.
- Criar uma consulta que retorne mais de uma solução e avançar manualmente com `;`.
- Evitar pares duplicados invertidos em `sibling/2` usando uma restrição de ordem.
- Adicionar um comentário curto explicando como o backtracking percorre alternativas.
