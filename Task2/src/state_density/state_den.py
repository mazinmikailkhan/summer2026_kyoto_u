import numpy as np
import matplotlib.pyplot as plt

def plot_density_of_states(evals_even, evals_odd, num_bins=100, title="Density of States"):
    # 1. Combine eigenvalues from both sectors
    all_evals = np.concatenate([evals_even, evals_odd])
    
    
    # 2. Create histogram
    counts, bin_edges = np.histogram(all_evals, bins=num_bins, density=True)
    
    # 3. Plot
    bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2
    
    plt.figure(figsize=(8, 5))
    plt.plot(bin_centers, counts, 'b-', linewidth=1.5, label=r'$\rho(E)$')
    plt.xlabel(r'Energy $E$')
    plt.ylabel(r'Density of States $\rho(E)$')
    plt.title(title)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.show()
    
    return bin_centers, counts