from typing import Tuple
import numpy as np
import scipy as sp
from scipy import ndimage
import imageio

corner = (1,30)
res = (8, 16.958333333)

def crop(img: np.ndarray):
    return img[corner[1]:,corner[0]:]

# unused
def findbordercol(textfn : str):
    with open(textfn) as fp:
        line = fp.readline()
        return len(line) -1


# unused
def findborderrow(textfn : str, mark : str = "██") -> int:
    with open(textfn) as fp:
        for i, line in enumerate(fp.readlines()):
            if line[:len(mark)] == mark: 
                return i
    raise ValueError("unable to find row mark")

def loadimg(imgfn : str, agg = np.average):
    image1 : np.ndarray = np.apply_over_axes(agg, imageio.imread(imgfn), (2,))[:,:,0].astype("int32")
    return image1

# unused
def getimgedges(image1):
    diffx = np.diff(image1, axis=1)
    diffy = np.diff(image1, axis=0)
    return diffx, diffy

class DCT:
    def __init__(self, Nx, Ny):
        self.Nx = Nx
        self.Ny = Ny
        self.grid = np.meshgrid(np.arange(self.Nx), np.arange(self.Ny))
        self.gridx, self.gridy = np.meshgrid(np.arange(self.Nx), np.arange(self.Ny))
        self.gendct_comp = self.dct_comp(self.grid, (self.gridx, self.gridy))
        self.gendct = self.dct(self.grid, self.gridx, self.gridy)

    def dct_comp(self,grid, x):
        def gendct(u,v):
            return (
                    np.cos((2*x[0]+1)*u*np.pi/(self.Nx*2)) * 
                    np.cos((2*x[1]+1)*v*np.pi/(self.Ny*2))
                    )
        return gendct

    def dct(self,grid, u,v):
        def gendct(x):
            return (
                    np.cos((2*x[0]+1)*u*np.pi/(self.Nx*2)) * 
                    np.cos((2*x[1]+1)*v*np.pi/(self.Ny*2))
                    )
        return gendct

    def decomp(self, img, nx = None, ny = None):
        if nx is None:
            nx = self.Nx
        if ny is None:
            ny = self.Ny
        ret : np.ndarray = np.zeros((ny, nx), dtype = "float32")
        for iy in range(ny):
            for ix in range(nx):
                component: np.ndarray = self.gendct_comp(ix,iy)
                # component.resize(img.shape)
                ret[iy][ix] += np.sum(np.multiply(component, img))
        return ret

    def recomp(self, comp):
        ny, nx = comp.shape
        ret = sum(
                self.gendct_comp(ix,iy) * comp[iy, ix]
                for ix in range(nx) for iy in range(ny)
                )
        return ret

def dctshit(subimg: np.ndarray, norm = False):
    if norm is True:
        raise NotImplementedError()
    dct = None

def getsub(gsimage : np.ndarray, cellres : Tuple[float, float], idx : Tuple[int, int]):
    rx, ry = cellres
    ix, iy = idx
    return gsimage[
            int(iy * ry) : int(iy * ry)+int(ry),
            int(ix * rx) : int(ix * rx)+int(rx)]

class PageFilt:
    def __init__(self, *args):
        pass

