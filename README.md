# Automações Python — E-commerce

Scripts desenvolvidos para automatizar operações diárias de um cliente de e-commerce,
substituindo processos manuais em planilhas por soluções em Python.

---

## Contexto

Assumi a demanda técnica da operação sem cargo formal de desenvolvedor.
Com Python e ferramentas de IA, identifiquei os gargalos diários e construí automações
que passaram a fazer parte da rotina da equipe — reduzindo erros, tempo e retrabalho.

Cada script aqui nasceu de um problema real: uma planilha que levava horas para atualizar,
pedidos que se perdiam entre sistemas, motoboys sem rota definida, clientes sem rastreio.

---

## Projetos

### 📦 [pedidos/](pedidos/) — Gestão de Pedidos
Reconciliação de pedidos entre Tray, Bling e sistema próprio de envio.
Identifica discrepâncias entre plataformas e gera relatórios de divergência automaticamente.

**Destaque:** `encontraPedidos.py` — join entre três fontes de dados distintas com detecção de divergência.

---

### 🚚 [logistica/](logistica/) — Logística e Motoboys
Automações para gestão de entregas via motoboy: match de pedidos, controle de combustível
e geração de listas de separação ordenadas por data.

**Destaque:** `motomoto.py` — merge entre CSV de pedidos e planilha de motoboys com detecção de não encontrados.

---

### 👥 [clientes/](clientes/) — CRM de Clientes
Filtros e segmentações sobre a base de clientes: aniversariantes por mês,
clientes por cidade e extração de contatos para ações de marketing.

**Destaque:** `aniversarianteselaborado.py` — cruza três bases distintas e filtra por mês de aniversário com entrada interativa.

---

### 📮 [rastreio/](rastreio/) — Rastreio e Postagem
Atualização automatizada de códigos de rastreio em planilhas multi-aba,
geração de declarações de NF e sincronização de NCM entre Tray e Bling.

**Destaque:** `basepostagem.py` — lê aba de referência, mapeia nome → código de rastreio
e propaga para todas as outras abas automaticamente.

---

### 🗺️ [geo/](geo/) — Geoprocessamento
Cálculo de distâncias rodoviárias de Curitiba para todas as cidades do Brasil
usando a Matrix API do OpenRouteService.

**Destaque:** `build_distances_ors.py` — cliente de API com chunking (3.000 pares/request),
retry com backoff exponencial e CLI via argparse.

---

### 🛍️ [produtos/](produtos/) — Catálogo de Produtos
Scripts de sincronização, auditoria e exportação do catálogo de produtos
entre plataformas (Tray, Bling, farmácias parceiras).

---

### 🌐 [flask-produtos/](flask-produtos/) — App Web Interno
Aplicação web para gerenciar catálogo de produtos via upload de planilha Excel.
Interface simples para uso interno da equipe operacional.

**Stack:** Flask · SQLite · openpyxl · Jinja2

---

### 📬 [modico/](modico/) — Conversor de Postagem
Converte planilha de endereços XLSX para o formato CSV da transportadora Módico,
com tratamento de CEP (zfill), encoding ISO-8859-1 e sanitização de campos.

---

## Stack

```
Python 3.x
pandas · openpyxl · numpy
requests
Flask · SQLite
argparse · unicodedata · tqdm
```

---

## Aviso

Os caminhos de arquivo nos scripts são hardcoded para os ambientes originais de desenvolvimento.
Para uso, atualize as constantes de caminho no início de cada script.
Arquivos de dados (xlsx, csv) não estão incluídos neste repositório.
