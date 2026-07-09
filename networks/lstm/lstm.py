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
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'  # or any {'0', '1', '2'}

#os.environ["CUDA_VISIBLE_DEVICES"] = "-1"
import tensorflow as tf
import json
from tensorflow.keras.models import Sequential
from tensorflow.keras.utils import plot_model

# Graphics imports
import matplotlib as mpl
# Use the pgf backend (must be done before import pyplot interface)
mpl.use('pgf')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
#import seaborn as sns

#r"""
#print(plt.rcParams.keys())
#exit(0)

# 1. Configurar as dimensões exatas da coluna da IEEE
# Uma coluna do template IEEEtran tem exatamente 3.5 polegadas (8.89 cm) de largura.
# A proporção de ouro (golden ratio ~1.618) define uma altura harmônica de 2.16 polegadas.
fig_width = 3.5
fig_height = 2.16


# 2. Configurar o estilo global para combinar com o texto da IEEE
plt.rcParams.update({
     "pgf.texsystem": "pdflatex",
     "pgf.rcfonts": True,
#    "text.usetex": True,            # Usa o motor do LaTeX para renderizar as fontes
#    "font.family": "serif",         # Define a família de fontes com serifa (Times)
    "text.usetex": True,           # DESATIVADO: Não depende mais do TeX Live / cm-super
    "font.family": "serif",         # Usa fontes com serifa padrão do Linux
    "font.serif": ["Nimbus Roman", "Times New Roman", "DejaVu Serif"], # Ordem de prioridade
    "mathtext.fontset": "stix",     # Altera as fontes matemáticas para o padrão STIX (idêntico ao Times)

    "font.size": 8,                 # Tamanho padrão do texto da legenda da IEEE
    "axes.labelsize": 8,            # Tamanho do texto dos eixos (X e Y)
    "axes.titlesize": 9,            # Tamanho do título (se houver)
    "figure.titleweight": 'bold',
    "legend.fontsize": 7,           # Legenda ligeiramente menor para economizar espaço
    "xtick.labelsize": 7,           # Números dos eixos X
    "ytick.labelsize": 7,           # Números dos eixos Y
    "pgf.preamble": "\n".join([
      r"\usepackage[utf8x]{inputenc}",
      r"\usepackage[T1]{fontenc}",
    ]),
    "figure.figsize": [fig_width, fig_height] # Aplica o tamanho exato da figura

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

#plt.style.use('default')
#plt.style.use('classic')
#plt.style.use('ggplot')
#plt.style.use('seaborn')
#plt.style.use('Solarize_Light2')
#plt.style.use('bmh')
#plt.style.use('tex')


# Own modules (local sources)
sys.path.append("../../")
sys.path.append("./")

from lib.config import *
from lib.decor import *

""" ################################ """

def main():
  #args = parse_args()
  args = get_args()
  configs = get_confs(args.config_file)
  #show_args(args)
  #show_config(configs)

  tf.config.set_visible_devices([], 'GPU')

  dir = configs['model_out_dir']+configs['model_name']+"/"
  if not os.path.isdir(dir):
    os.makedirs(dir)

  dir = configs['graph_out_dir']+configs['model_name']+"/"
  if not os.path.isdir(dir):
    os.makedirs(dir)

  #fin = sys.argv[1]
  #fin = args.dataset_file
  fin = configs['dataset_file']

  pd.set_option("display.precision", 2)
  pd.options.display.float_format = '{:,.2f}'.format

  # INMET
  #df = pd.read_csv(fin, sep=';', on_bad_lines='skip', float_precision=None, converters = {'no': str,'pluv_vol':str}, parse_dates=['time'] )
  df = pd.read_csv(fin, sep=';', decimal=",", on_bad_lines='skip', float_precision=None, parse_dates=['time'] )

  # NO02
  #df = pd.read_csv(fin, sep=';', on_bad_lines='skip', float_precision=None, converters = {'no': str,'pluv_vol':str}, parse_dates=['time'] )
  #df = pd.read_csv(fin, sep=';', decimal=".", on_bad_lines='skip', float_precision=None, parse_dates=['time'] )

  #date_time = pd.to_datetime(df.pop('time'), format='%d.%m.%Y %H:%M:%S')
  date_time = pd.to_datetime(df["time"], format='%Y-%m-%d %H:%M:%S')
  #df.set_index('time',inplace=True)

  df["temp"] = pd.to_numeric(df["temp"])
  df["umid"] = pd.to_numeric(df["umid"])
  df["pres"] = pd.to_numeric(df["pres"])
  df["alti"] = pd.to_numeric(df["alti"])
  df["pluv"] = pd.to_numeric(df["pluv"])

  df['category'] = pd.Categorical(df.category)

  #print('\x1b[6;30;42m' + '*** Original DF ***' + '\x1b[0m')
  #print (df.info())
  #print (df.head(n=6))

  # $$$$$$$$$$$$$$$
  r'''
  df["dven"] = pd.to_numeric(df["dven"])
  df["vven"] = pd.to_numeric(df["vven"])

  timestamp_s = date_time.map(pd.Timestamp.timestamp)

  df['month'] = df['time'].dt.month

  day = 24*60*60
  month = 30.403*24*60*60
  #year = (365.2425)*day
  df['Day sin'] = np.sin(timestamp_s * day)
  df['Day cos'] = np.cos(timestamp_s * day)

  pluvcol = df.pop('pluv')
  df.insert(11, 'pluv', pluvcol)

  wv = df['vven']
  # Convert to radians.
  wd_rad = df['dven']*np.pi / 180
  df.drop(['vven'], axis=1, inplace=True)
  df.insert(6, "vvens", np.nan)
  df.insert(7, "vvenc", np.nan)

  # Calculate the wind x and y components.
  df['vvenc'] = wv*np.cos(wd_rad)
  df['vvens'] = wv*np.sin(wd_rad)
  df["dven"] = df['dven']*np.pi / 180

  # '''
  # $$$$$$$$$$$$$$$

  df.drop(['time','category'], axis=1, inplace=True)

  #print('\x1b[6;30;42m' + '*** mod DF ***' + '\x1b[0m')
  #print (df.info())
  #print (df.head(n=6))
  #sys.exit(0)

  np.random.seed(configs['random_seed'])
  tf.random.set_seed(configs['random_seed'])

  # Split (treinamento, validação e teste)
  column_indices = {name: i for i, name in enumerate(df.columns)}


  n = len(df)
  limit_train=configs['train_percent']
  limit_val=configs['val_percent']
  train_df = df[0:int(n*limit_train)]
  val_df = df[int(n*limit_train):int(n*limit_val)]
  test_df = df[int(n*limit_val):]

  #n = len(df)
  #train_df = df[0:int(n*0.8)]
  #val_df = df[int(n*0.8):int(n*0.9)]
  #test_df = df[int(n*0.9):]

  # Não dropar coluna 'time' acima
  #fouth = "./train_df.csv"
  #train_df.to_csv(fouth, mode='w', sep=';', header=True, index=True, encoding='utf-8', decimal='.', float_format='%.2f')
  #fouth = "./val_df.csv"
  #val_df.to_csv(fouth, mode='w', sep=';', header=True, index=True, encoding='utf-8', decimal='.', float_format='%.2f')
  #fouth = "./test_df.csv"
  #test_df.to_csv(fouth, mode='w', sep=';', header=True, index=True, encoding='utf-8', decimal='.', float_format='%.2f')
  #sys.exit(0)


  num_features = df.shape[1]

  #print(f"column_indices: {column_indices}")
  #print(f"num_features: {num_features}")
  #print(f"{RED}{'Total:':.<10}{RED1}{len(df): >4}\x1b[0m")
  #print(f"{RED}{'Train set:':.<10}{RED1}{len(train_df): >4}\x1b[0m")
  #print(f"{RED}{'Val set:':.<10}{RED1}{len(val_df): >4}\x1b[0m")
  #print(f"{RED}{'Test set:':.<10}{RED1}{len(test_df): >4}\x1b[0m")
  #sys.exit(0)


  # Normalize
  train_mean = train_df.mean()
  train_std = train_df.std()
  train_df = (train_df - train_mean) / train_std
  val_df = (val_df - train_mean) / train_std
  test_df = (test_df - train_mean) / train_std

  ## Plot candles
  #df_std = (df - train_mean) / train_std
  #df_std = df_std.melt(var_name='Column', value_name='Normalized')
  #plt.figure(figsize=(12, 6))
  #ax = sns.violinplot(x='Column', y='Normalized', data=df_std)
  #_ = ax.set_xticklabels(df.keys(), rotation=90)
  #plt.show()

  col_to_pred = configs['col_to_pred']
  #col_to_pred = 'pluv'

  class WindowGenerator():
    def __init__(self, input_width, label_width, shift,
               train_df=train_df, val_df=val_df, test_df=test_df,
               label_columns=None):
      # Store the raw data.
      self.train_df = train_df
      self.val_df = val_df
      self.test_df = test_df
      quant = (configs['window_width']+5)
      #print(quant)
      self.plot_df = test_df[-quant:]

      # Work out the label column indices.
      self.label_columns = label_columns
      if label_columns is not None:
        self.label_columns_indices = {name: i for i, name in
                                    enumerate(label_columns)}
      self.column_indices = {name: i for i, name in
                           enumerate(train_df.columns)}

      # Work out the window parameters.
      self.input_width = input_width
      self.label_width = label_width
      self.shift = shift

      self.total_window_size = input_width + shift

      self.input_slice = slice(0, input_width)
      self.input_indices = np.arange(self.total_window_size)[self.input_slice]

      self.label_start = self.total_window_size - self.label_width
      self.labels_slice = slice(self.label_start, None)
      self.label_indices = np.arange(self.total_window_size)[self.labels_slice]

    def __repr__(self):
      return '\n'.join([
          f'=========== Window =========>>',
          f'Total window size: {self.total_window_size}',
          f'Input indices: {self.input_indices}',
          f'Label indices: {self.label_indices}',
          f'Label column name(s): {self.label_columns}',
          f'==============================',])


  #w1 = WindowGenerator(input_width=24, label_width=1, shift=24,
                       #label_columns=[col_to_pred])
  #print (w1)

  #w2 = WindowGenerator(input_width=6, label_width=1, shift=1,
                     #label_columns=[col_to_pred])
  #print (w2)

  def split_window(self, features):
    inputs = features[:, self.input_slice, :]
    labels = features[:, self.labels_slice, :]
    if self.label_columns is not None:
      labels = tf.stack(
        [labels[:, :, self.column_indices[name]] for name in self.label_columns],
        axis=-1)

    # Slicing doesn't preserve static shape information, so set the shapes
    # manually. This way the `tf.data.Datasets` are easier to inspect.
    inputs.set_shape([None, self.input_width, None])
    labels.set_shape([None, self.label_width, None])

    return inputs, labels

  WindowGenerator.split_window = split_window


  # Stack three slices, the length of the total window.
  #example_window = tf.stack([np.array(train_df[:w2.total_window_size]),
                           #np.array(train_df[100:100+w2.total_window_size]),
                           #np.array(train_df[200:200+w2.total_window_size])])

  #example_inputs, example_labels = w2.split_window(example_window)
  ##print('\x1b[6;30;42m All shapes are: (batch, time, features)\x1b[0m')
  ##print(f'Window shape: {example_window.shape}')
  ##print(f'Inputs shape: {example_inputs.shape}')
  ##print(f'Labels shape: {example_labels.shape}')
  #w2.example = example_inputs, example_labels


  def plot(self, model=None, plot_col=col_to_pred, max_subplots=3, m_name=None, file_to_out=None):
    inputs, labels = self.example
    #plt.figure(figsize=(12, 8))
    plt.figure(figsize=(6.40, 5.6), dpi=300, facecolor="w", edgecolor="k", tight_layout=True)
    plot_col_index = self.column_indices[plot_col]
    max_n = min(max_subplots, len(inputs))
    for n in range(max_n):
      plt.subplot(max_n, 1, n+1)
      plt.ylabel(f'{plot_col} [normed]')
      plt.plot(self.input_indices, inputs[n, :, plot_col_index],
              label='Inputs', marker='.', zorder=-10)

      if self.label_columns:
        label_col_index = self.label_columns_indices.get(plot_col, None)
      else:
        label_col_index = plot_col_index

      if label_col_index is None:
        continue

      plt.scatter(self.label_indices, labels[n, :, label_col_index],
                  edgecolors='k', label='Labels', c='#2ca02c', s=48)
      if model is not None:
        predictions = model(inputs)
        plt.scatter(self.label_indices, predictions[n, :, label_col_index],
                    marker='X', edgecolors='k', label='Predictions',
                    c='#ff7f0e', s=38)

      if n == 0:
        plt.legend()
        #plt.title('Model: ' + str(m_name))

    plt.xlabel('Time [d]')

    if file_to_out is not None:
      img_out=file_to_out+'.png'
      plt.savefig(img_out, format='png', dpi=300)
      img_out=file_to_out+'.pgf'
      #plt.savefig(img_out, format='pgf', bbox_inches="tight")
    else:
      plt.show()
    plt.close()

  WindowGenerator.plot = plot

  #w2.plot()

  def make_dataset(self, data):
    data = np.array(data, dtype=np.float32)
    ds = tf.keras.utils.timeseries_dataset_from_array(
        data=data,
        targets=None,
        sequence_length=self.total_window_size,
        sequence_stride=1,
        shuffle=False,
        batch_size=32,)
    ds = ds.map(self.split_window)
    return ds

  def make_datasetp(self, data):
    data = np.array(data, dtype=np.float32)
    ds = tf.keras.utils.timeseries_dataset_from_array(
        data=data,
        targets=None,
        sequence_length=self.total_window_size,
        sequence_stride=1,
        shuffle=False,
        batch_size=32,)
    ds = ds.map(self.split_window)
    return ds


  WindowGenerator.make_dataset = make_dataset
  WindowGenerator.make_datasetp = make_datasetp

  @property
  def train(self):
    return self.make_dataset(self.train_df)

  @property
  def val(self):
    return self.make_dataset(self.val_df)

  @property
  def test(self):
    return self.make_dataset(self.test_df)

  @property
  def plotg(self):
    return self.make_datasetp(self.plot_df)

  @property
  def example(self):
    """Get and cache an example batch of `inputs, labels` for plotting."""
    result = getattr(self, '_example', None)
    if result is None:
      # No example batch was found, so get one from the `.train` dataset
      #result = next(iter(self.test))
      result = next(iter(self.plotg))
      # And cache it for next time
      self._example = result
    return result

  WindowGenerator.train = train
  WindowGenerator.val = val
  WindowGenerator.test = test
  WindowGenerator.example = example
  WindowGenerator.plotg = plotg

  # Each element is an (inputs, label) pair.
  #print (w2.train.element_spec)

  # A iteração em um conjunto de Dataset produz lotes concretos:
  #for example_inputs, example_labels in w2.train.take(1):
    #print(f'Inputs shape (batch, time, features): {example_inputs.shape}')
    #print(f'Labels shape (batch, time, features): {example_labels.shape}')


  single_step_window = WindowGenerator(
    input_width=1, label_width=1, shift=1,
    label_columns=[col_to_pred])

  #print(single_step_window)

  #for example_inputs, example_labels in single_step_window.train.take(1):
    #print(f'Inputs shape (batch, time, features): {example_inputs.shape}')
    #print(f'Labels shape (batch, time, features): {example_labels.shape}')


  wide_window = WindowGenerator(
    input_width=configs['window_width'], label_width=configs['window_width'], shift=configs['window_shift'],
    label_columns=[col_to_pred])

  #print(wide_window)

  MAX_EPOCHS = configs['max_epochs']
  def compile_and_fit(model, window, patience=2):
    early_stopping = tf.keras.callbacks.EarlyStopping(monitor='val_loss',
                                                      patience=patience,
                                                      mode='min')

    #['adadelta', 'adafactor', 'adagrad', 'adam', 'adamw', 'adamax', 'ftrl', 'lamb', 'lion', 'lossscaleoptimizer', 'multioptimizer', 'muon', 'nadam', 'rmsprop', 'sgd', 'schedulefreeadamw']
    #['Adadelta', 'Adafactor', 'Adagrad', 'Adam', 'AdamW', 'Adamax', 'Ftrl', 'Lamb', 'Lion', 'LossScaleOptimizer', 'MultiOptimizer', 'Muon', 'Nadam', 'RMSprop', 'SGD', 'ScheduleFreeAdamW']

    if configs['optimizer'] == 'adadelta':
      model.compile(loss=tf.losses.MeanSquaredError(),
                  optimizer=tf.optimizers.Adadelta(learning_rate=0.01),
                  metrics=[tf.keras.metrics.RootMeanSquaredError(), tf.keras.metrics.MeanAbsoluteError(), tf.keras.metrics.MeanAbsolutePercentageError()])

    if configs['optimizer'] == 'adafactor':
      model.compile(loss=tf.losses.MeanSquaredError(),
                  optimizer=tf.optimizers.Adafactor(learning_rate=0.01),
                  metrics=[tf.keras.metrics.RootMeanSquaredError(), tf.keras.metrics.MeanAbsoluteError(), tf.keras.metrics.MeanAbsolutePercentageError()])

    if configs['optimizer'] == 'adagrad':
      model.compile(loss=tf.losses.MeanSquaredError(),
                  optimizer=tf.optimizers.Adagrad(learning_rate=0.01),
                  metrics=[tf.keras.metrics.RootMeanSquaredError(), tf.keras.metrics.MeanAbsoluteError(), tf.keras.metrics.MeanAbsolutePercentageError()])

    if configs['optimizer'] == 'adam':
      model.compile(loss=tf.losses.MeanSquaredError(),
                  optimizer=tf.optimizers.Adam(learning_rate=0.01),
                  metrics=[tf.keras.metrics.RootMeanSquaredError(), tf.keras.metrics.MeanAbsoluteError(), tf.keras.metrics.MeanAbsolutePercentageError()])

    if configs['optimizer'] == 'adamw':
      model.compile(loss=tf.losses.MeanSquaredError(),
                  optimizer=tf.optimizers.AdamW(learning_rate=0.01),
                  metrics=[tf.keras.metrics.RootMeanSquaredError(), tf.keras.metrics.MeanAbsoluteError(), tf.keras.metrics.MeanAbsolutePercentageError()])

    if configs['optimizer'] == 'adamax':
      model.compile(loss=tf.losses.MeanSquaredError(),
                  optimizer=tf.optimizers.Adamax(learning_rate=0.01),
                  metrics=[tf.keras.metrics.RootMeanSquaredError(), tf.keras.metrics.MeanAbsoluteError(), tf.keras.metrics.MeanAbsolutePercentageError()])

    if configs['optimizer'] == 'ftrl':
      model.compile(loss=tf.losses.MeanSquaredError(),
                  optimizer=tf.optimizers.Ftrl(learning_rate=0.01),
                  metrics=[tf.keras.metrics.RootMeanSquaredError(), tf.keras.metrics.MeanAbsoluteError(), tf.keras.metrics.MeanAbsolutePercentageError()])

    if configs['optimizer'] == 'lamb':
      model.compile(loss=tf.losses.MeanSquaredError(),
                  optimizer=tf.optimizers.Lamb(learning_rate=0.01),
                  metrics=[tf.keras.metrics.RootMeanSquaredError(), tf.keras.metrics.MeanAbsoluteError(), tf.keras.metrics.MeanAbsolutePercentageError()])

    if configs['optimizer'] == 'lion':
      model.compile(loss=tf.losses.MeanSquaredError(),
                  optimizer=tf.optimizers.Lion(learning_rate=0.01),
                  metrics=[tf.keras.metrics.RootMeanSquaredError(), tf.keras.metrics.MeanAbsoluteError(), tf.keras.metrics.MeanAbsolutePercentageError()])

    if configs['optimizer'] == 'lossscaleoptimizer':
      model.compile(loss=tf.losses.MeanSquaredError(),
                  optimizer=tf.optimizers.LossScaleOptimizer(learning_rate=0.01),
                  metrics=[tf.keras.metrics.RootMeanSquaredError(), tf.keras.metrics.MeanAbsoluteError(), tf.keras.metrics.MeanAbsolutePercentageError()])

    if configs['optimizer'] == 'multioptimizer':
      model.compile(loss=tf.losses.MeanSquaredError(),
                  optimizer=tf.optimizers.MultiOptimizer(learning_rate=0.01),
                  metrics=[tf.keras.metrics.RootMeanSquaredError(), tf.keras.metrics.MeanAbsoluteError(), tf.keras.metrics.MeanAbsolutePercentageError()])

    if configs['optimizer'] == 'muon':
      model.compile(loss=tf.losses.MeanSquaredError(),
                  optimizer=tf.optimizers.Muon(learning_rate=0.01),
                  metrics=[tf.keras.metrics.RootMeanSquaredError(), tf.keras.metrics.MeanAbsoluteError(), tf.keras.metrics.MeanAbsolutePercentageError()])

    if configs['optimizer'] == 'nadam':
      model.compile(loss=tf.losses.MeanSquaredError(),
                  optimizer=tf.optimizers.Nadam(learning_rate=0.01),
                  metrics=[tf.keras.metrics.RootMeanSquaredError(), tf.keras.metrics.MeanAbsoluteError(), tf.keras.metrics.MeanAbsolutePercentageError()])

    if configs['optimizer'] == 'rmsprop':
      model.compile(loss=tf.losses.MeanSquaredError(),
                  optimizer=tf.optimizers.RMSprop(learning_rate=0.01),
                  metrics=[tf.keras.metrics.RootMeanSquaredError(), tf.keras.metrics.MeanAbsoluteError(), tf.keras.metrics.MeanAbsolutePercentageError()])

    if configs['optimizer'] == 'sgd':
      model.compile(loss=tf.losses.MeanSquaredError(),
                  optimizer=tf.optimizers.SGD(learning_rate=0.01),
                  metrics=[tf.keras.metrics.RootMeanSquaredError(), tf.keras.metrics.MeanAbsoluteError(), tf.keras.metrics.MeanAbsolutePercentageError()])

    if configs['optimizer'] == 'schedulefreeadamw':
      model.compile(loss=tf.losses.MeanSquaredError(),
                  optimizer=tf.optimizers.ScheduleFreeAdamW(learning_rate=0.01),
                  metrics=[tf.keras.metrics.RootMeanSquaredError(), tf.keras.metrics.MeanAbsoluteError(), tf.keras.metrics.MeanAbsolutePercentageError()])

    # tf.keras.metrics.MeanSquaredError()
    # tf.keras.metrics.RootMeanSquaredError()
    # tf.keras.metrics.MeanAbsoluteError()
    # tf.keras.metrics.MeanAbsolutePercentageError()
    # tf.keras.metrics.MeanSquaredLogarithmicError()
    # tf.keras.metrics.CosineSimilarity(axis=1)
    # tf.keras.metrics.LogCoshError()

    #print("\033[1;31m")
    #model.summary()
    #print("\033[0m")


    history = model.fit(window.train, epochs=MAX_EPOCHS,
                        validation_data=window.val, verbose=1)
                        #callbacks=[early_stopping])
    return history


  # #### Modelo LSTM
  lstm = tf.keras.models.Sequential([
    # Shape [batch, time, features] => [batch, time, lstm_units]
    tf.keras.layers.LSTM(units=configs['units1'], return_sequences=True, activation=configs['activation'], recurrent_activation='sigmoid', recurrent_dropout=0.1, unroll=False, use_bias=True),
    tf.keras.layers.LSTM(units=configs['units2'], activation=configs['activation'], return_sequences=True),
    tf.keras.layers.Dense(units=configs['units3'], activation=configs['activation']),
    # Shape => [batch, time, features]
    tf.keras.layers.Dense(units=1, activation='linear')
  ], name="modelo_LSTM")

  #print('Input shape:', wide_window.example[0].shape)
  #print('Output shape:', lstm(wide_window.example[0]).shape)

  history = compile_and_fit(lstm, wide_window)

  val_performance = {}
  performance = {}
  val_performance['lstm'] = lstm.evaluate(wide_window.val)
  performance['lstm'] = lstm.evaluate(wide_window.test, verbose=0)


  if configs['mutation'] == 0:
    print('------------------------------------------------------------------------')
    print(f"Metrics for model: {configs['model_name']}")
    metrics_names = ['MSE', 'RMSE', 'MAE', 'MAPE']
    for i in range(0, len(metrics_names)):
      print(f"{RED}{metrics_names[i]:.<6}: {RED1}{performance[configs['model_name']][i]:.4f}\x1b[0m")

    f = "./" + configs['model_name'] + "_metrics.txt"
    f1 = open(f, 'w')
    orig_stdout = sys.stdout
    sys.stdout = f1
    print('-------------------------')
    print(f"Metrics for model: {configs['model_name']}")
    metrics_names = ['MSE', 'RMSE', 'MAE', 'MAPE']
    for i in range(0, len(metrics_names)):
      print(f"{metrics_names[i]:.<6}: {performance[configs['model_name']][i]:.4f}")
    f1.close()
    sys.stdout = orig_stdout

  if configs['mutation'] == 0:
    img = "./" + configs['model_name'] + "_prediction"
    wide_window.plot(lstm, m_name=configs['model_name'], file_to_out=img)
  #else:
    #img = configs['graph_out_dir'] + configs['model_name'] + "/" + configs['model_name'] + "_prediction_" + str('{:04d}'.format(configs['mutation']))
    #wide_window.plot(lstm, m_name=configs['model_name'], file_to_out=img)

  if configs['mutation'] == 0:
    img2 = "./" + configs['model_name'] + "_learnCurves"
  else:
    img2 = configs['graph_out_dir'] + configs['model_name'] + "/" + configs['model_name'] + "_learnCurves_" + str('{:04d}'.format(configs['mutation']))

  # summarize history for loss
  epochs = range(1,len(history.history['loss']) + 1)
  plt.plot(epochs, history.history['loss'], 'b', label='Train loss')
  plt.plot(epochs, history.history['val_loss'], 'g', label='Val loss')
  plt.ylabel('Loss [MSE]')
  plt.xlabel('Epoch')
  plt.legend()
  #plt.title('Curva de Aprendizado (' + configs['model_name'] + ')')

  # 1. Main Title (using suptitle)
  plt.suptitle('Curva de Aprendizado (' + configs['model_name'] + ')', fontsize=16, fontweight='bold', y=0.98)
  # 2. Subtitle (using title)
  subtitulo_str=' window_width='+str(configs['window_width']) + ' optimizer='+str(configs['optimizer']) + ' units1='+str(configs['units1']) + ' units2='+str(configs['units2']) + ' units3='+str(configs['units3']) + ' activation='+str(configs['activation'])
  plt.title(subtitulo_str, fontsize=11, color='gray', pad=10)

  img_out2=img2+'.png'
  plt.savefig(img_out2, format='png', dpi=300)
  img_out2=img2+'.pgf'
  #plt.savefig(img_out2, format='pgf', bbox_inches="tight")
  #plt.show()
  plt.close()

  if configs['mutation'] == 0:

    fname=configs['metric_out_dir']+'val_performance.json'
    if not os.path.isfile(fname):
      dict0 = {}
      dict0[configs['model_name']] = val_performance[configs['model_name']]
      with open(fname, 'w') as fjs:
        json.dump(dict0, fjs, separators=(',', ': '), indent=2)
    else:
      with open(fname, 'r') as fjs:
        dict1 = json.load(fjs)
      dict1[configs['model_name']] = val_performance[configs['model_name']]
      with open(fname, 'w') as fjs:
        json.dump(dict1, fjs, separators=(',', ': '), indent=2)


    fname=configs['metric_out_dir']+'performance.json'
    if not os.path.isfile(fname):
      dict0 = {}
      dict0[configs['model_name']] = performance[configs['model_name']]
      with open(fname, 'w') as fjs:
        json.dump(dict0, fjs, separators=(',', ': '), indent=2)
    else:
      with open(fname, 'r') as fjs:
        dict1 = json.load(fjs)
      dict1[configs['model_name']] = performance[configs['model_name']]
      with open(fname, 'w') as fjs:
        json.dump(dict1, fjs, separators=(',', ': '), indent=2)


  else:
    p = []
    p.append(configs['mutation'])
    p.append(performance[configs['model_name']])

    fname=configs['metric_out_dir']+'performance_'+configs['model_name']+'.json'

    def append_json_to_file(filename, new_data):
      """ If filename does not exist """
      data = []
      if not os.path.isfile(filename):
        with open(filename, 'w') as f:
          f.write("[\n")
          f.write(json.dumps(new_data))
          f.write("\n]")

      else:
        """ If filename exists but empty """
        if os.stat(filename).st_size == 0:
          with open(filename, 'w') as f:
            f.write("[\n")
            f.write(json.dumps(new_data))
            f.write("\n]")

        else:
          """ If filename exists and there is content """
          with open(filename, 'rb+') as f:
            f.seek(-2, os.SEEK_END )
            #f.truncate()
            f.write(b",\n")
            f.write(str.encode(json.dumps(new_data)))
            f.write(b"\n]")

    append_json_to_file(fname, p)

if __name__ == "__main__":
  banner("Program -> Network LSTM")
  main()
sys.exit(0)
