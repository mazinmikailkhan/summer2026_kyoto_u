import numpy as np
import matplotlib.pyplot as plt


def gap_ratios(eigenvalues):
    """
    Compute gap ratios r_n from a sorted list of eigenvalues.
    r_n = min(s_n, s_{n+1}) / max(s_n, s_{n+1})
    """
    eig = np.sort(np.array(eigenvalues))

    # Consecutive spacings
    spacings = np.diff(eig)

    # Remove zero spacings if numerical duplicates exist exist
    spacings = spacings[spacings > 0]

    # Need at least 2 spacings
    if len(spacings) < 2:
        return np.array([])

    r = np.minimum(spacings[:-1], spacings[1:]) / \
        np.maximum(spacings[:-1], spacings[1:])

    return r


def gap_ratio_plot(eigen_even, eigen_odd):
    r_even = gap_ratios(eigen_even)
    r_odd = gap_ratios(eigen_odd)

    # Histogram bins
    bins = np.linspace(0, 1, 40)
    plt.figure(figsize=(8, 5))
    # Plot normalized histograms
    plt.hist(
        r_even,
        bins=bins,
        density=True,
        histtype='step',
        linewidth=2,
        label='Even parity'
    )

    plt.hist(
        r_odd,
        bins=bins,
        density=True,
        histtype='step',
        linewidth=2,
        label='Odd parity'
    )
    plt.xlabel("Gap ratio $r$")
    plt.ylabel("$P(r)$")
    plt.legend()
    plt.show()