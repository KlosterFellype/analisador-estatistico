"""
Analisador Estatistico de Resultados
Calcula estatisticas descritivas de medidas analiticas para controle de qualidade.
Autor: Fellype Kloster
"""

# Coleta das medidas: lista vazia preenchida pelo que o usuario digitar
medidas = []
entrada = input("Cole as medidas separadas por virgula: ")
partes = entrada.split(",")  # quebra o texto numa lista, separando pela virgula

for parte in partes:
    medidas.append(float(parte))  # converte cada pedaco em numero e adiciona a lista

# Somatoria e media (acumulador)
soma = 0
for medida in medidas:
    soma = soma + medida  # soma cada medida ao acumulador
media = soma / len(medidas)

# Desvio-padrao amostral: segundo acumulador para a soma dos quadrados das diferencas
soma_quadrados = 0
for medida in medidas:
    soma_quadrados = soma_quadrados + (medida - media) ** 2  # distancia de cada medida a media, ao quadrado

variancia = soma_quadrados / (len(medidas) - 1)  # variancia amostral (divide por n-1)
desvio = variancia ** 0.5  # desvio-padrao = raiz quadrada da variancia (** 0.5)
cv = (desvio / media) * 100  # coeficiente de variacao (CV%)

# Minimo, maximo e amplitude
menor = min(medidas)
maior = max(medidas)
amplitude = maior - menor

# Exibicao dos resultados
print(f'\n======== Resultados ========')
print(f'Somatoria: {soma:.2f}')
print(f'Media: {media:.2f}')
print(f'Minimo: {menor:.2f}  |  Maximo: {maior:.2f}')
print(f'Amplitude: {amplitude:.2f}')
print(f'Desvio-padrao: {desvio:.2f}')
print(f'CV%: {cv:.2f}%')