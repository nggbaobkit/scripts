import os
from cleanup_folder import cleanup_empty
from find import search_files
import shutil
import sys
from send2trash import send2trash
from database import UserDatabase
from user_list import SEARCH_STRINGS

t7 = "/Volumes/T7 Shield/T7-All"
_2023_temp = "/Volumes/T7 Shield/T7-All/2023-temp"
_2024_temp = "/Volumes/T7 Shield/T7-All/2024-temp"
_2024_April = "/Volumes/T7 Shield/T7-All/2024-April"
_2024_Sep = "/Volumes/T7 Shield/T7-All/2024-Sep"
_2025_Mar = "/Volumes/T7 Shield/T7-All/2025-Mar"
downloads = "/Users/knight/Downloads"
mac = "/Users/knight/Mac"

SEARCH_LOCATIONS = {
    "downloads": downloads,
    "2023_temp": _2023_temp,
    "2024_temp": _2024_temp,
    "2024_april": _2024_April,
    "2024_sep": _2024_Sep,
    "2025_mar": _2025_Mar,
}

def get_home_folder(search_string):
    
    ans = []
    for folder in [t7, mac]:
        for root, dirs, files in os.walk(folder):
            for directory in dirs:
                # Check if the directory name contains the search string
                # if directory.lower().startswith(search_string.lower()):
                if search_string.lower() in directory.lower():
                    ans.append(os.path.join(root, directory))
    if len(ans) == 0:
        raise Exception("Found no home folder")
    elif len(ans) > 1:
        errMsg = "Too many home folders:\n" + "\n".join(ans)
        raise Exception(errMsg)
    else:
        return ans[0]
    

if __name__ == "__main__":
    # Initialize database
    db = UserDatabase("users_data.db")
    
    # Add all users to database
    db.add_users_batch(SEARCH_STRINGS)

    for search_string in SEARCH_STRINGS:
        print("Processing: {}...".format(search_string))
        
        # Create operation record in database
        user_id = db.get_user_id(search_string)
        operation_id = db.create_operation(user_id)
        
        try:
            home_folder = get_home_folder(search_string)
            print("Home folder:", home_folder)

            # Search for files in all locations
            files_by_location = {}
            for location_name, location_path in SEARCH_LOCATIONS.items():
                files_by_location[location_name] = search_files(location_path, search_string)

            # Aggregate all files
            files = []
            for location_files in files_by_location.values():
                files.extend(location_files)

            # Find orphan files (not in home folder)
            orphans = []
            for file in files:
                if not file.startswith(home_folder):
                    orphans.append(file)
            
            if len(orphans) == 0:
                print("No orphan found.\n")
                db.update_operation(operation_id, status='success', orphans_found_count=0)
            else:
                print(f"Found {len(orphans)} orphans:")
                for file in orphans:
                    print(file)

                files_moved = 0
                total_bytes_moved = 0

                for file in orphans:
                    # Get the base name and extension of the file
                    base_name = os.path.basename(file)
                    name, ext = os.path.splitext(base_name)
                    new_file = base_name
                    counter = 1
                    renamed = False

                    # Check if the file already exists in the destination folder
                    while os.path.exists(os.path.join(home_folder, new_file)):
                        # Create a new file name with a counter
                        new_file = f"{name}_{counter}{ext}"
                        counter += 1
                        renamed = True  # Set renamed to True if a rename occurs

                    # Get file size
                    file_size = os.path.getsize(file)
                    
                    # Move file
                    destination_path = os.path.join(home_folder, new_file)
                    shutil.copy(file, destination_path)
                    send2trash(file)
                    
                    # Determine source location
                    source_location = "unknown"
                    for loc_name, loc_path in SEARCH_LOCATIONS.items():
                        if file.startswith(loc_path):
                            source_location = loc_name
                            break

                    # Record file operation details
                    db.add_operation_detail(
                        operation_id=operation_id,
                        source_location=source_location,
                        file_name=base_name,
                        file_size=file_size,
                        was_renamed=renamed,
                        destination=destination_path
                    )

                    files_moved += 1
                    total_bytes_moved += file_size

                    if renamed:
                        print(f"Renamed and moved: {file} to {new_file}")
                    else:
                        print(f"Moved: {file} to {destination_path}")

                # Update operation with final stats
                db.update_operation(
                    operation_id,
                    files_moved_count=files_moved,
                    files_found_count=len(files),
                    orphans_found_count=len(orphans),
                    total_bytes_moved=total_bytes_moved,
                    status='success'
                )

        except Exception as e:
            error_msg = f"Error processing user '{search_string}': {str(e)}"
            print(error_msg)
            db.update_operation(operation_id, status='error', error_message=error_msg)
            raise Exception(error_msg)
    
    # Print summary report
    print("\n" + "="*60)
    print("OPERATION SUMMARY")
    print("="*60)
    summary = db.get_summary_report()
    print(f"Total Users: {summary['total_users']}")
    print(f"Total Operations: {summary['total_operations']}")
    print(f"Total Files Moved: {summary['total_files_moved']}")
    print(f"Total Bytes Moved: {summary['total_bytes_moved']:,}")
    print(f"Avg Files per Operation: {summary['avg_files_per_operation']:.2f}")
    print("="*60 + "\n")
    
    cleanup_empty(downloads)