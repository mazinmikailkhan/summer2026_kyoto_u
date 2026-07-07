import numpy as np
import scipy.linalg as la
import syk_builder as builder
import parity.parity_sep as par
import state_density.state_den as stden
import gap_ratio_dist.GR_dist as gr
from tqdm import tqdm
if __name__ == "__main__":
    # Start with a small N so it runs quickly on your CPU
    N = 16
    print(f"Generating Binary-Coupling Sparse SYK for N={N}...")
    eigenvalues_even = []
    eigenvalues_odd = []
    for i in tqdm(range(1000), desc="Processing: "):
        H = builder.build_syk(N, "B")
        H_prime, H_even, H_odd = par.separate_parity_sectors(H, N)
        even_eigs = la.eigvalsh(H_even)
        odd_eigs = la.eigvalsh(H_odd)
        
        eigenvalues_even += list(even_eigs)
        eigenvalues_odd += list(odd_eigs)

    #H = builder.build_syk(N)
    #H_prime, H_even, H_odd = par.separate_parity_sectors(H, N)
    #print(H_even)
    #print(H_odd)
    #print("____________________________________")

    #print("Diagonalizing the matrix to find the value spectrum...")
    # la.eigvalsh is optimized for Hermitian matrices
    #eigenvalues_even = la.eigvalsh(H_even)
    #eigenvalues_odd = la.eigvalsh(H_odd)
    #print("\nCalculated Energy Spectrum (Eigenvalues):")
    #print(np.round(eigenvalues_even, 4))
    #print(np.round(eigenvalues_odd, 4))
    x, y = stden.plot_density_of_states(eigenvalues_even, eigenvalues_odd)
    gr.gap_ratio_plot(eigenvalues_even, eigenvalues_odd)