import pandas as pd

# === Caminhos dos arquivos ===
arquivo_mes1 = 'mes 01.xlsx'
arquivo_mes2 = 'mes 02.xlsx'
arquivo_mes3 = 'mes 03.xlsx'
arquivo_clientes = 'clientes.xlsx'
saida_arquivo = 'aniversariantes_filtrados.xlsx'

# === Entrada do usuário ===
mes_desejado = input("Digite o número do mês desejado (ex: 04 para Abril): ").zfill(2)

# === Leitura dos dados ===
df_mes1 = pd.read_excel(arquivo_mes1)
df_mes2 = pd.read_excel(arquivo_mes2)
df_mes3 = pd.read_excel(arquivo_mes3)
df_clientes = pd.read_excel(arquivo_clientes)

# === Normaliza os nomes ===
clientes_mes1 = df_mes1['Cliente'].astype(str).str.strip()
clientes_mes2 = df_mes2['Cliente'].astype(str).str.strip()
clientes_mes3 = df_mes3['Cliente'].astype(str).str.strip()

# === Encontra os clientes que aparecem nos três arquivos ===
clientes_comuns = set(clientes_mes1) & set(clientes_mes2) & set(clientes_mes3)

# === Filtra a base de clientes apenas com os que estão nos 3 meses ===
df_filtrados = df_clientes[df_clientes['Nome cliente'].astype(str).str.strip().isin(clientes_comuns)].copy()

# === Converte a coluna de data e extrai o mês ===
df_filtrados['Data nascimento'] = pd.to_datetime(df_filtrados['Data nascimento'], errors='coerce')
df_filtrados['MesNascimento'] = df_filtrados['Data nascimento'].dt.strftime('%m')

# === Filtra pelo mês informado pelo usuário ===
df_resultado = df_filtrados[df_filtrados['MesNascimento'] == mes_desejado]

# === Seleciona colunas desejadas ===
colunas_saida = ['Nome cliente', 'Data nascimento', 'E-mail', 'Telefone 2', 'Última compra']
df_resultado[colunas_saida].to_excel(saida_arquivo, index=False, engine='openpyxl')

print(f"✅ Resultado salvo com sucesso em: {saida_arquivo}")