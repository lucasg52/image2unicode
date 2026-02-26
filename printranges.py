# from typing import List
import numpy as np
import unicodedata as ucd

class PrintFilter:
    def __init__(self, eaw : None | str = None, combining : bool  = False):
        self.eaw = eaw
        self.combining = combining
    def fprint(self, s):
        out = ""
        for ch in s:
            if bool(ucd.combining(ch) != 0) == self.combining:
                out += ch
            else:
                out += " "
        print(out)

def printrange_pair( pair: str, filt : PrintFilter, spaced : bool = True) -> None:
    b : bytes = pair.encode("utf_16_le")
    a = np.frombuffer(b, dtype = "<u2")
    printrange(a[0], a[1], filt, spaced)

def printrange(start : int, stop : int, filt : PrintFilter, spaced : bool = True) -> None:
    if filt.eaw is None:
        r : np.ndarray = np.arange(start, stop + 1, dtype = "<u2")
        b:bytes = r.tobytes()
        if spaced:
            filt.fprint(" ".join(list(b.decode("utf_16_le"))))
        else:
            filt.fprint(b.decode("utf_16_le"))

pairs1 = "!~¡ÿĀſƀɏɐʯͰϿЀӿԀԯԱևאתװ״؀۹܀ݏݐݿ߀ߺऄॿਅੴઅ૱ଅ୷அ"

# it = iter(pairs1)
# for c1 in it:
#     printrange_pair(c1 + next(it), filt = PrintFilter())

pairs2 = "!~ ¡ÿ Āſ ƀɏ ɐʯ ͰϿ Ѐӿ Ԁԯ Ա֏ ऄॿ ਅੴ  ઁૹ"
pairs3= "ಅೲ അൿ අ෴ ก๛ ກໟ ༀ࿘ က႟ Ⴀჼ ᄀᇿ ሀ፼ ᎀ᎙ ᎠᏴ ᐀ᙿ ᚁ᚜ ᚠᛰ ᜠ᜶ ក៹ ᢰᣵ ᥐᥴ ᧠᧿ ᨀ᨟ ᲀᲈ ᴀᴫ ᵫᵿ ᶀᶚ ‐⁞ ⁰ₜ ₠₿ ℀⅏ ⅐↉ ←⇿ ∀⋿ ⌀⏺ ␀␦ ⑀⑊ ①⓿ ─╿ ▀▟ ■◿ ☀⛽ ✁➿ ⟀⟯ ⟰⟿ ⠁⣿ ⤀⥿ ⬀⬿ ⸀⹒ 、〿"
pairs4= "ꓐ꓿ ꔀꘫ Ꙁꚛ ꜠ꟾ ꩠꩿ ꬁꬮ ꬰꭨ ｡￮ ﬀﬗ ﹐﹫ ꧠꧾ"

for p in pairs2.split(" "):
    if len(p) == 2:
        printrange_pair(p, filt = PrintFilter(), spaced=False)
for p in pairs3.split(" "):
    if len(p) == 2:
        printrange_pair(p, filt = PrintFilter(), spaced=False)
for p in pairs4.split(" "):
    if len(p) == 2:
        printrange_pair(p, filt = PrintFilter(), spaced=False)
