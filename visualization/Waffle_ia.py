#!/usr/bin/env python3
# -*- coding: utf-8 -*-
""" Python scripts for...

Opção 2: Gráfico de Waffle (Waffle Chart) — O melhor para relatórios e dashboardsO gráfico de waffle substitui o antigo gráfico de pizza. Ele mostra um quadrado de 10x10 (100 quadradinhos) onde cada bloco representa 1% dos dias do seu histórico. É extremamente intuitivo e excelente para apresentações executivas.

Escolha o Gráfico de Waffle se o objetivo for uma apresentação rápida para mostrar o impacto estatístico acumulado (ex: "80% dos dias do ano quase não chove, mas 2% são críticos").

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

from pywaffle import Waffle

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


# 1. Carrega os dados e categoriza nos seus intervalos específicos

limites = [-0.01, 0.20, 20.0, 30.0, 50.0, 80.0, 120.0, 99999]
nomes_intervalos = [
    "0 ~ 0.20 mm",
    "0.21 ~ 20 mm",
    "20.1 ~ 30 mm",
    "30.1 ~ 50 mm",
    "50.1 ~ 80 mm",
    "80.1 ~ 120 mm",
    "> 120 mm",
]

df["Intervalo"] = pd.cut(
    df["pluv"], bins=limites, labels=nomes_intervalos, right=True
)

# 2. Conta quantos dias caíram em cada intervalo
contagem = df["Intervalo"].value_counts().to_dict()

# 3. Desenha o Gráfico de Waffle
fig = plt.figure(
    FigureClass=Waffle,
    rows=10,  # Cria uma matriz 10x10 (100 blocos representando proporções)
    values=contagem,
    legend={
        "loc": "upper left",
        "bbox_to_anchor": (1, 1),
        "fontsize": 11,
        "frameon": False,
    },
    colors=[
        "#e0e0e0",
        "#a1c9f4",
        "#8de5a1",
        "#ffb57a",
        "#ff9f9b",
        "#d0bbff",
        "#debb9b",
    ],
    figsize=(11, 5),
)

plt.title(
    "Proporção Total de Dias por Intervalo de Precipitação",
    fontsize=14,
    pad=15,
)


# 7. Salva o grafico em disco
img = "./" + name_out + "_Waffle-IA.png"
plt.savefig(img, format='png', dpi=300)

img = "./" + name_out + "_Waffle-IA.pgf"
plt.savefig(img, format='pgf', bbox_inches="tight")

plt.show()



sys.exit(0)
