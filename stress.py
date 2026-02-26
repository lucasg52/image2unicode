from typing import List, Any
import numpy as np
import time

np.repeat
np.stack
np.vstack
np.repeat
dssize : int = 2**14
keysize : int = 1000
ndim = 8

neighbors = np.memmap("1GiB_rand.bin", mode = "r", shape = (dssize, ndim), dtype = "i1")
keys : np.ndarray = np.memmap("1GiB_rand.bin", offset= dssize * ndim, shape = (keysize, ndim), dtype = "i1")
tstart = time.perf_counter_ns()
minis : List[Any] = []
for i in range(len(keys)):
    k : np.ndarray = keys[i]
    k = k.reshape((1,ndim))
    minis.append(
            np.argmin(
                np.sum((k.repeat(dssize, axis=0) - neighbors).astype("i2")**2, axis=1)
                )
            )
tend = time.perf_counter_ns()
