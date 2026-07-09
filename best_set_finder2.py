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
#mpl.use('pgf')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import seaborn as sns

mpl.rcParams['figure.figsize'] = (8, 5)
mpl.rcParams['axes.grid'] = False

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
    fin = sys.argv[1]
  except IndexError:
    print("Arquivo de entrada esperado (.json) não fornecido")
    sys.exit(1)

  try:
    with open(fin, 'r') as fjs:
      dicionario = json.load(fjs)
      print(type(dicionario))
  except FileNotFoundError as fnf:
    print(f"Arquivo ou diretório não encontrado: '{fnf.filename}'")
    sys.exit(1)

  arr = np.asarray(dicionario, dtype=object)

  print(type(arr))
  print(arr)


  df = pd.DataFrame( columns = ['MSE', 'RMSE', 'MAE', 'MAPE'])

  #for x in arr:
  for x in np.nditer(arr):
    print(x[1])
    #df = df.append(x[1])
    df.loc[x[0]] = x[1]

  msg="  Metric table: model ("+ fin[26:-5] + ")"
  line(YEL1, 1, msg)


  print(df)
  minMSE = df[['MSE']].idxmin().values
  minRMSE = df[['RMSE']].idxmin().values
  minMAE = df[['MAE']].idxmin().values
  minMAPE = df[['MAPE']].idxmin().values

  melhor = []
  melhor.append(minMSE[0])
  melhor.append(minRMSE[0])
  melhor.append(minMAE[0])
  melhor.append(minMAPE[0])

  msg="Best set for Metric " + RED1 + "MSE" + GRE + " is: " + GRE1 + str(minMSE) + GRE + " with value: " + GRE1 + str(df.loc[minMSE, 'MSE'].values)
  line(GRE, 2, msg)

  msg="Best set for Metric " + RED1 + "RMSE" + GRE + " is: " + GRE1 + str(minRMSE) + GRE + " with value: " + GRE1 + str(df.loc[minRMSE, 'RMSE'].values)
  line(GRE, 2, msg)
  msg="Best set for Metric " + RED1 + "MAE" + GRE + " is: " + GRE1 + str(minMAE) + GRE + " with value: " + GRE1 + str(df.loc[minMAE, 'MAE'].values)
  line(GRE, 2, msg)

  msg="Best set for Metric " + RED1 + "MAPE" + GRE + " is: " + GRE1 + str(minMAPE) + GRE + " with value: " + GRE1 + str(df.loc[minMAPE, 'MAPE'].values)
  line(GRE, 2, msg)

  if len(melhor) == len(set(melhor)):
    print("There is no best of all, with more than one metric")
  else:
    print("Found best set(s)!")
    dup = {x for x in melhor if melhor.count(x) > 1}
    print (f"Set(s) with more than one best metric: {RED1}{dup}{NC}")

if __name__ == "__main__":
  banner("Program -> Best set finder")
  main()
sys.exit(0)
