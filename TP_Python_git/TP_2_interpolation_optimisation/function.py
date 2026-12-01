# coding: utf-8

# -----------------------------------------------------------------------------
# Copyright 2025 (C) Jeremy Fix
# Released under a Creative Commons
#
# -----------------------------------------------------------------------------

# Standard imports
import os

# External imports
import numpy as np
import matplotlib
matplotlib.use("tkagg")
import matplotlib.pyplot as plt
import numpy.linalg

# Usefull functions to replace plt.show when the graphical backend of matplotlib is failing
# with core dumped
def savefig():
    i = 0
    while os.path.exists(filename:=f"output-{i:04d}.png"):
        i = i + 1
    plt.savefig(filename, dpi=300, bbox_inches="tight")

class NdFunc:

    def __init__(self, f, bounds):
        """
        Class to sample, possibly plot a function over a N dimensional
        input domain
        """
        self.f = f
        self.bounds = bounds
        self.Ndims = len(bounds) // 2
        # Extract the mins
        self.mins = np.array(bounds[::2])

        # deltas are maxs minus mins
        self.deltas = np.array(bounds[1::2]) - np.array(bounds[::2])

    def sample(self, N):
        """
        Sample the f function on random locations within
        the domain bounds = [xmin, xmax, ymin, ymax, zmin, zmax...]
        """
        xi = self.get_inputs(N, mode="random")
        return xi, self.f(xi)

    def get_inputs(self, N, mode):
        if mode == "regular":
            if self.Ndims == 1:
                xi = np.arange(N) / (N - 1.0)  # N
            elif self.Ndims == 2:
                XX, YY = np.meshgrid(np.arange(N) / (N - 1.0), np.arange(N) / (N - 1.0))
                xi = np.stack((XX.ravel(), YY.ravel()), axis=1)
        elif mode == "random":
            xi = np.random.random((N, self.Ndims))
        xi = self.deltas[np.newaxis, :] * xi + self.mins[np.newaxis, :]
        return xi

    def __call__(self, xi):
        return self.f(xi)

    def plot(self, N, filename=None):
        """
        Plots the function over the domain
        """
        xi = self.get_inputs(N, "regular")
        yi = self.f(xi)

        plt.figure()
        if self.Ndims == 1:
            plt.plot(xi.squeeze(), yi.squeeze())
            xj, yj = self.sample(10)
            plt.scatter(xj, yj, color="red", marker="x")

        elif self.Ndims == 2:
            yi = yi.reshape(N, N)
            plt.imshow(yi, extent=self.bounds, origin="lower", aspect="auto")
            xj, yj = self.sample(10)
            plt.scatter(xj[:, 0], xj[:, 1], color="red", marker="x")
        else:
            pass

        if filename is not None:
            plt.savefig(filename, dpi=300, bbox_inches="tight")
        # In case of core dumped, 
        else:
            savefig()
        # plt.show()


class Sinc(NdFunc):

    def __init__(self):
        super().__init__(np.sinc, (0, 10))


class Norm(NdFunc):

    def __init__(self):
        super().__init__(lambda x: np.linalg.norm(x, axis=1), (-1, 1, -1, 1))


class Rastrigin(NdFunc):

    def __init__(self):
        super().__init__(
            lambda x: 20 + (x**2 - 10 * np.cos(2.0 * np.pi * x)).sum(axis=1),
            (-5, 5, -5, 5),
        )


def test_sinc():
    sampler = Sinc()
    xi, yi = sampler.sample(10)

    sampler.plot(200, filename="sinc.png")


def test_norm():
    sampler = Norm()
    xi, yi = sampler.sample(10)

    sampler.plot(50, filename="norm.png")


def test_rastrigin():
    sampler = Rastrigin()
    xi, yi = sampler.sample(10)

    sampler.plot(100, filename="rastrigin.png")

if __name__ == "__main__":
    test_sinc()
    test_norm()
    test_rastrigin()
