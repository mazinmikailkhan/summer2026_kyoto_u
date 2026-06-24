# The following code can be used to test /build_binary_sparse_syk.py

import build_binary_sparse_syk
import math
p = 0.291309
N = 6

N_TOTAL = math.comb(N, 4)
Kcpl = p * N_TOTAL
Kcpl = int(Kcpl)

H = build_binary_sparse_syk.build_binary_sparse_syk(N, Kcpl)
print(H)

