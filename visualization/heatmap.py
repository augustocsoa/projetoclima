#https://sharkcoder.com/data-visualization/seaborn-heatmap

# Common imports
import os
import sys
import glob
import yaml
import argparse
#sys.path.append("../")
#from configs.config import *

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

#import pprint
import matplotlib as mpl
# Use the pgf backend (must be done before import pyplot interface)
#mpl.use('pgf')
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
    "figure.titlesize": 10,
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
plt.rc('axes', labelsize=MEDIUM_SIZE)    # fontsize of the x and y labels
plt.rc('xtick', labelsize=SMALL_SIZE)    # fontsize of the tick labels
plt.rc('ytick', labelsize=SMALL_SIZE)    # fontsize of the tick labels
plt.rc('legend', fontsize=SMALL_SIZE)    # legend fontsize
plt.rc('figure', titlesize=BIGGER_SIZE)  # fontsize of the figure title

""" #"""

#plt.style.use('default')
plt.style.use('classic')
#plt.style.use('ggplot')
#plt.style.use('seaborn')
#plt.style.use('Solarize_Light2')
#plt.style.use('bmh')
#plt.style.use('tex')

fin = sys.argv[1]
name_out = fin.split("/")[2]
print(fin)

pd.set_option("display.precision", 2)
pd.options.display.float_format = '{:,.2f}'.format
#df = pd.read_csv(fin, sep=';', on_bad_lines='skip', float_precision=None, converters = {'no': str,'pluv_vol':str}, parse_dates=['time'] )
df = pd.read_csv(fin, sep=';', decimal=".", on_bad_lines='skip', float_precision=None, parse_dates=['time'] )
df.set_index('time',inplace=True)

print('\x1b[6;30;42m' + '*** Original DF ***' + '\x1b[0m')
print (df.info())
print (df.head())


#dm = df.groupby(pd.Grouper(freq='M'))
#df_m = df.resample('M').agg({'temp': np.mean, 'umid': np.mean, 'pres': np.mean, 'alti': np.mean, 'pluv': np.sum }).dropna()
#print('\x1b[6;30;42m' + '*** Mod DF ***' + '\x1b[0m')
#print (df_m.info())
#print (df_m.head())


#df_m['YearMonth'] = pd.to_datetime(df_m['time']).apply(lambda x: '{year}-{month}'.format(year=x.year, month=x.month))

#by_time = df_m.groupby('time')['pluv'].sum()
#by_ssss = df_m.groupby(df.date.dt.month)['sales'].sum()


#print (by_time.describe)


month_names = df.index.month_name()
dy = df.index.day

print(month_names)
#print(dy)

#soma = df_m.groupby(month_names)["pluv"].sum()
#print(soma)

pd.set_option('display.max_rows', None)
soma2 = df.groupby([month_names, dy])["pluv"].sum().rename_axis(["mês", "dia"])

#soma2.set_index('mês',inplace=True)
#soma2.sort_index()

#category =  ['x', 'Aviso_chuva', 'Aviso_amarelo', 'Aviso_laranja', 'Aviso_vermelho']
#ranges =   [0, 0.2,           20,              50,              100,            300]
#soma2['category']=pd.cut(x=soma2['pluv'], bins=ranges,labels=category, include_lowest=True)

#print(soma2)

##############
df.drop(['temp', 'umid', 'pres', 'alti', 'category'], axis=1, inplace=True)

print (df.info())
print (df.head())

#df_m = df.copy()
#df_m['Day'] = [i.day for i in df_m.index]
#df_m['Month'] = [i.month for i in df_m.index]
#df_m = df_m.groupby(['Day', 'Month']).sum()
##category =  ['x', 'Aviso_chuva', 'Aviso_amarelo', 'Aviso_laranja', 'Aviso_vermelho']
##ranges =   [0, 0.2,           20,              50,              100,            300]
##df_m['category']=pd.cut(x=df_m['pluv'], bins=ranges,labels=category, include_lowest=True)
#df_m = df_m.unstack(level=0)
#df_m = df_m.T.fillna(0)
#print (df_m.info())
#print (df_m)
#months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
##pt = df_m.reindex_axis(months)
#sns.heatmap(df_m, annot=True)
#plt.show()



