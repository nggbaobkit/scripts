# Gather Module

This folder contains the refactored `gather` system for organizing and moving user files.

## 📁 Folder Structure

```
/Users/knight/utils/scripts/
├── gather/                          # This folder
│   ├── main.py                      # Main processing script (formerly gather.py)
│   ├── database.py                  # Database interface
│   ├── user_list.py                 # User list configuration
│   ├── analytics.py                 # Reporting and statistics
│   ├── database_manager.py          # Database maintenance tools
│   ├── examples.py                  # Code examples and learning
│   ├── README.md                    # This file
│   ├── QUICK_START.md               # Quick start guide
│   ├── REFACTORING_GUIDE.md         # Technical documentation
│   ├── REFACTORING_SUMMARY.md       # Summary of changes
│   ├── ARCHITECTURE.md              # System design
│   ├── INDEX.md                     # Complete reference
│   ├── SETUP_CHECKLIST.md           # Setup checklist
│   ├── README_REFACTORING.md        # Detailed refactoring info
│   ├── REFACTORING_STATUS.py        # Status report script
│   └── users_data.db                # SQLite database (auto-created)
│
└── [Parent directory]               # Existing utilities
    ├── find.py                      # File search utility
    ├── cleanup_folder.py            # Cleanup utility
    └── [other scripts]
```

## 🚀 Quick Start

```bash
cd /Users/knight/utils/scripts/gather

# Run the main processing
python main.py

# View results
python analytics.py

# Check database info
python database_manager.py info

# See code examples
python examples.py
```

## 📚 Documentation

Start with these files in order:

1. **QUICK_START.md** - Basic commands (5 min read)
2. **REFACTORING_SUMMARY.md** - What changed (10 min read)
3. **ARCHITECTURE.md** - System design (10 min read)
4. **REFACTORING_GUIDE.md** - Technical details (30 min read)
5. **INDEX.md** - Complete reference (bookmark this)

## 🔧 Main Scripts

### `main.py`
Main processing script. Searches for orphaned files and moves them to user home folders.

```bash
cd /Users/knight/utils/scripts/gather
python main.py
```

### `analytics.py`
Generate reports and statistics from the database.

```bash
# Summary report
python analytics.py

# User details
python analytics.py --user "username"

# Export to CSV
python analytics.py --export report.csv
```

### `database_manager.py`
Database maintenance and management.

```bash
# Database info
python database_manager.py info

# Create backup
python database_manager.py backup

# List all users
python database_manager.py list-users

# Clean old operations
python database_manager.py clean-old 30
```

### `examples.py`
Working code examples and learning patterns.

```bash
python examples.py
```

## 📋 Core Modules

### `database.py`
SQLite database interface for storing and querying user and operation data.

### `user_list.py`
Configuration file containing the list of usernames to process.

Edit this file to add/remove users:
```python
SEARCH_STRINGS = [
    "user1",
    "user2",
    "user3",  # Add new users here
]
```

## 📊 Database

The SQLite database `users_data.db` is automatically created in this folder on first run.

It contains three tables:
- **users** - User information
- **operations** - Processing records
- **operation_details** - Individual file movements

## 🔄 Workflow

### Initial Setup
```bash
cd /Users/knight/utils/scripts/gather
python main.py
```

### Regular Use
```bash
# Run processing
python main.py

# Check results
python analytics.py
```

### Maintenance
```bash
# Create backup
python database_manager.py backup

# Clean old data
python database_manager.py clean-old 60
```

## 📈 Statistics Tracked

- Files moved per user
- Data volume moved (bytes)
- Operation timestamps
- Success/error status
- Source locations
- Rename detection
- File details

## 🆘 Help

- Check **QUICK_START.md** for common commands
- Review **ARCHITECTURE.md** for system design
- See **REFACTORING_GUIDE.md** for technical details
- Run **examples.py** for code samples
- Consult **INDEX.md** for complete reference

## 🔐 Backups

Create a backup before making changes:
```bash
python database_manager.py backup
```

Restore if needed:
```bash
python database_manager.py restore backups/users_data_backup_*.db
```

## 📝 Configuration

Edit `user_list.py` to configure which users to process:
```python
SEARCH_STRINGS = [
    "username1",
    "username2",
    # Add more usernames here
]
```

## ✅ Next Steps

1. Read **QUICK_START.md**
2. Run `python main.py`
3. Check results with `python analytics.py`
4. Explore examples with `python examples.py`
5. Review documentation as needed

---

All files in this module work together to provide a complete file organization and tracking system. Happy organizing! 🎉
