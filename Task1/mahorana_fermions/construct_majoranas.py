import numpy as np
import scipy.linalg as la
import itertools
import random

def construct_majoranas(N):
    assert N % 2 == 0, "N must be even!"
    
    dim = 2**(N // 2)
    
    # Define standard 2x2 matrices (Pauli gates and Identity matrix)
    I = np.array([[1, 0], [0, 1]], dtype=complex)
    X = np.array([[0, 1], [1, 0]], dtype=complex)
    Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
    Z = np.array([[1, 0], [0, -1]], dtype=complex)
    
    chis = []
    
    """
    TODO: Read the formulas of /mahorana_fermions/README.md to fully understand the formulas 
    involved in the Jordan-Wigner transformation to generate the matrices representing 
    the mahorana fermions. For now, assume the following while loop is correct if test.py generates
    an output of a valid format. 

    As of 23rd June 2026, construct_majorana function in construct_mahorana.py is generating 8x8 
    matrices with mostly 0s and a few 1s.

    """



    # Construct each Majorana operator using tensor products (np.kron)
    for i in range(1, N + 1):               #Run the loop N times and append each \chi_i in the array chis
        op = np.array([[1]], dtype=complex)
        k = (i + 1) // 2  # Pair index
        
        for j in range(1, (N // 2) + 1):
            if j < k:
                op = np.kron(op, Z)
            elif j == k:
                if i % 2 != 0:
                    op = np.kron(op, X)
                else:
                    op = np.kron(op, Y)
            else:
                op = np.kron(op, I)
        chis.append(op)
        
    return chis