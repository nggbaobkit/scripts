# Quick Start Guide

## Before You Begin

Make sure you have `send2trash` installed:
```bash
pip install send2trash
```

## Running the Main Script

```bash
python gather.py
```

This will:
1. Import all users from `user_list.py`
2. Process each user
3. Search for orphaned files
4. Move orphaned files to home folders
5. Record all statistics in the database
6. Print a summary report

## Viewing Results

### Quick Summary
```bash
python analytics.py
```

### Specific User Details
```bash
python analytics.py --user "username"
```

### Export to CSV
```bash
python analytics.py --export report.csv
```

## Database Management

### View Database Info
```bash
python database_manager.py info
```

### Backup Database
```bash
python database_manager.py backup
# or specify backup directory:
python database_manager.py backup my_backups
```

### List All Users
```bash
python database_manager.py list-users
```

### Clean Old Operations
```bash
# Delete operations older than 30 days
python database_manager.py clean-old

# Delete operations older than 60 days
python database_manager.py clean-old 60
```

## Adding New Users

Simply edit `user_list.py` and add the username to the `SEARCH_STRINGS` list:

```python
SEARCH_STRINGS = [
    "existing_user1",
    "existing_user2",
    "new_user_here",  # ← Add here
    ...
]
```

Then run `gather.py` again.

## Typical Workflow

1. **Initial Run**
   ```bash
   python gather.py
   ```

2. **Check Results**
   ```bash
   python analytics.py
   ```

3. **Inspect Specific User**
   ```bash
   python analytics.py --user "john_doe"
   ```

4. **Backup Before Maintenance**
   ```bash
   python database_manager.py backup
   ```

5. **Export Data**
   ```bash
   python analytics.py --export weekly_report.csv
   ```

## Files Overview

| File | Purpose |
|------|---------|
| `gather.py` | Main processing script |
| `user_list.py` | User list (data) |
| `database.py` | Database interface |
| `analytics.py` | Reporting and statistics |
| `database_manager.py` | Database maintenance |
| `users_data.db` | SQLite database (auto-created) |

## Troubleshooting

### Database not created
The database will auto-create on first run. No setup needed.

### Import errors
Make sure all Python scripts are in the same directory, or add the directory to your PYTHONPATH.

### Permission errors
Make sure you have read/write access to the script directory and volumes.

### No home folder found
Check that the username exists in your `mac` or `t7` directories.

## Next Steps

- Read `REFACTORING_GUIDE.md` for detailed technical documentation
- Explore the database with SQLite tools
- Set up automated reporting with cron jobs
- Create a dashboard or web interface (future enhancement)
