# 📘 Atividade: Building REST APIs with FastAPI

## 🎯 Objetivo

Construir uma API REST básica com FastAPI para praticar criação de rotas, validação de dados e manipulação de respostas HTTP.

## 📝 Tarefas

### 🛠️ Criar Endpoints de CRUD para Tarefas

#### Descrição
Implemente uma API para gerenciar tarefas com operações de criar, listar, buscar por id, atualizar e remover. Use armazenamento em memória (lista/dicionário) para manter o foco na lógica da API.

#### Requisitos
O programa concluído deve:

- Expor os endpoints `GET /tasks`, `GET /tasks/{task_id}`, `POST /tasks`, `PUT /tasks/{task_id}` e `DELETE /tasks/{task_id}`.
- Retornar códigos HTTP apropriados (`200`, `201`, `404`).
- Validar os dados de entrada com Pydantic (por exemplo, título obrigatório e status válido).
- Retornar respostas em JSON com estrutura consistente.


### 🛠️ Adicionar Filtros e Tratamento de Erros

#### Descrição
Evolua a API para aceitar filtros por status na listagem e implemente mensagens de erro claras para cenários comuns.

#### Requisitos
O programa concluído deve:

- Permitir filtrar tarefas por status em `GET /tasks?status=pending`.
- Retornar erro `404` ao buscar, atualizar ou remover uma tarefa inexistente.
- Garantir que o id da tarefa seja gerado automaticamente e seja único.
- Documentar no próprio código exemplos simples de requisição para facilitar testes.
