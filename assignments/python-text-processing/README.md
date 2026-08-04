# 📘 Atividade: Python Text Processing

## 🎯 Objetivo

Praticar processamento de texto em Python trabalhando com strings, leitura e escrita de arquivos, e transformações comuns de texto.

## 📝 Tarefas

### 🛠️ Limpar e Normalizar Texto

#### Descrição
Implemente funções para limpar linhas de texto removendo espaços extras, padronizando caixa (maiúsculas/minúsculas) e removendo pontuação básica.

#### Requisitos
O programa concluído deve:

- Ler uma lista de linhas e remover espaços em branco no início/fim de cada linha.
- Converter o texto para minúsculas.
- Remover pontuação básica (`.`, `,`, `!`, `?`, `;`, `:`).
- Retornar o texto limpo preservando a ordem original das linhas.


### 🛠️ Gerar Relatório de Frequência de Palavras

#### Descrição
Use o texto limpo para contar palavras e salvar um relatório em arquivo com as palavras mais frequentes.

#### Requisitos
O programa concluído deve:

- Ler um arquivo de entrada de texto e processar seu conteúdo com as funções de limpeza.
- Contar a frequência de cada palavra ignorando diferenças entre maiúsculas e minúsculas.
- Exibir no terminal as 10 palavras mais frequentes.
- Salvar um arquivo `word-frequency.txt` com `palavra: quantidade` em ordem decrescente de frequência.
