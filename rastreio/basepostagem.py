import pandas as pd
import numpy as np
from openpyxl import load_workbook

# Configuração dos arquivos
input_file = 'C:\\Users\\RaYon3\\Documents\\VS CODE\\Base Postagem\\Livro Eubiose.xlsx'
output_file = 'C:\\Users\\RaYon3\\Documents\\VS CODE\\Base Postagem\\Livro Eubiose atualizado.xlsx'

def processar_rastreios():
    """
    Lê a aba 'Base de postagem' e atualiza códigos de rastreio nas outras abas
    baseado na correspondência de nomes de clientes.
    """
    try:
        # Ler todas as abas do arquivo
        print("📖 Lendo arquivo Excel...")
        excel_file = pd.ExcelFile(input_file)
        all_sheets = excel_file.sheet_names
        print(f"Abas encontradas: {all_sheets}")
        
        # Verificar se existe a aba 'Base de postagem'
        if 'Base de postagem' not in all_sheets:
            print("❌ Aba 'Base de postagem' não encontrada!")
            return
        
        # Ler a aba Base de postagem (referência)
        print("📋 Carregando aba 'Base de postagem'...")
        df_base = pd.read_excel(input_file, sheet_name='Base de postagem', dtype=str)
        
        # Verificar colunas necessárias na base
        colunas_necessarias = ['DESTINATARIO', 'OBJETO']
        colunas_base = df_base.columns.tolist()
        print(f"Colunas na Base de postagem: {colunas_base}")
        
        # Tentar encontrar colunas similares se não existirem exatamente
        col_nome = None
        col_rastreio = None
        
        for col in colunas_base:
            if any(palavra in col.upper() for palavra in ['NOME', 'DESTINAT', 'CLIENT']):
                col_nome = col
            elif any(palavra in col.upper() for palavra in ['OBJETO', 'RASTR', 'CODIGO']):
                col_rastreio = col
        
        if not col_nome or not col_rastreio:
            print(f"❌ Colunas necessárias não encontradas!")
            print(f"Coluna de nome encontrada: {col_nome}")
            print(f"Coluna de rastreio encontrada: {col_rastreio}")
            return
        
        print(f"✅ Usando coluna de nome: '{col_nome}'")
        print(f"✅ Usando coluna de rastreio: '{col_rastreio}'")
        
        # Criar dicionário de mapeamento nome -> código de rastreio
        # Limpar e padronizar nomes para comparação
        df_base[col_nome] = df_base[col_nome].fillna('').astype(str).str.strip().str.upper()
        df_base[col_rastreio] = df_base[col_rastreio].fillna('').astype(str).str.strip()
        
        # Filtrar apenas registros com código de rastreio válido
        df_base_validos = df_base[
            (df_base[col_rastreio] != '') & 
            (df_base[col_rastreio] != 'NAN') & 
            (df_base[col_rastreio].notna())
        ]
        
        # Criar dicionário de mapeamento
        mapeamento_rastreio = dict(zip(df_base_validos[col_nome], df_base_validos[col_rastreio]))
        print(f"📊 {len(mapeamento_rastreio)} códigos de rastreio válidos encontrados na base")
        
        # Processar outras abas
        abas_para_processar = [aba for aba in all_sheets if aba != 'Base de postagem']
        
        # Criar um writer para salvar o arquivo atualizado
        with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
            # Copiar a aba base sem alterações
            df_base.to_excel(writer, sheet_name='Base de postagem', index=False)
            
            total_atualizacoes = 0
            
            for aba in abas_para_processar:
                print(f"\n🔄 Processando aba: '{aba}'")
                
                try:
                    df_aba = pd.read_excel(input_file, sheet_name=aba, dtype=str)
                    
                    if df_aba.empty:
                        print(f"⚠️  Aba '{aba}' está vazia")
                        df_aba.to_excel(writer, sheet_name=aba, index=False)
                        continue
                    
                    # Encontrar coluna de nome na aba atual
                    colunas_aba = df_aba.columns.tolist()
                    col_nome_aba = None
                    col_rastreio_aba = None
                    
                    for col in colunas_aba:
                        if any(palavra in col.upper() for palavra in ['NOME', 'DESTINAT', 'CLIENT']):
                            col_nome_aba = col
                        elif any(palavra in col.upper() for palavra in ['RASTR', 'OBJETO', 'CODIGO']):
                            col_rastreio_aba = col
                    
                    if not col_nome_aba:
                        print(f"⚠️  Coluna de nome não encontrada na aba '{aba}'")
                        df_aba.to_excel(writer, sheet_name=aba, index=False)
                        continue
                    
                    # Se não existe coluna de rastreio, criar uma
                    if not col_rastreio_aba:
                        col_rastreio_aba = 'Rastreio'
                        df_aba[col_rastreio_aba] = ''
                        print(f"➕ Coluna 'Rastreio' criada na aba '{aba}'")
                    
                    print(f"   Nome: '{col_nome_aba}' | Rastreio: '{col_rastreio_aba}'")
                    
                    # Padronizar nomes para comparação
                    df_aba[col_nome_aba] = df_aba[col_nome_aba].fillna('').astype(str).str.strip().str.upper()
                    
                    # Contar atualizações nesta aba
                    atualizacoes_aba = 0
                    
                    # Atualizar códigos de rastreio
                    for idx, nome in enumerate(df_aba[col_nome_aba]):
                        if nome in mapeamento_rastreio:
                            # Verificar se já tem rastreio
                            rastreio_atual = str(df_aba.loc[idx, col_rastreio_aba]).strip()
                            if rastreio_atual == '' or rastreio_atual == 'nan' or pd.isna(rastreio_atual):
                                df_aba.loc[idx, col_rastreio_aba] = mapeamento_rastreio[nome]
                                atualizacoes_aba += 1
                    
                    print(f"   ✅ {atualizacoes_aba} códigos de rastreio atualizados")
                    total_atualizacoes += atualizacoes_aba
                    
                    # Salvar aba processada
                    df_aba.to_excel(writer, sheet_name=aba, index=False)
                    
                except Exception as e:
                    print(f"❌ Erro ao processar aba '{aba}': {str(e)}")
                    # Tentar salvar a aba original em caso de erro
                    try:
                        df_original = pd.read_excel(input_file, sheet_name=aba)
                        df_original.to_excel(writer, sheet_name=aba, index=False)
                    except:
                        pass
        
        print(f"\n🎉 Processamento concluído!")
        print(f"📊 Total de códigos de rastreio atualizados: {total_atualizacoes}")
        print(f"💾 Arquivo salvo como: {output_file}")
        
        # Mostrar resumo
        print(f"\n📋 Resumo:")
        print(f"   • Arquivo original: {input_file}")
        print(f"   • Arquivo atualizado: {output_file}")
        print(f"   • Abas processadas: {len(abas_para_processar)}")
        print(f"   • Códigos disponíveis na base: {len(mapeamento_rastreio)}")
        print(f"   • Total de atualizações: {total_atualizacoes}")
        
    except FileNotFoundError:
        print(f"❌ Arquivo '{input_file}' não encontrado!")
    except Exception as e:
        print(f"❌ Erro geral: {str(e)}")

# Executar o processamento
if __name__ == "__main__":
    processar_rastreios()
