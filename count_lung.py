import os

# Terminal path-ah current folder-ah vachukkom
dataset_path = '.' 

def deep_check_folders(path):
    print(f"{'Folder Name':<40} | {'Image Count':<12}")
    print("-" * 55)
    
    total_images = 0
    # os.walk use panna ulla irukira ella folders-ahyum scan pannum
    for root, dirs, files in os.walk(path):
        # Images mattum filter pannuvom
        images = [f for f in files if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
        
        if len(images) > 0:
            # Folder name-ah azhaga kaata
            folder_name = os.path.basename(root)
            if not folder_name:
                folder_name = root
                
            print(f"{folder_name:<40} | {len(images):<12}")
            total_images += len(images)

    print("-" * 55)
    print(f"{'TOTAL IMAGES FOUND':<40} | {total_images:<12}")

if __name__ == "__main__":
    deep_check_folders(dataset_path)