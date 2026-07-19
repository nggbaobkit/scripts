import os

def traverse_folders(base_path):
    folder_names = []

    for dirpath, dirnames, filenames in os.walk(base_path):
        # Create a relative path from the base path
        relative_path = os.path.relpath(dirpath, base_path)
        # If the folder is not the base path itself, add it to the list
        if relative_path != '.':
            folder_names.append(relative_path)

    # Sort folder names alphabetically
    folder_names.sort()
    return folder_names

def export_to_file(folder_names, output_file):
    with open(output_file, 'w') as f:
        for name in folder_names:
            f.write(name + '\n')

if __name__ == "__main__":
    base_directory = "/Volumes/T7 Shield/T7-All"
    output_file_path = "folderNames.txt"

    folder_names = traverse_folders(base_directory)
    export_to_file(folder_names, output_file_path)

    print(f"Folder names exported to {output_file_path}")
