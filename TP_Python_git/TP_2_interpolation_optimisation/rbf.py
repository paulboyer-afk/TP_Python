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
from sklearn import linear_model
import scipy.spatial.distance as sc
import matplotlib
matplotlib.use("tkagg")
import matplotlib.pyplot as plt

# Local imports
import function


class RBF:

    def __init__(self):
        self.centers = None
        self.sigma = None
        self.theta = None
        self.beta = None

    def fit(self, X, y, sigma, alpha):
        """
        Fit the RBF to the data X and y.

        Arguments :
            X (np.array): (n_samples, n_features)
            y (np.array): (n_samples,)
            sigma (float): the width of the RBF kernel
            alpha (float): the regularization parameter, default is 0.0
        """

        # Set the centers to the datapoints location
        # TODO : 1 line
        self.centers = np.zeros_like(X)
        self.centers = X # applicable a une focntion

        # Set the sigma to the provided value
        # TODO : 1 line
        self.sigma = sigma

        # Solve the LASSO problem to find the weights and intercept

        # Compute the RBF features and build the matrix Phi
        # TODO : 1 line
        Phi = np.zeros((X.shape[0], X.shape[0]))
        Phi = np.array(np.exp(-(sc.cdist(X, self.centers, 'euclidean'))**2/2*self.sigma**2))
        # Optimize the weights using LASSO regression
        # TODO : 2 lines
        lasso = linear_model.Lasso(alpha)  # Placeholder for LASSO regression
        lasso.fit(Phi, y)  # This line is a placeholder

        # Keep a copy of the centers, as well as the parameters
        self.theta = lasso.coef_
        self.beta = lasso.intercept_


    def __call__(self, X):
        """
        Evaluate the RBF at points X.

        X is of shape (n_samples, n_features)
        """
        if self.theta is None or self.beta is None:
            raise ValueError("RBF model is not fitted yet.")

        # Compute the RBF features and build the matrix Phi
        # TODO : 2 lines
        Phi = np.zeros((X.shape[0], self.centers.shape[0]))
        Phi = np.array(np.exp(-(sc.cdist(X, self.centers, 'euclidean'))**2/2*self.sigma**2))
        # Compute the predicted output using the weights and intercept and the features
        # Phi
        # TODO : 1 line
        out = np.zeros(X.shape[0])
        out = np.dot(Phi, self.theta) + self.beta
        
        return out


# -----------------------------------------------------------------------------
def test_line():

    xi = np.array([[0], [1], [2], [3], [4], [5]])
    yi = np.array([[0], [1], [2], [3], [4], [5]])

    nn = RBF()
    nn.fit(xi, yi, sigma=0.5, alpha=0.0001)

    # Compute the predictions over a grid
    xg = np.linspace(0, 6, 100).reshape(-1, 1)
    y_pred = nn(xg)

    # Plot the results
    plt.figure()
    plt.plot(xg, y_pred, label="RBF approximation", color="red")
    plt.scatter(xi, yi, color="green", marker="x", label="Sampled points")
    plt.show()


# -----------------------------------------------------------------------------
def test_sinc():

    # Sample the function to be approximated
    sampler = function.Sinc()
    xi, yi = sampler.sample(25)

    # Construct and fit the optimizer
    rbf = RBF()
    alpha = 0.00000000001
    sigma = 2
    rbf.fit(xi, yi, sigma=sigma, alpha=alpha)

    # Compute the predictions over a grid
    xg = np.linspace(0, 10, 100).reshape(-1, 1)
    y_pred = rbf(xg)
    y_true = sampler(xg)

    # Plot the results
    with plt.xkcd():
        plt.figure()
        plt.plot(xg, y_true, label="True function", color="blue")
        plt.plot(xg, y_pred, label="RBF approximation", color="red")
        plt.scatter(xi, yi, color="green", marker="x", zorder=2, label="Sampled points")
        plt.ylabel("f(x)")
        plt.xlabel("x")
        plt.legend()
        plt.tight_layout()
        plt.savefig("rbf_sinc.png", dpi=300)
        plt.show()


if __name__ == "__main__":
    test_line()
    test_sinc()