category =  ['x', 'Aviso_chuva', 'Aviso_amarelo', 'Aviso_laranja', 'Aviso_vermelho']
ranges =   [0, 0.2,           20,              50,              100,            300]
df['category']=pd.cut(x=df['pluv'], bins=ranges,labels=category, include_lowest=True)

df['Day'] = [i.day for i in df.index]
df['Month'] = [i.month for i in df.index]

print (df.head())


#dez = len(df[(df['category']=='x') & (df['Month']=='7')])


newdf = pd.DataFrame(columns=['mes', 'x', 'Aviso_chuva', 'Aviso_amarelo', 'Aviso_laranja', 'Aviso_vermelho'])

mesx = len(df[(df['category']=='x') & (df['Month']==1)])
mesc = len(df[(df['category']=='Aviso_chuva') & (df['Month']==1)])
mesa = len(df[(df['category']=='Aviso_amarelo') & (df['Month']==1)])
mesl = len(df[(df['category']=='Aviso_laranja') & (df['Month']==1)])
mesv = len(df[(df['category']=='Aviso_vermelho') & (df['Month']==1)])
#newdf = newdf.append({'mes': 'Jan', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv }, ignore_index=True)
newdf = pd.concat([newdf, pd.DataFrame([{'mes': 'Jan', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv}])], ignore_index=True)


mesx = len(df[(df['category']=='x') & (df['Month']==2)])
mesc = len(df[(df['category']=='Aviso_chuva') & (df['Month']==2)])
mesa = len(df[(df['category']=='Aviso_amarelo') & (df['Month']==2)])
mesl = len(df[(df['category']=='Aviso_laranja') & (df['Month']==2)])
mesv = len(df[(df['category']=='Aviso_vermelho') & (df['Month']==2)])
#newdf = newdf.concat({'mes': 'Fev', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv }, ignore_index=True)
newdf = pd.concat([newdf, pd.DataFrame([{'mes': 'Fev', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv}])], ignore_index=True)


mesx = len(df[(df['category']=='x') & (df['Month']==3)])
mesc = len(df[(df['category']=='Aviso_chuva') & (df['Month']==3)])
mesa = len(df[(df['category']=='Aviso_amarelo') & (df['Month']==3)])
mesl = len(df[(df['category']=='Aviso_laranja') & (df['Month']==3)])
mesv = len(df[(df['category']=='Aviso_vermelho') & (df['Month']==3)])
#newdf = newdf.concat({'mes': 'Mar', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv }, ignore_index=True)
newdf = pd.concat([newdf, pd.DataFrame([{'mes': 'Mar', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv}])], ignore_index=True)

mesx = len(df[(df['category']=='x') & (df['Month']==4)])
mesc = len(df[(df['category']=='Aviso_chuva') & (df['Month']==4)])
mesa = len(df[(df['category']=='Aviso_amarelo') & (df['Month']==4)])
mesl = len(df[(df['category']=='Aviso_laranja') & (df['Month']==4)])
mesv = len(df[(df['category']=='Aviso_vermelho') & (df['Month']==4)])
#newdf = newdf.concat({'mes': 'Abr', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv }, ignore_index=True)
newdf = pd.concat([newdf, pd.DataFrame([{'mes': 'Abr', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv}])], ignore_index=True)

mesx = len(df[(df['category']=='x') & (df['Month']==5)])
mesc = len(df[(df['category']=='Aviso_chuva') & (df['Month']==5)])
mesa = len(df[(df['category']=='Aviso_amarelo') & (df['Month']==5)])
mesl = len(df[(df['category']=='Aviso_laranja') & (df['Month']==5)])
mesv = len(df[(df['category']=='Aviso_vermelho') & (df['Month']==5)])
#newdf = newdf.concat({'mes': 'Mai', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv }, ignore_index=True)
newdf = pd.concat([newdf, pd.DataFrame([{'mes': 'Mai', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv}])], ignore_index=True)


