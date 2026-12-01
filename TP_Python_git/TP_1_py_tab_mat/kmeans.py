# coding: utf-8

# -----------------------------------------------------------------------------
# Copyright 2023 (C) Jeremy Fix
# Released under a BSD two-clauses license
#
# Modified from: N. Rougier(2019)
# https://github.com/rougier/ML-Recipes/blob/master/recipes/ANN/som.py
# -----------------------------------------------------------------------------

# Standard imports
from time import time
from functools import wraps

# External imports
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np
from scipy.spatial.distance import cdist
import scipy as sc

# Utilitary function to compute walltime clock (this is not CPU time)
# From: https://stackoverflow.com/a/27737385/2164582
def timing(f):
    @wraps(f)
    def wrap(*args, **kw):
        ts = time()
        result = f(*args, **kw)
        te = time()
        print("func:%r args:[%r, %r] took: %2.4f sec" % (f.__name__, args, kw, te - ts))
        return result

    return wrap


class KMeans:
    """KMeans clustering"""

    def __init__(self, K: int):
        """Initialize som"""

        self.vk = np.random.uniform(-1, 1, (K, 2))

    @timing
    def learn(self, samples, epsilon):
        """
        Learn one epoch, i.e. iterating over all the samples

        Arguments:
            samples: (N, 2) ndarray the collection of N samples
            epsilon: float, the learning rate
        """

        # TODO: To be implemented ! Approximately 4 lines
        for xi in samples:
            """
            tab_norm = np.linalg.norm(self.vk-xi, axis=1)**2
            print(f"tab norm est {tab_norm}")
            ke = np.argmin(tab_norm)
            print(f"ke est {ke}")
            vke = self.vk[ke]
            vke = vke + epsilon*(xi - vke)
            self.vk[ke]=vke
            """
        distances = []
        for k in self.vk :
            distances.append(sc.cdist(samples, k ,euclidean))
             

            continue



# -----------------------------------------------------------------------------
if __name__ == "__main__":
    K = 20
    epsilon = 0.01
    kmeans = KMeans(K)

    # Generate the samples to present to the network
    T = np.random.uniform(0.0, 2.0 * np.pi, 25000)
    R = np.sqrt(np.random.uniform(0.50**2, 1.0**2, len(T)))
    samples = np.c_[R * np.cos(T), R * np.sin(T)]

    # Animation functions
    fig, ax = plt.subplots(figsize=(8, 8), tight_layout=True)
    # Prepare the draw for the prototypes
    scatter_proto = ax.scatter([], [], s=50, c="k", edgecolors="w", zorder=3)
    epoch_text = ax.text(-0.9, 0.9, "", fontsize=15)

    def init():
        global ln, ax
        # Draw the samples, this will be statically drawn
        x, y = samples[:, 0], samples[:, 1]
        ax.scatter(x, y, s=1.0, color="b", alpha=0.05, zorder=1)
        #
        plt.axis([-1, 1, -1, 1])
        plt.xticks([]), plt.yticks([])
        return (scatter_proto, epoch_text)

    def update(t):
        global kmeans, ln
        # Perform one interation of learning
        kmeans.learn(samples, epsilon=epsilon)
        # Update the plot of the prototypes
        scatter_proto.set_offsets(kmeans.vk)
        # Update the epoch text
        epoch_text.set_text(f"Epoch : {t}")
        return (scatter_proto, epoch_text)

    ani = FuncAnimation(fig, update, init_func=init, blit=True, frames=50)

    plt.show()
