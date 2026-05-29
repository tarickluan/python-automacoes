import pandas as pd
from openpyxl import Workbook
from openpyxl.utils.dataframe import dataframe_to_rows
from openpyxl.styles import Font
from openpyxl.worksheet.table import Table, TableStyleInfo


arquivo_input = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Pedidos Export\\pedidos.csv'  
arquivo_output = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Pedidos Export\\saida.csv'  

try:
    
    df = pd.read_csv(arquivo_input, encoding='utf-8')

    # Filtrar pedidos que NÃO contêm "Cromo" ou "Zinco" no campo SKU
    filtro = ~df['SKU'].str.contains('Cromo|Zinco', case=False, na=False)

    # Aplicar o filtro
    df_filtrado = df[filtro]

    # Selecionar apenas as colunas desejadas
    colunas_desejadas = ['PEDIDO', 'PEDIDO CANAL', 'DESTINATÁRIO', 'MÉTODO DE ENVIO']
    resultado = df_filtrado[colunas_desejadas]

    # Remover pedidos duplicados (baseado na coluna 'PEDIDO')
    resultado = resultado.drop_duplicates(subset='PEDIDO', keep='first')

    
    wb = Workbook()
    ws = wb.active
    ws.title = "Pedidos Filtrados"

    
    for r_idx, row in enumerate(dataframe_to_rows(resultado, index=False, header=True), 1):
        ws.append(row)

    
    tab = Table(displayName="TabelaPedidos", ref=ws.dimensions)
    estilo = TableStyleInfo(
        name="TableStyleMedium9", showFirstColumn=False, showLastColumn=False,
        showRowStripes=True, showColumnStripes=True
    )
    tab.tableStyleInfo = estilo
    ws.add_table(tab)

   
    for cell in ws[1]:
        cell.font = Font(bold=True)

    
    wb.save(arquivo_output)
    print(f"\nArquivo de saída salvo em formato XLSX em: {arquivo_output}")

except FileNotFoundError:
    print("Erro: Arquivo de entrada não encontrado. Verifique o caminho e tente novamente.")
except KeyError as e:
    print(f"Erro: Coluna não encontrada no arquivo de entrada. Detalhes: {e}")
except Exception as e:
    print(f"Erro inesperado: {e}")