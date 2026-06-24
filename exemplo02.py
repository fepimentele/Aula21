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

    # iso-8859-1 | utf-8 | latin1 | cp1252
    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')

    # df_ocorrencias = df_ocorrencias[
    #     (df_ocorrencias['ano'] == 2022) |
    #     (df_ocorrencias['ano'] == 2023)
    # ]

    # Filtrando por ano (método IsIn())
    # df_ocorrencias = df_ocorrencias[df_ocorrencias['ano'].isin([2003, 2004, 2005])]

    df_ocorrencias.loc[df_ocorrencias['regiao'].str.contains('Grande Niter', na=False), 'regiao'] = 'Grande Niterói'    
    
    # Filtrando por região - Baixada Fluminense

    df_ocorrencias = df_ocorrencias[df_ocorrencias['regiao'] == 'Grande Niterói']

    # delimitando as variáveis:

    df_roubo_veiculo = df_ocorrencias[['munic', 'roubo_veiculo']]

    # agrupando e quantificando as variáveis quantitativas
    df_roubo_veiculo = df_roubo_veiculo.groupby('munic', as_index=False)['roubo_veiculo'].sum()

    # ordena em decrescente
    df_roubo_veiculo = df_roubo_veiculo.sort_values(by='roubo_veiculo', ascending=False)

    # print(df_roubo_veiculo)
                                
except Exception as e:
    print(f'Erro ao obter os dados: {e}')
    exit()

# Obtendo informações:

try:
    print('Obtendo informações a cerca dos roubos de veículos...')
    array_roubo_veiculo = np.array(df_roubo_veiculo['roubo_veiculo'])

    media_roubo_veiculo = np.mean(array_roubo_veiculo)
    mediana_roubo_veiculo = np.median(array_roubo_veiculo)
    distancia = abs((media_roubo_veiculo - mediana_roubo_veiculo) / mediana_roubo_veiculo * 100)

    print('\nMedidas de tendência central:')
    print(29*'=')
    print(f'Média: {media_roubo_veiculo:.2f}')
    print(f'Mediana: {mediana_roubo_veiculo:.2f}')
    print(f'Distância entre média e mediana: {distancia:.2f}%')

    # obtendo os quartis

    q1 = np.quantile(array_roubo_veiculo, 0.25)
    q2 = np.quantile(array_roubo_veiculo, 0.50)
    q3 = np.quantile(array_roubo_veiculo, 0.75)

    print('\nMedidas Posição:')
    print(16*'=')
    print(f'Q1: {q1:.2f}')
    print(f'Q2: {q2:.2f}')
    print(f'Q3: {q3:.2f}')

    # menores

    df_roubo_veiculo_menores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] < q1]

    # maiores

    df_roubo_veiculo_maiores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] > q3]

    print('\nMunicipios com mais roubos')
    print(40 * '=')
    print(df_roubo_veiculo_maiores)

    print('\nMunicipios com mais roubos')
    print(40 * '=')
    # ordem decrescente
    print(df_roubo_veiculo_menores.sort_values(by='roubo_veiculo', ascending=True))

except Exception as e:
    print(f'Erro ao calcular as informações...')

# Verificando Medidas de dispersão - Amplitude total:

try:
    # Amplitude Total = meu maior_valor - menor_valor
    # Quanto mais próximo de zero, maior a homogeneidade dos dados
    # Se for igual a 0 (zero), todos os dados são iguais
    # Quanto mais próximo do maior valor, maior a dispersão
    maximo = np.max(array_roubo_veiculo)
    minimo = np.min(array_roubo_veiculo)
    amplitude = maximo - minimo

    print('\nMedidas de dispersão: ')
    print(25 * '=')
    print(f'Máximo: {maximo}')
    print(f'Mínimo: {minimo}')
    print(f'Amplitude total: {amplitude}')
    
except Exception as e:
    print(f'Erro ao calcular Medidas de dispersão... {e}')


# Outliers:
    
