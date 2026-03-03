import numpy as np
import mkdset
import pagefilt
ds = mkdset.DataSet("myds.npy")
ds.loaddset()
d = ds.d

weights = 16 - np.add(*np.meshgrid(*map(np.arange, (ds.Nx,ds.Ny))))
# weights = np.ones((ds.Ny, ds.Nx))

def similarity(dcompa, dcompb):
    return np.sum(weights * (dcompa-dcompb)**2)

def argnearest(k : np.ndarray, dset : np.ndarray):
    dssize = ds.size
    k = np.array([k,])
    weights1 = np.array([weights,])
    return np.argmin(
            np.sum((k.repeat(dssize, axis=0) - dset)**2 * weights1.repeat(dssize, axis=0), axis = (1,2))
            )
# 
# with open("img.out", 'w') as fp:
#     myimg = pagefilt.loadimg("Untitled.png")
#     for row in range(48):
#         line = ""
#         for col in range(99):
#             try:
#                 dc = d.decomp(pagefilt.getsub(myimg, pagefilt.res, (col, row)), nx = ds.Nx, ny = ds.Ny)
#                 line += ds.dset_chars[argnearest(dc, ds.dset_enc)].tobytes().decode("utf_16_le")
#             except ValueError:
#                 break
#         fp.writelines([line + "\n",])
# 
