# coding: utf-8

# -----------------------------------------------------------------------------
# Copyright 2025 (C) Jeremy Fix
# Released under a Creative Commons
#
# -----------------------------------------------------------------------------

# External imports
import numpy as np
import numpy.linalg
import scipy
import matplotlib
matplotlib.use("tkagg")
import matplotlib.pyplot as plt

# Local imports
import function


class IDW:

    def __init__(self):
        self.X = None
        self.y = None
        self.p = None

    def fit(self, X, y, p):
        """
        Fit the IDW to the data X and y.

        Arguments :
            X (np.array): (n_centers, n_features)
            y (np.array): (n_centers,)
            p (float): power of the distance
        """

        # Stores the data points to be used for prediction.
        # @SOL
        self.X = X.copy()
        self.y = y.copy()
        self.p = p
        # SOL@
        # @TEMPL
        # # TODO
        # self.X = None
        # self.y = None
        # self.p = None
        # TEMPL@

    def __call__(self, X):
        """
        Evaluate the RBF at points X.

        X is of shape (n_samples, n_features)
        """
        if self.X is None or self.y is None or self.p is None:
            raise ValueError("IDW model is not fitted yet.")

        # Compute the distances from the centers
        distances = scipy.spatial.distance.cdist(X, self.X, metric="euclidean")

        border_case = distances.min(axis=1) == 0.0

        # Initialize the output
        out = np.zeros(X.shape[0])

        # Handle the border case where distance is zero
        if border_case.any():
            # @SOL
            new_y = self.y[np.argmin(distances[border_case], axis=1)].squeeze()
            out[border_case] = new_y
            # SOL@
            # @TEMPL
            # # TODO: 1 line
            # out[border_case] = 0.0
            # TEMPL@

        # Handle the other cases
        distances = distances[~border_case]
        distances = distances**self.p
        weights = 1.0 / distances  # of shape (n_samples, n_centers)

        # Compute the predicted values using the weights and the y values
        # @SOL
        norm_factor = np.sum(weights, axis=1)  # of shape (n_samples,)
        weights = weights / norm_factor[:, np.newaxis]  # Normalize weights

        # Weights the self.y by the weights
        out[~border_case] = np.dot(weights, self.y).squeeze()
        # SOL@
        # @TEMPL
        # # TODO: 3 lines
        # out[~border_case] = 0
        # TEMPL@

        return out


def test_sinc():

    # Sample the function to be approximated
    sampler = function.Sinc()
    xi, yi = sampler.sample(25)

    # Construct and fit the optimizer
    idw = IDW()
    idw.fit(xi, yi, p=2.0)

    # Compute the predictions over a grid
    xg = np.linspace(0, 10, 100).reshape(-1, 1)
    y_pred = idw(xg)
    y_true = sampler(xg)

    # Plot the results
    with plt.xkcd():
        plt.figure()
        plt.plot(xg, y_true, label="True function", color="blue")
        plt.plot(xg, y_pred, label="IDW approximation", color="red")
        plt.scatter(xi, yi, color="green", marker="x", zorder=2, label="Sampled points")
        plt.ylabel("f(x)")
        plt.xlabel("x")
        plt.legend()
        plt.tight_layout()
        plt.savefig("idw_sinc.png", dpi=300)
        plt.show()


if __name__ == "__main__":
    test_sinc()
