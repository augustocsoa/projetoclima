#https://keras.io/examples/timeseries/timeseries_weather_forecasting/

# Common imports
import os
import sys
import glob
import yaml
import argparse

# Own modules (local sources)
sys.path.append("../../")
sys.path.append("../")
sys.path.append("./")

from lib.config import *
from lib.decor import *

# Especific imports
# Especific imports
import json
import math
import numpy as np
import pandas as pd
import seaborn as sns
from tabulate import tabulate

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


fin = sys.argv[1]
name_out = fin.split("/")[2]

pd.set_option("display.precision", 2)
pd.options.display.float_format = '{:,.2f}'.format
#df = pd.read_csv(fin, sep=';', on_bad_lines='skip', float_precision=None, converters = {'no': str,'pluv_vol':str}, parse_dates=['time'] )
df = pd.read_csv(fin, sep=';', decimal=".", on_bad_lines='skip', float_precision=None, parse_dates=['time'] )
#df.set_index('time',inplace=True)

print('\x1b[6;30;42m' + '*** Original DF ***' + '\x1b[0m')
print (df.info())
print (df.head())

print(tabulate(df.info(), tablefmt='fancy_grid'))
print (df.describe())



#sys.exit(0)

titles = [
    "Temperatura",
    "Umidade",
    "Pressão",
    "Altitude",
    "Pluv",
]

feature_keys = [
    "temp",
    "umid",
    "pres",
    "alti",
    "pluv",
]

colors = [
    "blue",
    "orange",
    "green",
    "red",
    "purple",
]

date_time_key = "time"
time_data = df[date_time_key]


fig = plt.figure(figsize=(16, 8), dpi=300, facecolor="w", edgecolor="k", tight_layout=True)
#fig = plt.figure(figsize=set_size(width), dpi=300, facecolor="w", edgecolor="k", tight_layout=True )
#fig, (ax1, ax2, ax3, ax4, ax5) = plt.subplots(3, 2, gridspec_kw={'height_ratios': [1, 1],  'height_ratios': [1, 1, 3] })
#fig, ax = plt.subplots(3, 2, gridspec_kw={'width_ratios': [1, 1],  'height_ratios': [1, 1, 2] })

ax1 = fig.add_subplot(421)
key = feature_keys[0]
c = colors[0 % (len(colors))]
t_data = df[key]
t_data.index = time_data
t_data.head()
ax1.set_title("{} - {}".format(titles[0], key))
ax1.plot(t_data.index,t_data, color=c, linewidth=1.0)
#ax1.set_xlabel('Tempo')
ax1.set_ylabel('Temperatura(°C)')
ax1.tick_params(axis='x', rotation=40)
#ax1.legend([titles[0]])

ax2 = fig.add_subplot(422)
key = feature_keys[1]
c = colors[1 % (len(colors))]
t_data = df[key]
t_data.index = time_data
t_data.head()
ax2.set_title("{} - {}".format(titles[1], key))
ax2.plot(t_data.index,t_data, color=c, linewidth=1.0)
#ax2.set_xlabel('Tempo')
ax2.set_ylabel('Umidade(\%)')
ax2.tick_params(axis='x', rotation=40)
#ax2.legend([titles[1]])

ax3 = fig.add_subplot(423)
key = feature_keys[2]
c = colors[2 % (len(colors))]
t_data = df[key]
t_data.index = time_data
t_data.head()
ax3.set_title("{} - {}".format(titles[2], key))
ax3.plot(t_data.index,t_data, color=c, linewidth=1.0)
#ax3.set_xlabel('Tempo')
ax3.set_ylabel('Pressão (hPa)')
ax3.tick_params(axis='x', rotation=40)
#ax3.legend([titles[2]])

ax4 = fig.add_subplot(424)
key = feature_keys[3]
c = colors[3 % (len(colors))]
t_data = df[key]
t_data.index = time_data
t_data.head()
ax4.set_title("{} - {}".format(titles[3], key))
ax4.plot(t_data.index,t_data, color=c, linewidth=1.0)
#ax4.set_xlabel('Tempo')
ax4.set_ylabel('Altitude (m)')
ax4.tick_params(axis='x', rotation=40)
#ax4.legend([titles[3]])


