import numpy as np
import pagefilt

class DataSet():
    def __init__(
            self,
            fn,
            imgfn = "cmap.png",
            txtfn = "cmaptest.txt",
            maxsize = 5000,
            Ny = 10,
            Nx = 8
        ):
        self.fn = fn
        self.img = pagefilt.crop(pagefilt.loadimg(imgfn))
        self.d = pagefilt.DCT(*map(int, pagefilt.res))

        self.weights = np.add(*np.meshgrid(*map(np.arange, (Nx,Ny))))
        self.dset_chars = np.zeros(maxsize, dtype = "<u2")
        self.dset_enc = np.zeros((maxsize, Ny, Nx),dtype = "float32")
        self.size = 0
        self.imgfn = imgfn
        self.txtfn = txtfn
        self.maxsize = maxsize
        self.Ny = Ny
        self.Nx = Nx

    def add(self, c, cnum, lnum):
        self.dset_chars[self.size] = np.frombuffer(bytes(c, "utf_16_le")[:2], dtype = "<u2")
        self.dset_enc[self.size] = self.d.decomp(
                pagefilt.getsub(self.img, pagefilt.res, (cnum,lnum)),
                nx = self.Nx, ny = self.Ny) 
        self.size += 1
        
    def mkdset(self): 
        if 'y' not in input("mkdset: are u sure? this can take a while"):
            return
        with open(self.txtfn) as fp:
            for lnum, line in enumerate(fp):
                for cnum, c in enumerate(line):
                    if not c.isspace():
                        self.add(c, cnum, lnum)

    def savdset(self):
        np.savez(self.fn, self.dset_chars[:self.size], self.dset_enc[:self.size])

    def loaddset(self):
        load =  np.load(self.fn + ".npz")
        self.dset_chars = load["arr_0"]
        self.dset_enc = load["arr_1"]
        self.size = len(self.dset_enc)


