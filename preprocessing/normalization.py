import numpy as np

def zscore(volume, mask=None):
    if mask is not None:
        v = volume[mask > 0]
    else:
        v = volume.flatten()
    return (volume - v.mean()) / (v.std() + 1e-8)