try:
    # IQR (Intervalo Interquartil)
    # É a amplitude dos 50% dos dados mais centrais
    # IQR = Q3 - Q1
    # Ele ignora os valores mais extremos, max e min estão fora
    # Não sofre influência dos extremos
    # Quanto mais próximo de zero, maior a homogeneidade dos dados
    # Se for igual a 0 (zero), todos os dados são iguais
    # Quanto mais próximo do Q3, maior a dispersão
    iqr = q3 - q1

    # print(f'\nIQR: {iqr}')

    # Limite superior:
    limite_superior = q3 + (1.5 * iqr)
      
    # Limite inferior:
    limite_inferior = q1 - (1.5 * iqr)

    # Outliers:
    df_roubo_veiculo_outliers_superiores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] > limite_superior]

    df_roubo_veiculo_outliers_inferiores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] < limite_inferior]

    print('\nMedidas: ')
    print(25 * '=')
    print(f'Mínimo: {minimo}')
    print(f'Limite inferior: {limite_inferior}')
    print(f'Q1: {q1}')
    print(f'Q2: {q2}')
    print(f'Q3: {q3}')
    print(f'IQR: {iqr}')
    print(f'Limite superior: {limite_superior}')
    print(f'Máximo: {maximo}')
    
    # Printando os Outliers:
    print('\nOutliers superiores: ')
    print(50 * '=')
    if len(df_roubo_veiculo_outliers_superiores) == 0:
        print('Não existem Outliers superiores')
    else:
        print(f'\n{df_roubo_veiculo_outliers_superiores}')

    print('\nOutliers inferiores: ')
    print(50 * '=')
    if len(df_roubo_veiculo_outliers_inferiores) == 0:
        print('Não existem Outliers inferiores')
    else:
        print(f'\n{df_roubo_veiculo_outliers_inferiores}')
    
except Exception as e:
    print(f'Erro ao calcular Outliers {e}')


# Calculando assimetria:
    
try:

    # Assimetria
    # Medida que indica como os dados estão distribuidos em torno do valor central
    # Estão distribuidos em torno do Centro?
    # Existe uma quantidade maior de registros maiores ou menores?
    # Para que lado está o peso.
    # É a medida usada para descrever o grau de simetria ou assimetria

    # INTERPRETAÇÃO (Pontos de observação):
    # Assimetria > 1: Positiva alta
    # Valores altos puxando a média para cima.
    # A média tende a ser maior que a mediana

    # Assimetria entre 0.5 e 1: Positiva moderada
    # Há cauda a direita, mas é menos acentuada
    
    # Assimetria entre -0.5 a 0.5: Distribuição aproximadamente simétrica
    # Tendência de dados equilibrados
    # A média, a mediana, e a moda tenha valores próximos

    # Assimetria entre -1 e -0.5: Negativa moderada
    # Há cauda a esquerda, mas é menos acentuada

    # Assimetria < -1: Netagiva alta
    # Valores Baixo, puxando a média para baixo
    # A média tede a ser menor que a mediana

    assimetria = df_roubo_veiculo['roubo_veiculo'].skew()

    # Curtose
    # Descreve o formato da distribuição
    # Nos ajuda a entender como os dados estão concentrados,
    # se próximos à média ou mais espalhados
    # Pode indicar outliers (ou não)

    # Interpretação:
    # Curtose = 0 (Mesocúrtica)
    # Concentração moderada no centro
    # Extremos com menos relevância

    # Curtose > 0 (Leptocúrtica)
    # Pico mais alto
    # Mais valores próximos a média
    # Comum ter outliers bem pesados

    # Curtose < 0 (Platicúrtica)
    # Pico mais achadato
    # Dados mais espalhados
    # Poucos extremos, mas pode haver outliers

    curtose = df_roubo_veiculo['roubo_veiculo'].kurtosis()

    print('\nMedidas de Distribuição: ')
    print(40*'=')
    print(f'Assimetria: {assimetria:.2f}')
    print(f'Curtose: {curtose:.2f}')

except Exception as e:
    print(f'Erro ao plotar o gráfico: {e}')


# Medidas de dispersão "Variabilidade"
    
try:
    print('Calculando a variabilidade dos dados')
    # variância
    # É a medida para observar a dispersão dos dados
    # Observa-se em relação a média
    # É a média dos quadrados, das diferenças entre cada valor e a média
    # OBS.: O resultado da variância está elevado ao quadrado

    # Interpretação:
    # Quanto maior a variância, maior é o afastamento dos valores em relação a média
    # Neste caso, a variância elevada indica alta dispersão

    variancia = np.var(array_roubo_veiculo)

    distancia_var_media = variancia / (media_roubo_veiculo**2) * 100

    # Desvio padrão:
    # É a raiz quadrada da variância
    # É a normalização da Variância. Por isso é mais fácil a interpretação
    # Apresentar o quanto os dados estão afastados da média, tanto para mais, quanto para menos

    desvio_padrao = np.std(array_roubo_veiculo)

    # Coeficiência de Variância
    # É a magnitude do Desvio Padrão em relação à média

    coef_variacao = desvio_padrao / media_roubo_veiculo
    
    print('\nMedidas de Distribuição: ')
    print(40*'=')
    print(f'Variância: {variancia:.2f}')
    print(f'Distância entre Média e Variância: {distancia_var_media:.2f}%')
    print(f'Desvio Padrão: {desvio_padrao:.2f}')
    print(f'Coeficiente de variação: {coef_variacao:.2f}')

