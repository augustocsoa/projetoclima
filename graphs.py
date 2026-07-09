#!/usr/bin/env python3
# -*- coding: utf-8 -*-
""" Python scripts for Baseline comparison

"""

# Built-in/Generic/Standard
import os
import sys
import glob
import yaml
import datetime
import argparse

# Related 3rd party packages
import math
import numpy as np
import pandas as pd
import json
from pprint import pprint

# Graphics imports
import matplotlib as mpl
# Use the pgf backend (must be done before import pyplot interface)
mpl.use('pgf')
import matplotlib.pyplot as plt
from matplotlib import cm
from matplotlib.colors import ListedColormap, LinearSegmentedColormap
import matplotlib.colors
import matplotlib.dates as mdates
#import seaborn as sns

#r"""
#print(plt.rcParams.keys())
#exit(0)

plt.rcParams.update({
    "pgf.texsystem": "pdflatex",
    "font.family": "serif",
    "text.usetex": True,
    "pgf.rcfonts": True,
    "font.size": 10,
    "figure.titlesize": 12,
    "figure.titleweight": 'bold',
    "pgf.preamble": "\n".join([
      r"\usepackage[utf8x]{inputenc}",
      r"\usepackage[T1]{fontenc}",
    ]),
})

#mpl.rcParams['figure.figsize'] = (14, 4.8)
#mpl.rcParams['axes.grid'] = False
#mpl.rcParams['figure.dpi'] = 300

SMALL_SIZE = 8
MEDIUM_SIZE = 10
BIGGER_SIZE = 12

plt.rc('font', size=MEDIUM_SIZE)          # controls default text sizes
plt.rc('axes', titlesize=BIGGER_SIZE)     # fontsize of the axes title
plt.rc('axes', labelsize=MEDIUM_SIZE)    # fontsize of the x and y labels
plt.rc('xtick', labelsize=MEDIUM_SIZE)    # fontsize of the tick labels
plt.rc('ytick', labelsize=MEDIUM_SIZE)    # fontsize of the tick labels
plt.rc('legend', fontsize=MEDIUM_SIZE)    # legend fontsize
plt.rc('figure', titlesize=BIGGER_SIZE)  # fontsize of the figure title

""" #"""

# Own modules (local sources)
sys.path.append("../../")
from lib.config import *
from lib.decor import *

""" ################################ """

def main():
  #args = parse_args()
  #args = get_args()
  #configs = get_confs(args.config_file)
  #show_args(args)
  #show_config(configs)

  #sys.exit(0)
  #fin = sys.argv[1]
  #fin = args.dataset_file
  #fin = configs['dataset_file']

  try:
    fin1 = sys.argv[1]
    fin2 = sys.argv[2]
  except IndexError:
    print("Arquivo de entrada esperado (.json) não fornecido [2 arquivos]")
    sys.exit(1)

  try:
    with open(fin1, 'r') as fjs1:
     primeiro = json.load(fjs1)
  except FileNotFoundError as fnf1:
    print(f"Arquivo ou diretório não encontrado (performance): '{fnf1.filename}'")
    sys.exit(1)

  try:
    with open(fin2, 'r') as fjs2:
     segundo = json.load(fjs2)
  except FileNotFoundError as fnf2:
    print(f"Arquivo ou diretório não encontrado (performance): '{fnf2.filename}'")
    sys.exit(1)


  fout = "./outputs/stats/graphs/MSE"

  #x = np.arange(len(performance))
  #width = 0.3
  #metric_name = 'MSE'
  ##metric_index = baseline.metrics_names.index('mean_absolute_error')
  #metric_index = 0
  #val_mae = [v[metric_index] for v in val_performance.values()]
  #test_mae = [v[metric_index] for v in performance.values()]
  #plt.figure(figsize=(5.40, 2.8), dpi=300, facecolor="w", edgecolor="k", tight_layout=True)
  #plt.ylabel('[' + 'Pluv' + ', normalized]')
  #plt.bar(x - 0.17, val_mae, width, label='Validation')
  #plt.bar(x + 0.17, test_mae, width, label='Test')
  #plt.xticks(ticks=x, labels=performance.keys(),
             #rotation=45)
  #_ = plt.legend()
  #plt.title('Performance [' + metric_name + ']')
  #plt.show()
  #plt.close()


  #x = np.arange(len(performance))
  #width = 0.3
  #metric_name = 'MAPE'
  ##metric_index = baseline.metrics_names.index('mean_absolute_error')
  #metric_index = 3
  #val_mae = [v[metric_index] for v in val_performance.values()]
  #test_mae = [v[metric_index] for v in performance.values()]
  #plt.figure(figsize=(5.40, 2.8), dpi=300, facecolor="w", edgecolor="k", tight_layout=True)
  #plt.ylabel('[' + 'Pluv' + ', normalized]')
  #plt.bar(x - 0.17, val_mae, width, label='Validation')
  #plt.bar(x + 0.17, test_mae, width, label='Test')
  #plt.xticks(ticks=x, labels=performance.keys(),
             #rotation=45)
  #_ = plt.legend()
  #plt.title('Performance [' + metric_name + ']')
  #plt.show()
  #plt.close()


  metric_names=["MSE", "RMSE", "MAE", "MAPE"]
  for m in range(len(primeiro)-1):
    fout = "./outputs/graphs/Metric_"+metric_names[m]
    x = np.arange(len(primeiro))
    width = 0.3
    metric_name = metric_names[m]
    #metric_index = baseline.metrics_names.index('mean_absolute_error')
    metric_index = m
    pri = [v[metric_index] for v in primeiro.values()]
    metric_index = m
    sec = [v[metric_index] for v in segundo.values()]
    plt.figure(figsize=(5.40, 2.8), dpi=300, facecolor="w", edgecolor="k", tight_layout=True)
    ax = plt.axes()
    ax.set_facecolor("silver")
    #ax.yaxis.grid(True, color='#FFBBBB')

    # Axis formatting.
    #ax.spines['top'].set_visible(False)
    #ax.spines['right'].set_visible(False)
    #ax.spines['left'].set_visible(False)
    #ax.spines['bottom'].set_color('#DDDDDD')
    #ax.tick_params(bottom=False, left=False)
    ax.set_axisbelow(True)
    ax.yaxis.grid(True, color='#333333', linestyle='--', alpha=0.3)
    #ax.xaxis.grid(False)
    #ax.grid(which='major', color='#CCCCCC', linestyle='--')

    cores = ["darkorange", "gold", "lawngreen", "lightseagreen", "royalblue"]
    plt.ylabel(metric_name)
    plt.bar(x - 0.17, pri, width, label='Train', edgecolor='black', linewidth=0.8, color=cores[4], alpha=0.8 )
    plt.bar(x + 0.17, sec, width, label='Test', edgecolor='black', linewidth=0.8, color=cores[0], alpha=0.8 )
    plt.xticks(ticks=x, labels=primeiro.keys(),
              rotation=45)
    _ = plt.legend()
    #plt.title('Performance [' + metric_name + ']')
    #plt.show()

    img_out=fout+'.png'
    plt.savefig(img_out, format='png', dpi=300)
    img_out=fout+'.pgf'
    plt.savefig(img_out, format='pgf', bbox_inches="tight")
    plt.close()


if __name__ == "__main__":
  banner("Program -> Plot graphics")
  main()
sys.exit(0)
