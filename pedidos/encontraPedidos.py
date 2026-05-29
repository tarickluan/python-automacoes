import pandas as pd

# === Caminhos dos arquivos ===
tray_path = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Encontra Pedidos\\pepe tratra.xlsx'
bling_path = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Encontra Pedidos\\pepe blibli.xlsx'
enviando_path = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Encontra Pedidos\\pedidos (36).csv'
saida_relatorio = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Encontra Pedidos\\relatorio_discrepancias.xlsx'

# Leitura dos arquivos
df_tray = pd.read_excel(tray_path)
df_bling = pd.read_excel(bling_path)
df_enviando = pd.read_csv(enviando_path, encoding='utf-8-sig', low_memory=False)

# Normalização dos campos de comparação
df_tray['Pedido'] = df_tray['Pedido'].astype(str).str.strip()
df_bling['Número pedido'] = df_bling['Número pedido'].astype(str).str.strip()
df_enviando['PEDIDO CANAL'] = df_enviando['PEDIDO CANAL'].astype(str).str.strip()

# Remoção de duplicatas
df_bling = df_bling.drop_duplicates(subset='Número pedido')
df_enviando = df_enviando.drop_duplicates(subset='PEDIDO CANAL')

# Filtrar pedidos com status desejado
df_tray_filtrado = df_tray[df_tray['Status pedido'].isin(['A ENVIAR VINDI', 'ENVIADO'])]

# Lista de discrepâncias
discrepancias = []

# Verificação
for _, row in df_tray_filtrado.iterrows():
    pedido = row['Pedido']
    nome_cliente = row['Nome do Cliente']
    status = row['Status pedido']

    # Verificar se o pedido está no Bling ou Enviando
    encontrado_bling = pedido in df_bling['Número pedido'].values
    encontrado_enviando = pedido in df_enviando['PEDIDO CANAL'].values

    # Só adiciona se não está em nenhum dos dois
    if not encontrado_bling and not encontrado_enviando:
        discrepancias.append({
            'Pedido': pedido,
            'Nome do Cliente': nome_cliente,
            'Status': status,
            'Frete tipo': row.get('Frete tipo', ''),
            'Data': row.get('Data', ''),
            'Celular': row.get('Celular', ''),
            'Frete valor': row.get('Frete valor', ''),
            'Pagamento tipo': row.get('Pagamento tipo', ''),
            'Discrepância': 'Não encontrado no Bling e Enviando'
        })

# Criar DataFrame de resultado
df_resultado = pd.DataFrame(discrepancias)

# Exportar para Excel
df_resultado.to_excel(saida_relatorio, index=False)

print(f"✅ Relatório gerado com sucesso: {saida_relatorio}")