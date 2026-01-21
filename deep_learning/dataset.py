import torch
import nibabel as nib
import numpy as np
from torch.utils.data import Dataset

class BrainMRIDataset(Dataset):
    def __init__(self, csv, root):
        self.df = csv
        self.root = root

    def __len__(self):
        return len(self.df)

    def __getitem__(self, idx):
        row = self.df.iloc[idx]
        pid = row.patient_id

        vols = []
        for mod in ["T1", "T1c", "T2", "FLAIR"]:
            v = nib.load(f"{self.root}/{mod}/{pid}_{mod.lower()}.nii.gz").get_fdata()
            v = (v - v.mean()) / (v.std() + 1e-8)
            vols.append(v)

        x = np.stack(vols)
        y = row.grade

        return torch.tensor(x).float(), torch.tensor(y).long()

