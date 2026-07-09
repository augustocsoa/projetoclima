#!/usr/bin/env python3
# -*- coding: utf-8 -*-
""" Python scripts for...

Opção 1: Gráfico de Cumes (Ridge Plot / Joyplot) — O mais impactanteEste gráfico cria "montanhas" empilhadas para cada mês ou ano. Ele é visualmente impressionante porque mostra perfeitamente a transição entre a seca e a época de chuvas. Você consegue ver o "pico" dos dias sem chuva mudando de forma suave para os dias de tempestade.


Escolha o Gráfico de Cumes (Ridge Plot) se você quiser mostrar o comportamento científico e a sazonalidade dos dados (como a chuva muda entre inverno e verão).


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

# 1,5 prepara os dados
df["time"] = pd.to_datetime(df["time"])
df["Mes"] = df["time"].dt.strftime("%m - %b")

# Filtramos valores zerados/muito baixos apenas para o gráfico não ficar com uma linha gigante no zero,
# permitindo focar na distribuição das chuvas reais.
df_chuva = df[df["pluv"] > 0.2].copy()

# 2. Configura o estilo "Ridge"
sns.set_theme(style="white", rc={"axes.facecolor": (0, 0, 0, 0)})

# Cria o gráfico empilhado por Mês
paleta = sns.color_palette("Blues", 12)
g = sns.FacetGrid(
    df_chuva,
    row="Mes",
    hue="Mes",
    aspect=15,
    height=0.75,
    palette=paleta,
)

# Desenha as densidades (as montanhas)
g.map(sns.kdeplot, "pluv", bw_adjust=0.5, clip_on=False, fill=True, alpha=1, linewidth=1.5)
g.map(sns.kdeplot, "pluv", clip_on=False, color="white", lw=2, bw_adjust=0.5)

# Desenha a linha horizontal de base de cada mês
g.map(plt.axhline, y=0, lw=2, clip_on=False, color="gray", alpha=0.5)

# Ajustes estéticos para sobrepor os gráficos levemente
g.figure.subplots_adjust(hspace=-0.25)
g.set_titles("")
g.set(yticks=[], ylabel="")
g.despine(bottom=True, left=True)

plt.xlabel("Precipitação (mm)", fontsize=12)
g.figure.suptitle(
    "Densidade e Intensidade das Chuvas ao Longo dos Meses",
    fontsize=14,
    y=0.98,
)

# 7. Salva o grafico em disco
img = "./" + name_out + "_RidgePlot-IA.png"
plt.savefig(img, format='png', dpi=300)

img = "./" + name_out + "_RidgePlot-IA.pgf"
plt.savefig(img, format='pgf', bbox_inches="tight")


plt.show()







sys.exit(0)
