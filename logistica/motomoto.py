import pandas as pd

# Caminhos dos arquivos
csv_1 = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Pedidos Moto Moto\\pedidos (2).csv'  # Contém: Nome Cliente
csv_2 = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Pedidos Moto Moto\\pedidosmotomotoenviando.csv'
arquivo_xlsx = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Pedidos Moto Moto\\pintoquesaco.xlsx'  # Contém: Nome do Cliente, Pedido
arquivo_saida_match = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Pedidos Moto Moto\\resultado_match.xlsx'
arquivo_saida_nao_encontrados = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Pedidos Moto Moto\\nao_encontrados.xlsx'

# Leitura dos arquivos
df_xlsx = pd.read_excel(arquivo_xlsx)
df_csv1 = pd.read_csv(csv_1, encoding='utf-8-sig')
df_csv2 = pd.read_csv(csv_2, encoding='utf-8-sig')

# Unir os dois CSVs
df_csv = pd.concat([df_csv1, df_csv2], ignore_index=True)

# Padronizar colunas
df_xlsx['Pedido'] = df_xlsx['Pedido'].astype(str).str.strip()
df_xlsx['Nome do Cliente'] = df_xlsx['Nome do Cliente'].astype(str).str.strip()
df_csv['PEDIDO CANAL'] = df_csv['PEDIDO CANAL'].astype(str).str.strip()
df_csv['DESTINATÁRIO'] = df_csv['DESTINATÁRIO'].astype(str).str.strip()

# Converter coluna de data
df_csv['ENVIO PARA SEPARAÇÃO'] = pd.to_datetime(df_csv['ENVIO PARA SEPARAÇÃO'], errors='coerce', dayfirst=True)

# Remover duplicatas
df_xlsx = df_xlsx.drop_duplicates(subset=['Pedido', 'Nome do Cliente'])
df_csv = df_csv.drop_duplicates(subset=['PEDIDO CANAL', 'DESTINATÁRIO'])

# Realiza o merge com base nas colunas de pedido e nome
df_merge = pd.merge(
    df_csv,
    df_xlsx,
    how='inner',
    left_on=['PEDIDO CANAL', 'DESTINATÁRIO'],
    right_on=['Pedido', 'Nome do Cliente']
)

# Ordenar por ENVIO PARA SEPARAÇÃO
df_merge_ordenado = df_merge.sort_values(by='ENVIO PARA SEPARAÇÃO')

# Salvar os dados que deram match
df_merge_ordenado[['PEDIDO CANAL', 'DESTINATÁRIO', 'ENVIO PARA SEPARAÇÃO']].drop_duplicates().to_excel(arquivo_saida_match, index=False)

# Registros que não deram match
df_nao_encontrados = df_csv.merge(
    df_xlsx,
    how='left',
    left_on=['PEDIDO CANAL', 'DESTINATÁRIO'],
    right_on=['Pedido', 'Nome do Cliente'],
    indicator=True
).query('_merge == "left_only"')[['PEDIDO CANAL', 'DESTINATÁRIO']].drop_duplicates()

df_nao_encontrados.to_excel(arquivo_saida_nao_encontrados, index=False)

print(f"✅ Resultado com correspondências salvo em: {arquivo_saida_match}")
print(f"⚠️ Nomes não encontrados salvos em: {arquivo_saida_nao_encontrados}")