# Flask Produtos — App Web Interno

Aplicação web interna para gerenciar catálogo de produtos via upload de planilha Excel.

## Problema

A equipe precisava consultar e atualizar o catálogo de produtos sem acesso direto ao banco.
Editar a planilha localmente e enviar por e-mail gerava versões conflitantes.

## Solução

App web simples: a equipe acessa pelo navegador, faz upload da planilha atualizada
e os dados são importados automaticamente para o banco SQLite.

---

## Funcionalidades

- Upload de arquivo `.xlsx` via formulário web
- Importação automática dos dados para SQLite
- Listagem de produtos com filtro
- Interface responsiva com Jinja2

---

## Stack

| Camada | Tecnologia |
|---|---|
| Backend | Flask (Python) |
| Banco de dados | SQLite |
| ORM/Query | SQLAlchemy |
| Leitura de planilha | openpyxl |
| Templates | Jinja2 |

---

## Estrutura

```
flask-produtos/
├── config.py          # Configuração do banco e app
├── produtos.py        # Rotas e lógica de importação
└── templates/
    ├── layout.html    # Template base
    ├── index.html     # Listagem de produtos
    ├── form.html      # Formulário de cadastro
    └── upload.html    # Upload de planilha
```

---

## Como rodar

```bash
pip install flask openpyxl sqlalchemy
python produtos.py
```

Acesse: `http://localhost:5000`
