# Majorana fermions and their implementation

The matrices that represent the Majorana fermions are derived as Tensor Products of the Pauli gates.

---

## Jordan-Wigner Transformation

### Pauli gates and the identity matrix

The Pauli gates $\sigma_x, \sigma_y, \sigma_z$ and the Identity matrix $I$ is defined as:

$$
\sigma_{x} =
\begin{bmatrix}
0 & 1 \\
1 & 0
\end{bmatrix},
\sigma_y =
\begin{bmatrix}
0 & -i \\
i & 0
\end{bmatrix},
\sigma_z =
\begin{bmatrix}
1 & 0 \\
0 & -1
\end{bmatrix},
I_2 =
\begin{bmatrix}
1 & 0 \\
0 & 1
\end{bmatrix}
$$

### Introduction to the Jordan-Wigner transformation

Majorana fermions are fermions that anti-commute with each other. To simulate $N$ Majorana fermions, we need to create $N$ Operators that anti-commute with each other. The Jordan-Wigner transformation is a technique that enables us to do this. [1]

For the odd indices ($i = 2k - 1$):

$$
\chi_{2k-1} = \left( \bigotimes_{j=1}^{k-1} Z \right) \otimes X \otimes \left( \bigotimes_{j=k+1}^{N/2} I \right)
$$

For the even indices ($i = 2k$):

$$
\chi_{2k} = \left( \bigotimes_{j=1}^{k-1} Z \right) \otimes Y \otimes \left( \bigotimes_{j=k+1}^{N/2} I \right)
$$

Here, we are combining smaller 2x2 matrices into larger matrices using the **Kronecker Tensor Product**, implemented by `np.kron` in `numpy`.

---

## References

[1] Jordan, P., Wigner, E. _Über das Paulische Äquivalenzverbot_. Z. Physik 47, 631–651 (1928). [https://doi.org/10.1007/BF01331938](https://doi.org/10.1007/BF01331938)
