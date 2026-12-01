# coding: utf-8

# -----------------------------------------------------------------------------
# Copyright 2025 (C) Jeremy Fix
# Released under a Creative Commons
#
# -----------------------------------------------------------------------------

# External imports
import numpy as np
import numpy.linalg
import scipy as sc
import scipy 
import scipy.spatial.distance as sc
import matplotlib
matplotlib.use("tkagg")
import matplotlib.pyplot as plt

# Local imports
import function


class NN:

    def __init__(self):
        self.X = None
        self.y = None

    def fit(self, X, y):
        """
        Fit the Nearest Neighbour to the data X and y.

        Arguments :
            X (np.array): (n_samples, n_features)
            y (np.array): (n_samples,)
        """

        # Stores the data points to be used for prediction.
        # TODO

        self.X = X
        self.y = y

    def __call__(self, Xpred):
        """
        Evaluate the NN at points X.

        X is of shape (n_samples, n_features)
        """
        if self.X is None or self.y is None:
            raise ValueError("NN model is not fitted yet.")

        # Compute the distances from the centers
        # TODO
        distances = np.zeros((Xpred.shape[0], self.X.shape[0]))
        distances = sc.cdist(Xpred, self.X, 'euclidean')
        # Find the index of the nearest neighbor
        # TODO
        
        nearest_indices = np.zeros(Xpred.shape[0], dtype=int)
        nearest_indices = np.argmin(distances, axis=1)
        # Compute the output using the nearest neighbor indices
        # TODO

        out = np.zeros(Xpred.shape[0])
         #on va prendre les y de bon indices
        out = self.y[nearest_indices]
        return out


# -----------------------------------------------------------------------------
def test_line():

    xi = np.array([[0], [1], [2], [3], [4], [5]])
    yi = np.array([[0], [1], [2], [3], [4], [5]])

    nn = NN()
    nn.fit(xi, yi)

    # Compute the predictions over a grid
    xg = np.linspace(0, 6, 100).reshape(-1, 1)
    y_pred = nn(xg)

    # Plot the results
    plt.figure()
    plt.plot(xg, y_pred, label="NN approximation", color="red")
    plt.scatter(xi, yi, color="green", marker="x", label="Sampled points")
    plt.show()


# -----------------------------------------------------------------------------
def test_sinc():

    # Sample the function to be approximated
    sampler = function.Sinc()
    xi, yi = sampler.sample(25)

    # Construct and fit the optimizer
    nn = NN()
    nn.fit(xi, yi)

    # Compute the predictions over a grid
    xg = np.linspace(0, 10, 10000).reshape(-1, 1)
    y_pred = nn(xg)
    y_true = sampler(xg)

    # Plot the results
    with plt.xkcd():
        plt.figure()
        plt.plot(xg, y_true, label="True function", color="blue")
        plt.plot(xg, y_pred, label="NN approximation", color="red")
        plt.scatter(xi, yi, color="green", marker="x", zorder=2, label="Sampled points")
        plt.ylabel("f(x)")
        plt.xlabel("x")
        plt.legend()
        plt.tight_layout()
        plt.savefig("nn_sinc.png", dpi=300)
        plt.show()


if __name__ == "__main__":
    test_line()
    test_sinc()
