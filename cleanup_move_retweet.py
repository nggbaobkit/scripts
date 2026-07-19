import os
import shutil
import sys


def move_retweet_files(folder_path):
    if not os.path.isdir(folder_path):
        print(f"Provided path '{folder_path}' is not a directory.")
        return

    retweet_folder = os.path.join(folder_path, "retweet")
    os.makedirs(retweet_folder, exist_ok=True)

    folder_name = os.path.basename(os.path.normpath(folder_path))

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        if os.path.isfile(file_path):
            if folder_name not in filename:
                dest_path = os.path.join(retweet_folder, filename)
                shutil.move(file_path, dest_path)
                print(f"Moved: {filename} -> retweet/")

if __name__ == "__main__":
    # folder_path = "/Volumes/T7 Shield/T7-All/Scat (master)/DAVID7542991588"
    folder_path = "/Volumes/T7 Shield/T7-All/Shy muscle bot - master/malang9128"
    # folder_path = "/Users/knight/Downloads/Wang930618"
    
    if not os.path.isdir(folder_path):
        print(f"Error: {folder_path} is not a valid directory.")
        sys.exit(1)

    move_retweet_files(folder_path)
