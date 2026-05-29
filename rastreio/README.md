# Rastreio e Postagem

Scripts de automação de rastreio de pedidos e geração de documentos fiscais.

## Problema

Após a postagem, os códigos de rastreio dos Correios precisavam ser distribuídos
para cada aba de cada planilha de controle (por produto, por linha, por período).
O processo era manual: copiar o código da aba de base e colar nas abas certas — aba por aba.
Com dezenas de linhas e múltiplas abas, levava horas e gerava erros.

## Solução

Script que lê a aba de referência, monta um dicionário `nome → código de rastreio`
e propaga automaticamente para todas as outras abas do arquivo.

---

## Scripts

### `basepostagem.py`
Automação completa de distribuição de códigos de rastreio em planilha multi-aba.

**Fluxo:**
1. Lê aba `Base de postagem` como referência
2. Detecta colunas automaticamente (busca por nome parcial, case-insensitive)
3. Cria dicionário `nome_cliente → código_rastreio`
4. Percorre todas as outras abas e atualiza os códigos onde o nome bate
5. Cria coluna de rastreio se não existir
6. Salva arquivo atualizado sem sobrescrever o original

**Técnicas:** `pd.ExcelFile`, multi-sheet, column discovery, `ExcelWriter` com engine openpyxl.

---

### `ncmtraybling.py`
Sincroniza código NCM de produtos entre Tray e Bling.

---

### `declaracaoNF.py`
Geração automatizada de declarações de Nota Fiscal.

---

### `dcYnf.py`
Script auxiliar de declaração NF.

---

## Stack
pandas · openpyxl · numpy
