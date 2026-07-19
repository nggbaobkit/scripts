# Complete Documentation Index

## 📖 Documentation Files

### Getting Started
- **[QUICK_START.md](QUICK_START.md)** - Start here! Basic commands and workflow
- **[REFACTORING_SUMMARY.md](REFACTORING_SUMMARY.md)** - What changed and why
- **[REFACTORING_GUIDE.md](REFACTORING_GUIDE.md)** - Detailed technical documentation

### Features & Usage
- **[USER_DETAILS_AND_PATHS.md](USER_DETAILS_AND_PATHS.md)** - User folder paths and detailed information display

## 🚀 Python Modules

### Core Modules

#### `database.py` - Database Interface
Main class for all database operations.

**Key Methods:**
- `add_user(username, notes)` - Add single user
- `add_users_batch(usernames)` - Add multiple users
- `create_operation(user_id)` - Start tracking an operation
- `update_operation(operation_id, **kwargs)` - Update operation stats
- `add_operation_detail(...)` - Record individual file movements
- `get_user_stats(username)` - Get aggregated user statistics
- `get_all_users()` - List all users
- `update_user_home_folder(username, path)` - Update user's home folder path
- `get_all_users_detailed()` - Get all users with detailed statistics including paths
- `get_summary_report()` - Overall statistics

**Usage:**
```python
from database import UserDatabase

db = UserDatabase()
db.add_user("john_doe")
stats = db.get_user_stats("john_doe")
```

#### `gather.py` - Main Processing Script
Processes users and moves files to home folders.

**What it does:**
1. Loads users from `user_list.py`
2. For each user:
   - Searches for files in configured locations
   - Identifies orphaned files
   - Moves orphans to user's home folder
   - Records operation in database
3. Prints summary report

**Usage:**
```bash
python gather.py
```

#### `analytics.py` - Reporting & Statistics
Generates various reports from the database.

**Key Methods:**
- `print_summary()` - Overall statistics
- `print_user_details(username)` - User-specific report
- `top_users_by_files_moved(limit)` - Top users by file count
- `top_users_by_bytes(limit)` - Top users by data volume
- `recent_operations(limit)` - Latest operations
- `users_with_errors()` - Error tracking
- `export_csv(filename)` - Export to CSV

**Usage:**
```bash
python analytics.py                 # Summary
python analytics.py --user john_doe # User details
python analytics.py --export report.csv
```

#### `database_manager.py` - Database Maintenance
Tools for backup, restore, and maintenance.

**Key Methods:**
- `backup_database(backup_dir)` - Create backup
- `restore_database(backup_path)` - Restore from backup
- `get_database_info()` - Database statistics
- `delete_user_data(username)` - Remove user data
- `clean_old_operations(days)` - Delete old records
- `list_all_users()` - Show all users in table format with home folder paths
- `list_users_detailed()` - Show detailed information for all users including paths

**Usage:**
```bash
python database_manager.py info
python database_manager.py backup
python database_manager.py list-users              # Table format with paths
python database_manager.py list-users-detailed     # Detailed format
python database_manager.py clean-old 30
```

#### `user_list.py` - User Data
Simple list of usernames to process.

**Contains:**
- `SEARCH_STRINGS` - List of all usernames

**Usage:**
Edit this file to add/remove users:
```python
SEARCH_STRINGS = [
    "user1",
    "user2",  # Add new users here
    "user3"
]
```

### Utility Modules

#### `examples.py` - Example Queries
Complete working examples of common tasks.

**Contains examples for:**
- Basic database queries
- Using the Database class
- Using the Analytics reporter
- Advanced SQL queries
- Data analysis and insights
- Custom reports
- Data export

**Usage:**
```bash
python examples.py
```

View the file for example code you can adapt.

## 📊 Database Schema

### Tables

#### `users`
```sql
id                  INTEGER PRIMARY KEY
username            TEXT UNIQUE NOT NULL
added_date          TIMESTAMP DEFAULT CURRENT_TIMESTAMP
notes               TEXT
home_folder_path    TEXT
```

#### `operations`
```sql
id                    INTEGER PRIMARY KEY
user_id               INTEGER NOT NULL (FOREIGN KEY → users.id)
operation_date        TIMESTAMP DEFAULT CURRENT_TIMESTAMP
files_moved_count     INTEGER DEFAULT 0
files_found_count     INTEGER DEFAULT 0
orphans_found_count   INTEGER DEFAULT 0
total_bytes_moved     INTEGER DEFAULT 0
status                TEXT DEFAULT 'pending' ('success', 'error')
error_message         TEXT
```

#### `operation_details`
```sql
id                INTEGER PRIMARY KEY
operation_id      INTEGER NOT NULL (FOREIGN KEY → operations.id)
source_location   TEXT
file_name         TEXT
file_size         INTEGER
was_renamed       BOOLEAN DEFAULT 0
destination       TEXT
```

