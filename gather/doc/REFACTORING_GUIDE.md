# Refactored Gather Script Documentation

## Overview
This refactored system replaces a large hardcoded list of usernames with a SQLite database that tracks operations, files moved, and various statistics.

## Files

### Core Files

#### `database.py`
Main database interface class that handles all database operations.

**Key Classes:**
- `UserDatabase` - Manages users and operations in SQLite

**Key Methods:**
- `add_user(username, notes)` - Add a single user
- `add_users_batch(usernames)` - Add multiple users at once
- `get_user_id(username)` - Get user ID from database
- `create_operation(user_id)` - Create a new operation record
- `update_operation(operation_id, **kwargs)` - Update operation with statistics
- `add_operation_detail(...)` - Record details about moved files
- `get_user_stats(username)` - Get aggregated stats for a user
- `get_all_users()` - Get all users in database
- `get_summary_report()` - Get overall statistics

#### `user_list.py`
Contains the `SEARCH_STRINGS` list of usernames to process. This separates data from logic.

#### `gather.py`
Main processing script. Refactored to:
- Import users from `user_list.py`
- Use `UserDatabase` for persistence
- Record detailed statistics about each operation
- Print summary reports after processing

#### `analytics.py`
New reporting and analytics script with comprehensive tools:

**Reports Available:**
- Summary report with overall statistics
- Top users by files moved
- Top users by data moved
- Recent operations
- Users with errors
- Individual user details

**Usage:**
```bash
# Print summary report
python analytics.py

# Show details for a specific user
python analytics.py --user "username"

# Export all stats to CSV
python analytics.py --export report.csv
python analytics.py --export custom_name.csv
```

## Database Schema

### `users` table
```sql
- id (PRIMARY KEY)
- username (UNIQUE)
- added_date (TIMESTAMP)
- notes (TEXT)
```

### `operations` table
```sql
- id (PRIMARY KEY)
- user_id (FOREIGN KEY)
- operation_date (TIMESTAMP)
- files_moved_count (INTEGER)
- files_found_count (INTEGER)
- orphans_found_count (INTEGER)
- total_bytes_moved (INTEGER)
- status (TEXT) - 'success' or 'error'
- error_message (TEXT)
```

### `operation_details` table
Granular tracking of individual file movements:
```sql
- id (PRIMARY KEY)
- operation_id (FOREIGN KEY)
- source_location (TEXT) - which location the file came from
- file_name (TEXT)
- file_size (INTEGER)
- was_renamed (BOOLEAN)
- destination (TEXT)
```

## Benefits of This Refactoring

### 1. **Data Persistence**
   - All operations are recorded in a database
   - Can analyze historical trends
   - No data loss after script completion

### 2. **Statistics & Analytics**
   - Track how many files were moved per user
   - Monitor total data moved
   - Identify users with persistent errors
   - See which locations have the most orphans

### 3. **Maintainability**
   - User list separated from processing logic
   - Easy to add/remove users
   - Add notes to users for context
   - Database queries for complex analysis

### 4. **Reporting**
   - Built-in summary reports
   - Export data to CSV for further analysis
   - Per-user statistics available
   - Error tracking and monitoring

### 5. **Scalability**
   - Database can handle thousands of users
   - Track operations over extended periods
   - Query performance remains fast

## How to Use

### Initial Setup
```bash
# Nothing special needed - database creates itself on first run
python gather.py
```

### View Summary Report
```bash
python analytics.py
```

### Check Specific User
```bash
python analytics.py --user "username"
```

### Export Report
```bash
python analytics.py --export my_report.csv
```

## Adding Users

### Method 1: Add to `user_list.py`
Edit `user_list.py` and add usernames to the `SEARCH_STRINGS` list.

### Method 2: Add via Database
```python
from database import UserDatabase

db = UserDatabase()
db.add_user("new_username", notes="Optional notes about this user")
```

### Method 3: Batch Import
```python
from database import UserDatabase

db = UserDatabase()
new_users = ["user1", "user2", "user3"]
db.add_users_batch(new_users)
```

## Querying the Database

### Direct SQL Queries
```python
import sqlite3

with sqlite3.connect("users_data.db") as conn:
    cursor = conn.cursor()
    
    # Get all users
    cursor.execute("SELECT username FROM users ORDER BY username")
    print(cursor.fetchall())
    
    # Get files moved per user
    cursor.execute("""
        SELECT u.username, SUM(o.files_moved_count)
        FROM users u
        JOIN operations o ON u.id = o.user_id
        GROUP BY u.id
    """)
    print(cursor.fetchall())
```

## Future Enhancement Ideas

1. **Web Dashboard** - Create a Flask/Django dashboard to visualize statistics
2. **Email Reports** - Automatic daily/weekly email summaries
3. **Performance Alerts** - Alert if operations take too long or move too much data
4. **Duplicate Detection** - Track files moved to prevent duplicates across operations
5. **Scheduling** - Use Cron/Task Scheduler to run operations on a schedule
6. **Backup/Archive** - Archive old database records periodically
7. **Validation** - Verify files were moved correctly

## Database File

The database is stored as `users_data.db` in the same directory as the scripts.

You can inspect it with any SQLite browser:
```bash
# Using sqlite3 CLI
sqlite3 users_data.db

# Or use a GUI tool like DB Browser for SQLite
```
