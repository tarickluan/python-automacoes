# Clientes

Scripts de CRM: filtros, segmentações e extração de contatos da base de clientes.

## Problema

A empresa queria enviar mensagens personalizadas para clientes aniversariantes
e segmentar a base por cidade para ações regionais.
A base de clientes existia em planilha, mas o cruzamento entre planilhas era manual e demorado.

## Solução

Scripts que automatizam o cruzamento e filtro, gerando listas prontas para uso.

---

## Scripts

### `aniversarianteselaborado.py`
Filtro avançado de aniversariantes.
Cruza três planilhas mensais distintas, encontra clientes que aparecem nas três,
e filtra por mês de aniversário via entrada interativa do usuário.
Exporta lista com nome, data de nascimento, e-mail, telefone e última compra.

**Técnicas:** interseção de conjuntos (`set &`), `pd.to_datetime`, `strftime`, input interativo.

---

### `aniveranualpega.py`
Versão anual do filtro de aniversariantes — gera lista para o ano completo.

---

### `aniversarioclientes.py`
Filtro de aniversariantes direto na base principal de clientes.

---

### `clientesCidade.py`
Segmenta a base de clientes por cidade, útil para campanhas regionais.

---

### `clientes.py`
Extração e listagem geral da base de clientes.

---

## Stack
pandas · openpyxl
