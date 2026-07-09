import os
import sys
import csv
import json
import numpy as np
import math
import pandas as pd
from tabulate import tabulate
# !!!!!!!!!!!!!!!!!

def main():
  fin = sys.argv[1]

  pd.set_option("display.precision", 2)
  pd.options.display.float_format = '{:,.2f}'.format

  # INMET
  #df = pd.read_csv(fin, sep=';', on_bad_lines='skip', float_precision=None, converters = {'no': str,'pluv_vol':str}, parse_dates=['time'] )
  df = pd.read_csv(fin, sep=';', decimal=",", on_bad_lines='skip', float_precision=None, parse_dates=['time'] )

  # NO02
  #df = pd.read_csv(fin, sep=';', on_bad_lines='skip', float_precision=None, converters = {'no': str,'pluv_vol':str}, parse_dates=['time'] )
  #df = pd.read_csv(fin, sep=';', decimal=".", on_bad_lines='skip', float_precision=None, parse_dates=['time'] )

  df.set_index('time',inplace=True)

  df["temp"] = pd.to_numeric(df["temp"])
  df["umid"] = pd.to_numeric(df["umid"])
  df["pres"] = pd.to_numeric(df["pres"])
  df["alti"] = pd.to_numeric(df["alti"])
  df["pluv"] = pd.to_numeric(df["pluv"])

  df['category'] = pd.Categorical(df.category)

  print('\x1b[6;30;42m' + '*** Original DF ***' + '\x1b[0m')
  print (df.info())
  print (df.head(n=6))

  #print(tabulate(df.info(), tablefmt='fancy_grid'))
  print(tabulate(df.head(), tablefmt='fancy_grid'))

  stats = df.describe(include='all')

  print (stats)

if __name__ == "__main__":
  print("Programa resample -> aplica reamostragem e categoriza, base INMET")
  main()
sys.exit(0)