mesx = len(df[(df['category']=='x') & (df['Month']==6)])
mesc = len(df[(df['category']=='Aviso_chuva') & (df['Month']==6)])
mesa = len(df[(df['category']=='Aviso_amarelo') & (df['Month']==6)])
mesl = len(df[(df['category']=='Aviso_laranja') & (df['Month']==6)])
mesv = len(df[(df['category']=='Aviso_vermelho') & (df['Month']==6)])
#newdf = newdf.concat({'mes': 'Jun', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv }, ignore_index=True)
newdf = pd.concat([newdf, pd.DataFrame([{'mes': 'Jun', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv}])], ignore_index=True)

mesx = len(df[(df['category']=='x') & (df['Month']==7)])
mesc = len(df[(df['category']=='Aviso_chuva') & (df['Month']==7)])
mesa = len(df[(df['category']=='Aviso_amarelo') & (df['Month']==7)])
mesl = len(df[(df['category']=='Aviso_laranja') & (df['Month']==7)])
mesv = len(df[(df['category']=='Aviso_vermelho') & (df['Month']==7)])
#newdf = newdf.concat({'mes': 'Jul', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv }, ignore_index=True)
newdf = pd.concat([newdf, pd.DataFrame([{'mes': 'Jul', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv}])], ignore_index=True)

mesx = len(df[(df['category']=='x') & (df['Month']==8)])
mesc = len(df[(df['category']=='Aviso_chuva') & (df['Month']==8)])
mesa = len(df[(df['category']=='Aviso_amarelo') & (df['Month']==8)])
mesl = len(df[(df['category']=='Aviso_laranja') & (df['Month']==8)])
mesv = len(df[(df['category']=='Aviso_vermelho') & (df['Month']==8)])
#newdf = newdf.concat({'mes': 'Ago', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv }, ignore_index=True)
newdf = pd.concat([newdf, pd.DataFrame([{'mes': 'Ago', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv}])], ignore_index=True)

mesx = len(df[(df['category']=='x') & (df['Month']==9)])
mesc = len(df[(df['category']=='Aviso_chuva') & (df['Month']==9)])
mesa = len(df[(df['category']=='Aviso_amarelo') & (df['Month']==9)])
mesl = len(df[(df['category']=='Aviso_laranja') & (df['Month']==9)])
mesv = len(df[(df['category']=='Aviso_vermelho') & (df['Month']==9)])
#newdf = newdf.concat({'mes': 'Set', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv }, ignore_index=True)
newdf = pd.concat([newdf, pd.DataFrame([{'mes': 'Set', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv}])], ignore_index=True)

mesx = len(df[(df['category']=='x') & (df['Month']==10)])
mesc = len(df[(df['category']=='Aviso_chuva') & (df['Month']==10)])
mesa = len(df[(df['category']=='Aviso_amarelo') & (df['Month']==10)])
mesl = len(df[(df['category']=='Aviso_laranja') & (df['Month']==10)])
mesv = len(df[(df['category']=='Aviso_vermelho') & (df['Month']==10)])
#newdf = newdf.concat({'mes': 'Out', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv }, ignore_index=True)
newdf = pd.concat([newdf, pd.DataFrame([{'mes': 'Out', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv}])], ignore_index=True)

mesx = len(df[(df['category']=='x') & (df['Month']==11)])
mesc = len(df[(df['category']=='Aviso_chuva') & (df['Month']==11)])
mesa = len(df[(df['category']=='Aviso_amarelo') & (df['Month']==11)])
mesl = len(df[(df['category']=='Aviso_laranja') & (df['Month']==11)])
mesv = len(df[(df['category']=='Aviso_vermelho') & (df['Month']==11)])
#newdf = newdf.concat({'mes': 'Nov', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv }, ignore_index=True)
newdf = pd.concat([newdf, pd.DataFrame([{'mes': 'Nov', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv}])], ignore_index=True)