except Exception as e:
    print(f'Erro ao plotar o gráfico: {e}')
    


# Visualizando os dados:
try:
    # mostrando cidades com maiores números de roubos
    # plt.figure(figsize=(16, 8))
    
    plt.subplots(2, 2, figsize=(16, 8))
    
    # subplot 1:
    plt.subplot(2, 2, 1)
    df_roubo_veiculo_maiores = (
        df_roubo_veiculo_maiores.sort_values(by='roubo_veiculo', ascending=False)
        .head(10)
        .sort_values(by='roubo_veiculo', ascending=True))
    plt.barh(df_roubo_veiculo_maiores['munic'], df_roubo_veiculo_maiores['roubo_veiculo'])

    # Rótulo de dados:

    deslocamento = max(df_roubo_veiculo_maiores['roubo_veiculo']) * 0.01

    for i, valor in enumerate(df_roubo_veiculo_maiores['roubo_veiculo']):
        plt.text(
            valor + deslocamento,  # posição X
            i,  # posição Y
            f'{valor:,}',
            ha='left',
            fontsize=8
        )

    plt.title('Cidades com os maiores casos de roubos de veículos:')
      
    # subplot 2

    plt.subplot(2, 2, 2)
    # df_roubo_veiculo_menores = (
    #     df_roubo_veiculo_menores.sort_values(by='roubo_veiculo', ascending=True)
    #     .head(10)
    #     .sort_values(by='roubo_veiculo', ascending=False))
    # plt.barh(df_roubo_veiculo_menores['munic'], df_roubo_veiculo_menores['roubo_veiculo'])
    # plt.title('Cidades com os menores casos de roubos de veículos:')

    plt.hist(array_roubo_veiculo, bins=50)
    plt.axvline(media_roubo_veiculo, color='purple', linewidth=1)
    plt.axvline(mediana_roubo_veiculo, color='orange', linewidth=1)
    
    contagens, limites = np.histogram(array_roubo_veiculo, bins=50)


    print('\nFaixas do Histograma')
    for i in range(len(contagens)):
        if contagens[i] > 0:
            print(
                f'Faixa {i+1}'
                f'{limites[i]:.0f} até {limites [i+1]:.0f} roubos: '
                f'=> {contagens[i]} municipios'
            )
        
    
    # Posição 3 - BOXPLOT

    # subplot 3    
    plt.subplot(2, 2, 3)

    plt.boxplot(array_roubo_veiculo, vert=False, showmeans=True, showfliers=False)

    plt.title('Boxplot dos roubos de vaículos por municípios')

    # subplot 4 - MEDIDAS ESTATÍSTICAS
    plt.subplot(2, 2, 4)

    plt.text(0.1, 0.9, f'Média: {media_roubo_veiculo:.2f}', fontsize=8)
    plt.text(0.1, 0.8, f'Mediana: {mediana_roubo_veiculo}', fontsize=8)
    plt.text(0.1, 0.7, f'Distâncoa: {distancia:.2f}', fontsize=8)
    plt.text(0.1, 0.6, f'Menor valor: {minimo}', fontsize=8)
    plt.text(0.1, 0.5, f'Limite inferior: {limite_inferior:.2f}', fontsize=8)
    plt.text(0.1, 0.4, f'Q1: {q1:.2f}', fontsize=8)
    plt.text(0.1, 0.3, f'Q3: {q3:.2f}', fontsize=8)
    plt.text(0.1, 0.2, f'Limite superior: {limite_superior:.2f}', fontsize=8)
    plt.text(0.1, 0.1, f'Maior valor: {maximo}', fontsize=8)
    plt.text(0.1, 0.0, f'Amplitude: {amplitude}', fontsize=8)

    plt.text(0.5, 0.9, f'Assimetria: {assimetria:.2f}', fontsize=8)
    plt.text(0.5, 0.8, f'Curtose: {curtose:.2f}', fontsize=8)
    plt.text(0.5, 0.7, f'Variância: {variancia:.2f}', fontsize=8)
    plt.text(0.5, 0.6, f'Diatância Variância: {distancia_var_media:.2f}%', fontsize=8)
    plt.text(0.5, 0.5, f'Desvio Padrão: {desvio_padrao:.2f}', fontsize=8)
    plt.text(0.5, 0.4, f'Coef. de variação: {coef_variacao:.2f}', fontsize=8)

    plt.title('Resumo estatístico')
    
    plt.axis('off')
    plt.tight_layout()
    plt.show()
        
except Exception as e:
    print(f'Erro ao plotar o gráfico: {e}')
