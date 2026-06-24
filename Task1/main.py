import numpy as np
import scipy.linalg as la
import itertools
import random
import build_binary_sparse_syk as builder
if __name__ == "__main__":
    # Start with a small N so it runs quickly on your CPU
    N = 10 
    Kcpl = 10  # Must be an even number, less than N_total (which is 15 for N=6)
    
    print(f"Generating Binary-Coupling Sparse SYK for N={N}, Kcpl={Kcpl}...")
    H = builder.build_binary_sparse_syk(N, Kcpl)
    
    print("Diagonalizing the matrix to find the value spectrum...")
    # la.eigvalsh is optimized for Hermitian matrices
    eigenvalues = la.eigvalsh(H)
    
    print("\nCalculated Energy Spectrum (Eigenvalues):")
    print(np.round(eigenvalues, 4))