mesx = len(df[(df['category']=='x') & (df['Month']==12)])
mesc = len(df[(df['category']=='Aviso_chuva') & (df['Month']==12)])
mesa = len(df[(df['category']=='Aviso_amarelo') & (df['Month']==12)])
mesl = len(df[(df['category']=='Aviso_laranja') & (df['Month']==12)])
mesv = len(df[(df['category']=='Aviso_vermelho') & (df['Month']==12)])
#newdf = newdf.concat({'mes': 'Dez', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv }, ignore_index=True)
newdf = pd.concat([newdf, pd.DataFrame([{'mes': 'Dez', 'x': mesx, 'Aviso_chuva': mesc, 'Aviso_amarelo': mesa, 'Aviso_laranja': mesl, 'Aviso_vermelho': mesv}])], ignore_index=True)

newdf.set_index('mes',inplace=True)

#months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
#newdf.set_index(months,inplace=True)
#newdf.drop(['mes'], axis=1, inplace=True)

print (newdf)
print (newdf.T)

#newdf.drop(['mes'], axis=1, inplace=True)

#sns.heatmap(newdf, annot=True)

#newdf.plot.hist();

BINS =     [0, 0.2, 20, 50, 100, 300]
price_by_points = df.groupby(['time', pd.cut(df['pluv'], BINS, include_lowest=True)]).size().unstack('pluv').fillna(0)

#category =  ['x', 'Aviso_chuva', 'Aviso_amarelo', 'Aviso_laranja', 'Aviso_vermelho']
#ranges =   [0, 0.2,           20,              50,              100,            300]
#df['category']=pd.cut(x=df['pluv'], bins=ranges,labels=category, include_lowest=True)


print('\x1b[6;30;41m' + '*** Original DF ***' + '\x1b[0m')
print(price_by_points)

#dm = price_by_points.groupby(pd.Grouper(freq='M'))

#dm = price_by_points.resample('M').agg({'pluv': np.sum, 'pluv': np.sum, 'pluv': np.sum, 'pluv': np.sum, 'pluv': np.sum, 'pluv': np.sum }).dropna()

month_names = df.index.month_name()

print(month_names)


soma = price_by_points.groupby(month_names).sum()


new_order = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']

df1 = soma.reindex(new_order, axis=0)

print('\x1b[6;30;42m' + '*** Original DF ***' + '\x1b[0m')

print(df1)

df1 = df1.fillna(0)

#df1.rename(columns={"(0.0, 0.2]": "x", "(0.2, 20.0]": "Aviso_chuva"})

#df1.rename(columns={df1.columns[0]: "x" }, inplace = True)


print(df1)

#cols = ['(0.0, 0.2]', '(0.2, 20.0]', '(20.0, 50.0]', '(50.0, 100.0]', '(100.0, 300.0]']
#df1[cols] = df1[cols].applymap(np.int64)

df1 = df1.apply(np.int64)

print(df1)



#plt.figure()
##ax = sns.heatmap(flights, cmap="YlGnBu")
#sns.heatmap(df1, annot=True, fmt='d', cmap="YlGnBu")
#plt.xlabel('Price')
#plt.show()


ano_min = str(df.index.min().year)
ano_max = str(df.index.max().year)

sns.set_context("talk")
f, ax = plt.subplots(figsize=(15, 12))

#cmap = sns.diverging_palette(220, 10, as_cmap=True)
cmap = sns.color_palette("Blues", as_cmap=True)
#cmap = sns.color_palette("YlGnBu", as_cmap=True)

ax = sns.heatmap(df1, annot=True, fmt='d', cmap=cmap, ax=ax,  linewidths=1)

ax.set_yticklabels(['Janeiro','Fevereiro','Março','Abril','Maio','Junho', 'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro'])

#ax = sns.heatmap(df_rides_day_hour3, annot=True, fmt="d", linewidths=.5, ax=ax, xticklabels=day_short_names, yticklabels=detailed_hours)

ax.axes.set_title("Heatmap, contagem mensal por faixa, " + ano_min + "~" + ano_max, fontsize=24, y=1.01)
ax.set(xlabel='Precipitação diária (mm)', ylabel='');

for _, spine in ax.spines.items():
    spine.set_visible(True)
    spine.set_linewidth(5)


img = "./" + name_out + "_distribuition.png"
plt.savefig(img, format='png', dpi=300)

img = "./" + name_out + "_distribuition.pgf"
plt.savefig(img, format='pgf', bbox_inches="tight")

plt.show()


##############


sys.exit(0)

