import os, shutil

files = os.listdir(".")
files.remove(os.path.basename(__file__))

for f in files:
    if "." in f:
        ext = f.split(".")[-1]
        if not os.path.exists(ext):
            os.mkdir(ext)
        if os.path.exists(f"{ext}/{f}"):
            print(f"Skipping {f}: already exists in {ext}")
            continue
        shutil.move(f, ext)
