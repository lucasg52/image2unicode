import numpy as np
import scipy as sp
from scipy import ndimage
import imageio

def findbordercol(textfn : str):
    with open(textfn) as fp:
        line = fp.readline()
        return len(line) -1


def findborderrow(textfn : str, mark : str = "██") -> int:
    with open(textfn) as fp:
        for i, line in enumerate(fp.readlines()):
            if line[:len(mark)] == mark: 
                return i
    raise ValueError("unable to find row mark")

def pagefilt(imgfn : str, agg = np.average):
    image1 = np.apply_over_axes(agg, imageio.imread(imgfn), (0,1))
    diffx = np.diff(image1, axis=1, dtype = "int32")
    diffy = np.diff(image1, axis=0, dtype = "int32")
    return diffx, diffy

class PageFilt:
    def __init__(self, *args):
        pass

