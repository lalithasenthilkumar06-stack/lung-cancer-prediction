import os
import shutil

# Paths
base_path = r'C:\Users\lalit\OneDrive\Desktop\lung cancer\dataset'
sets = ['train', 'val']

for s in sets:
    # Create required folders
    os.makedirs(os.path.join(base_path, s, 'images'), exist_ok=True)
    os.makedirs(os.path.join(base_path, s, 'labels'), exist_ok=True)
    
    current_set_path = os.path.join(base_path, s)
    for folder in os.listdir(current_set_path):
        if folder in ['images', 'labels']: continue
        
        folder_path = os.path.join(current_set_path, folder)
        if os.path.isdir(folder_path):
            for file in os.listdir(folder_path):
                # Move images to 'images' folder
                if file.endswith(('.jpg', '.png', '.jpeg')):
                    shutil.move(os.path.join(folder_path, file), os.path.join(base_path, s, 'images', file))