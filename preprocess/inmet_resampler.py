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
  df = pd.read_csv(fin, sep=';', decimal=",", on_bad_lines='skip', float_precision=None )
  #df.set_index('time',inplace=True)

  print('\x1b[6;30;42m' + '*** Original DF ***' + '\x1b[0m')
  print (df.info())
  print (df.head())


  print("=====================================")


  #try:
  time = pd.to_datetime(df['DATA (YYYY-MM-DD)'] + ' ' + df['HORA (UTC)'].str.slice(stop=4) , format='mixed'  )

  #except ValueError:
    #time = pd.to_datetime(df['DATA (YYYY-MM-DD)'] + ' ' + df['HORA (UTC)'].str.slice(stop=4)  )

  #time2 = time - pd.DateOffset(hours=3)

  print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")




  df.insert(loc=0, column='time', value=time)
  df.drop(['DATA (YYYY-MM-DD)','HORA (UTC)'], axis=1, inplace=True)

  print('\x1b[6;30;42m' + '*** Mod DF ***' + '\x1b[0m')
  print (df.info())
  print (df.head())

  temp = df['TEMPERATURA DO AR - BULBO SECO, HORARIA (°C)']

  umid = df['UMIDADE RELATIVA DO AR, HORARIA (%)']

  pres = df['PRESSAO ATMOSFERICA AO NIVEL DA ESTACAO, HORARIA (mB)']

  def barometric(p: float):
    at =  ( 1 - ( (p / 1013.25)**(1 / 5.255) ) ) * 44330
    return at

  alti = df['PRESSAO ATMOSFERICA AO NIVEL DA ESTACAO, HORARIA (mB)'].apply(lambda x: barometric(x) )
  alti = alti.round(2).astype(float)

  pluv = df['PRECIPITAÇÃO TOTAL, HORÁRIO (mm)']

  novo = pd.concat(
    [df['time'],
     temp,
     umid,
     pres,
     alti,
     pluv],
     axis=1,
    keys=[
      'time',
      'temp',
      'umid',
      'pres',
      'alti',
      'pluv'
      ])

  novo.set_index('time',inplace=True)

  print('\x1b[6;30;42m' + '>> Dropping missing values...' + '\x1b[0m')
  novo.dropna(inplace=True)

  print('\x1b[6;30;42m' + '*** New DF ***' + '\x1b[0m')
  print (novo.info())
  print (novo.head())

  print('\x1b[6;30;42m' + '>> Dropping unexpected values...' + '\x1b[0m')
  values_to_drop = [-9999.00,-12316.18]
  mask_novo = ~novo.isin(values_to_drop)
  novo = novo[mask_novo]

  print('\x1b[6;30;42m' + '>> Resampling to H, D, 3D...' + '\x1b[0m')

  df_hou = novo.resample('h').agg({'temp': 'mean', 'umid': 'mean', 'pres': 'mean', 'alti': 'mean', 'pluv': 'sum' }).dropna()

  df_day = novo.resample('d').agg({'temp': 'mean', 'umid': 'mean', 'pres': 'mean', 'alti': 'mean', 'pluv': 'sum' }).dropna()

  df_3day = novo.resample('3D', label='right').agg({'temp': 'mean', 'umid': 'mean', 'pres': 'mean', 'alti': 'mean', 'pluv': 'sum' }).dropna()

  print('\x1b[6;30;42m' + '>> Dropping missing values...' + '\x1b[0m')
  df_hou.dropna(inplace=True)
  df_day.dropna(inplace=True)
  df_3day.dropna(inplace=True)

  # print('\x1b[6;30;42m' + '>> Dropping unexpected values...' + '\x1b[0m')
  # values_to_drop = [-9999.00,-12316.18]
  # mask_df_hou = ~df_hou.isin(values_to_drop)
  # mask_df_day = ~df_day.isin(values_to_drop)
  # mask_df_3day = ~df_3day.isin(values_to_drop)
  # df_hou = df_hou[mask_df_hou]
  # df_day = df_day[mask_df_day]
  # df_3day = df_3day[mask_df_3day]
  #



  ################## limpar os lixos primeiro, antes de fazer resampler @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@







  print('\x1b[6;30;42m' + '>> Dropping NaN values...' + '\x1b[0m')
  df_hou.dropna(inplace=True)
  df_day.dropna(inplace=True)
  df_3day.dropna(inplace=True)


  print(df_hou.iloc[30] )
  print("%%%%%%%%%%%%%%%%%%%%%")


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
  print("Programa resample -> aplica reamostragem e categoriza, base INMET")
  main()
sys.exit(0)
