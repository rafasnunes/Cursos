from datetime import datetime
import polars as pl
import os
import gc #Garbage Collector

ENDERECO_DADOS = r'../../dados/'

ENDERECO_DADOS_BRONZE = r'../../dados/bronze/'

try:
    print('Obtendo dados...')

    inicio = datetime.now()

    df_bolsa_familia = None

    # lista dos csvs que serão processados

    lista_arquivos = []

    lista_dir_arquivos = os.listdir(ENDERECO_DADOS)

    # pegando apenas os csvs

    for arquivo in lista_dir_arquivos:
        if arquivo.endswith('.csv'):
            lista_arquivos.append(arquivo)
    
    print(lista_arquivos)

    for arquivo in lista_arquivos:
        print(f'Lendo o arquivo {arquivo}')

        df = pl.read_csv(ENDERECO_DADOS + arquivo, separator=';', encoding='iso-8859-1')

        if df_bolsa_familia is None:
            df_bolsa_familia = df
        else:
            df_bolsa_familia = pl.concat([df_bolsa_familia, df]) # concatena os dados do dataframe df ao df_bolsa_familia que já tem os dados da primeira passagem do for

        print(df.head())

        del df
  
        print(f'Arquivo {arquivo} processado com sucesso.')

    print(df_bolsa_familia.head())

    # Converter para float o valor da parcela
    df_bolsa_familia = df_bolsa_familia.with_columns(
        pl.col('VALOR PARCELA').str.replace(',', '.').cast(pl.Float64)
    )

    print('Dados concatenados com sucesso!')

    print('Iniciando a gravação do arquivo Parquet')

    df_bolsa_familia.write_parquet(ENDERECO_DADOS_BRONZE + 'bolsa_familia.parquet')
    
    print(df_bolsa_familia.head())
    print(df_bolsa_familia.shape)

    del df_bolsa_familia

    gc.collect()

    print('Gravação do arquivo parquet concluída com sucesso.')

    fim = datetime.now()

    print(f'Tempo de execução: { fim - inicio}')


except Exception as e:
    print(f'Erro ao obter os dados: {e}')