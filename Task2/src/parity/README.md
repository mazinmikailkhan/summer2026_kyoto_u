# Using the parity module

- To import the module in a script outside the `/parity` folder, add the following code on top of the code block:
  `import parity.parity_sep as parsep`
- The function `separate_parity_sectors` takes as input the Hamiltonian $H$ with unsorted basis and the number of majorana fermions $N$. It returns a tuple with $H^{\prime}$, $H_{even}$ and $H_{odd}$ that must be unpacked. To do so, use the function like the following command in `python`:
  `H_prime, H_even, H_odd = parsep.separate_parity_sectors(H,N)`
