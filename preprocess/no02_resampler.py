import os
import sys
import csv
import json
import numpy as np
import math
import pandas as pd
# !!!!!!!!!!!!!!!!!

def main():
  fin = sys.argv[1]

  fouth = fin[:-4]+"_resample_hour.csv"
  foutd = fin[:-4]+"_resample_day.csv"
  fout3d = fin[:-4]+"_resample_3day.csv"

  pd.set_option("display.precision", 2)
  pd.options.display.float_format = '{:,.2f}'.format
  #df = pd.read_csv(fin, sep=';', on_bad_lines='skip', float_precision=None, converters = {'no': str,'pluv_vol':str}, parse_dates=['time'] )
  df = pd.read_csv(fin, sep=';', decimal=".", on_bad_lines='skip', float_precision=None, parse_dates=['time'] )
  df.set_index('time',inplace=True)

  print('\x1b[6;30;42m' + '*** Original DF ***' + '\x1b[0m')
  print (df.info())
  print (df.head())

  print('\x1b[6;30;42m' + '>> Resampling to H, D, 3D...' + '\x1b[0m')

  df_hou = df.resample('H').agg({'temp': np.mean, 'umid': np.mean, 'pres': np.mean, 'alti': np.mean, 'pluv': np.sum }).dropna()

  df_day = df.resample('D').agg({'temp': np.mean, 'umid': np.mean, 'pres': np.mean, 'alti': np.mean, 'pluv': np.sum }).dropna()

  df_3day = df.resample('3D', label='right').agg({'temp': np.mean, 'umid': np.mean, 'pres': np.mean, 'alti': np.mean, 'pluv': np.sum }).dropna()

  print('\x1b[6;30;42m' + '>> Dropping missing values...' + '\x1b[0m')
  df_hou.dropna()
  df_day.dropna()
  df_3day.dropna()

  print('\x1b[6;30;42m' + '>> Creating categorical column...' + '\x1b[0m')

  category =  ['x', 'Aviso_chuva', 'Aviso_amarelo', 'Aviso_laranja', 'Aviso_vermelho']
  ranges =   [0, 0.2,           20,              50,              100,            300]
  df_day['category']=pd.cut(x=df_day['pluv'], bins=ranges,labels=category, include_lowest=True)

  category = ['x', 'chuvisco', 'chuva_fraca', 'chuva_moderada', 'chuva_forte', 'chuva_extrema']
  ranges =   [0, 0.1,     0.2,            9.9,              20,            60,    300]
  df_hou['category']=pd.cut(x=df_hou['pluv'], bins=ranges,labels=category, include_lowest=True)


  print('\x1b[6;30;42m' + 'Writing output files' + '\x1b[0m')

  df_hou.to_csv(fouth, mode='w', sep=';', header=True, index=True, encoding='utf-8', decimal='.', float_format='%.2f')
  df_day.to_csv(foutd, mode='w', sep=';', header=True, index=True, encoding='utf-8', decimal='.', float_format='%.2f')
  df_3day.to_csv(fout3d, mode='w', sep=';', header=True, index=True, encoding='utf-8', decimal='.', float_format='%.2f')


if __name__ == "__main__":
  print("Programa resample -> aplica reamostragem e categoriza, base no02")
  main()
sys.exit(0)
