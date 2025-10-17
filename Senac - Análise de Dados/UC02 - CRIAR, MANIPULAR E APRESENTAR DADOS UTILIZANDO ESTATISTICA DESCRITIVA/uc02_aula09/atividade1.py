import pandas as pd
import numpy as np
from utils import limpar_nome_municipio
import matplotlib.pyplot as plt

# OBTENDO OS DADOS

try:
    print('Obtendo dados...')

    ENDERECO_DADOS = "https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv"
    df_ocorrencia = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')

    for i in range(2):

        df_ocorrencia['munic'] = df_ocorrencia['munic'].apply(limpar_nome_municipio)

except Exception as e:
    print(f'Erro de conexão: {e}')
    exit()

df_ocorrencia = df_ocorrencia[['munic', 'estelionato']]

df_estelionato = df_ocorrencia.groupby('munic').sum(['estelionato']).reset_index()

array_estelionato = np.array(df_estelionato['estelionato'])
media_estelionato = np.mean(array_estelionato)
mediana_estelionato = np.median(array_estelionato)
distancia = abs((media_estelionato - mediana_estelionato) / mediana_estelionato)

print(df_estelionato.to_string())

# Medidas

q1 = np.quantile(array_estelionato, 0.25, method='weibull')
q2 = np.quantile(array_estelionato, 0.50, method='weibull')
q3 = np.quantile(array_estelionato, 0.75) # q3 = np.quantile(array_estelionato, 0.75, method='weibull')
iqr = q3 - q1 # Necessário para calcular o Limite Inferior e Superior
limite_inferior = q1 - (1.5 * iqr)
limite_superior = q3 + (1.5 * iqr)
minimo = np.min(array_estelionato)
maximo = np.max(array_estelionato)
amplitude_total = maximo - minimo

# Outliers

df_estelionato_outinf = df_estelionato[df_estelionato['estelionato'] < limite_inferior]
df_estelioneto_outsup = df_estelionato[df_estelionato['estelionato'] > limite_superior]

# Medidas de Dispersão

variancia = np.var(array_estelionato)
distancia_var_media = variancia / ( media_estelionato ** 2 )
desvio_padrao = np.std(array_estelionato)
coef_variacao = desvio_padrao / media_estelionato


# Iniciando Análise

try:
    print('Obtendo informações sobre padrão de estelionato:')


    print("\nMEDIDAS DE TENDENCIA CENTRAL")
    print(30*"=")
    print(f'Média de Estelionatos: {media_estelionato}')
    print(f'Mediana de Estelionatos: {mediana_estelionato}')
    print(f'Distância entre a média e a mediana: {distancia}')

    print("\nMEDIDAS DE DISPERSÃO")
    print(30*"=")
    print(f'Variância: {variancia}')
    print(f'Distância da Média (Variância): {distancia_var_media}')
    print(f'Desvio Padrão: {desvio_padrao}')
    print(f'Coeficiente de Variação: {coef_variacao}')

    # Medidas de Posição


except Exception as e:
    print(f'Erro no processamento das medidas {e}')

# PLOTANDO O  GRÁFICO
# Matplotlib

try:
    plt.subplots(2,2, figsize=(16,10))
    plt.suptitle('Análise de Estelionatos - RJ')

    # Posição 01
    # Boxplot

    plt.subplot(2, 2, 1)
    plt.boxplot(array_estelionato, vert=False, showmeans=True)
    plt.title("Boxplot dos Dados")

    # Posição 02
    # Medidas
    
    plt.subplot(2, 2, 2)
    plt.title('Medidas Estatísticas')
    plt.text(0.1, 0.9, f'Limite inferior: {limite_inferior}', fontsize = 10)
    plt.text(0.1, 0.8, f'Menor Valor: {minimo}', fontsize = 10)
    plt.text(0.1, 0.7, f'Q1: {q1}', fontsize = 10)
    plt.text(0.1, 0.6, f'Mediana: {mediana_estelionato}', fontsize = 10)
    plt.text(0.1, 0.5, f'Q3: {q3}', fontsize = 10)
    plt.text(0.1, 0.4, f'Média: {media_estelionato:.3f}', fontsize = 10)
    plt.text(0.1, 0.3, f'Maior Valor: {maximo}', fontsize = 10)
    plt.text(0.1, 0.2, f'Limite Superior: {limite_superior}', fontsize = 10)

    plt.text(0.5, 0.9, f'Distância Média x Mediana: {distancia:.4f}', fontsize = 10)
    plt.text(0.5, 0.8, f'IQR: {iqr}', fontsize = 10)
    plt.text(0.5, 0.7, f'Amplitude Total: {amplitude_total}', fontsize = 10)
    plt.text(0.5, 0.6, f'Variância: {variancia}', fontsize = 10)
    plt.text(0.5, 0.5, f'Distância da Média (Variância): {distancia_var_media}', fontsize = 10)
    plt.text(0.5, 0.4, f'Desvio Padrão: {desvio_padrao}', fontsize = 10)
    plt.text(0.5, 0.3, f'Coeficiente de Variação: {coef_variacao}')

    # Posição 03
    # Outliers Inferiores

    plt.subplot(2, 2, 3)
    plt.title('Outliers Inferiores')

    if not df_estelionato_outinf.empty:
        dados_inferiores = df_estelionato_outinf.sort_values(by='estelionato', ascending=True) # Exibir de forma crescente
        plt.barh(dados_inferiores['munic'], dados_inferiores['estelionato'])
    else:
        plt.text(0.5, 0.5, "Sem Outliers Inferiores", ha='center', va='center', fontsize = 12)
        plt.title('Outliers Inferiores')
        plt.xticks([])
        plt.yticks([])
    
    # Posição 04
    # Outliers Superiores
    plt.subplot(2, 2, 4)
    plt.title('Outliers Superiores')
    
    if not df_estelioneto_outsup.empty:
        dados_superiores = df_estelioneto_outsup.sort_values(by='estelionato', ascending=True)
        barras = plt.barh(dados_superiores['munic'], dados_superiores['estelionato'])
        plt.bar_label(barras, fmt='%.0f', label_type='edge', fontsize=8, padding=2)
        plt.xticks(fontsize=8)
        plt.yticks(fontsize=8)
        plt.title('Outliers Superiores')
        plt.xlabel('Total de Estelionatos')
    else: # Se não houver outliers superiores
        plt.text(0.5, 0.5, 'Sem outliers superiores', ha='center', va='center', fontsize = 12)
        plt.xticks([])
        plt.yticks([])
        
    plt.tight_layout()
    plt.show()

except Exception as e:
    print(f'Erro no plotar: {e}')