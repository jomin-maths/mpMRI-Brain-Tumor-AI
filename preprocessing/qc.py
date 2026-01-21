import numpy as np

def qc_volume(vol):
    if np.isnan(vol).mean() > 0.01:
        return False
    if vol.std() < 1:
        return False
    return True

