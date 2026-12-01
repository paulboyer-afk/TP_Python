# coding: utf-8

# Standard imports
import math
from time import time
from functools import wraps

# External imports
import numpy as np
import matplotlib.pyplot as plt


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


def f_tmpl(x, y):
    return (x * x + y * y) / 4000.0 - math.cos(x) * math.cos(y / math.sqrt(2)) + 1


@timing
def regular_grid(N):
    x_min, x_max, y_min, y_max = -100, 100, -100, 100

    # Compute the value of the function
    x_values = [x_min + ix * (x_max - x_min) / (N - 1.0) for ix in range(N)]
    y_values = [y_min + iy * (y_max - y_min) / (N - 1.0) for iy in range(N)]
    Z = [[f_tmpl(x, y) for x in x_values] for y in y_values]

    # Plot the result
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6, 3), tight_layout=True)
    ax1.set_title("Top view")
    ax1.imshow(Z, extent=[x_min, x_max, y_min, y_max], origin="lower")
    ax1.set_xlabel("x")
    ax1.set_ylabel("y")
    ax2.set_title("Slice along y=0")
    ax2.plot(x_values, Z[N // 2])
    ax2.set_xlabel("x")
    ax2.set_ylabel("Value")
    fig.suptitle("The Griewank function")

    plt.savefig("regular_grid_tmpl.png")



def f_tmpl_fast(X, Y):
    return (X * X + Y * Y) / 4000.0 - np.cos(X) * np.cos(Y / np.sqrt(2)) + 1


@timing
def regular_grid_sol(N):
    x_min, x_max, y_min, y_max = -100, 100, -100, 100

    # Compute the value of the function
    # TODO: Write your improved code here !
    x_values = [x_min + ix * (x_max - x_min) / (N - 1.0) for ix in range(N)]
    y_values = [y_min + iy * (y_max - y_min) / (N - 1.0) for iy in range(N)]
    xv, yv = np.meshgrid(x_values,y_values)
    Z = f_tmpl_fast(xv, yv)
    

    # Plot the result
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6, 3), tight_layout=True)
    ax1.set_title("Top view")
    ax1.imshow(Z, extent=[x_min, x_max, y_min, y_max], origin="lower")
    ax1.set_xlabel("x")
    ax1.set_ylabel("y")
    ax2.set_title("Slice along y=0")
    ax2.plot(x_values, Z[N // 2])
    ax2.set_xlabel("x")
    ax2.set_ylabel("Value")
    fig.suptitle("The Griewank function")
    # plt.show()

    plt.savefig("regular_grid_sol.png")


if __name__ == "__main__":
    N = 10000
    regular_grid(N)
    regular_grid_sol(N)
