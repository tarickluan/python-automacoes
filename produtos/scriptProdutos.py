import pandas as pd

pd.set_option('display.max_columns', None)  # Exibe todas as colunas
pd.set_option('display.max_colwidth', None)  # Mostra todo o conteúdo das colunas, sem truncar
pd.set_option('display.width', 1000)  # Ajusta a largura total da tabela

# Carrega o arquivo XLSX
arquivo = 'c:/Users/Tarick/Downloads/Produtos_mais_vendidos.xlsx'

try:
    # Lê o arquivo Excel
    df = pd.read_excel(arquivo)
    print(f"Arquivo {arquivo} lido com sucesso!\n")
    
    # Exibe as primeiras linhas do arquivo para verificar a leitura
    # print("Primeiras linhas do arquivo:")
    # print(df.head())
    
    # Limpa os nomes das colunas, removendo espaços extras
    df.columns = df.columns.str.strip()

    # Exclui colunas desnecessárias
    colunas_para_manter = ['Unnamed: 1', 'Unnamed: 3', 'Unnamed: 4']
    df = df[colunas_para_manter]

    # Renomeia as colunas para facilitar o acesso
    df.columns = ['Nome', 'Quantidade', 'Valor']
    
    # Converte a coluna 'Valor' para numérico, forçando erros para NaN
    df['Valor'] = pd.to_numeric(df['Valor'], errors='coerce')

    # Formata a coluna 'Valor' para estilo monetário de Reais
    df['Valor'] = df['Valor'].apply(lambda x: f"R$ {x:,.2f}")

    while True:
        # Verifica se a coluna 'Nome' é a correta
        coluna_produto = 'Nome'  # Modifique com o nome correto da coluna onde estão os produtos
    
        # Converte os valores da coluna para string e remove valores nulos
        df[coluna_produto] = df[coluna_produto].astype(str).fillna('')

        # Solicita o nome do produto para filtro
        produto_filtro = input("\nDigite o nome do produto que deseja filtrar: ")
    
        if produto_filtro.lower() == 'sair':
            print("Saindo do programa.")
            break

        # Filtra ignorando maiúsculas e minúsculas
        filtro = df[df[coluna_produto].str.contains(produto_filtro, case=False, na=False)]

        # Verifica se encontrou algum resultado
        if not filtro.empty:
            print(f"\nResultados encontrados para '{produto_filtro}':\n")
            print(filtro)
        else:
            print(f"\nNenhum dado encontrado para o produto '{produto_filtro}'. Confira o nome e tente novamente.")

except FileNotFoundError:
    print(f"Erro: O arquivo {arquivo} não foi encontrado.")
except Exception as e:
    print(f"Ocorreu um erro: {e}")