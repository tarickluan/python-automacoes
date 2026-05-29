# Geoprocessamento

Cálculo de distâncias rodoviárias entre Curitiba e cidades de destino dos pedidos.

## Problema

A operação precisava calcular o frete para centenas de cidades do Brasil, além disso era necessário verificar a prioridade de envios - destinos mais próximos saiam primeiro - por conta da demanda de estoque.
A distância rodoviária real entre Curitiba e cada cidade era necessária para definir
o valor do frete e a viabilidade da entrega prioritária.

## Solução

Script CLI que consome a Matrix API do OpenRouteService para calcular distâncias
em lote, com chunking para respeitar os limites da API e retry automático em caso de falha.

---

## Scripts

### `build_distances_ors.py`
Gera `distances.json` com distâncias rodoviárias de Curitiba para N cidades.

**Recursos:**
- CLI completo via `argparse` (input, output, api-key, chunk size, origem)
- API key via argumento ou variável de ambiente `ORS_API_KEY`
- Chunking configurável (padrão: 3.000 destinos por request)
- Retry com backoff exponencial (5 tentativas, base 2s)
- Tratamento de rate limit (HTTP 429, 500, 502, 503, 504)
- Normalização de texto com `unicodedata` para chaves consistentes
- Progress bar com `tqdm` (com fallback silencioso se não instalado)
- Output: `{ "cidade|uf": distancia_km, ... }`

**Uso:**
```bash
export ORS_API_KEY="sua_chave"
python build_distances_ors.py --input cidades.csv --output distances.json
```

---

### `processacidades.py`
Pré-processa o CSV de cidades com coordenadas geográficas (lat/lon).
Normaliza nomes, remove duplicatas e prepara o input para `build_distances_ors.py`.

---

### `extrairorigem.py`
Extrai a cidade de origem dos pedidos para análise de fluxo logístico.

---

## Stack
requests · pandas · argparse · unicodedata · tqdm
