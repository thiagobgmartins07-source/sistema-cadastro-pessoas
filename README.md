# Sistema de Cadastro de Pessoas

Projeto de terminal desenvolvido em **Python** e **SQLite** para praticar operações de cadastro e gerenciamento de dados.

## 🖥️ Demonstração visual

A imagem abaixo é uma **representação ilustrativa** da interface de terminal e das funcionalidades do projeto; não é uma captura real de uma execução.

![Demonstração ilustrativa](assets/demo-cadastro-pessoas.svg)

## Funcionalidades

- Cadastrar pessoas com nome e altura.
- Listar todas as pessoas cadastradas.
- Buscar pessoas pelo nome, inclusive por parte do nome.
- Atualizar o nome ou a altura de uma pessoa.
- Excluir uma pessoa, com confirmação antes da exclusão.
- Validar os dados informados pelo usuário.
- Armazenar os dados em um banco SQLite local.

## Tecnologias utilizadas

- Python 3.10 ou superior.
- SQLite, por meio do módulo `sqlite3` que já acompanha o Python.

Não é necessário instalar bibliotecas externas.

## Como executar

1. Instale o Python 3.10 ou superior.
2. Baixe ou clone este repositório.
3. Abra o terminal na pasta do projeto.
4. Execute:

```bash
python main.py
```

No Windows, também pode ser necessário utilizar:

```bash
py main.py
```

Na primeira execução, o programa cria automaticamente o arquivo `cadastro.db` e a tabela `pessoas`.

## Estrutura do projeto

```text
sistema-cadastro-pessoas/
├── main.py       # Menu principal e execução do programa
├── crud.py       # Funções de acesso e manipulação dos dados
├── README.md     # Documentação do projeto
└── .gitignore    # Arquivos que não devem ser enviados ao GitHub
```

## Validações

- O nome não pode ficar vazio.
- A altura deve ser numérica, maior que 0,30 m e menor ou igual a 3,00 m.
- A atualização e a exclusão só aceitam códigos apresentados na busca realizada.
- A exclusão pede confirmação antes de remover o registro.

## Banco de dados

O programa cria a tabela `pessoas` com estas colunas:

| Coluna | Tipo | Descrição |
|---|---|---|
| `cod` | INTEGER | Identificador único gerado automaticamente |
| `nome` | TEXT | Nome da pessoa |
| `altura` | REAL | Altura em metros |

O arquivo `cadastro.db` é criado localmente quando o programa é executado. Ele está no `.gitignore` para que os dados pessoais/de teste não sejam publicados junto com o código.

## Objetivo de aprendizagem

Este projeto foi desenvolvido para praticar funções, módulos, entrada e validação de dados, tratamento de exceções, consultas SQL e operações CRUD (Create, Read, Update e Delete).
