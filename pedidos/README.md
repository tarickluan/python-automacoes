# Pedidos

Scripts de gestão e reconciliação de pedidos entre plataformas de e-commerce.

## Problema

O cliente operava com Tray (plataforma de vendas), Bling (ERP) e um sistema próprio de envio.
Pedidos às vezes existiam em uma plataforma mas não em outra.
O processo de auditoria era manual — comparar planilhas exportadas uma a uma.

## Solução

Scripts que automatizam a comparação entre as fontes e geram relatórios de divergência.

---

## Scripts

### `encontraPedidos.py`
Reconcilia pedidos entre Tray, Bling e CSV de envio.
Detecta pedidos com status "A ENVIAR" ou "ENVIADO" na Tray que não aparecem no Bling nem no sistema de envio.
Gera relatório de discrepâncias em Excel.

**Técnicas:** merge entre múltiplos DataFrames, filtragem por status, detecção com `indicator=True`.

---

### `process_pedidos.py`
Pipeline completo de processamento de pedidos.
Script central da operação — maior e mais complexo do repositório.

---

### `extrairpedidosenviando.py`
Extrai pedidos no status "enviando" do sistema próprio.

---

### `scriptPedidos.py`
Exportação estruturada de pedidos da plataforma.

---

### `pedidosCZ.py`
Filtro específico para pedidos com destino Cascavel/PR.

---

## Stack
pandas · openpyxl · csv
