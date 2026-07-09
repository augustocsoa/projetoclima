#!/usr/bin/env python3
# -*- coding: utf-8 -*-
""" Python scripts for...

"""

import os
import sys
import glob
import yaml
import argparse

#import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

####
#import pprint
import matplotlib as mpl
# Use the pgf backend (must be done before import pyplot interface)
mpl.use('pgf')
import matplotlib.pyplot as plt
import pickle
import pprint

# if __name__ == "__main__":
#args = parse_args()

#r"""
#print(plt.rcParams.keys())
#exit(0)

plt.rcParams.update({
    "pgf.texsystem": "pdflatex",
    "font.family": "serif",
    "text.usetex": True,
    "pgf.rcfonts": True,
    "font.size": 8,
    "figure.titlesize": 12,
    "figure.titleweight": 'bold',
    "pgf.preamble": "\n".join([
      r"\usepackage[utf8x]{inputenc}",
      r"\usepackage[T1]{fontenc}",
    ]),
})

SMALL_SIZE = 8
MEDIUM_SIZE = 10
BIGGER_SIZE = 12

plt.rc('font', size=SMALL_SIZE)          # controls default text sizes
plt.rc('axes', titlesize=SMALL_SIZE)     # fontsize of the axes title
plt.rc('axes', labelsize=SMALL_SIZE)    # fontsize of the x and y labels
plt.rc('xtick', labelsize=SMALL_SIZE)    # fontsize of the tick labels
plt.rc('ytick', labelsize=SMALL_SIZE)    # fontsize of the tick labels
plt.rc('legend', fontsize=SMALL_SIZE)    # legend fontsize
plt.rc('figure', titlesize=BIGGER_SIZE)  # fontsize of the figure title

""" #"""

#plt.style.use('default')
#plt.style.use('classic')
#plt.style.use('ggplot')
#plt.style.use('seaborn')
#plt.style.use('Solarize_Light2')
#plt.style.use('bmh')
#plt.style.use('tex')


def set_size(width, fraction=1, subplots=(1, 1)):
  """Set figure dimensions to avoid scaling in LaTeX.

  Parameters
  ----------
  width: float or string
          Document width in points, or string of predined document type
  fraction: float, optional
          Fraction of the width which you wish the figure to occupy
  subplots: array-like, optional
          The number of rows and columns of subplots.
  Returns
  -------
  fig_dim: tuple
          Dimensions of figure in inches
  """
  if width == 'thesis':
      width_pt = 426.79135
  elif width == 'beamer':
      width_pt = 307.28987
  else:
      width_pt = width

  # Width of figure (in pts)
  fig_width_pt = width_pt * fraction
  # Convert from pt to inches
  inches_per_pt = 1 / 72.27
  inches_per_pt = 1 / 72.27

  # Golden ratio to set aesthetic figure height
  # https://disq.us/p/2940ij3
  golden_ratio = (5**.5 - 1) / 2

  # Figure width in inches
  fig_width_in = fig_width_pt * inches_per_pt
  # Figure height in inches
  fig_height_in = fig_width_in * golden_ratio * (subplots[0] / subplots[1])

  return (fig_width_in, fig_height_in)

width = 455

print(set_size(width))
#sys.exit(0)



####

fin = sys.argv[1]
name_out = fin.split("/")[2]

# 1. Carrega o arquivo CSV
df = pd.read_csv(fin, sep=";")

# 1,5. Remove a coluna 'time' para o cálculo da correlação
# Mapas de correlação precisam apenas de variáveis numéricas
df_numerico = df.drop(columns=["category"])

# 2. Garante que as colunas estão no formato correto
df["time"] = pd.to_datetime(df["time"])
df["pluv"] = pd.to_numeric(df["pluv"])

# Extrai o nome do mês (em português) para o eixo do gráfico
df["Mes"] = df["time"].dt.strftime("%m - %b")

# 3. Define os limites (bins) e os nomes dos intervalos de chuva
# O valor 99999 serve para cobrir qualquer valor acima de 120
limites = [-0.01, 0.20, 20.0, 30.0, 50.0, 80.0, 120.0, 99999]
nomes_intervalos = [
    "0 ~ 0.20",
    "0.21 ~ 20",
    "20.1 ~ 30",
    "30.1 ~ 50",
    "50.1 ~ 80",
    "80.1 ~ 120",
    "> 120",
]

# Cria a nova coluna categorizada
df["Intervalo_Pluv"] = pd.cut(
    df["pluv"], bins=limites, labels=nomes_intervalos, right=True
)

# 4. Cria uma tabela cruzada (Contagem de dias por Mês e Intervalo)
# Usamos .reindex para garantir que todos os intervalos apareçam na ordem correta
tabela_contagem = pd.crosstab(df["Mes"], df["Intervalo_Pluv"]).reindex(
    columns=nomes_intervalos, fill_value=0
)

# 5. Configura e desenha o Mapa de Calor
plt.figure(figsize=(12, 7))

sns.heatmap(
    tabela_contagem,
    annot=True,  # Mostra a quantidade de dias dentro do quadrado
    fmt="d",  # Exibe como número inteiro (dias)
    cmap="YlGnBu",  # Paleta que vai do amarelo (poucos dias) ao azul escuro (muitos dias)
    linewidths=0.5,
    cbar_kws={"label": "Quantidade de Dias"},
)

# 6. Ajusta títulos e rótulos
plt.title(
    "Distribuição de Dias por Intervalo de Chuva (pluv) e Mês",
    fontsize=14,
    pad=15,
)
plt.xlabel("Intervalos de Precipitação (mm)", fontsize=11, labelpad=10)
plt.ylabel("Mês do Ano", fontsize=11)
plt.xticks(rotation=45)  # Rotaciona as legendas de baixo para não embolar
plt.tight_layout()

# 7. Salva o grafico em disco
img = "./" + name_out + "_heatmap-IA.png"
plt.savefig(img, format='png', dpi=300)

img = "./" + name_out + "_heatmap-IA.pgf"
plt.savefig(img, format='pgf', bbox_inches="tight")

# 8. Exibe o gráfico
plt.show()
