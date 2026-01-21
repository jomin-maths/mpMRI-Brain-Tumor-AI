import os
import pandas as pd
from pipeline.run_single import run_single

pids = [f.replace("_t1.nii.gz","") for f in os.listdir("data/raw/T1")]
rows = []

for pid in pids:
    try:
        rows.append(run_single(pid))
        print(f"Processed {pid}")
    except Exception as e:
        print(f"Failed {pid}: {e}")

pd.DataFrame(rows).to_csv("features_all.csv", index=False)

