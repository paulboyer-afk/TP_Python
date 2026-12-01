# coding: utf-8

# -----------------------------------------------------------------------------
# Copyright 2023 (C) Jeremy Fix
# Released under a BSD two-clauses license
# -----------------------------------------------------------------------------

# Standard imports
# External imports
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation


def finite_difference_ddf_dx(f, ds):
    # @TEMPL
    # # TODO: The second derivative along x using finite differences
    # # Note, f is a nd array that is already padded with a constant
    # # value of 0
    # # We add a dummy return for the base code to run
    # return f[1:-1, 1:-1]
    # TEMPL@
    # @SOL
    R = f[2:, 1:-1]
    L = f[:-2, 1:-1]
    C = f[1:-1, 1:-1]
    result = (L + R - 2 * C) / (ds**2)
    return result
    # return (f[2:, 1:-1] - 2 * f[1:-1, 1:-1] + f[:-2, 1:-1]) / (ds**2)
    # SOL@


def finite_difference_ddf_dy(f, ds):
    # @TEMPL
    # # TODO: The second derivative along y using finite differences
    # # Note, f is a nd array that is already padded with a constant
    # # value of 0
    # # We add a dummy return for the base code to run
    # return f[1:-1, 1:-1]
    # TEMPL@
    # @SOL
    T = f[1:-1, 2:]
    B = f[1:-1, :-2]
    C = f[1:-1, 1:-1]
    result = (B + T - 2 * C) / (ds**2)
    return result
    # SOL@


class WaveEquation:

    c = 1  # m/s

    def __init__(self, Ns, ds, dt):
        """
        Ns : number of spatial samples
        ds : sampling step in space
        dt : sampling step in time
        """
        # The 3d in space, 1d in time displacement
        # x is indexed by the first dimension
        # y by the second
        # t by the last in the order : t-1, t, t+1
        self.displacement = np.zeros((Ns + 2, Ns + 2, 3))
        self.ds = ds
        self.dt = dt
        self.Ns = Ns
        print(
            f"Checking if the stability condition (c * dt / ds) * np.sqrt(2.0) < 1, i.e. {self.c * self.dt / self.ds * np.sqrt(2.0)} <? 1"
        )
        assert self.c * self.dt / self.ds * np.sqrt(2.0) < 1
        self.bump()

    def step(self):
        # Time shift
        # @TEMPL
        # # TODO: 2 lines
        # # u(x, y, t) is now u(x, y, t-1)
        # # u(x, y, t+1) is now u(x, y, t)
        # TEMPL@
        # @SOL
        self.displacement[..., 0] = self.displacement[..., 1]
        self.displacement[..., 1] = self.displacement[..., 2]
        # SOL@

        # Compute the discrete second derivatives along x and y
        # d2x d2y are computed without the "ghost cells", the constant padding
        # around the array
        d2x = finite_difference_ddf_dx(self.displacement[..., 1], self.ds)
        d2y = finite_difference_ddf_dy(self.displacement[..., 1], self.ds)

        # Time update of the displacement
        # @TEMPL
        # # TODO: Compute u(x, y, t+1) from u(x,y,t), u(x,y,t-1) and
        # # ddu/dx2(x, y, t) and ddu/dy2(x, y, t)
        # # Should fit in 1 line
        # TEMPL@
        # @SOL
        self.displacement[1:-1, 1:-1, 2] = (
            -self.displacement[1:-1, 1:-1, 0]
            + 2 * self.displacement[1:-1, 1:-1, 1]
            + self.dt**2 * self.c**2 * (d2x + d2y)
        )
        # SOL@

        # Enforce the mirror Neumann constraints
        # Along x
        self.displacement[0, :, 2] = self.displacement[1, :, 2]
        self.displacement[-1, :, 2] = self.displacement[-2, :, 2]
        # Along y
        self.displacement[:, 0, 2] = self.displacement[:, 1, 2]
        self.displacement[:, -1, 2] = self.displacement[:, -2, 2]

    def get_surface(self, threshold=0.5):
        return self.displacement[1:-1, 1:-1, -1]

    def bump(self):
        x, y = np.meshgrid(np.arange(self.Ns), np.arange(self.Ns))
        s = 3
        self.displacement[...] = 0
        values = -3 * np.exp(
            -((x - (self.Ns - self.Ns / 4.0) / 2.0) ** 2) / (2 * s**2)
            - (y - self.Ns / 2.0) ** 2 / (2 * s**2)
        )  # + 0.01 * np.random.randn(self.Ns, self.Ns)
        self.displacement[1:-1, 1:-1, 1] = values[...]
        self.displacement[1:-1, 1:-1, 2] = values[...]


def next_step(framenumber, wave, surfplot, ax, x, y):
    wave.step()
    # surfplot.remove()
    ax.clear()
    wave_surface = wave.get_surface()
    surfplot = ax.plot_surface(
        x,
        y,
        wave_surface,
        facecolors=plt.cm.viridis(wave_surface),
        rstride=1,
        cstride=1,
        alpha=1.0,
        cmap="viridis",
    )
    ax.set_zlim([-1, 1])

    return (surfplot,)


def main():

    Ns = 50
    dt = 0.7  # s
    ds = 1  # m
    wave = WaveEquation(Ns, ds, dt)
    # for i in range(800):
    #     wave.step()
    wave_surface = wave.get_surface()

    # Create a meshgrid for x, y, and z
    x, y = np.meshgrid(np.arange(Ns), np.arange(Ns))

    fig = plt.figure()
    ax = fig.add_subplot(111, projection="3d")
    surfplot = ax.plot_surface(
        x,
        y,
        wave_surface,
        facecolors=plt.cm.viridis(wave_surface),
        rstride=1,
        cstride=1,
        alpha=1.0,
        cmap="viridis",
    )

    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    ax.set_zlim([-1, 1])
    ani = animation.FuncAnimation(
        fig, next_step, fargs=(wave, surfplot, ax, x, y), blit=False
    )
    # writer = animation.PillowWriter(
    #     fps=15, metadata=dict(artist="ST5 students"), bitrate=1800
    # )
    # ani.save("wave.gif", writer=writer)
    plt.show()


if __name__ == "__main__":
    main()
