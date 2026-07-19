import os
import sys
from send2trash import send2trash

# Usage: python cleanup_same_size.py <folder_path>
def cleanup_same_size(folder_path):
    size_to_files = {}
    # Gather files by size
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        if os.path.isfile(file_path):
            size = os.path.getsize(file_path)
            size_to_files.setdefault(size, []).append(file_path)
    # For each size group, keep one and delete the rest
    for files in size_to_files.values():
        if len(files) > 1:
            # Keep the first, delete the rest
            for file_to_delete in files[1:]:
                try:
                    send2trash(file_to_delete)
                    print(f"Sent to trash: {file_to_delete}")
                except Exception as e:
                    print(f"Error sending {file_to_delete} to trash: {e}")
    



if __name__ == "__main__":

    # folder_path = "/Volumes/T7 Shield/T7-All/fayinterrifai"
    folder_path = "/Volumes/T7 Shield/T7-All/Saline - Silicone (master)/nivenb (IG) - media - silicone"
    # folder_path = "/Users/knight/Downloads/HORSEBOYZAIN - media"

    if not os.path.isdir(folder_path):
        print(f"Error: {folder_path} is not a valid directory.")
        sys.exit(1)
    
    cleanup_same_size(folder_path)
