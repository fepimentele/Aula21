# python -m venv venv
# source ./venv/Scripts/activate
# pip install pandas
# pip install pandas numpy
# pip install matplotlib

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# obtendo dados:

try: 
    print('Obtendo os dados...')

    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    df_recuperacao_veiculos = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')

    df_veiculos_recuperados = df_recuperacao_veiculos[['cisp', 'recuperacao_veiculos']]

    df_veiculos_recuperados = df_veiculos_recuperados.groupby('cisp', as_index=False)['recuperacao_veiculos'].sum()

    df_veiculos_recuperados = df_veiculos_recuperados.sort_values(by='recuperacao_veiculos', ascending=False)

    print(df_veiculos_recuperados)


except Exception as e:
    print(f'Erro ao obter os dados: {e}')
    exit()

try:
    print('Obtendo informações a cerca dos veículos recuperados...')
    array_veiculos_recuperados = np.array(df_veiculos_recuperados['recuperacao_veiculos'])
    
    media_veiculos_recuperados = np.mean(array_veiculos_recuperados)
    mediana_veiculos_recuperados = np.median(array_veiculos_recuperados)
    distancia = abs((media_veiculos_recuperados - media_veiculos_recuperados) / mediana_veiculos_recuperados * 100)

    print('\nMedidas de tendência central:')
    print(35*'=')
    print(f'Média: {media_veiculos_recuperados:.2f}')
    print(f'Mediana: {mediana_veiculos_recuperados:.2f}')
    print(f'Distância entre média e mediana: {distancia:.2f}%')



