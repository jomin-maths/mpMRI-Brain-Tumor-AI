import numpy as np
from scipy.stats import entropy

def adc_features(adc, mask):
    roi = adc[mask]
    hist,_ = np.histogram(roi, bins=50)
    return {
        "adc_mean": roi.mean(),
        "adc_p10": np.percentile(roi,10),
        "adc_p90": np.percentile(roi,90),
        "adc_entropy": entropy(hist)
    }

