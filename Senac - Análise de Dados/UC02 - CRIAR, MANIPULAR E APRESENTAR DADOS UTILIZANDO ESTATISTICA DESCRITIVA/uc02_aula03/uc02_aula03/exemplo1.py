# pip install sqlalchemy pymysql

from sqlalchemy import create_engine, text

# Variáveis de conexão

host = 'localhost'
user = 'root'
password = ''
database = 'bd_analise'

# Função para iniciar a conexão com o banco

def conecta_banco():
    try:
        # URL de conexão com o banco de dados
        engine = create_engine(f'mysql+pymysql://{user}:{password}@{host}/{database}')

        with engine.connect() as conexao:
            query = 'SELECT * FROM vendas'

            resultado = conexao.execute(text(query))

            # print(resultado)

            if resultado.rowcount > 0:
                for item in resultado:
                    # print(item) - Imprime todas as colunas da tabela do BD
                    print(item[0], item[1], item[2]) # Imprime apenas as colunas definidas


    except Exception as e:
        print(f'Erro: {e}')    


conecta_banco()
