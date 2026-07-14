# User Registration CLI System

Sistema de cadastro de usuários desenvolvido em Python para execução via linha de comando (CLI). O projeto permite cadastrar, listar e consultar usuários utilizando uma interface simples pelo terminal, com persistência dos dados em arquivo JSON.

---

## Tecnologias

- Python
- JSON

---

## Funcionalidades

- Cadastro de usuários.
- Listagem de usuários cadastrados.
- Busca por nome ou e-mail.
- Persistência em arquivo `usuarios.json`.
- Interface totalmente em linha de comando.
- Estrutura simples e modular.

---

## Estrutura do Projeto

```text
.
├── main.py
├── usuarios.json
├── README.md
└── ...
```

---

## Requisitos

- Python 3.8+

---

## Como executar

Clone o repositório:

```bash
git clone https://github.com/fireone-Ops/user-registration-cli-system.git
```

Entre na pasta:

```bash
cd user-registration-cli-system
```

Execute o projeto:

```bash
python main.py
```

---

## Funcionamento

Ao iniciar o sistema, será apresentado um menu com as opções disponíveis.

```text
=== Sistema de Cadastro de Usuários ===

1 - Cadastrar usuário
2 - Listar usuários
3 - Buscar usuário
4 - Sair
```

Os dados cadastrados são armazenados automaticamente no arquivo:

```text
usuarios.json
```

---

## Exemplo

```text
=== Sistema de Cadastro de Usuários ===

1 - Cadastrar usuário
2 - Listar usuários
3 - Buscar usuário
4 - Sair

Escolha uma opção: 1

Nome: João Silva
Email: joao@email.com

Usuário cadastrado com sucesso!
```

---

## Arquitetura

Fluxo simplificado da aplicação:

```text
Usuário
    │
    ▼
Menu CLI
    │
    ▼
Validação
    │
    ▼
usuarios.json
```

---

## Melhorias Futuras

- Migração para SQLite ou PostgreSQL.
- Cadastro com CPF e telefone.
- Edição e exclusão de usuários.
- Sistema de autenticação.
- Criptografia de senhas.
- Testes automatizados.
- Interface utilizando `Typer` ou `Click`.
- API REST utilizando Flask ou Django REST Framework.

---

## Aprendizados

Durante o desenvolvimento deste projeto foram aplicados conceitos como:

- Manipulação de arquivos JSON.
- Estruturas de dados.
- Entrada e saída de dados.
- Validação de informações.
- Organização de projetos Python.

