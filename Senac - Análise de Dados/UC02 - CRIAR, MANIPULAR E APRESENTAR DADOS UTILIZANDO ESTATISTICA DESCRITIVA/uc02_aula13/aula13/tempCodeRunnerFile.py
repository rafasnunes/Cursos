    # Converter para float o valor da parcela
    df_bolsa_familia = df_bolsa_familia.with_columns(
        pl.col('VALOR PARCELA').str.replace(',', '.').cast(pl.Float64)
    )

    print('Dados concatenados com sucesso!')

    print('Iniciando a gravação do arquivo Parquet')