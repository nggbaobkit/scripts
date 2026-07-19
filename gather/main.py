import os
import sys
import shutil
from pathlib import Path

# from cleanup_folder import cleanup_empty
from send2trash import send2trash
from database import UserDatabase

# User list for gather operations
SEARCH_STRINGS = [
    # "AnonBttmMia",
    # "YuriSavagexxx",
    # "0x0a_0x0a",
    # "Gabriel Cross",
    # "jakedanieloffic",
    # "oliverwoooo1",
    # "pupTitan73",
    # "9Carl99",
    # "cacbu6mui",
    # "CagedMask",
    # "Trophy Muscle",
    # "thicchino",
    # "RioNguyen220893",
    # "playhard2024",
    # "phucbontu2023",
    # "nguyentangym",
    # "LockedboyEli",
    # "Jiroudajiba2",
    # "jackienguyen94",
    # "guanyinluc",
    # "ffpunchpig",
    # "DaddyFuckedSlut",
    # "chocolatemint_g",
    # "Born2EatNYC",
    # "BodyBuildWannab",
    # "Colby Jansen",
    # "_AcunG_",
    # "s_chan1992",
    # "peedeedi",
    # "Micah Martinez",
    # "ma66949",
    # "fitness_ruby",
    # "ARTofABS2",
    # "topgymer",
    # "BrunoTurboTV",
    # "musclejamie0",
    # "OwenHawkXXX",
    # "OXT9999",
    # "SEXUALPECS",
    # "jiaolianheizi",
    # "wuhaolongdada",
    # "ranranaihaohao",
    # "GN_175",
    # "BY_666_YB",
    # "chuotchelsea88",
    # "8BrMMdhWQAHmlJN",
    # "kakarianweed",
    # "QiNa130",
    # "destroymyabs",
    # "Fuck_Ox1",
    # "SlackJock",
    # "PUPHULKY",
    # "ch1nitobottom",
    # "SuperSizeSeth",
    # "lazytigerjj",
    # "Kamahuhu",
    # "MCBS_1",
    # "blackpeachboy",
    # "LoveJiaolian",
    # "gattouz0",
    # "kazumanko3",
    # "kazumanko_1",
    # "kazumanko2nd",
    # "raunchywolf1",
    # "RockBiggs",
    # "royhuang8016",
    # "realdamienlou",
    # "damienlouxx",
    # "xdamienloux",
    # "partagastexas",
    # "Henrik Sommer",
    # "AnhCaChepVN",
    # "mystery_manxxx",
    # "DonnieRusso19",
    # "comcontrlvn",
    # "ciopowerbtm2",
    # "chiluo666",
    # "Faggotshithole1",
    # "Conmung2992",
    # "AngelDiazXXL",
    # "anhvlog1996",
    # "Anhgutpunch1",
    # "botanpeony69",
    # "luongvanduc68",
    # "CuirAsFolk",
    # "cbtbdsm99",
    # "stevestrongarm",
    # "lockedhunk",
    # "LiiamWest",
    # "Lh_2134",
    # "ToroPupFF",
    # "FitFForFilth",
    "imaslavef0ru",
    # "naked_truth1087"
    # "flynnrubberboy",
    # "Daniel_fit_boy",
    # "harney_mar89358",
    # "tw_becao125",
    # "Gokuuu_son59",
    # "tico",
    # "bagelijun",
    # "Rickyslut2",
    # "Derek Bolt",
    # "DeafSuperSaiyan",
    # "ctxy5211314",
    # "Mr_T_192",
    # "oliasopiah5",
    # "_AcunG_",
    # "ma66949",
    # "xekox36",
    # "NoesiRenee28362",
    # "tvphim18",
    # "topdzam",
    # "meiriGV",
    # "hi_mtoxud10o",
    # "khoisexy",
    # "shitou56482",
    # "tophanoigym",
    # "Roc34506",
    # "traihanquocday",
    # "bhcmb83218558",
    # "avi_111a",
    # "XRZLXRZL",
    # "hard66777",
    # "lil_thingz",
    # "HancockSha49786",
    # "NettieRive65059",
    # "gymdam123",
    # "QQ3189419",
    # "xeko2024",
    # "molisi99",
    # "AmandaGome15973",
    # "LatoyaRobi60153",
    # "ErikaTo49013218",
    # "Sharon1198957",
    # "mitaoxuedi520",
    # "DAVID7542991588",
    # "FFrenchFFarmer",
    # "fhlx19821031",
    # "javao",
    # "bic12xxx",
    # "oliverwoooo",
    # "MCBS_1",
    # "stevestrongarm",
    # "muscle_bottom0",
    # "kerarasu",
    # "whdaji1",
    # "benleevn",
    # "puetoFF",
    # "Lanyueliang789",
    # "fourdick",
    # "jianwxf1",
    # "Whitemuscl",
    # "folsom",
    # "KevinSinghKing",
    # "fayinterrifai",
    # "xiao6bj",
    # "zaier1985",
    # "xgd66688",
    # "pThuygym1995",
    # "guisousaa_",
    # "dajijiaolian",
    # "alfred_mon13",
    # "LichengRyan",
    # "musclebigpup",
    # "knitflexxxandc1",
    # "Submuscledog",
    # "SebastianCoxxx",
    # "master501212",
    # "phodam17cm",
    # "phodam2022",
    # "touchmelovely",
    # "Castle_G69",
    # "trainedbutthole",
    # "gutongjirou",
    # "BotanBotan99",
    # "jirouquanshou19",
    # "hattior",
    # "DomHattior",
    # "trophymuscle",
    # "QuanGrap_9999",
    # "JerichoJam41047",
    # "kkrobin_",
    # "malang9128",
    # "Krobin",
    # "wangyan30370221",
    # "BottomBus",
    # "jirouxionghua",
    # "KevinXXX_T",
    # "xiaoyangGG1021",
    # "muscle_bottom0",
    # "batahunk",
    # "Lucas_big95",
    # "Gym4Pig",
    # "daddysize18",
    # "muscleffist",
    # "Timothyg58",
    # "hattior",
    # "EmanweriN",
    # "Fhhkhc1150041"
    # "gunnar_gates",
    # "xiajianshichu",
    # "chuvikov2",
    # "chuvikov2real",
    # "shenwudaniou",
    # "MatheusRio",
    # "thirddd88",
    # "jiaoguan69",
    # "ton_r3",
    # "VirginAdonis",
    # "dajiba18da",
    # "EzraLucian_Jin",
    # "ffopener",
    # "felixmars830",
    # "BakDdae982",
    # "fusu084",
    # "daniwtscat",
    # "ffist_love",
    # "scat_king69",
    # "maixiaoxuan520",
    # "PowerfansCio",
    # "Oxebodybuilder"
    "Grande Simoes"
]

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
    # Initialize database in gather folder
    db_path = os.path.join(os.path.dirname(__file__), "users_data.db")
    db = UserDatabase(db_path)
    
    # Add all users to database
    db.add_users_batch(SEARCH_STRINGS)
    
    # Convert to set for faster lookup
    current_users_set = set(SEARCH_STRINGS)

    for search_string in SEARCH_STRINGS:
        print("Processing: {}...".format(search_string))
        
        # Skip if user not in current user list (removed from user_list.py)
        if search_string not in current_users_set:
            print(f"  [SKIPPED] User not in current user list\n")
            continue
        
        # Create operation record in database
        user_id = db.get_user_id(search_string)
        operation_id = db.create_operation(user_id)
        
        try:
            # Try to get home folder from database first
            user_stats = db.get_user_stats(search_string)
            home_folder = user_stats.get('home_folder_path') if user_stats else None
            
            # If not in database, search for it and store it
            if not home_folder:
                home_folder = get_home_folder(search_string)
                db.update_user_home_folder(search_string, home_folder)
            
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
    
    # cleanup_empty(downloads)