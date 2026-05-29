import pandas as pd

# Definir caminho do arquivo de entrada e saída
input_file = "C:\\Users\\Tarick\\Documents\\VS CODE\\Clientes Import\\peidos.xlsx"
output_file = "C:\\Users\\Tarick\\Documents\\VS CODE\\Clientes Import\\resultado extracao saude mulher.xlsx" 

# Ler o arquivo Excel
df = pd.read_excel(input_file)

# Selecionar colunas desejadas
colunas_desejadas = ["Pedido", "Nome do Cliente", "Email", "Celular"]
df_extraido = df[colunas_desejadas]

# Salvar os dados extraídos em um novo arquivo Excel
df_extraido.to_excel(output_file, index=False)

print(f"Arquivo {output_file} gerado com sucesso!")
     