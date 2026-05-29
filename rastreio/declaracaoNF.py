import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment
from openpyxl.styles.numbers import FORMAT_CURRENCY_BRL

# Inicializa listas para armazenar os pedidos
declaracao_pedidos = []
nota_fiscal_pedidos = []

# Caminho fixo para salvar o arquivo
CAMINHO_SAIDA = 'C:\\Users\\Tarick\\Documents\\VS CODE\\DeclaracaoNF\\pedidos.xlsx'

def salvar_tabela_excel(declaracao_pedidos, nota_fiscal_pedidos):
    # Cria um DataFrame para os pedidos de declaração
    df_declaracao = pd.DataFrame(declaracao_pedidos, columns=["Número do Pedido", "Valor (R$)"])
    df_nota_fiscal = pd.DataFrame(nota_fiscal_pedidos, columns=["Número do Pedido", "Valor (R$)"])

    # Calcula os totais
    total_declaracao = df_declaracao["Valor (R$)"].sum() if not df_declaracao.empty else 0
    total_nota_fiscal = df_nota_fiscal["Valor (R$)"].sum() if not df_nota_fiscal.empty else 0

    # Cria um arquivo Excel com os dados
    wb = Workbook()
    ws = wb.active
    ws.title = "Pedidos"

    # Adiciona os dados de Declaração
    ws.append(["Pedidos por Declaração"])
    ws.append(["Número do Pedido", "Valor (R$)"])
    for pedido in declaracao_pedidos:
        ws.append(pedido)
    ws.append(["", "Total (Declaração):", total_declaracao])
    ws.append([])

    # Adiciona os dados de Nota Fiscal
    ws.append(["Pedidos por Nota Fiscal"])
    ws.append(["Número do Pedido", "Valor (R$)"])
    for pedido in nota_fiscal_pedidos:
        ws.append(pedido)
    ws.append(["", "Total (Nota Fiscal):", total_nota_fiscal])

    # Formata a planilha
    for row in ws.iter_rows(min_row=3, max_row=2 + len(declaracao_pedidos) + len(nota_fiscal_pedidos) + 5, min_col=2, max_col=2):
        for cell in row:
            if isinstance(cell.value, (int, float)):
                cell.number_format = FORMAT_CURRENCY_BR  # Define o formato monetário brasileiro
            cell.alignment = Alignment(horizontal="right")  # Alinha valores à direita

    # Estiliza cabeçalhos
    for cell in ws[2] + ws[len(declaracao_pedidos) + 5]:
        cell.font = Font(bold=True)

    # Salva o arquivo Excel
    try:
        wb.save(CAMINHO_SAIDA)
        print(f"Arquivo gerado com sucesso: {CAMINHO_SAIDA}")
    except Exception as e:
        print(f"Erro ao salvar o arquivo: {e}")

def menu():
    while True:
        print("\n--- Menu ---")
        print("1. Adicionar Pedido por Declaração")
        print("2. Adicionar Pedido por Nota Fiscal")
        print("3. Gerar Tabela (XLSX)")
        print("4. Sair")

        escolha = input("Escolha uma opção: ").strip()

        if escolha == "1":
            try:
                numero_pedido = input("Digite o número do pedido (Declaração): ").strip()
                valor = float(input("Digite o valor do pedido (em R$): "))
                declaracao_pedidos.append([numero_pedido, valor])
                print("Pedido adicionado com sucesso!")
            except ValueError:
                print("Erro: Digite um valor numérico válido para o valor do pedido.")

        elif escolha == "2":
            try:
                numero_pedido = input("Digite o número do pedido (Nota Fiscal): ").strip()
                valor = float(input("Digite o valor do pedido (em R$): "))
                nota_fiscal_pedidos.append([numero_pedido, valor])
                print("Pedido adicionado com sucesso!")
            except ValueError:
                print("Erro: Digite um valor numérico válido para o valor do pedido.")

        elif escolha == "3":
            salvar_tabela_excel(declaracao_pedidos, nota_fiscal_pedidos)

        elif escolha == "4":
            print("Saindo...")
            break

        else:
            print("Opção inválida. Por favor, tente novamente.")

# Inicia o menu interativo
menu()