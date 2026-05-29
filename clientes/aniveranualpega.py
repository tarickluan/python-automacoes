import pandas as pd

# === Caminhos dos arquivos ===
arquivo_csv = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Aniversariantes elaborado\\pedidos (29).csv'
arquivo_clientes = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Aniversariantes elaborado\\clientes.xlsx'
saida_arquivo = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Aniversariantes elaborado\\aniversariantes_filtrados.xlsx'

# === Entrada do usuário ===
mes_desejado = input("Digite o número do mês desejado (ex: 04 para Abril): ").zfill(2)

# === Leitura dos dados ===
df_csv = pd.read_csv(arquivo_csv, encoding='utf-8-sig', low_memory=False)
df_clientes = pd.read_excel(arquivo_clientes)

# === Normaliza os nomes ===
clientes_csv = df_csv['DESTINATÁRIO'].astype(str).str.strip()
df_clientes['Nome cliente'] = df_clientes['Nome cliente'].astype(str).str.strip()

# === Filtra clientes que estão na base de clientes ===
df_filtrados = df_clientes[df_clientes['Nome cliente'].isin(clientes_csv)].copy()

# === Converte colunas de data ===
df_filtrados['Data nascimento'] = pd.to_datetime(df_filtrados['Data nascimento'], errors='coerce')
df_filtrados['Última compra'] = pd.to_datetime(df_filtrados['Última compra'], errors='coerce')

# === Extrai mês e ano para filtros ===
df_filtrados['MesNascimento'] = df_filtrados['Data nascimento'].dt.strftime('%m')
df_filtrados['AnoUltimaCompra'] = df_filtrados['Última compra'].dt.year

# === Aplica filtros por mês e ano ===
df_resultado = df_filtrados[
    (df_filtrados['MesNascimento'] == mes_desejado) &
    (df_filtrados['AnoUltimaCompra'] == 2025)
]

# === Seleciona colunas desejadas ===
colunas_saida = ['Nome cliente', 'Data nascimento', 'E-mail', 'Telefone 2', 'Última compra']
df_resultado[colunas_saida].to_excel(saida_arquivo, index=False, engine='openpyxl')

print(f"✅ Resultado salvo com sucesso em: {saida_arquivo}")