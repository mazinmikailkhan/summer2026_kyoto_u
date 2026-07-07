# Gap ratio distribution

## Understanding what gap ratio is

The following algorithm is taken from the paper referenced below [*]

Suppose we have a sorted array of eigenvalues. For each neighbouring eigenvalues $E_n$, $E_{n+1}$, $E_{n+2}$, we can calculate the space between them: $s_n = E_{n+1} - E_n$ and $s_{n+1} = E_{n+2} - E_{n+1}$. Then, we can calculate the gap ratio $r = \frac{min(s_n, s_{n+1})}{max(s_n, s_{n+1})}$.

## Plotting the gap ratio distribution

For the even and odd eigenvalues, we compute all values of $r$ and plot the two distributions accordingly. The gap ratio distribution is a probability distribution that is essentially the histogram plotted from all the calculated gap ratios.

## Algorithm

Input two arrays that contain the eigenvalues of the even and odd parity sector. For each neighbouring eigenvalue, calculate the space between two consecutive eigenvalues and then the gap ratio $r$ based on the above-mentioned formulas. Use all the values of $r$ to calculate the two histograms.

## Implementation

The code is implemented in `./GR_dist.py`.

## Reference

[*] Cotler, Jordan S., Guy Gur-Ari, Masanori Hanada, Joseph Polchinski, Phil Saad, Stephen H. Shenker, Douglas Stanford, Alexandre Streicher, and Masaki Tezuka. _Black holes and random matrices._ Journal of High Energy Physics 2017, no. 5 (2017): 1-54.
[arXiv preprint](https://arxiv.org/pdf/1611.04650)
