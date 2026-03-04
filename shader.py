import numpy as np

# beta dot x assumed to be x[0][0]
def l2(x : np.ndarray) -> np.float32:
    return truedot(x,x)

def truedot(a: np.ndarray,b:np.ndarray) -> np.float32:
    return np.sum(a*b)

def betadot(x : np.ndarray) -> np.float32:
    return x[0,0]

def l2_minusb(x : np.ndarray) -> np.float32:
    return (l2(x)-2*x[0,0]+1)

def ctheta0(x : np.ndarray) -> np.float32:
    return x[0,0]/l2(x)**0.5

def ctheta1(x : np.ndarray) -> np.float32:
    return (x[0,0]-1)/l2_minusb(x)**0.5

def perpdist_sq(x, k):
    return l2(k) - truedot(x,k)**2/l2(x)

def shadesim_bounded(x, k):
    ax1 = l2(k)
    ax = l2(x)
    b1 = k.flatten()[0]
    b = x.flatten()[0]
    c1 = (b1/ax1**0.5 >= b)
    c2 = (b1 - 1)/(ax1-2*b1+1) > (b-1)/(ax-2*b+1)
    if c1 and c2:
        raise NotImplementedError()
    elif c1 and not c2:
        raise NotImplementedError()
        return perpdist_sq(x,k)
    elif c2 and not c2:
        raise NotImplementedError()
        return perpdist_sq(x,k)

def shadesim_bounded_fast(x, k):
    s0 = np.signbit(ctheta0(x) - ctheta0(k))
    s1 = np.signbit(ctheta1(x) - ctheta1(k))
    raise NotImplementedError()
    return (s0 * perpdist_sq(x, k) +
            s1 * (l2_minusb(k) - (1-x[0,0]-k[0,0]+truedot(x,k))**2/l2_minusb(x))
        )

def argnearest(k : np.ndarray, dset : np.ndarray, metric = shadesim_bounded_fast):
    return np.nanargmin(np.apply_over_axes(metric, dset, (0,)))

class ShadedMetric:
    def __init__(self, ds, res, colors = 26):
        self.ds = ds
        self.beta = np.zeros(ds.shape[1:])
        self.mag = res[0]*res[1]*255
        self.getmatx()
        self.beta[0,0] = self.mag
        self.betanorm = np.zeros(ds.shape[1:])
        self.betanorm[0,0] = 1

    def l2_minusb(self, x : np.ndarray) -> np.float32:
        return (l2(x)-2*x[0,0]+self.mag**2)

    def perpdist_plane_sq(self, x, k):
        return perpdist_sq(x-x[0,0]*self.betanorm, k-k[0,0]*self.betanorm)

    def shadesim_bounded_fast(self, x, k):
        raise NotImplementedError()
        s0 = np.signbit(ctheta0(x) - ctheta0(k))
        # s1 = np.sign(ctheta1(x) - ctheta1(k))
        s1 = np.signbit(ctheta0(self.beta-x) - ctheta0(self.beta-k))
        return (s0 * perpdist_sq(x, k) +
                s1 * perpdist_sq(self.beta-x, self.beta-k) +
                self.perpdist_plane_sq(x, k)
            )

    def argnearest(self, k : np.ndarray, dset : np.ndarray, metric):
        def metric1(x):
            return metric(np.reshape(x, dset.shape[1:]), k)
        return np.nanargmin(np.apply_along_axis(metric1, axis=1, arr=dset.reshape((dset.shape[0], -1))))

    def getbestshade(self, x, k):
        b = k[0,0]
        # solve c**2 perpdist_sq(self.beta, x) = l2(k-k[0,0]*beta) - perpdist_plane_sq(x, k)
        side = truedot(x-x[0,0]*self.betanorm, k-k[0,0]*self.betanorm)
        c = np.sqrt(
                (l2(k-k[0,0]*self.betanorm) - self.perpdist_plane_sq(x,k))
                / l2(x-x[0,0]*self.betanorm)
                )*np.sign(side)
        # return (b,c)
        # back, fore
        b -= c*x[0,0]
        # return (b * (1/self.mag))*np.array([1,1]) + c*np.array([0,1])
        return self.to_cspace_matx @ np.array([b,c])

    def getmatx(self):
        self.to_cspace_matx = np.array(
                (np.array([1,1])*(1/self.mag), [0,1])
                ).T
        self.from_cs_matx = np.linalg.inv(self.to_cspace_matx)

    def getbestshade_bound(self, x, k):
        return np.maximum(np.minimum(self.getbestshade(x, k), np.ones(2)),np.zeros(2))

    def shadesim_bounded(self, x, k):
        b, c = self.from_cs_matx @ self.getbestshade_bound(x, k)
        diff = b*self.betanorm + c*x - k
        diff *= 1/self.mag
        return np.sum(diff**2)



