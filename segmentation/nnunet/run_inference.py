import subprocess

def run_nnunet(input_dir, output_dir):
    subprocess.run([
        "nnUNetv2_predict",
        "-i", input_dir,
        "-o", output_dir,
        "-d", "Dataset001_BraTS",
        "-c", "3d_fullres"
    ], check=True)

