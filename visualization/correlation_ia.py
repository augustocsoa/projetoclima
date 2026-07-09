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

# 1. Carrega o arquivo CSV especificando o separador de ponto e vírgula (;)
# Substitua 'seu_arquivo.csv' pelo nome real do seu arquivo
df = pd.read_csv(fin, sep=";")

# 2. Remove a coluna 'time' para o cálculo da correlação
# Mapas de correlação precisam apenas de variáveis numéricas
df_numerico = df.drop(columns=["time", "category"])

# 3. Calcula a matriz de correlação (Pearson por padrão)
matriz_correlacao = df_numerico.corr()

# 4. Configura o tamanho e o estilo da figura do gráfico
plt.figure(figsize=(8, 6))
sns.set_theme(style="white")

# 5. Desenha o mapa de calor (Heatmap)
sns.heatmap(
    matriz_correlacao,
    annot=True,  # Mostra os valores numéricos dentro dos quadrados
    cmap="coolwarm",  # Paleta de cores (azul para negativa, vermelho para positiva)
    fmt=".2f",  # Arredonda os números para 2 casas decimais
    vmin=-1,  # Limite mínimo da escala de correlação
    vmax=1,  # Limite máximo da escala de correlação
    linewidths=0.5,  # Linhas finas separando os quadrados
)

# 6. Adiciona títulos e ajusta o layout
plt.title("Mapa de Correlação das Variáveis Meteorológicas", fontsize=14, pad=15)
plt.tight_layout()

# 7. Salva o grafico em disco
img = "./" + name_out + "_correlation-IA.png"
plt.savefig(img, format='png', dpi=300)

img = "./" + name_out + "_correlation-IA.pgf"
plt.savefig(img, format='pgf', bbox_inches="tight")

# 8. Exibe o gráfico na tela
plt.show()

sys.exit(0)
