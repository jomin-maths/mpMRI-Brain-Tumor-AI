import os
import shutil

def prepare_case(pid, src_root, dst_root):
    os.makedirs(dst_root, exist_ok=True)

    modalities = {
        "0000": "T1",
        "0001": "T1c",
        "0002": "T2",
        "0003": "FLAIR"
    }

    for suffix, mod in modalities.items():
        src = f"{src_root}/{mod}/{pid}_{mod.lower()}.nii.gz"
        dst = f"{dst_root}/{pid}_{suffix}.nii.gz"
        shutil.copy(src, dst)

