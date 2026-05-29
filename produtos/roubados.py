import pandas as pd

# Caminhos dos arquivos
arquivo_destinatarios = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Roubados jad\\FITO VERDE - PEDIDOS ROUBADOS.xlsx'  # Arquivo com coluna DESTINATARIO
arquivo_clientes = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Roubados jad\\pedidosjade.xlsx'           # Arquivo com Nome do Cliente, Email e Celular
arquivo_saida = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Roubados jad\\clientesjad.xlsx'        # Arquivo de saída com os dados combinados

# Lê os arquivos Excel
df_dest = pd.read_excel(arquivo_destinatarios)
df_cli = pd.read_excel(arquivo_clientes)

# Lê os arquivos Excel
df_dest = pd.read_excel(arquivo_destinatarios)
df_cli = pd.read_excel(arquivo_clientes)

# Padroniza nomes para comparação
df_dest['DESTINATARIO_PAD'] = df_dest['DESTINATARIO'].astype(str).str.strip().str.lower()
df_cli['Nome_PAD'] = df_cli['Nome do Cliente'].astype(str).str.strip().str.lower()

# Remove duplicatas nas bases antes da junção
df_dest = df_dest.drop_duplicates(subset='DESTINATARIO_PAD')
df_cli = df_cli.drop_duplicates(subset='Nome_PAD')

# Faz o merge com base no nome padronizado
df_merged = pd.merge(
    df_dest,
    df_cli[['Nome_PAD', 'Nome do Cliente', 'Email', 'Celular', 'Pedido']],
    left_on='DESTINATARIO_PAD',
    right_on='Nome_PAD',
    how='inner'
)

# Seleciona colunas finais e remove duplicatas no resultado
df_final = df_merged[['Pedido', 'Nome do Cliente', 'Email', 'Celular']].drop_duplicates()

# Salva o resultado em arquivo Excel
df_final.to_excel(arquivo_saida, index=False)

print(f"✅ Arquivo gerado com sucesso: {arquivo_saida}")