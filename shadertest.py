import numpy as np
import matplotlib.pyplot as plt
from shader import ShadedMetric
import mkdset
ds = mkdset.DataSet("ds")
ds.loaddset()
sm = ShadedMetric(ds.dset_enc, res = (8,16))
a = sm.argnearest(ds.dset_enc[1234], ds.dset_enc, sm.shadesim_bounded)
de = ds.dset_enc
