# User Details and Home Folder Paths

## Overview

The database now stores and displays home folder paths for each user, providing detailed information about where files are being organized.

## Changes Made

### 1. Database Schema
- Added `home_folder_path` column to the `users` table
- Column is automatically added to existing databases on first run

### 2. Data Collection
When `main.py` processes users:
- Finds the user's home folder
- Saves the path to the database
- This path is stored for future reference and reporting

### 3. Reporting Commands

#### List Users with Paths (compact view)
```bash
python database_manager.py list-users
```

Shows:
- Username
- Number of operations
- Files moved
- Last operation date
- **Home folder path**

**Example output:**
```
==================================================================================================================================
Username                                   Operations  Files Moved Last Operation       Home Folder Path                        
==================================================================================================================================
0x0a_0x0a                                            1            0 2026-02-22 08:00:28 /Volumes/T7 Shield/T7-All/0x0a_0x0a   
9Carl99                                              1            0 2026-02-22 08:00:29 /Volumes/T7 Shield/T7-All/9Carl99     
AnonBttmMia                                          1            0 2026-02-22 08:00:28 /Volumes/T7 Shield/T7-All/AnonBttmMia 
==================================================================================================================================
```

#### List Users Detailed View
```bash
python database_manager.py list-users-detailed
```

Shows comprehensive information for each user:
- Username
- Home folder path
- When added to database
- Total operations
- Total files moved
- Total data moved (formatted)
- Last operation date

**Example output:**
```
============================================================================

DETAILED USER INFORMATION

============================================================================

Username:           0x0a_0x0a
Home Folder:        /Volumes/T7 Shield/T7-All/0x0a_0x0a
Added Date:         2026-02-22 08:00:28
Total Operations:   1
Total Files Moved:  0
Total Data Moved:   0.00 B
Last Operation:     2026-02-22 08:00:28
------------

Username:           9Carl99
Home Folder:        /Volumes/T7 Shield/T7-All/9Carl99
Added Date:         2026-02-22 08:00:29
Total Operations:   1
Total Files Moved:  0
Total Data Moved:   0.00 B
Last Operation:     2026-02-22 08:00:29
```

## Database Methods

### `update_user_home_folder(username, home_folder_path)`
Updates a user's home folder path in the database.

**Called automatically by `main.py`** when processing users.

```python
from database import UserDatabase

db = UserDatabase()
db.update_user_home_folder("username", "/path/to/folder")
```

### `get_all_users_detailed()`
Returns all users with detailed information as a list of dictionaries.

```python
from database import UserDatabase

db = UserDatabase()
users = db.get_all_users_detailed()

for user in users:
    print(f"{user['username']}: {user['home_folder_path']}")
```

## Use Cases

### 1. Quick User Reference
Get all users and their home folder paths:
```bash
python database_manager.py list-users
```

### 2. Detailed Analysis
View comprehensive stats including home folder location:
```bash
python database_manager.py list-users-detailed
```

### 3. Backup/Export
Export user data with paths to CSV:
```bash
python analytics.py --export users_with_paths.csv
```

### 4. Verification
Verify that users are pointing to correct home folders.

### 5. Troubleshooting
Check if a user's home folder path is set correctly:
```python
from database import UserDatabase

db = UserDatabase()
stats = db.get_user_stats("username")
print(stats)  # Includes home folder path
```

## What Gets Stored

When you run `main.py`:

**For each user, the system stores:**
- Username
- Home folder path (e.g., `/Volumes/T7 Shield/T7-All/username`)
- Added date (when first added to database)
- Notes (optional)

**Plus operations data:**
- How many times they've been processed
- Files moved
- Data volume moved
- Last operation timestamp

## Existing Users

Users already in the database before this update:
- Will still work normally
- Home folder path will be `NULL` initially
- Will be populated on next run of `main.py`
- Can be manually updated if needed

## Examples

### Example 1: Show all users and paths
```bash
cd /Users/knight/utils/scripts/gather
python3 database_manager.py list-users
```

### Example 2: Get detailed info for one user
```bash
python3 database_manager.py list-users-detailed | grep -A 10 "Username:           username"
```

### Example 3: Check if paths are set
```bash
python3 -c "
from database import UserDatabase
db = UserDatabase()
users = db.get_all_users_detailed()
for u in users:
    if u['home_folder_path'] is None:
        print(f'{u[\"username\"]}: HOME FOLDER NOT SET')
"
```

### Example 4: Export for backup/reference
```bash
python3 database_manager.py list-users > user_paths_backup.txt
```

## Performance

- ✅ Minimal overhead - just one additional column
- ✅ Fast lookups - indexed by username
- ✅ Backward compatible - works with existing databases
- ✅ Automatic migration - adds column on first run

## Troubleshooting

**Q: Why are home folder paths showing as "Not set"?**
A: Users added before this feature won't have paths. Run `main.py` to populate them.

**Q: Can I manually set a home folder path?**
A: Yes, use the database directly:
```python
from database import UserDatabase
db = UserDatabase()
db.update_user_home_folder("username", "/path/to/folder")
```

**Q: What if a user's home folder path changes?**
A: The path will be updated automatically on the next run of `main.py`.
