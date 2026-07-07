import numpy as np
#import scipy.linalg as la
import itertools
import random
import math
import majorana_fermions.construct_majoranas as mah

def build_syk(N, dist, K_cpl = None):
    
    """
    The following function assumes p = 0.5
    """

    if K_cpl is None:
        K_cpl = math.comb(N, 4)
    
    if K_cpl > math.comb(N, 4):
        raise ValueError("K_cpl cannot be greater than N for sparse models")
    
    chis = mah.construct_majoranas(N)
    dim = 2**(N // 2)
    H = np.zeros((dim, dim), dtype=complex) # Initialize a zero matrix of size dim x dim
    
    # Generate all possible (a, b, c, d) index combinations
    all_combinations = list(itertools.combinations(range(N), 4))
    N_total = len(all_combinations)
    
    '''
    # As per the paper: choose Kcpl/2 to be +1, and Kcpl/2 to be -1
    '''
    
    chosen_indices = random.sample(all_combinations, K_cpl) 
    
    l = len(chosen_indices)

    for (a, b, c, d) in chosen_indices:
        term = chis[a] @ chis[b] @ chis[c] @ chis[d]
        if(dist == "B"):
            # J_abcd chosen from a binary distribution [+1, -1]
            J_abcd = random.choice([1, -1])
        elif(dist == "G"):
            # J_abcd chosen from a Gaussian distribution with mean zero, s.d. 1
            J_abcd = np.random.normal()
        else:
            raise ValueError("Input dist invalid. Must be either 'B' (representing binary) or 'G' (representing Gaussian)")
        term = J_abcd * term
        H += term
    
    '''
    # OLDER CODE:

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

    '''
        
    # Apply normalization constant C_N_p = 1 / sqrt(Kcpl)
    C_Np = 1.0 / np.sqrt(K_cpl) # Kcpl = N for dense models
    H = C_Np * H
    return H