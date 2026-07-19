import os

def search_files(folder, search_string):
    # print(folder)
    matches = []

    # Iterate through all items in the folder
    for root, dirs, files in os.walk(folder):
        for file in files:
            if file.startswith('._'):
                continue

            # Check if the file name contains the search string
            if search_string.lower() in file.lower():
                matches.append(os.path.join(folder, root, file))

        for directory in dirs:
            # Check if the directory name contains the search string
            if search_string.lower() in directory.lower():
                matches.append(os.path.join(folder, root, directory))

    return matches

if __name__ == "__main__":

    # Example usage
    t7 = "/Volumes/T7 Shield/T7-All"
    downloads = "/Users/knight/Downloads"
    mac = "/Users/knight/Downloads"
    mac_local = "/Users/knight/Mac"

    search_string = "Archer Croft"

    # Check if the folder path exists
    # if not os.path.exists(t7):
    #     raise FileNotFoundError(f"The folder '{t7}' does not exist.")
    results = (search_files(t7, search_string) if os.path.exists(t7) else []) + search_files(downloads, search_string) + search_files(mac, search_string) + search_files(mac_local, search_string)
 
    if results:
        print()
        for item in results:
            # print(item)
            print(item.split('/')[3:])
            print()
    else:
        print("No matches found.")