## 🔄 Typical Workflows

### Initial Setup
```bash
# Just run the main script
python gather.py
```

### Monitor Progress
```bash
# Check overall statistics
python analytics.py

# Check specific user
python analytics.py --user "john_doe"
```

### Maintenance
```bash
# Create backup before major changes
python database_manager.py backup

# Clean up old data
python database_manager.py clean-old 60

# Restore if needed
python database_manager.py restore backups/users_data_backup_*.db
```

### Reporting
```bash
# Quick summary
python analytics.py

# Export data
python analytics.py --export weekly_report.csv
```

## 🔍 Common Queries

### Direct SQL Access
```python
import sqlite3

with sqlite3.connect("users_data.db") as conn:
    cursor = conn.cursor()
    
    # Top 5 users by files moved
    cursor.execute("""
        SELECT u.username, SUM(o.files_moved_count)
        FROM users u
        JOIN operations o ON u.id = o.user_id
        GROUP BY u.id
        ORDER BY SUM(o.files_moved_count) DESC
        LIMIT 5
    """)
    
    for username, files in cursor.fetchall():
        print(f"{username}: {files} files")
```

### Using the API
```python
from database import UserDatabase

db = UserDatabase()

# Get user stats
stats = db.get_user_stats("john_doe")
print(f"Files moved: {stats['total_files_moved']}")

# Get overall summary
summary = db.get_summary_report()
print(f"Total users: {summary['total_users']}")
```

## 📋 File Organization

```
scripts/
├── gather.py                    # Main script
├── database.py                  # Database interface
├── user_list.py                 # User list
├── analytics.py                 # Reports
├── database_manager.py          # Maintenance
├── examples.py                  # Example code
├── QUICK_START.md               # This guide
├── REFACTORING_GUIDE.md         # Technical details
├── REFACTORING_SUMMARY.md       # Summary
├── INDEX.md                     # This file
├── users_data.db                # Database (auto-created)
└── backups/                     # Backups (created on demand)
```

## 🛠️ Development & Customization

### Adding New Features

1. **New Report Type:**
   - Add method to `AnalyticsReporter` in `analytics.py`
   - Call from command line interface

2. **New Statistics:**
   - Add column to `operations` or `operation_details` table
   - Update database.py initialization
   - Update analytics queries

3. **New Location:**
   - Add to `SEARCH_LOCATIONS` dict in `gather.py`
   - Script automatically searches there

4. **New User Property:**
   - Add column to `users` table
   - Update database.py
   - Access through `get_user_stats()`

### Running Queries

See `examples.py` for 7 complete working examples:
1. Basic database queries
2. Using the Database class
3. Using Analytics reporter
4. Advanced SQL queries
5. Data analysis
6. Custom reports
7. Data export

## 📈 Statistics Available

Per user, you can track:
- Total files moved
- Total data moved (in bytes)
- Number of operations performed
- Files found (vs orphans)
- Orphans discovered
- Success rate
- Errors encountered
- Last operation date
- When user was added

## 🔐 Database Backup & Restore

```bash
# Automatic backups
python database_manager.py backup
python database_manager.py backup my_backup_dir/

# List backups
ls backups/

# Restore
python database_manager.py restore backups/users_data_backup_20240222_120000.db
```

## 🎯 Performance Tips

1. **Regular Backups:** Run `backup` weekly
2. **Clean Old Data:** Run `clean-old 90` monthly
3. **Optimize Queries:** Use indexes (done automatically)
4. **Export for Archive:** Export to CSV before cleanup

## ❓ Troubleshooting

| Issue | Solution |
|-------|----------|
| Database not created | Run `gather.py` once to initialize |
| Import error | Ensure all `.py` files in same directory |
| Permission denied | Check read/write access to directories |
| No home folder found | Verify username exists in `/Volumes/T7` or `/Users/knight/Mac` |
| Database locked | Close other connections or restart |

## 📞 Support Resources

1. **QUICK_START.md** - Fast start guide
2. **REFACTORING_GUIDE.md** - Technical deep dive
3. **examples.py** - Working code examples
4. **comments in code** - Inline documentation

## 🚀 Next Steps

1. Read QUICK_START.md
2. Run `python gather.py`
3. Run `python analytics.py` to see results
4. Explore examples.py for custom queries
5. Check REFACTORING_GUIDE.md for detailed info

## 📝 Version History

**Current Version:** 2.0 (Database-backed)
- SQLite database
- Comprehensive tracking
- Advanced analytics
- Database management tools

**Previous Version:** 1.0 (Hardcoded list)
- Static list in gather.py
- No persistence
- Limited tracking
