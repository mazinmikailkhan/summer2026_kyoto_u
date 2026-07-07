def separate_parity_sectors(H, N):
    #print(H)
    """
    Takes the full SYK Hamiltonian H (as list of lists) 
    and returns H_prime in block-diagonal form.
    
    Parameters:
        H : list of lists (2D matrix), size D x D
        N : int, total number of Majorana fermions (must be even)
    
    Returns:
        H_prime : list of lists, block-diagonal Hamiltonian
        H_even  : list of lists, even parity block
        H_odd   : list of lists, odd parity block
    """
    if N % 2 != 0:
        raise ValueError("N must be even")
    
    Nd = N // 2
    D = 1 << Nd  # 2**Nd
    
    # Step 1: Compute parity of each basis state
    parity = [0] * D
    for k in range(D):
        parity[k] = bin(k).count('1') % 2 # bin(k).count('1') returns
                                          # the number of 1 bits in
                                          # the binary representation
                                          # of k. See step 1 in
                                          # parity.md (popcount)
    '''
    The parity array is now an array of 0s and 1s where each indice
    k (0 <= k <= D) represents whether the basis state corresponding
    to that index has an even parity (0) or an odd parity (1)
    '''
    # Step 2: Get indices for even and odd sectors
    I_even = [k for k in range(D) if parity[k] == 0]
    I_odd  = [k for k in range(D) if parity[k] == 1]
    
    # Step 3: Construct the reordering (permutation)
    new_order = I_even + I_odd
    
    # Step 4: Reorder rows and columns to get block-diagonal H'
    # Create new matrix H_prime that has the block-diagonal form
    
    H_prime = [[0j for _ in range(D)] for _ in range(D)] #Creates a zero matrix with dimension D x D,
                                                         # Where each entry is of complex type
    '''
    For every position (i, j) in the new matrix,
    We take the value from the old matrix at position (new_order[i], new_order[j]).
    '''
    
    for i in range(D):
        for j in range(D):
            H_prime[i][j] = H[new_order[i]][new_order[j]]
            H_prime[i][j] = complex(H_prime[i][j]) #remove np.complex from output
    
    # Extract the two blocks
    half = len(I_even)  # 2**(Nd-1)
    
    H_even = [row[:half] for row in H_prime[:half]]
    H_odd  = [row[half:] for row in H_prime[half:]]
    
    return H_prime, H_even, H_odd