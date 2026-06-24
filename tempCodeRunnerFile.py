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

    df_veiculos_recuperados = df_veiculos_recuperados.sort_values(by='roubo_veiculo', ascending=False)

except Exception as e:
    print(f'Erro ao obter os dados: {e}')
    exit()