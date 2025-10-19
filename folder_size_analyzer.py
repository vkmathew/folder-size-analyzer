import os

def get_folder_size(path):
    total = 0
    for root, _, files in os.walk(path):
        for f in files:
            try:
                total += os.path.getsize(os.path.join(root, f))
            except FileNotFoundError:
                pass
    return total / (1024 * 1024)  # size in MB

base_path = input("Enter directory path: ").strip() or "."
for item in os.listdir(base_path):
    full_path = os.path.join(base_path, item)
    if os.path.isdir(full_path):
        size_mb = get_folder_size(full_path)
        print(f"{item:30} {size_mb:10.2f} MB")
