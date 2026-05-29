import pandas as pd

input_file = 'C:\\Users\\RaYon3\\Documents\\VS CODE\\Modicos Import\\dados oleos.xlsx'  
output_file = 'C:\\Users\\RaYon3\\Documents\\VS CODE\\Modicos Import\\livros oleos essenciais.csv'

# Carrega o arquivo XLSX com todas as colunas como string
df = pd.read_excel(input_file, dtype=str)

# Reorganiza e renomeia as colunas
df_reorganizado = df.rename(columns={
    'Nome': 'DESTINATARIO',
    'Endereço': 'ENDERECO',
    'Número': 'NUMERO',
    'CEP': 'CEP',
    'Estado': 'UF',
    'Cidade': 'CIDADE',                    
    'Complemento': 'COMPLEMENTO',
    'Valor Declarado': 'VALOR DECLARADO',  
    'Produto': 'PRODUTO'         
})

# Seleciona e reordena as colunas (incluindo CIDADE após UF)
df_reorganizado = df_reorganizado[['DESTINATARIO', 'ENDERECO', 'NUMERO', 'CEP', 'UF', 'CIDADE', 'COMPLEMENTO', 'VALOR DECLARADO', 'PRODUTO']]

# Corrige CEPs: remove não numéricos, trata nulos e preenche com zeros à esquerda
df_reorganizado['CEP'] = df_reorganizado['CEP'].fillna('').astype(str)                      # Garante string e substitui NaN por string vazia
df_reorganizado['CEP'] = df_reorganizado['CEP'].str.replace(r'\D', '', regex=True)          # Remove tudo que não for número
df_reorganizado['CEP'] = df_reorganizado['CEP'].apply(lambda x: x.zfill(8) if x else '')    # zfill se houver conteúdo

# Adiciona apenas a coluna SERVICO como fixa
df_reorganizado['SERVICO'] = '20192'
df_reorganizado['VALOR DECLARADO'] = 'R$95,00' 
df_reorganizado['PRODUTO'] = '1 livro {{95.00}}'
# Substitui vírgulas por ponto e vírgula no endereço
df_reorganizado['ENDERECO'] = df_reorganizado['ENDERECO'].str.replace(',', ';')

# Reordena as colunas na ordem final desejada (incluindo CIDADE)
colunas_finais = ['DESTINATARIO', 'ENDERECO', 'NUMERO', 'CEP', 'UF', 'CIDADE', 'COMPLEMENTO', 'SERVICO', 'VALOR DECLARADO', 'PRODUTO']
df_reorganizado = df_reorganizado[colunas_finais]

# Salva como CSV com codificação compatível com Excel
df_reorganizado.to_csv(output_file, index=False, encoding='utf-8-sig')
print(f"✅ Arquivo CSV salvo com sucesso em: {output_file}")
print(f"📊 Total de registros processados: {len(df_reorganizado)}")
print("📋 Colunas no arquivo final:")
for i, coluna in enumerate(colunas_finais, 1):
    print(f"   {i}. {coluna}")

# Mostra as primeiras linhas para verificação
print("\n📄 Amostra dos dados:")
print(df_reorganizado.head())