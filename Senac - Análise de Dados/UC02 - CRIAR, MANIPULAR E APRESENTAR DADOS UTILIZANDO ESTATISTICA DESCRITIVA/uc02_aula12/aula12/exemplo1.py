from datetime import datetime
import pandas as pd
import polars as pl


# Primeira utilização da biblioteca Polars - pip install polars

# Obtendo dados

try:
    ENDERECO_DADOS = r'../dados/'

    # Tempo Início
    
    hora_inicio = datetime.now()

    print('Carregando os Dados...')

    # Pandas

    # df_janeiro = pd.read_csv(ENDERECO_DADOS + '202501_NovoBolsaFamilia.CSV', sep=';', encoding='iso-8859-1')

    # print(df_janeiro.head())

    # Polars

    df_janeiro_pl = pl.read_csv(ENDERECO_DADOS + '202501_NovoBolsaFamilia.CSV', separator=';', encoding='iso-8859-1')

    print(df_janeiro_pl.head())

    # Tempo Final

    hora_final = datetime.now()

    print(f'Tempo de Execução: {hora_final - hora_inicio}')

except Exception as e:
    print(f'Erro ao obter dados {e}')
