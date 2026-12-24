import numpy as np, OpenEXR
def le(f):
    """EXR em float32 RGBA (cor já multiplicada pela transparência)"""
    c = OpenEXR.File(f).channels(); k = list(c)
    if len(k) == 1: return np.asarray(c[k[0]].pixels, np.float32)
    return np.stack([np.asarray(c[n].pixels, np.float32) for n in "RGBA"], -1)
