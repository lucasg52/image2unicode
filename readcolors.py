import numpy as np
from ansicolor import  ansicolor
from typing import Dict
infile = "colors2.txt"

colordict : Dict[int, int] = {}
for line in open(infile):
    try:
        num, code = map(str.strip, (line.split("#")))
    except ValueError:
        print("?")
    colordict[bytes.fromhex(code)[0]] = int(num)

def cmap(colordict):
    cmap_l = list(colordict.items())
    cmap_l.sort()
    cmap_a = np.array(cmap_l).T
    return lambda a: cmap_a[1][np.argmin(np.abs(cmap_a[0]/255 - a))]

def ccolor(text : str, cvec : np.ndarray, cmap):
    return ansicolor(cmap(cvec[0]), cmap(cvec[1]), text)
