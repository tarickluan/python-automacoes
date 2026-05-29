import pandas as pd
from datetime import datetime

# Caminho do arquivo fornecido
file_path = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Clientes Tray\\clientes.xlsx'

# Ler o arquivo Excel
def load_data(file_path):
    try:
        df = pd.read_excel(file_path)
        return df
    except Exception as e:
        print(f"Erro ao carregar o arquivo: {e}")
        return None

# Filtrar aniversariantes com base no mês fornecido
def filter_by_month(df, month):
    try:
        # Certifique-se de que a coluna de data está no formato correto
        df['Data nascimento'] = pd.to_datetime(df['Data nascimento'], errors='coerce')

        # Filtrar os clientes cujo mês de nascimento corresponde ao informado
        filtered_df = df[df['Data nascimento'].dt.month == month]

        # Selecionar apenas as colunas desejadas
        result = filtered_df[["Nome cliente", "E-mail", "Telefone 2", "Data nascimento"]]
        return result
    except Exception as e:
        print(f"Erro ao filtrar os dados: {e}")
        return None

# Solicitar o mês ao usuário
def get_month_from_user():
    while True:
        try:
            month = int(input("Digite o mês (1-12) para buscar os aniversariantes: "))
            if 1 <= month <= 12:
                return month
            else:
                print("Por favor, insira um número entre 1 e 12.")
        except ValueError:
            print("Entrada inválida. Insira um número entre 1 e 12.")

# Programa principal
def main():
    df = load_data(file_path)
    if df is not None:
        month = get_month_from_user()
        filtered_data = filter_by_month(df, month)

        if filtered_data is not None and not filtered_data.empty:
            print("Clientes aniversariantes do mês selecionado:")
            print(filtered_data)

            # Salvar o resultado em um arquivo Excel
            output_path = f"C:\\Users\\Tarick\\Documents\\VS CODE\\Clientes Tray\\aniversariantes_mes_{month}.xlsx"
            filtered_data.to_excel(output_path, index=False, engine='openpyxl')
            print(f"Relatório salvo em: {output_path}")
        else:
            print("Nenhum aniversariante encontrado para o mês selecionado.")

if __name__ == "__main__":
    main()
