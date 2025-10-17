from datetime import datetime
import pandas as pd
import polars as pl

# Obtendo dados

try:
    ENDERECO_DADOS = r'../dados/'

    hora_inicio = datetime.now()

    lista_arquivos = ['202501_NovoBolsaFamilia.CSV',
                      '202502_NovoBolsaFamilia.CSV',
                      '202503_NovoBolsaFamilia.CSV',
                      '202504_NovoBolsaFamilia.CSV',
                      '202505_NovoBolsaFamilia.CSV']

    df_bolsa_familia = None

    for cada_arquivo in lista_arquivos:
        print(f'Processando o arquivo {cada_arquivo}')

        # Pandas
        df = pd.read_csv(ENDERECO_DADOS + cada_arquivo, sep=';', encoding='iso-8859-1')

        if df_bolsa_familia is None:
            df_bolsa_familia = df
        else:
            df_bolsa_familia = pd.concat([df_bolsa_familia, df])

        print(df)
        print(df.shape) # .shape exibe a quantidade de linhas e colunas no dataframe

        del df # apaga os dados da variável temporária df para otimizar a memória RAM do computador
    
    print('Bolsa Família Concatenado')
    print(df_bolsa_familia.head())
    print(df_bolsa_familia.shape)

    # Tempo Final

    hora_final = datetime.now()

    print(f'Tempo de Execução: {hora_final - hora_inicio}')

    hora_final = datetime.now()

except Exception as e:
    print(f'Erro ao obter dados {e}')