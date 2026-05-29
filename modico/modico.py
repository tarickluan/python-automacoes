import pandas as pd

# Caminho para o arquivo XLSX de entrada e o CSV de saída
input_file = 'C:\\Users\\RaYon3\\Documents\\Python\\modico\\dados.xlsx'  # Substitua pelo caminho do seu arquivo XLSX
output_file = 'C:\\Users\\RaYon3\\Documents\\Python\\modico\\resultado.csv'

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

# Adiciona a coluna 'SERVIÇO' com o valor fixo "MÓDICO"
df_reorganizado['SERVICO'] = '20117'
df_reorganizado['VALOR DECLARADO'] = 'R$95,00'

# Corrige o campo CEP para que tenha sempre 8 dígitos, adicionando '0' no início se necessário
df_reorganizado['CEP'] = df_reorganizado['CEP'].apply(lambda x: str(x).zfill(8))

# Substitui vírgulas no endereço por ponto e vírgula para evitar problemas no CSV
df_reorganizado['ENDERECO'] = df_reorganizado['ENDERECO'].str.replace(',', ';')

# Salva o DataFrame reorganizado em um arquivo CSV com codificação ISO-8859-1
df_reorganizado.to_csv(output_file, index=False, encoding='ISO-8859-1')

print(f"Arquivo CSV salvo com sucesso em {output_file}")
