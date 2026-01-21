import nibabel as nib
from preprocessing.normalization import zscore
from segmentation.subregions import get_subregions
from features.enhancement import enhancement_ratio
from features.radiomics import extract_radiomics
from features.adc import adc_features
from features.cbv import cbv_features

def load(path):
    return nib.load(path).get_fdata()

def run_single(pid):
    t1  = load(f"data/raw/T1/{pid}_t1.nii.gz")
    t1c = load(f"data/raw/T1c/{pid}_t1ce.nii.gz")
    seg = load(f"data/segmentations/{pid}_seg.nii.gz")

    t1n  = zscore(t1)
    t1cn = zscore(t1c)

    ET,_,_ = get_subregions(seg)

    feats = {}
    feats["enhancement"] = enhancement_ratio(t1cn, t1n, ET)
    feats.update(extract_radiomics(t1cn, ET))

    try:
        adc = load(f"data/raw/ADC/{pid}_adc.nii.gz")
        feats.update(adc_features(adc, ET))
    except:
        pass

    try:
        cbv = load(f"data/raw/CBV/{pid}_cbv.nii.gz")
        feats.update(cbv_features(cbv, ET))
    except:
        pass

    feats["patient_id"] = pid
    return feats

