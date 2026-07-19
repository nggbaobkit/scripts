import os

def get_folder_size(folder):
    """Calculate the total size of the given folder, excluding subfolders."""
    total_size = 0
    for item in os.listdir(folder):
        item_path = os.path.join(folder, item)
        if os.path.isfile(item_path):  # Only include files, not subfolders
            total_size += os.path.getsize(item_path)
    return total_size

def get_top_largest_folders(directory, top_n=10):
    """Get the top N largest folders in the specified directory."""
    folder_sizes = {}

    # Traverse the directory and calculate folder sizes
    for item in os.listdir(directory):
        item_path = os.path.join(directory, item)
        if os.path.isdir(item_path):  # Check if it is a directory
            folder_size = get_folder_size(item_path)
            folder_sizes[item_path] = folder_size

    # Sort the folders by size in descending order
    sorted_folders = sorted(folder_sizes.items(), key=lambda x: x[1], reverse=True)

    return sorted_folders[:top_n]

def main():
    top_folders = get_top_largest_folders("/Volumes/T7 Shield/T7-All")

    print("\nTop 10 Largest Folders:")
    for folder, size in top_folders:
        print(f"{folder}: {size / (1024 ** 3):.2f} GB")  # Convert size to GB

if __name__ == "__main__":
    main()
