#!/usr/bin/env python3
# -*- coding: utf-8 -*-
""" Python scripts for run all tests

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
import time
import pprint as pp

# Related 3rd party packages
import itertools
import subprocess

# Own modules (local sources)
#sys.path.append("../../")
from lib.decor import *


class quoted(str):
    pass

def quoted_presenter(dumper, data):
    return dumper.represent_scalar('tag:yaml.org,2002:str', data, style='"')
yaml.add_representer(quoted, quoted_presenter)


total_comb = 0

def all_tests(li: list)-> None:
  #pp.pprint(li)
  netname = li[0][0]
  cfile = li[0][1]
  genes = li[1]
  gvalues = li[2:]

  dir = "./outputs/configs/"+netname
  if not os.path.isdir(dir):
    os.makedirs(dir)

  with open(cfile, 'r') as file:
    fdict = yaml.safe_load(file)

  #pp.pprint(fdict)

  #print(ncfile)

  all_combos = [p for p in itertools.product(*gvalues)]
  #print(all_combos)


  msg="Total combinations (" +netname+ "): " + RED1 + str(len(all_combos))
  line(RED, 1, msg)

  global total_comb
  total_comb = total_comb + len(all_combos)
  #return

  msg="Initiating sequence of combinations for Neural Network: " + RED1 + netname
  line(RED, 1, msg)


  base = fdict['dataset_file']
  model = fdict['model_out_dir']
  graph = fdict['graph_out_dir']
  metric = fdict['metric_out_dir']
  count=0
  for combo in all_combos:
    count+=1
    #ncfile = li[0][1][:-5]+"_"+str('{:05d}'.format(count))+".yaml"
    ncfile = "./outputs/configs/"+netname+"/"+netname+"_"+str('{:04d}'.format(count))+".yaml"
    #print(combo)
    msg="Combination ("+str(count)+"/"+str(len(all_combos))+") " + BLU1 + "params sequence: "  + GRE1 + str(combo)
    line(GRE, 2, msg)
    fdict['this_file']=netname+"_"+str('{:04d}'.format(count))+".yaml"
    fdict['mutation']=count
    fdict['dataset_file']=base[4:]
    fdict['model_out_dir']=model[4:]
    fdict['graph_out_dir']=graph[4:]
    fdict['metric_out_dir']=metric[4:]
    count2=0
    for gene in genes:
      #print(gene)
      if type(combo[count2]) == int or type(combo[count2]) == float or type(combo[count2]) == bool:
        fdict[gene]=combo[count2]
      else:
        fdict[gene]=quoted(combo[count2])
      count2+=1

    #pp.pprint(fdict)
    #ndict = yaml.safe_load(fdict)

    #print(ncfile)
    with open(ncfile, 'w') as file:
      yaml.dump(fdict, file, sort_keys=False)

    # rodar a rede neural (passando os genes mutados)
    linha_net="python3 ./networks/"+netname+"/"+netname+".py --config_file " + ncfile #    lstms/lstms_train.py --load_config ./configs/lstms/lstms_config.yaml"
    pyfile= "./networks/"+netname+"/"+netname+".py"
    print(linha_net)
    print("Running network... ", end='', flush=True)
    timeStarted = time.time()

    result = subprocess.run(['python3', pyfile, "--config_file", ncfile ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    exit_code = result.returncode

    #response = subprocess.Popen(linha_net, shell=True, stderr=subprocess.PIPE, stdout=subprocess.PIPE, universal_newlines=True)
    #ok = response.stdout.read().decode('utf-8')
    #er = response.stderr.read().decode('utf-8')
    #stdout, stderr = response.communicate()
    #ok = stdout.decode('utf-8')
    #er = stderr.decode('utf-8')
    #exit_code = response.wait()

    timeDelta = time.time() - timeStarted

    if exit_code == 1:
      #print("\033[31m",stderr,"\033[0m")
      print("\033[31mERROR\033[0m")
    else:
      #print("\033[32m",stdout,"\033[0m")
      print(f"\033[32mOK\033[0m ({timeDelta:.2f}s)")


banner("Program -> All tests")

baseline=[['baseline', './networks/baseline/baseline.yaml'],
        ['random_seed'],
        [1, 2, 3, 10, 13 ] ]

linear=[['linear', './networks/linear/linear.yaml'],
        ['window_width', 'max_epochs', 'optimizer'],
        [3, 7, 15],
        [100, 300, 600],
        ['adam', 'sgd'] ]

dense=[['dense', './networks/dense/dense.yaml'],
        ['window_width', 'max_epochs', 'optimizer', 'units1', 'units2', 'activation'],
        [3, 7, 15],
        [100, 300, 600],
        ['adam', 'sgd' ],
        [5 ],
        [8, 16, 32 ],
        ['relu', 'tanh'] ]

lstm=[['lstm', './networks/lstm/lstm.yaml'],
        ['window_width', 'max_epochs', 'optimizer', 'units1', 'units2', 'units3', 'activation'],
        [3, 7, 15],
        [100, 300, 600],
        ['adam', 'sgd' ],
        [5 ],
        [16, 32 ],
        [8, 16, 32 ],
        ['relu', 'tanh'] ]

mlp=[['mlp', './networks/mlp/mlp.yaml'],
        ['window_width', 'max_epochs', 'optimizer', 'units1', 'units2', 'units3', 'activation'],
        [3, 7, 15],
        [100, 300, 600],
        ['adam', 'sgd' ],
        [5 ],
        [16, 32 ],
        [8, 16, 32 ],
        ['relu', 'tanh'] ]

"""
        [3, 7, 15],
        [100, 300, 600],
        ['adam', 'sgd' ],
        [5 ],
        [16, 32 ],
        [8, 16, 32 ],
        ['relu', 'tanh'] ]


"""


# List all available optimizers
#['adadelta', 'adafactor', 'adagrad', 'adam', 'adamw', 'adamax', 'ftrl', 'lamb', 'lion', 'lossscaleoptimizer', 'multioptimizer', 'muon', 'nadam', 'rmsprop', 'sgd', 'schedulefreeadamw']
# ['adagrad', 'adam', 'sgd', ]



# List all available activation functions
#['celu', 'elu', 'exponential', 'gelu', 'glu', 'hard_shrink', 'hard_sigmoid', 'hard_silu', 'hard_swish', 'hard_tanh', 'leaky_relu', 'linear', 'log_sigmoid', 'log_softmax', 'mish', 'relu', 'relu6', 'selu', 'sigmoid', 'silu', 'soft_shrink', 'softmax', 'softplus', 'softsign', 'sparse_plus', 'sparse_sigmoid', 'sparsemax', 'squareplus', 'swish', 'tanh', 'tanh_shrink', 'threshold']

# boas
#['celu', 'elu', 'glu', 'hard_sigmoid', 'hard_tanh', 'leaky_relu', 'linear', 'log_sigmoid', 'log_softmax', 'mish', 'relu',  'selu', 'sigmoid', 'silu', 'softmax', 'softplus', 'softsign', 'sparse_plus', 'sparse_sigmoid', 'sparsemax', 'squareplus', 'swish', 'tanh', 'tanh_shrink', 'threshold']




#all_tests(baseline)
#all_tests(linear)
#all_tests(dense)
#all_tests(lstm)
all_tests(mlp)

msg="Total combinations: " + YEL1 + str(total_comb)
line(YEL, 1, msg)

try:
  if sys.argv[1] and sys.argv[2]:
    n = str(sys.argv[1])
    m = int(sys.argv[2])
    #print(f"{n}--{m}")

except IndexError as ie:
  pass


sys.exit(0)
