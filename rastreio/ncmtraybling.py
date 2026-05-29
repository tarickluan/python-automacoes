import pandas as pd

# Caminhos dos arquivos de entrada
arquivo_a = 'C:\\Users\\Tarick\\Documents\\VS CODE\\NCM\\produtos bling.xlsx'
arquivo_b = 'C:\\Users\\Tarick\\Documents\\VS CODE\\NCM\\produtos tray.xlsx'

# Caminho do arquivo de saída
arquivo_saida = 'C:\\Users\\Tarick\\Documents\\VS CODE\\NCM\\produtos_encontrados.xlsx'

try:
    # Leitura dos arquivos XLSX
    df_a = pd.read_excel(arquivo_a)
    df_b = pd.read_excel(arquivo_b)

    # Normaliza os campos para garantir correspondência (string, sem espaços extras)
    df_a['Código'] = df_a['Código'].astype(str).str.strip()
    df_b['Referência'] = df_b['Referência'].astype(str).str.strip()

    # Realiza a junção (merge) com base nas colunas Código (A) e Referência (B)
    df_merged = pd.merge(df_a, df_b, left_on='Código', right_on='Referência', how='inner')

    # Seleciona as colunas desejadas para o resultado
    resultado = df_merged[['Nome produto', 'Código', 'NCM']]

    # Salva em um novo arquivo Excel
    resultado.to_excel(arquivo_saida, index=False, engine='openpyxl')

    print(f"✅ Comparação concluída com sucesso. Resultado salvo em: {arquivo_saida}")

except Exception as e:
    print(f"❌ Ocorreu um erro: {e}")