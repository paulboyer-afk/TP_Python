# coding: utf-8

# -----------------------------------------------------------------------------
# Copyright 2023 (C) Jeremy Fix
# Released under a BSD two-clauses license
# -----------------------------------------------------------------------------

# Standard imports
# External imports
import numpy as np
from PIL import Image

# Implement the default Matplotlib key bindings
import matplotlib.pyplot as plt

def f(c):
    if c <= 0.04045 :
        c = c/12.92
    else :
        c= ((c+0.055)/1.055)**2.4

f_array = np.vectorize(f)

def to_grayscale(src: np.array):
    """
    Computes the source image to grayscale
    If the source image has 1 channel

    We use the luminance definition from the CIE 1931
    """

    if len(src.shape) != 3:
        raise RuntimeError("We except a 3D input array")

    if src.dtype != np.uint8:
        raise RuntimeError(
            "The input array is expected to be unsigned int 8, with values in [0, 255]"
        )
    
    # TODO: To be implemented, should fit in 7 lines
    
    R,G,B = src[:, :, 0]/255, src[:, :, 1]/255, src[:, :, 2]/255

    print (R)

    Rf, Gf, Bf = np.empty_like(R), np.empty_like(R), np.empty_like(R)

    conditionR = (R <= 0.04045)
    conditionG = (G <= 0.04045)
    conditionB = (B <= 0.04045)

    R[conditionR] = R[conditionR] / 12.92
    R[~conditionR] = ((R[~conditionR]+0.055)/1.055)**2.4

    G[conditionG] = G[conditionG] / 12.92
    G[~conditionG] = ((G[~conditionG]+0.055)/1.055)**2.4
    
    B[conditionB] = B[conditionB] / 12.92
    B[~conditionB] = ((B[~conditionB]+0.055)/1.055)**2.4

    print (R)
    Y = 0.2126*R + 0.7152*G + 0.0722*B

    print(Y,Y.dtype)
    
    # In order to have a base code running without errors,
    # we add this dummy return
    return np.mean(src, axis=-1)



def compute_2d_laplacian(src: np.array):
    """
    Computes the laplacian of the source image
    If the source image has 1 channel
    """
    if len(src.shape) != 2:
        raise RuntimeError("We except a 2D input array")

    # TODO: To be implemented, should fit in 2 lines
    padded_src = np.pad(src, pad_width=1, mode="constant")  # zero padding src
    laplacian = (
      + padded_src[0:-2, 1:-1]
      + padded_src[1:-1, 0:-2]
      - 4 * padded_src[1:-1, 1:-1]
      + padded_src[1:-1, 2:]
      + padded_src[2:, 1:-1]
    )
    return laplacian[1:-1, 1:-1]

    # In order to have a base code running without errors,
    # we add this dummy return
    return np.zeros_like(src)


def main():

    src_imagename = "bunny.jpg"
    np_src = np.asarray(Image.open(src_imagename))
    gray_src = to_grayscale(np_src)
    laplacian = compute_2d_laplacian(gray_src)
    scaled_laplacian = np.clip(np.abs(laplacian), 0, 1)

    fig, axes = plt.subplots(1, 3, figsize=(10, 5))
    ax = axes[0]
    ax.imshow(np_src)
    ax.axis("off")
    ax.set_title("Source image")

    ax = axes[1]
    ax.imshow(gray_src, cmap="gray")
    ax.axis("off")
    ax.set_title("Luminance")

    ax = axes[2]
    ax.imshow(scaled_laplacian, cmap="gray_r")
    ax.axis("off")
    ax.set_title("Laplacian")

    plt.savefig("laplacian.png", bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    main()

src_imagename = "bunny.jpg"

np_src = np.asarray(Image.open(src_imagename))
gray_src = to_grayscale(np_src)