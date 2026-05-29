# Logística

Scripts de apoio à operação logística: motoboys, combustível e separação de pedidos.

## Problema

A operação usava motoboys para entregas locais.
Não havia sistema: os pedidos chegavam por CSV, os motoboys eram gerenciados em planilha Excel,
e o match entre os dois era feito manualmente.
Erros de entrega eram frequentes por falta de cruzamento entre as bases.

## Solução

Scripts que automatizam o match entre CSV de pedidos e planilha de motoboys,
identificando pedidos sem motoboy atribuído e os que não foram encontrados.

---

## Scripts

### `motomoto.py`
Cruza dois CSVs de pedidos com planilha de motoboys.
Usa merge pandas com detecção de registros sem correspondência.
Gera dois arquivos: pedidos com match e pedidos não encontrados.

**Técnicas:** `pd.concat`, `pd.merge`, `indicator=True`, ordenação por data de envio.

---

### `motoboy.py`
Script auxiliar de controle de motoboys.

---

### `gasosa.py`
Controle e cálculo de reembolso de combustível para motoboys.

---

## Stack
pandas · openpyxl · csv
