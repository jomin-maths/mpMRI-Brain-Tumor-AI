import SimpleITK as sitk
from radiomics import featureextractor

def extract_radiomics(img_np, mask_np):
    img = sitk.GetImageFromArray(img_np.astype("float32"))
    msk = sitk.GetImageFromArray(mask_np.astype("uint8"))

    extractor = featureextractor.RadiomicsFeatureExtractor()
    feats = extractor.execute(img, msk)

    return {k: float(v) for k,v in feats.items() if isinstance(v,(int,float))}

