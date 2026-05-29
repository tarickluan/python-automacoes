import pandas as pd

# Caminho do arquivo de entrada XLSX
input_xlsx = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Clientes cidade\\Clientes tray.xlsx'
output_xlsx = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Clientes cidade\\clientes_curitiba.xlsx'

try:
    # Ler o arquivo XLSX
    df = pd.read_excel(input_xlsx, dtype=str)

    # Renomear as colunas, se necessário (aqui só garantindo consistência nos nomes)
    df = df.rename(columns=lambda x: x.strip())

    # Verifica se as colunas existem
    colunas_necessarias = ['Nome cliente', 'E-mail', 'Cidade']
    if not all(col in df.columns for col in colunas_necessarias):
        faltando = [col for col in colunas_necessarias if col not in df.columns]
        print(f"❌ Colunas faltando no arquivo: {faltando}")
    else:
        # Filtrar clientes da cidade Curitiba (insensível a maiúsculas/minúsculas)
        df_curitiba = df[df['Cidade'].str.strip().str.lower() == 'curitiba']

        # Selecionar apenas as colunas desejadas
        df_final = df_curitiba[['Nome cliente', 'E-mail', 'Cidade']]

        # Salvar em novo arquivo XLSX
        df_final.to_excel(output_xlsx, index=False, engine='openpyxl')
        print(f"✅ Arquivo gerado com sucesso: {output_xlsx}")
        print(df_final.head())

except Exception as e:
    print(f"❌ Erro ao processar o arquivo: {e}")