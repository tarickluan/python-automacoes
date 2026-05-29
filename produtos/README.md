# Produtos

Scripts de sincronização, auditoria e exportação de catálogo de produtos.

## Contexto

A operação mantinha catálogo de produtos sincronizado entre Tray, Bling e farmácias parceiras.
Divergências de NCM, SKU e preço entre plataformas geravam erros em pedidos e notas fiscais.

---

## Scripts

### `scriptProdutos.py`
Exportação estruturada do catálogo de produtos da plataforma.

### `oleos.py`
Gestão e sincronização de linha de óleos entre plataformas.

### `oleoyfarmacia.py`
Integração de produtos de óleo com farmácia parceira.

### `farmaciaviva.py`
Scripts de integração com farmácia Viva.

### `roubados.py`
Auditoria de pedidos com divergência de produto — detecta itens que saem do estoque
sem ordem de pedido registrada.

### `enviandoytrayprodutoscontato.py`
Envia dados de produtos e contatos via integração com Ytray.

### `compactarBase64json.py`
Utilitário: compacta payload JSON em Base64 para envio via API.

---

## Stack
pandas · openpyxl · requests · base64