#ax5 = fig.add_subplot(325)
#ax =     subplot2grid((nrows, ncols), (row, col), rowspan, colspan)
ax5 = plt.subplot2grid((4, 2), (2, 0), colspan=2, rowspan=2)
key = feature_keys[4]
c = colors[4 % (len(colors))]
t_data = df[key]
t_data.index = time_data
t_data.head()
ax5.set_title("{} - {}".format(titles[4], key))
ax5.plot(t_data.index,t_data, color=c, linewidth=2.0)
ax5.set_xlabel('Tempo')
ax5.set_ylabel('Chuva (mm)')
ax5.tick_params(axis='x', rotation=40)
#ax5.legend([titles[4]])
ax5.tick_label=t_data.index.strftime('%Y')


ax5.xaxis.set_major_locator(mpl.ticker.MultipleLocator(380)) # set BIG ticks


ax5.axhline(y = 50, color = 'r', alpha=0.3, linestyle = '--', label='aaa')
ax5.legend(['volume', 'lim. perigo'])
ax5.set_title('Chuvas no período (Total: ' + str(  round(np.sum(t_data),3)) + "mm)"    , pad=15, color='#333333', weight='bold')

plt.tight_layout()

img = "./" + name_out + "_visualization.png"
plt.savefig(img, format='png', dpi=300)

try:
  img = "./" + name_out + "_visualization.pgf"
  plt.savefig(img, format='pgf', bbox_inches="tight")
except:
  print("Não foi possível gerar o arquivo .pgf")

#sys.exit(0)

def show_heatmap(data):
    fig = plt.figure(figsize=(6.2958, 6.2958), dpi=300, facecolor="w", edgecolor="k", tight_layout=True )

    plt.matshow(data.corr(), cmap=plt.cm.RdBu)
    plt.xticks(range(data.shape[1]), data.columns, fontsize=12, rotation=90)
    plt.gca().xaxis.tick_bottom()
    plt.yticks(range(data.shape[1]), data.columns, fontsize=12)

    cb = plt.colorbar()
    cb.ax.tick_params(labelsize=14)
    plt.title("Feature Correlation Heatmap", fontsize=14)

    img = "./" + name_out + "_correlation.png"
    plt.savefig(img, format='png', dpi=300)

    img = "./" + name_out + "_correlation.pgf"
    plt.savefig(img, format='png', bbox_inches="tight")

df_heat = df[['temp', 'umid', 'pres', 'alti', 'pluv']]

show_heatmap(df_heat)



### heatmap TTTOP
df.set_index('time',inplace=True)


BINS =     [0, 0.2, 20, 50, 100, 300]
price_by_points = df.groupby(['time', pd.cut(df['pluv'], BINS, include_lowest=True)]).size().unstack('pluv').fillna(0)


month_names = df.index.month_name()

#print(month_names)

soma = price_by_points.groupby(month_names).sum()

new_order = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']

df1 = soma.reindex(new_order, axis=0)

df1 = df1.fillna(0)

df1 = df1.apply(np.int64)

ano_min = str(df.index.min().year)
ano_max = str(df.index.max().year)


#sns.set(rc={'text.usetex': True})
sns.set_context("talk")
f, ax = plt.subplots(figsize=(11, 8))

#5.03664

#cmap = sns.diverging_palette(220, 10, as_cmap=True)
cmap = sns.color_palette("Blues", as_cmap=True)
#cmap = sns.color_palette("YlGnBu", as_cmap=True)

ax = sns.heatmap(df1, annot=True, fmt='d', cmap=cmap, ax=ax,  linewidths=1)

ax.set_xticklabels(['0 - 0.2','0.2 - 20','20 - 50','50 - 100','100 - 300'])
ax.set_yticklabels(['Janeiro','Fevereiro','Março','Abril','Maio','Junho', 'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro'])

#ax = sns.heatmap(df_rides_day_hour3, annot=True, fmt="d", linewidths=.5, ax=ax, xticklabels=day_short_names, yticklabels=detailed_hours)

ax.axes.set_title("Heatmap, contagem mensal por faixa, " + ano_min + "--" + ano_max, fontsize=24, y=1.01)
ax.set(xlabel='Precipitação diária (mm)', ylabel='');

for _, spine in ax.spines.items():
    spine.set_visible(True)
    spine.set_linewidth(5)

img = "./" + name_out + "_distribuition.png"
plt.savefig(img, format='png', dpi=300)

img = "./" + name_out + "_distribuition.pgf"
plt.savefig(img, format='pgf', bbox_inches="tight")


sys.exit(0)

