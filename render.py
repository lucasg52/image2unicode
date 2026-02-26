# render ah terminal thingy and screen shot it.
# This is the file u shoulkd be customizing to fit your desktop environment needs.
from typing import List
import warnings
import os
import subprocess
import time

def renderfile(
        textfn: str, imgfn : str, chexists = False,
        termcmd : List[str] = ["xfce4-terminal", "--disable-server", "--fullscreen"],
        termsubcmdarg : str = "--command={}",
        pagercmd : List[str] = ["less"],
        screenshotcmd : List[str] = ["xfce4-screenshooter", "-f", "--save"]
        ):
    """render a text file to a terminal and screen shot it into imgfn."""
    if chexists and imgfn in os.listdir():
        warnings.warn(f"image file {imgfn} already exists. aborting lol")
        return
    pagercmd_full = pagercmd + [textfn]
    termcmd_full = termcmd + [termsubcmdarg.format(" ".join(pagercmd_full))]
    screenshotcmd_full = screenshotcmd + [imgfn]
    if 'y' not in input(termcmd_full):
        exit()
    proc = subprocess.Popen(termcmd_full)
    time.sleep(0.5)
    subprocess.run(screenshotcmd_full, timeout=0.2)
    proc.kill()
