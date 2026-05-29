import pandas as pd
import chardet

# Caminhos dos arquivos (ajuste conforme necessário)
csv_file_path = 'C:\\Users\\RaYon3\\Documents\\VS CODE\\Enviando tray e contato por produto\\pedidos kit enviando.csv'
xlsx_file_path = 'C:\\Users\\RaYon3\\Documents\\VS CODE\\Enviando tray e contato por produto\\pedidos tray ge.xlsx'
output_path = 'C:\\Users\\RaYon3\\Documents\\VS CODE\\Enviando tray e contato por produto\\correspondencias_encontradas.xlsx'

def detectar_encoding(file_path):
    """Detecta o encoding do arquivo"""
    with open(file_path, 'rb') as f:
        resultado = chardet.detect(f.read())
    return resultado['encoding']

try:
    # Detectar encoding do CSV
    encoding_detectado = detectar_encoding(csv_file_path)
    print(f"Encoding detectado: {encoding_detectado}")

    # Ler o arquivo XLSX (agora como base)
    df_xlsx = pd.read_excel(xlsx_file_path, dtype=str)
    df_xlsx = df_xlsx.rename(columns={
        "Pedido": "Pedido Canal",
        "Nome do Cliente": "Destinatario",
        "Email": "E-mail",
        "Celular": "Celular"
    })

    # Padronizar colunas do XLSX
    df_xlsx["Pedido Canal"] = df_xlsx["Pedido Canal"].astype(str).str.strip().str.lower()
    df_xlsx["Destinatario"] = df_xlsx["Destinatario"].astype(str).str.strip().str.lower()

    # Ler o arquivo CSV com encoding detectado
    df_csv = pd.read_csv(csv_file_path, encoding=encoding_detectado, dtype=str)
    df_csv = df_csv.rename(columns={
        "PEDIDO CANAL": "Pedido Canal",
        "DESTINATÁRIO": "Destinatario"
    })

    # Padronizar colunas do CSV
    df_csv["Pedido Canal"] = df_csv["Pedido Canal"].astype(str).str.strip().str.lower()
    df_csv["Destinatario"] = df_csv["Destinatario"].astype(str).str.strip().str.lower()

    # Consolidar duplicatas no CSV com base no número do pedido
    df_csv_consolidated = df_csv.groupby(["Pedido Canal"], as_index=False).agg({
        "Destinatario": "first"
    })

    # Fazer merge para encontrar apenas as correspondências
    correspondencias = pd.merge(
        df_xlsx[["Pedido Canal", "Destinatario", "E-mail", "Celular"]], 
        df_csv_consolidated[["Pedido Canal", "Destinatario"]], 
        on=["Pedido Canal", "Destinatario"], 
        how="inner"  # inner join mantém apenas as correspondências
    )

    # Remover duplicatas se houver
    correspondencias = correspondencias.drop_duplicates()

    # Salvar apenas as correspondências encontradas
    if not correspondencias.empty:
        correspondencias.to_excel(output_path, index=False, engine='openpyxl')
        print(f"Arquivo com correspondências salvo em: {output_path}")
        print("Amostra das correspondências encontradas:")
        print(correspondencias.head())

        # Mostrar estatísticas
        total_correspondencias = len(correspondencias)
        print(f"\nEstatísticas:")
        print(f"Total de correspondências encontradas: {total_correspondencias}")

        # Mostrar informações sobre registros únicos
        pedidos_unicos = correspondencias["Pedido Canal"].nunique()
        print(f"Número de pedidos únicos: {pedidos_unicos}")
    else:
        print("Nenhuma correspondência foi encontrada entre os arquivos.")

except Exception as e:
    print(f"Erro ao processar os arquivos: {e}")
    import traceback
    traceback.print_exc()
