import numpy as np
import scipy.linalg as la
import itertools
import random
import majorana_fermions.construct_majoranas as mah

"""
The following function takes the number of desired fermions N and the value of Kcpl,
where Kcpl = p * (N CHOOSE 4). The input Kcpl is thus set by the chosen probability p.
"""

def build_binary_sparse_syk(N):
    """
    The following function assumes p = 0.5
    """
    chis = mah.construct_majoranas(N)
    dim = 2**(N // 2)
    H = np.zeros((dim, dim), dtype=complex) # Initialize a zero matrix of size dim x dim
    
    # Generate all possible (a, b, c, d) index combinations
    all_combinations = list(itertools.combinations(range(N), 4))
    N_total = len(all_combinations)
    
    '''
    if Kcpl > 1:
        raise ValueError(f"p cannot exceed 1")
    '''
    # As per the paper: choose Kcpl/2 to be +1, and Kcpl/2 to be -1
    chosen_indices = random.sample(all_combinations, N) 
    l = len(chosen_indices)
    positive_couplings = chosen_indices[:l//2]
    negative_couplings = chosen_indices[l//2:]           # <- Made -ve later
    
    # Sum up the terms: H = C_N_p * sum(J_abcd * chi_a * chi_b * chi_c * chi_d)
    # Positive terms (+1)
    for (a, b, c, d) in positive_couplings:
        term = chis[a] @ chis[b] @ chis[c] @ chis[d]
        H += term
        
    # Negative terms (-1)
    for (a, b, c, d) in negative_couplings:               #For tuples, (a,b,c,d) = (b,a,d,c) order does not matter
        term = chis[a] @ chis[b] @ chis[c] @ chis[d]
        H -= term
        
    # Apply normalization constant C_N_p = 1 / sqrt(Kcpl)
    C_Np = 1.0 / np.sqrt(N)
    H = C_Np * H
    return H