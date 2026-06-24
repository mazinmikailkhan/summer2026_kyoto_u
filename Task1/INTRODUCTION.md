# Generating code for binary-coupling sparse SYK model

**This implementation is based on the research paper referenced below [1]**

We implement the **Binary-coupling sparse SYK (Sachdev-Ye-Kitaev) model** as described by the paper.

---

## Introduction

In the binary-coupling sparse SYK model, we have $N$ number of Majorana fermions. Each fermion is represented by a matrix $\chi_i$ where $1 < i < N$. Typically, $N$ will be very large. The simulation considers groups of 4 fermions that interact together such that many combinations of 4 fermions are simulated.

## Calculating a matrix $M_i$ for each combination of four fermions

Consider four selected fermions represented by matrices $\chi_a, \chi_b, \chi_c, \chi_d,$ such that $a \neq b \neq c \neq d$. Compute the following matrix:

$$
M_i = J_{abcd}\chi_a\chi_b\chi_c\chi_d
$$

In the computation, $J_{abcd}$ is $+1$ with a probability of $\frac{p}{2}$, $-1$ with probability $\frac{p}{2}$, and $0$ with probability $(1-p)$. As a result, when $J_{abcd} = 0$, avoid computing the matrix products in `python`.
The value of $p$ is adjusted or set according to experimental or simulation needs.

## Computing hamiltonian that represents the entire system

After running the above-mentioned procedures for all combinations of fermions, we compute the value of $H$:

$$
H = C_{N,p}\sum_{i=1}^{N_{TOTAL}} M_i
$$

Here, $N_{TOTAL} = \binom{N}{4}$ and $C_{N,p}$ is a constant needed to adjust the matrix.

$C_{N,p} = \frac{1}{\sqrt{K_{cpl}}}$ and $K_{cpl} = pN_{TOTAL}$

## Diagonalization

We diagonalize the computed Hamiltonian $H$ to get the eigenvalues such that

$$
Hv = \lambda v
$$

---

## Reference

[1] Masaki Tezuka, Onur Oktay, Enrico Rinaldi, Masanori Hanada, and Franco Nori,
_Binary-coupling sparse Sachdev-Ye-Kitaev model: An improved model of quantum chaos and holography_,
Phys. Rev. B 107, L081103 (2023年2月6日).
[arXiv preprint](https://doi.org/10.48550/arXiv.2208.12098)
