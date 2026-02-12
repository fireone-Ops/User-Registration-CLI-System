# User Registration CLI System

**User Registration CLI System**

Sistema de cadastro de usuários via linha de comando (CLI), desenvolvido em Python para fins didáticos e portfólio. Permite registrar, listar e gerenciar usuários de forma simples, direto pelo terminal.

> **Persistência:** Esta primeira versão utiliza um arquivo `usuarios.json` para armazenar os dados. Futuramente, pretendo migrar para um SGBD (Sistema Gerenciador de Banco de Dados).
---

## 📌 Tópicos
* [Sobre](#sobre)
* [Motivação](#motivação)
* [Funcionalidades](#funcionalidades)
* [Pré-requisitos](#pré-requisitos)
* [Instalação](#instalação)
* [Uso](#uso)
* [Exemplo de saída](#exemplo-de-saída)
* [Design e decisões técnicas](#design-e-decisoes-técnicas)
* [Contribuição](#contribuição)
* [Contato](#contato)

---
## 🔍 Sobre

Projeto simples para demonstrar:

* Manipulação de arquivos em Python;
* Interação com usuário via CLI;
* Estruturação de dados básicos (usuários);
* Boas práticas de organização de código.

---

## 🎯 Motivação

Mostrar domínio de operações básicas de entrada/saída, persistência de dados e lógica de controle em Python, tudo em um projeto enxuto e fácil de entender.

---

## ✅ Funcionalidades

* Cadastro de novos usuários (nome, e-mail, etc. — conforme implementado);
* Listagem de usuários cadastrados;
* Busca de usuários por nome ou e-mail;
* Persistência dos dados em arquivo local (`usuarios.json`);
* Interface totalmente via terminal.

---

## ⚙️ Pré-requisitos

* Python 3.8+

---

## 🛠️ Instalação (rápido)

1. Clone o repositório:

```bash
git clone <url-do-seu-repo>
cd User Registration CLI System
```

2. (Opcional) Crie e ative um virtualenv:

```bash
python -m venv venv
# Windows (PowerShell)
venv\Scripts\Activate.ps1
# Linux / macOS
source venv/bin/activate
```

---

## ▶️ Como rodar (local)

1. Certifique-se de estar na pasta do projeto e com o venv ativado (se usou).
2. Execute:

```bash
python main.py
```

---

## 🧭 Uso

* Siga as instruções exibidas no terminal para cadastrar, listar ou buscar usuários.
* Os dados são salvos em arquivo local (`usuarios.json`).
* Para reiniciar o cadastro, basta apagar o arquivo de dados.

---

## 📎 Exemplo de saída

```text
=== Sistema de Cadastro de Usuários ===
1. Cadastrar novo usuário
2. Listar usuários
3. Buscar usuário
4. Sair
Escolha uma opção: 1
Nome: João Silva
E-mail: joao@email.com
Usuário cadastrado com sucesso!
```

---

## 🧠 Design e decisões técnicas

* **Persistência simples**: uso de arquivo JSON (`usuarios.json`) para facilitar leitura, edição manual e portabilidade. Futuramente, a persistência será feita em um banco de dados relacional.
---

## 🗺️ Roadmap / Futuro

* Migrar persistência de dados para um SGBD relacional (ex: SQLite, PostgreSQL).
* Implementar autenticação de usuário.
* Adicionar testes automatizados.
* Melhorar tratamento de erros e validações.
* Interface CLI mais amigável (ex: uso de bibliotecas como `argparse` ou `click`).
* Exportação/importação de dados.

* **CLI puro**: sem dependências externas, apenas Python raiz.
* **Código modular**: funções separadas para cada operação principal.
* **Foco didático**: ideal para iniciantes entenderem fluxo de programas CLI.

---

## 🤝 Contribuição

Sugestões e melhorias são bem-vindas!

1. Abra uma *issue* descrevendo a ideia.
2. Faça um fork, crie uma branch `feature/sua-mudanca` e envie um PR.

---

## Contato

Davi Sousa
<p align="left">
    <a href="https://www.linkedin.com/in/davisousavilela">
        <img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" />
    </a>
    <a href="https://github.com/fireone-Ops">
        <img alt="GitHub" src="https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white" />
    </a>
</p>
