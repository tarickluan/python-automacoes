import pandas as pd

input_file = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Modicos Import\\dados oleos + farmacia.xlsx'  
output_file = 'C:\\Users\\Tarick\\Documents\\VS CODE\\Modicos Import\\livros oleos + farmacia viva.csv'

# Carrega o arquivo XLSX em um DataFrame
df = pd.read_excel(input_file)

# Reorganiza as colunas para a ordem especificada e renomeia conforme desejado
df_reorganizado = df.rename(columns={
    'Nome': 'DESTINATARIO',
    'Endereço': 'ENDERECO',
    'Número': 'NUMERO',
    'CEP': 'CEP',
    'Estado': 'UF',
    'Complemento': 'COMPLEMENTO'
})

# Define a ordem das colunas no DataFrame
df_reorganizado = df_reorganizado[['DESTINATARIO', 'ENDERECO', 'NUMERO', 'CEP', 'UF', 'COMPLEMENTO']]


df_reorganizado['SERVICO'] = '03298'
df_reorganizado['VALOR DECLARADO'] = 'R$99,00'
df_reorganizado['CEP'] = df_reorganizado['CEP'].apply(lambda x: str(x).zfill(8))


# Substitui vírgulas no endereço por ponto e vírgula para evitar problemas no CSV
df_reorganizado['ENDERECO'] = df_reorganizado['ENDERECO'].str.replace(',', ';')

# Salva o DataFrame reorganizado em um arquivo CSV com codificação ISO-8859-1
df_reorganizado.to_csv(output_file, index=False, encoding='utf-8-sig')

print(f"Arquivo CSV salvo com sucesso em {output_file}")