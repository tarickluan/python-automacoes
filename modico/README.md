# Módico — Conversor de Postagem

Converte planilha de endereços XLSX para o formato CSV aceito pela transportadora Módico.

## Problema

A transportadora Módico exige um CSV com colunas em formato e ordem específicos,
com encoding ISO-8859-1 e CEP sempre com 8 dígitos.
Montar esse CSV manualmente a partir da planilha de clientes era feito toda semana.

## Solução

Script que lê a planilha de clientes, reorganiza e renomeia as colunas,
aplica as correções necessárias e exporta o CSV pronto para importação.

---

## O que o script faz

1. Lê planilha XLSX de endereços
2. Renomeia colunas para o padrão Módico (`DESTINATARIO`, `ENDERECO`, `NUMERO`, `CEP`, `UF`, `COMPLEMENTO`)
3. Adiciona coluna `SERVICO` com código fixo `20117`
4. Adiciona coluna `VALOR DECLARADO` com valor padrão
5. Trata CEP com `zfill(8)` — garante sempre 8 dígitos
6. Substitui vírgulas no endereço por `;` para não quebrar o CSV
7. Exporta com encoding ISO-8859-1 (exigido pela transportadora)

---

## Uso

Atualize os caminhos no início do script e execute:

```bash
python modico.py
```

---

## Stack
pandas
