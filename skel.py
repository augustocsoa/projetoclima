#!/usr/bin/env python3
# -*- coding: utf-8 -*-
""" Python scripts for...

"""
"""
__author__ = "Augusto Carvalho"
__copyright__ = "Copyright 2022, FACOM - UFU"
__credits__ = ["Augusto Carvalho", "Laurence Amaral"]
__license__ = "GPL 2.0"
__version__ = "1.0"
__maintainer__ = "Augusto Carvalho"
__email__ = "augustocs@ufu.br"
__status__ = "Development"
"""

# Built-in/Generic/Standard
import os
import sys
import glob
import yaml
import argparse

# Related 3rd party packages
r"""
import math
import json
import pickle
import datetime
import numpy as np
import pandas as pd
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import (Dense, LSTM)
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_squared_error
from sklearn.metrics import mean_absolute_error
""" #"""

import matplotlib as mpl
# Use the pgf backend (must be done before import pyplot interface)
#mpl.use('pgf')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import seaborn as sns

# Own modules (local sources)
#sys.path.append("../../")
from lib.config import *
from lib.decor import *

""" +--------------------------------------+ """

r"""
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


def main():
  #args = parse_args()
  args = get_args()
  configs = get_confs(args.config_file)
  show_args(args)
  show_config(configs)

  line(YEL1, 1, "Exemple colored line with level")



if __name__ == "__main__":
  banner("Program -> Name of prog.")
  main()
  sys.exit(0)

sys.exit(0)
