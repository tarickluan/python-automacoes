import pandas as pd

# Caminho para o arquivo CSV de entrada
arquivo_csv = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Extrair origem\\falhas.csv'  # Substitua pelo nome real do seu arquivo

# Caminho para o arquivo XLSX de saída
arquivo_saida = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Extrair origem\\origens_extraidas.xlsx'

# Leitura do CSV
df = pd.read_csv(arquivo_csv)

# Extração da coluna 'ORIGEM' com valores únicos e não nulos
origens_unicas = df['ORIGEM'].dropna().unique()

# Criação de DataFrame com os dados extraídos
df_origens = pd.DataFrame(origens_unicas, columns=['ORIGEM'])

# Salvando como arquivo .xlsx
df_origens.to_excel(arquivo_saida, index=False)

print(f"Arquivo salvo com sucesso em: {arquivo_saida}")