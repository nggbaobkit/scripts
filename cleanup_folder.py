downloads = "/Users/knight/Downloads"
import os
import shutil
from send2trash import send2trash




def cleanup_double(downloads):
    # Define video and image extensions
    video_exts = {'.mp4', '.mov', '.avi', '.mkv', '.webm'}
    image_exts = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'}

    for folder in os.listdir(downloads):
        folder_path = os.path.join(downloads, folder)
        if os.path.isdir(folder_path):
            files = [f for f in os.listdir(folder_path) if not f.startswith('.')]
            if len(files) == 2:
                # Map base filename to extensions
                name_map = {}
                for f in files:
                    base, ext = os.path.splitext(f)
                    if base not in name_map:
                        name_map[base] = []
                    name_map[base].append(ext.lower())
                for base, exts in name_map.items():
                    if len(exts) == 2:
                        has_video = any(e in video_exts for e in exts)
                        has_image = any(e in image_exts for e in exts)
                        if has_video and has_image:
                            # Find video and image files
                            video_file = None
                            image_file = None
                            for e in exts:
                                if e in video_exts:
                                    video_file = base + e
                                elif e in image_exts:
                                    image_file = base + e
                            # Move video to downloads root
                            if video_file:
                                src_video = os.path.join(folder_path, video_file)
                                dst_video = os.path.join(downloads, video_file)
                                shutil.move(src_video, dst_video)
                            # Delete image file
                            if image_file:
                                send2trash(os.path.join(folder_path, image_file))
                            # Delete folder
                            send2trash(folder_path)
                            print(f"Cleaned up folder {folder}.")


def cleanup_single(downloads):
    for folder in os.listdir(downloads):
        folder_path = os.path.join(downloads, folder)
        if os.path.isdir(folder_path):
            files = [f for f in os.listdir(folder_path) if not f.startswith('.')]
            if len(files) < 10:
                print(folder, files)  # Debugging line
            if len(files) == 1:
                file_name = files[0]
                src_file = os.path.join(folder_path, file_name)
                dst_file = os.path.join(downloads, file_name)
                shutil.move(src_file, dst_file)
                send2trash(folder_path)
                print(f"Cleaned up folder {folder}.")


def cleanup_multiple(downloads):
    for folder in os.listdir(downloads):
        folder_path = os.path.join(downloads, folder)
        if os.path.isdir(folder_path):
            files = [f for f in os.listdir(folder_path) if not f.startswith('.')]
            # Only apply logic if all files are related to the folder name
            if files and all(f.startswith(folder) for f in files):
                if len(files) > 1:
                    # Find the largest related file by size
                    largest_file = None
                    largest_size = -1
                    for f in files:
                        file_path = os.path.join(folder_path, f)
                        size = os.path.getsize(file_path)
                        if size > largest_size:
                            largest_size = size
                            largest_file = f
                    # Move the largest file to downloads root
                    if largest_file:
                        src_file = os.path.join(folder_path, largest_file)
                        dst_file = os.path.join(downloads, largest_file)
                        shutil.move(src_file, dst_file)
                        print(f"Moved {largest_file} from {folder} to Downloads.", end=' ')
                    # Delete all other files
                    for f in files:
                        if f != largest_file:
                            send2trash(os.path.join(folder_path, f))
                    # Delete folder
                    send2trash(folder_path)
                    print(f"Cleaned up folder {folder}.")


def cleanup_empty(downloads):
    for folder in os.listdir(downloads):
        folder_path = os.path.join(downloads, folder)
        if os.path.isdir(folder_path):
            files = [f for f in os.listdir(folder_path) if not f.startswith('.')]
            if len(files) == 0:
                send2trash(folder_path)
                print(f"Removed empty folder {folder}.")


if __name__ == "__main__":
    cleanup_double(downloads)
    # cleanup_single(downloads)
    # cleanup_multiple(downloads)
    # cleanup_empty(downloads)
