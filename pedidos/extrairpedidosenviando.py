import pandas as pd

# Caminhos dos arquivos
csv_file_path = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Pedidos Enviando\\pedidos (8).csv'
xlsx_file_path = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Pedidos Enviando\\pedidos tray loggi.xlsx'
output_path = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Pedidos Enviando\\filtered_comparison.xlsx'
report_path = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Pedidos Enviando\\non_matching_items.xlsx'

try:
    # Ler o arquivo CSV
    df_csv = pd.read_csv(csv_file_path)
    df_csv = df_csv.rename(columns={
        "PEDIDO CANAL": "Pedido Canal",
        "DESTINATÁRIO": "Destinatario",
        "CEP": "Cep",
        "PESO PRODUTO": "Peso Produto"
    })

    # Padronizar colunas do CSV
    df_csv["Pedido Canal"] = df_csv["Pedido Canal"].astype(str).str.strip().str.lower()

    # Consolidar duplicatas no CSV com base no número do pedido
    df_csv = df_csv.groupby(["Pedido Canal"], as_index=False).agg({
        "Destinatario": "first",
        "Cep": "first",
        "Peso Produto": "sum"
    })

    # Ler o arquivo XLSX
    df_xlsx = pd.read_excel(xlsx_file_path)
    df_xlsx = df_xlsx.rename(columns={
        "Pedido": "Pedido Canal",
        "Nome do Cliente": "Destinatario",
        "Cep": "Cep",
        "Frete valor": "Frete Valor"
    })

    # Padronizar colunas do XLSX
    df_xlsx["Pedido Canal"] = df_xlsx["Pedido Canal"].astype(str).str.strip().str.lower()

    # Comparar os dois arquivos com base apenas na coluna 'Pedido Canal'
    df_merged = pd.merge(
        df_csv,
        df_xlsx[["Pedido Canal", "Frete Valor"]],
        on="Pedido Canal",
        how="inner"
    )

    # Identificar itens não correspondentes no CSV
    non_matching_items = df_csv[
        ~df_csv["Pedido Canal"].isin(df_merged["Pedido Canal"])
    ]

    # Salvar itens não correspondentes em um relatório
    if not non_matching_items.empty:
        non_matching_items.to_excel(report_path, index=False, engine='openpyxl')
        print(f"Relatório de itens não correspondentes salvo em: {report_path}")

    # Salvar o resultado em um novo arquivo XLSX
    if not df_merged.empty:
        df_merged.to_excel(output_path, index=False, engine='openpyxl')
        print(f"Comparação concluída e salva em: {output_path}")
        print("Amostra dos dados combinados:")
        print(df_merged.head())
    else:
        print("Nenhuma correspondência foi encontrada entre os arquivos.")

except Exception as e:
    print(f"Erro ao processar os arquivos: {e}")