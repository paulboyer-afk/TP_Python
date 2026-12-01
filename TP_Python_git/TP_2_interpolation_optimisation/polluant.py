# coding: utf-8

# -----------------------------------------------------------------------------
# Copyright 2025 (C) Jeremy Fix
# Released under a Creative Commons
#
# -----------------------------------------------------------------------------

# External imports
import pandas as pd
import contextily as cx
import matplotlib
matplotlib.use("tkagg")
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import numpy as np

# Local imports
from idw import IDW
from nn import NN
from rbf import RBF


def convert_coordinates(lon, lat):
    crs_3857 = ccrs.epsg(3857)
    crs_longlat = ccrs.PlateCarree()
    return crs_3857.transform_points(crs_longlat, lon, lat)




def plot_stations():

    # Load the CSV with the stations locations
    data = pd.read_csv("export.csv", delimiter=";")

    # Convert the coordinates to EPSG:3857
    coordinates = convert_coordinates(data["Longitude"], data["Latitude"])

    west, south, east, north = (1.83, 48.3, 3.09, 49.2)
    paris_img, paris_ext = cx.bounds2img(
        west,
        south,
        east,
        north,
        ll=True,
    )
    f, ax = plt.subplots(1, figsize=(9, 9))
    ax.imshow(paris_img, extent=paris_ext)
    ax.scatter(
        coordinates[:, 0],
        coordinates[:, 1],
        marker="o",
        color="red",
        s=10,
        label="Stations",
    )
    plt.tight_layout()
    plt.savefig("stations.png", dpi=300, bbox_inches="tight")
    plt.show()


def interpolate(method):
    # Load the CSV with the stations locations
    data = pd.read_csv("export2.csv", delimiter=";")

    # Convert the coordinates to EPSG:3857
    coordinates = convert_coordinates(data["Longitude"], data["Latitude"])
    measures = data["valeur"]
    X = coordinates[:, :2]
    y = measures.to_numpy()

    # Remove the Nan
    X = X[~np.isnan(y)]
    y = y[~np.isnan(y)]

    # Fit the interpolator
    # TODO
    if method == "NN":
        # TODO: 2 lines
        
        interpolator = NN()
        interpolator.fit(X,y)
        #y = nn(X)
        
    elif method == "IDW":
        # TODO: 2 lines
        interpolator = IDW()
        interpolator.fit(X,y, p = 1.5)
        #y = idw(X)
        
    elif method == "RBF":
        # TODO: 2 lines
        interpolator = RBF()
        interpolator.fit(X,y)
        #y = rbf(X)
        
    else:
        raise ValueError(f"Unknown method: {method}")

    west, south, east, north = (1.83, 48.3, 3.09, 49.2)

    x_min, x_max = X[:, 0].min(), X[:, 0].max()
    y_min, y_max = X[:, 1].min(), X[:, 1].max()

    # Create a grid of points
    Npoints = 100
    x_grid = np.linspace(x_min, x_max, Npoints)
    y_grid = np.linspace(y_min, y_max, Npoints)

    X_grid, Y_grid = np.meshgrid(x_grid, y_grid)
    grid_points = np.column_stack([X_grid.ravel(), Y_grid.ravel()])

    # Interpolate the values at the grid points
    interpolated_values = interpolator(grid_points)

    interpolated_values = interpolated_values.reshape(Npoints, Npoints)

    # Plot the results
    f, ax = plt.subplots(1, figsize=(9, 9))
    paris_img, paris_ext = cx.bounds2img(
        west,
        south,
        east,
        north,
        ll=True,
    )
    ax.imshow(paris_img, extent=paris_ext)
    im = ax.imshow(
        interpolated_values,
        extent=[x_min, x_max, y_min, y_max],
        origin="lower",
        alpha=0.5,
    )
    plt.colorbar(
        ax=ax,
        mappable=im,
        orientation="vertical",
        label="Interpolated values",
        fraction=0.02,
        pad=0.04,
    )
    plt.savefig(f"{method}_interpolation.png", dpi=300, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    plot_stations()
    interpolate("IDW")
