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
import pprint as pp

# Related 3rd party packages
import itertools
import subprocess

# Own modules (local sources)
#sys.path.append("../../")
from lib.decor import *


list=[0, 0.2, 'texto1 (0.3)', "texto2", True ]
dict={'numero': 0, 'flutuante': 0.2, 'texto1': 'texto1 (0.3)', 'texto2': "texto2", 'bool': True, 'dicti': {'textoi': 'string 1', 'numeroi': 2, 'booli': True}, 'listi': [0, 0.2, 'texto1 (0.3)', "texto2", True ] }


#for item in list:

  ##print(f"{item}: {type(item)}")

  #if type(item) == int or type(item) == float or type(item) == bool:
    #print(f"{item}")
  #else:
    #print(f"{repr(item)}")

with open('./aaa.yaml', 'w') as file:
  yaml.dump(dict, file, sort_keys=False)

with open('./configs/old/lstms_config.yaml', 'r') as file:
  fdict = yaml.safe_load(file)

pp.pprint(fdict)

#print(type(fdict['numero']))
#print(type(fdict['flutuante']))
#print(type(fdict['texto1']))
#print(type(fdict['texto2']))
#print(type(fdict['bool']))
#print(type(fdict['dicti']['numeroi']  ))
#print(type(fdict['listi'][1]  ))

sys.exit(0)
