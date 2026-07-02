# Density of states

Density of states tells us how many energy states there are near an energy E [*]

We will find the density of states like the paper [*] does so in Appendix H.4

## Procedure

1. Set up a binary dense SYK model and calculate the Hamiltonian matrix representing the model
2. Separate the even and odd parity sectors
3. Calculate the eigenvalues for the even parity sector and the odd parity sector respectively
4. Repeat steps 1,2,3 multiple times and to collect the eigenvalues for the even and odd parity sectors multiple times.
5. Plot the data collected in step 4 in a histogram.

## Algorithm and implementation

### Input

The function takes in two arrays as input, `evals_even` and `evals_odd` which contain the eigenvalues of the even parity sector and odd parity sector respectively.

### Goal

Plot ρ(E) as a histogram - exactly as done in the paper (Appendix H.4)

### Implementation

1. Combine the two arrays representing even and odd parity sector eigenvalues into one array
2. Create a histogram with the array of eigenvalues and plot the histogram using `matplotlib.pyplot`
3. Return `bin_centers` and `counts` as a tuple that needs to be unpacked.

The code for the implementation can be found in `./state_den.py`

## Reference

[*] Cotler, Jordan S., Guy Gur-Ari, Masanori Hanada, Joseph Polchinski, Phil Saad, Stephen H. Shenker, Douglas Stanford, Alexandre Streicher, and Masaki Tezuka. "Black holes and random matrices." Journal of High Energy Physics 2017, no. 5 (2017): 1-54.
[arXiv preprint](https://arxiv.org/pdf/1611.04650)
