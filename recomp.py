from readcolors import colordict , cmap, ccolor
import numpy as np
import mkdset
import pagefilt
from shader import ShadedMetric
ds = mkdset.DataSet("ds")
ds.loaddset()
d = ds.d
X,Y = np.meshgrid(*map(np.arange, (ds.Nx,ds.Ny)))
X *= 2
# weights = 16 - np.add(X,Y)
# weights = np.ones((ds.Ny, ds.Nx))
weights = 3/((X+Y)+3)
def similarity(dcompa, dcompb):
    return np.sum(weights * (dcompa-dcompb)**2)

def argnearest(k : np.ndarray, dset : np.ndarray):
    dssize = ds.size
    k = np.array([k,])
    weights1 = np.array([weights,])
    return np.argmin(
            np.sum((k.repeat(dssize, axis=0) - dset)**2 * weights1.repeat(dssize, axis=0), axis = (1,2))
            )

sm = ShadedMetric(ds.dset_enc, res = np.array(pagefilt.res, dtype="int16"))


def argnearest1(k : np.ndarray, dset : np.ndarray):
    charid = sm.argnearest(k * weights, dset * weights[np.newaxis, :, :], metric = sm.shadesim_bounded)
    x = ds.dset_enc[charid]
    xchar = ds.dset_chars[charid].tobytes().decode("utf_16_le")
    cvec = sm.getbestshade_bound(x, k)
    return charid, xchar, cvec

def renderimg():
    cm = cmap(colordict)
     
    with open("img1.out", 'w') as fp:
         myimg = pagefilt.loadimg("pngs/me_grey.png", agg=np.min)
         for row in range(48):
             line = ""
             for col in range(99):
                 try:
                     dc = d.decomp(pagefilt.getsub(myimg, pagefilt.res, (col, row)), nx = ds.Nx, ny = ds.Ny)
                     charid, xchar, cvec = argnearest1(dc, ds.dset_enc)
                     line += ccolor(xchar, cvec, cm)
                 except ValueError:
                     break
             fp.writelines([line + "\n",])
     
