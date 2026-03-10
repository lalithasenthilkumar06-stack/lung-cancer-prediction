import kagglehub

# Dataset download panra direct command
print("Downloading LIDC-IDRI dataset... please wait.")
path = kagglehub.dataset_download("zhangweiled/lidcidri")

# Download aana file enga irukku nu path-ah print pannum
print("Path to dataset files:", path)