#The following code can be used to test the validity of /mahorana_fermions/construct_mahoranas.py

import numpy as np
import scipy.linalg as la
import itertools
import random
import construct_majoranas

chis = construct_majoranas.construct_majoranas(6)
for i in range(len(chis)):
    print(chis[i])
