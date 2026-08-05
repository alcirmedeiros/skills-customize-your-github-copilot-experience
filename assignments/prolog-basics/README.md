# 📘 Atividade: Prolog Basics

## 🎯 Objetivo

Aprender os fundamentos de Prolog com fatos, regras e consultas (queries), construindo raciocínio lógico passo a passo.

## 📝 Tarefas

### 🛠️ Consultar Fatos

#### Descrição
Use a base de conhecimento inicial para executar consultas simples e entender como Prolog responde verdadeiro ou falso.

#### Requisitos
O programa concluído deve:

- Carregar o arquivo `starter-code.pl` no interpretador Prolog.
- Executar pelo menos 5 consultas de fatos já definidos (por exemplo: `likes/2`, `animal/1`).
- Registrar em comentários quais consultas retornam `true` e quais retornam `false`.
- Explicar em uma frase, em comentário, o que representa cada predicado consultado.


### 🛠️ Criar Regras de Relacionamento

#### Descrição
Implemente regras para derivar novas informações a partir dos fatos existentes.

#### Requisitos
O programa concluído deve:

- Completar os predicados `friend/2` e `pet_owner/2` no starter code.
- Garantir que `friend(X, Y)` só seja verdadeiro quando ambos gostam da mesma coisa e `X \= Y`.
- Garantir que `pet_owner(Person, Pet)` conecte pessoas e pets usando os fatos fornecidos.
- Testar as regras com consultas e registrar pelo menos 4 exemplos em comentários.


### 🛠️ Resolver um Mini Desafio Lógico

#### Descrição
Modele um pequeno desafio lógico com uma nova regra composta e use consultas para descobrir resultados.

#### Requisitos
O programa concluído deve:

- Criar o predicado `compatible/2` para indicar quando duas pessoas têm ao menos um interesse em comum.
- Fazer com que `compatible/2` não retorne pares duplicados invertidos na mesma consulta de exemplo.
- Escrever 3 consultas finais que usem variáveis (exemplo: `compatible(alice, Who)`).
- Incluir um comentário curto explicando como Prolog encontra as soluções por backtracking.
