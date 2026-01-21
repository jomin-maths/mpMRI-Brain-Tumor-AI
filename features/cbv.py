import numpy as np

def cbv_features(cbv, mask):
    roi = cbv[mask]
    return {
        "cbv_mean": roi.mean(),
        "cbv_hotspot": np.percentile(roi,98)
    }

