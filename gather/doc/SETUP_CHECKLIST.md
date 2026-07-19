# Getting Started Checklist

## ✅ Pre-Flight Checks

### System Requirements
- [ ] Python 3.6+ installed
- [ ] `send2trash` package installed (`pip install send2trash`)
- [ ] Read/write access to script directory
- [ ] Access to all required volumes/folders

### Environment Setup
```bash
# Verify Python
python --version  # Should be 3.6+

# Verify send2trash
python -c "import send2trash; print('✓ send2trash installed')"

# Check file structure
ls -la gather.py database.py analytics.py database_manager.py user_list.py
```

## 📋 Initial Setup (One-Time)

### Step 1: Verify Files
- [ ] `gather.py` - Main script (existing, now refactored)
- [ ] `database.py` - Database interface (NEW)
- [ ] `analytics.py` - Reporting tool (NEW)
- [ ] `database_manager.py` - Maintenance tool (NEW)
- [ ] `user_list.py` - User list (NEW)
- [ ] `find.py` - Search utility (existing)
- [ ] `cleanup_folder.py` - Cleanup utility (existing)

### Step 2: Review Documentation
- [ ] Read `QUICK_START.md` (5 min)
- [ ] Read `REFACTORING_SUMMARY.md` (10 min)
- [ ] Skim `INDEX.md` for reference (5 min)

### Step 3: Understand the Changes
- [ ] Usernames moved from `gather.py` to `user_list.py`
- [ ] Database automatically created on first run
- [ ] All operations recorded in `users_data.db`
- [ ] Analytics tools available for reporting

### Step 4: Test Setup
```bash
# Try to import all modules
python -c "from database import UserDatabase; print('✓ Database module OK')"
python -c "from user_list import SEARCH_STRINGS; print(f'✓ User list OK ({len(SEARCH_STRINGS)} users)')"
python -c "from analytics import AnalyticsReporter; print('✓ Analytics module OK')"
```

## 🚀 First Run

### Step 1: Backup Important Data
```bash
# Make a backup before running for the first time (optional but recommended)
# This doesn't backup the script directory, just important data
```

### Step 2: Run Initial Process (Optional Test)
```bash
# You can run with limited users first to test
# Edit user_list.py and keep just 2-3 users, then run:
python gather.py

# Monitor the output
```

### Step 3: Check Results
```bash
# View the database was created
ls -lh users_data.db

# Generate a report
python analytics.py

# Should show statistics
```

### Step 4: Verify Database Content
```bash
# List all users in database
python database_manager.py list-users

# Check database info
python database_manager.py info
```

## 📊 Regular Usage

### Daily Operations
```bash
# Run the main processing
python gather.py

# Monitor what happened
python analytics.py
```

### Weekly Tasks
```bash
# Check specific user results
python analytics.py --user "john_doe"

# Create backup
python database_manager.py backup
```

### Monthly Maintenance
```bash
# Clean up old operations (60 days old)
python database_manager.py clean-old 60

# Export report
python analytics.py --export monthly_report.csv

# Verify database
python database_manager.py info
```

## 🔧 Customization Checklist

### Modifying User List
- [ ] Open `user_list.py`
- [ ] Add/remove usernames from `SEARCH_STRINGS`
- [ ] Save file
- [ ] Run `python gather.py` to import new users

### Adding New Search Location
- [ ] Open `gather.py`
- [ ] Find `SEARCH_LOCATIONS` dict
- [ ] Add new location: `"name": "/path/to/location"`
- [ ] Save and test

### Creating Custom Report
- [ ] Check `examples.py` for query patterns
- [ ] Modify or create new analytics method
- [ ] Add to `analytics.py` if permanent
- [ ] Test with `python analytics.py`

## 🐛 Troubleshooting Checklist

### Script Won't Start
- [ ] Check Python version: `python --version`
- [ ] Verify imports work: `python -c "from database import UserDatabase"`
- [ ] Check file paths are correct
- [ ] Verify read/write permissions

### Database Issues
- [ ] Backup database: `python database_manager.py backup`
- [ ] Check database status: `python database_manager.py info`
- [ ] Try restore if corrupted: `python database_manager.py restore <backup>`

### Files Not Moved
- [ ] Verify usernames in `user_list.py` are correct
- [ ] Check home folders exist: `/Volumes/T7` or `/Users/knight/Mac`
- [ ] Verify files actually exist in search locations
- [ ] Check error messages in analytics report

### Import Errors
- [ ] Verify all `.py` files in same directory
- [ ] Check for typos in imports
- [ ] Ensure `send2trash` is installed: `pip install send2trash`
- [ ] Try running from script directory

