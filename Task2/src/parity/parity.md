# Parity

The following information is taken from the research paper refernced below [*]

## Dirac Fermions

Dirac fermions are particles like electrons. They are represented by complex numbers.

## Majorana Fermions

Majorana fermions are particles that are represented by real numbers only. As such, two majorana fermions combine to form one dirac fermion and one dirac fermion splits into two majorana fermions.

## Parity

When each combination of four majorana fermions is considered, the number of dirac fermions are either even or odd. Since the majorana fermions interact in groups of four, the number of dirac fermions either stay even or stay odd and cannot go from odd to even or vice versa. This is because four majorana fermions can interact to form two dirac fermions and two dirac fermions can form four interacting majorana fermions.

## Hidden structure in the SYK Hamiltonian

The `build_binary_dense_syk.py` file builds a Hamiltonian that represents a dense SYK model. It constructs a matrix $H$ that is the hamiltonian representing the energy state of the entire SYK model. However, the SYK model has an even parity sector and an odd parity sector, and the basis of the matrix $H$ can be rearranged such that it has the block diagonal form:

$$
H =
\begin{bmatrix}
H_{even} & 0     \\
0      & H_{odd} \\
\end{bmatrix} ,
$$

where $H_{even}$ and $H_{odd}$ represent the even and odd parity sectors respectively.

## Separating the parity sectors

### Converting Hamiltonian into block matrix form (high level overview)

1. **Label each row and column:** Every row and every column corresponds to one basis vector. If the state has an even number of fermions, it is labelled as even and if it has an odd number of fermions, it is labelled as odd.

2. **Sort the basis vectors:** The basis vectors are sorted such that all the even basis vectors come first and all the odd ones come last

3. **Reaarrange the matrix:** The Hamiltonian matrix is rearranged according to the sorted list of basis vectors such that the even parity sector and odd parity sector are separated into a block-diagonal form.

### Algorithm: Separation of Even and Odd Parity Sectors

**Input:**  
A Hamiltonian matrix \( H \in \mathbb{C}^{D \times D} \), where \( D = 2^{N_d} \) and \( N_d = N/2 \), expressed in the standard computational (Fock) basis \(\{ |0\rangle, |1\rangle, \dots, |D-1\rangle \}\).

**Output:**  
A matrix \( H' \) that is block-diagonal, containing the even parity sector and the odd parity sector.

#### Steps:

1. **Compute the charge parity of each basis state**  
   For each integer \( k = 0, 1, \dots, D-1 \), define  
   \[
   p(k) := \bigl( \text{popcount}(k) \bigr) \mod 2,
   \]  
   where `popcount(k)` is the number of 1-bits in the binary representation of \( k \).
   - \( p(k) = 0 \): even parity
   - \( p(k) = 1 \): odd parity

2. **Partition the basis indices into two sets**  
   Let

   $$
   I_{even} = \{ k \in \{0,1,\dots,D-1\} \mid p(k) = 0 \},
   $$

   $$
   I_{odd} = \{ k \in \{0,1,\dots,D-1\} \mid p(k) = 1 \}.
   $$

3. **Construct the reordering permutation**  
   Define a permutation \( \sigma: \{0,1,\dots,D-1\} \to \{0,1,\dots,D-1\} \) by listing:
   - First, all elements of $I_{even}$ in increasing order,
   - Then, all elements of $I_{odd}$ in increasing order.

4. **Reorder the Hamiltonian matrix**  
   Define the reordered matrix \( H' \) by  
   \[
   H'_{i,j} := H_{\sigma(i),\ \sigma(j)} \qquad \text{for all } i,j = 0,1,\dots,D-1.
   \]

**Result:**  
The matrix \( H' \) is block diagonal:

$$
H' = \begin{pmatrix}
H_{even} & 0 \\
0 & H_{odd}  \\
\end{pmatrix},
$$

where $H_{even}$ is the top-left block (even parity sector) and $H_{odd}$ is the bottom-right block (odd parity sector), each of size \( 2^{N_d-1} \times 2^{N_d-1} \).

#### Implementation

The algorithm is implemented in `./parity_sep.py`. See `/parity/README.md` to know how to use the function.

## Reference

[*] Cotler, Jordan S., Guy Gur-Ari, Masanori Hanada, Joseph Polchinski, Phil Saad, Stephen H. Shenker, Douglas Stanford, Alexandre Streicher, and Masaki Tezuka. "Black holes and random matrices." Journal of High Energy Physics 2017, no. 5 (2017): 1-54.
[arXiv preprint](https://arxiv.org/pdf/1611.04650)
