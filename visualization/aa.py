# Common imports
import os
import sys
import glob
import yaml
import matplotlib.pyplot as plt
import numpy as np


#ax1 = plt.subplot2grid((3, 2), (0, 0), colspan=1)
#ax2 = plt.subplot2grid((3, 2), (0, 1), colspan=1)
#ax3 = plt.subplot2grid((3, 2), (1, 0), colspan=2)
#ax4 = plt.subplot2grid((3, 2), (2, 0), colspan=2)
#plt.tight_layout()
#plt.show()


feature_keys = [
    "temp",
    "umid",
    "pres",
    "alti",
    "pluv",
]


def annotate_axes(fig):
    for i, ax in enumerate(fig.axes):
        ax.text(0.5, 0.5, "ax%d" % (i+1), va="center", ha="center")
        ax.tick_params(labelbottom=False, labelleft=False)

fig = plt.figure()
fig.suptitle("Controlling subplot sizes with width_ratios and height_ratios")

from matplotlib.gridspec import GridSpec
gs = GridSpec(3, 2, width_ratios=[1, 1], height_ratios=[1, 1, 1])

for i in range(len(feature_keys)-1):
    ax = fig.add_subplot(gs[i])

#ax1 = fig.add_subplot(gs[0])
#ax2 = fig.add_subplot(gs[1])
#ax3 = fig.add_subplot(gs[2])
#ax4 = fig.add_subplot(gs[3])

gs2 = GridSpec(3, 2, width_ratios=[2, 1], height_ratios=[1, 1, 1])
ax = fig.add_subplot(gs2[4] )
annotate_axes(fig)
plt.show()