## 📈 Monitoring Checklist

### Track Success
- [ ] Run `python analytics.py` after each operation
- [ ] Check "OPERATION SUMMARY" section
- [ ] Monitor total files moved
- [ ] Watch for errors

### Check User Activity
- [ ] Run `python analytics.py --user "name"` for specific user
- [ ] Review "total_files_moved"
- [ ] Check "total_operations"
- [ ] Verify "last_operation_date"

### Monitor Database Health
- [ ] Run `python database_manager.py info` weekly
- [ ] Check file size isn't growing too fast
- [ ] Verify record counts match operations
- [ ] Keep backups updated

## 🔒 Backup Checklist

### Before Major Changes
- [ ] Backup database: `python database_manager.py backup`
- [ ] Verify backup was created: `ls -l backups/`
- [ ] Test restore works (optional): `python database_manager.py restore <path>`

### Regular Backups
- [ ] Weekly: `python database_manager.py backup`
- [ ] Archive old backups monthly
- [ ] Keep at least 4 recent backups
- [ ] Document backup dates

### Disaster Recovery
- [ ] Know location of backups: `./backups/`
- [ ] Test restore process quarterly
- [ ] Have documented recovery steps
- [ ] Keep offline copy if critical

## 📚 Learning Resources

### Quick References
- [ ] **QUICK_START.md** - Common commands
- [ ] **ARCHITECTURE.md** - System design
- [ ] **INDEX.md** - Complete reference
- [ ] **examples.py** - Code examples

### Deep Dives
- [ ] **REFACTORING_GUIDE.md** - Technical details
- [ ] **REFACTORING_SUMMARY.md** - What changed
- [ ] **database.py source** - Database implementation
- [ ] **analytics.py source** - Reporting implementation

### Interactive Learning
- [ ] Run `python examples.py` to see queries
- [ ] Try examples from `examples.py`
- [ ] Write custom SQL queries
- [ ] Explore database with SQLite browser

## ✨ Performance Tips

### Optimize Speed
- [ ] Clean old operations monthly: `python database_manager.py clean-old 60`
- [ ] Archive exported reports
- [ ] Use targeted queries for analysis
- [ ] Batch operations when possible

### Save Space
- [ ] Export CSV regularly
- [ ] Delete old operations periodically
- [ ] Clean up old backups
- [ ] Archive database snapshots

### Maintain Health
- [ ] Monitor database size: `python database_manager.py info`
- [ ] Create backups regularly
- [ ] Check for errors in operations
- [ ] Review error reports weekly

## 🎯 Next Steps After Setup

1. **Day 1:** Run `python gather.py`, check results with `python analytics.py`
2. **Day 2:** Explore database with SQL queries from `examples.py`
3. **Day 3:** Create first backup, set up routine
4. **Week 1:** Add any additional users to `user_list.py`
5. **Month 1:** Review statistics, adjust if needed
6. **Ongoing:** Run weekly, backup monthly, analyze as needed

## 🆘 Emergency Contacts / Help

### Common Issues & Quick Fixes

| Problem | Quick Fix |
|---------|-----------|
| "Module not found" | Check all files in same directory |
| "Database locked" | Close other connections or restart |
| "Permission denied" | Check read/write access to folder |
| "No home folder found" | Verify username exists in correct location |
| Database corrupted | Restore from backup: `python database_manager.py restore backups/*` |

### Additional Help

1. Check **examples.py** for similar use cases
2. Review **comments in code** for documentation
3. Read **REFACTORING_GUIDE.md** for deep technical info
4. Examine **database schema** documentation
5. Try direct SQL queries with `sqlite3`

## ✅ Final Verification

Before you start:

```bash
# All checks should return ✓

# Check Python
python --version

# Check dependencies
python -c "import send2trash; print('✓ send2trash')"
python -c "import sqlite3; print('✓ sqlite3')"

# Check files exist
test -f gather.py && echo "✓ gather.py"
test -f database.py && echo "✓ database.py"
test -f analytics.py && echo "✓ analytics.py"
test -f database_manager.py && echo "✓ database_manager.py"
test -f user_list.py && echo "✓ user_list.py"

# Check imports
python -c "from database import UserDatabase; print('✓ database import')"
python -c "from user_list import SEARCH_STRINGS; print('✓ user_list import')"
python -c "from analytics import AnalyticsReporter; print('✓ analytics import')"

# You're ready!
echo "✓ All systems go!"
```

Ready? Start with:
```bash
python gather.py
```

Then check results:
```bash
python analytics.py
```

🎉 You're all set!
