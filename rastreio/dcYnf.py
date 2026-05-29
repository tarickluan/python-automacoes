import pandas as pd

def tratar_planilha_bling(arquivo_bling):
    df_bling = pd.read_excel(arquivo_bling)
    df_bling = df_bling.drop_duplicates(subset='Número pedido', keep='first')
    df_bling = df_bling[['Número pedido', 'Nome Comprador', 'Total Pedido']]
    df_bling['Nome Comprador'] = df_bling['Nome Comprador'].astype(str).str.strip().str.lower()
    return df_bling

def tratar_planilha_tray(arquivo_tray):
    df_tray = pd.read_excel(arquivo_tray)
    status_validos = ['A ENVIAR VINDI', 'A ENVIAR']
    df_tray = df_tray[df_tray['Status pedido'].isin(status_validos)]
    df_tray = df_tray.drop_duplicates(subset='Pedido', keep='first')
    df_tray = df_tray[['Pedido', 'Nome do Cliente', 'Total', 'Status pedido']]
    df_tray = df_tray.rename(columns={
        'Pedido': 'Número pedido',
        'Nome do Cliente': 'Nome Comprador',
        'Total': 'Total Pedido'
    })
    df_tray['Nome Comprador'] = df_tray['Nome Comprador'].astype(str).str.strip().str.lower()
    return df_tray

def comparar_planilhas(df_bling, df_tray):
    comparacao = pd.merge(df_bling, df_tray, on='Nome Comprador', how='inner', suffixes=('_bling', '_tray'))
    comparacao = comparacao[
        comparacao['Número pedido_bling'].notna() &
        comparacao['Número pedido_tray'].notna() &
        comparacao['Total Pedido_bling'].notna() &
        comparacao['Total Pedido_tray'].notna()
    ]
    comparacao['Discrepância'] = comparacao['Total Pedido_bling'] != comparacao['Total Pedido_tray']
    discrepancias = comparacao[comparacao['Discrepância']]
    return discrepancias

def verificar_pedidos_bling_nao_estao_na_tray(df_bling, df_tray):
    nomes_tray = df_tray['Nome Comprador'].unique()
    df_faltantes = df_bling[~df_bling['Nome Comprador'].isin(nomes_tray)]
    return df_faltantes

def main():
    arquivo_bling = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Pedidos Dc e Nf\\planilha bling.xlsx'
    arquivo_tray = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Pedidos Dc e Nf\\planilha tray.xlsx'
    
    df_bling = tratar_planilha_bling(arquivo_bling)
    df_tray = tratar_planilha_tray(arquivo_tray)
    
    resultado_comparacao = comparar_planilhas(df_bling, df_tray)
    pedidos_somente_bling = verificar_pedidos_bling_nao_estao_na_tray(df_bling, df_tray)
    
    with pd.ExcelWriter('C:\\Users\\Tarick\\Documents\\VS CODE\\Pedidos Dc e Nf\\resultado_comparacao.xlsx', engine='openpyxl') as writer:
        resultado_comparacao.to_excel(writer, sheet_name='Discrepâncias Totais', index=False)
        pedidos_somente_bling.to_excel(writer, sheet_name='Pedidos só no Bling', index=False)

    print("✅ Comparação concluída. Resultados salvos em 'resultado_comparacao.xlsx'.")

if __name__ == '__main__':
    main()