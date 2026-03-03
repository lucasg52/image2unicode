from typing import Dict
infile = "colors2.txt"

colordict : Dict[int, int] = {}
for line in open(infile):
    try:
        num, code = map(str.strip, (line.split("#")))
    except ValueError:
        print("?")
    colordict[bytes.fromhex(code)[0]] = int(num)
