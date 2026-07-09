import os
import sys
import csv
import json
import numpy as np
import math
import pandas as pd
# !!!!!!!!!!!!!!!!!!!

def truncate(num):
  temp = str(num)
  n = 2
  for x in range(len(temp)):
    if temp[x] == '.':
      try:
        return float(temp[:x+n+1])
      except:
        return float(temp)
  return float(temp)

def main():
  fin = sys.argv[1]
  fout = fin[:-4]+"_mean.csv"
  pd.options.display.float_format = '{:,.2f}'.format
  df = pd.read_csv(fin, sep=';', on_bad_lines='skip', float_precision=None, converters = {'no': str,'pluv_vol':str})

  print('\x1b[6;30;42m' + '*** Original DF ***' + '\x1b[0m')
  print (df.info())
  print (df.head())

  df['time'] = df['time'].values.astype('<M8[m]')
  temp_mean = df[['dhtt', 'bmet', 'rtct']].mean(axis=1)
  umid_mean = df[['dhtu', 'bmeu']].mean(axis=1)
  #df1 = np.trunc(1000 * temp_mean) / 1000
  #temp_mean.apply(truncate)
  #df.insert(4, 'rtct', temp_mean)
  #df['rtct'] = df['rtct'].apply(truncate)
  #df.set_index('time',inplace=True)
  #df.to_csv(fout, mode='a', sep=';', header=True, index=False, encoding='utf-8', decimal='.', float_format='%.2f')

  novo = pd.concat(
    [df['time'],
     temp_mean,
     umid_mean,
     df['bmep'],
     df['bmea'],
     df['pluv_vol'] ],
     axis=1,
    keys=[
      'time',
      'temp',
      'umid',
      'pres',
      'alti',
      'pluv'
      ])

  print('\x1b[6;30;42m' + '*** Processed DF ***' + '\x1b[0m')
  print (novo.info())
  print (novo.head())

  print('\x1b[6;30;42m' + 'Writing output files' + '\x1b[0m')

  novo.to_csv(fout, mode='a', sep=';', header=True, index=False, encoding='utf-8', decimal='.', float_format='%.2f')

if __name__ == "__main__":
  print("Programa média -> aplica a média para colunas de temperatua e umidade")
  main()
sys.exit(0)
