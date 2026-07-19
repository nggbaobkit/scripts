# Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     USER INTERACTION LAYER                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  gather.py              analytics.py        database_manager.py  │
│  (Processing)           (Reporting)         (Maintenance)       │
│  ──────────              ────────────        ────────────────    │
│  • Run operations       • Summary reports   • Backup/Restore    │
│  • Move files           • User details      • List users        │
│  • Record stats         • Top users         • Clean old data    │
│  • Handle errors        • CSV export        • Delete users      │
│                                                                   │
└────────────────┬──────────────────┬───────────────┬─────────────┘
                 │                  │               │
                 └──────────────────┴───────────────┘
                          │
        ┌─────────────────▼─────────────────┐
        │     DATABASE LAYER                 │
        ├────────────────────────────────────┤
        │                                    │
        │   database.py (DatabaseClass)     │
        │   ───────────────────────────      │
        │   • User management                │
        │   • Operation tracking            │
        │   • Statistics queries            │
        │   • Data persistence              │
        │                                    │
        └───────────────┬────────────────────┘
                        │
        ┌───────────────▼────────────────────┐
        │   SQLite Database                  │
        ├────────────────────────────────────┤
        │                                    │
        │  users                operations   │
        │  ─────────────      ──────────────  │
        │  • username         • user_id      │
        │  • added_date       • files_moved  │
        │  • notes            • bytes_moved  │
        │                     • status       │
        │                     • errors       │
        │                                    │
        │         operation_details          │
        │         ──────────────────        │
        │         • file_name               │
        │         • file_size               │
        │         • source_location         │
        │         • destination             │
        │         • was_renamed             │
        │                                    │
        └────────────────────────────────────┘
```

## Data Flow

```
┌─────────────────┐
│  user_list.py   │  Static list of usernames
│  (SEARCH_       │
│   STRINGS)      │
└────────┬────────┘
         │
         │ Imported by
         │
         ▼
┌─────────────────────────────────────┐
│        gather.py                     │
│    Main Processing Script            │
├──────────────────────────────────────┤
│                                      │
│  For each user:                     │
│  1. Create operation record          │
│  2. Search for files                 │
│  3. Find orphaned files              │
│  4. Move to home folder              │
│  5. Update operation stats           │
│  6. Record file details              │
│                                      │
└─────────────┬──────────────────────┘
              │
              │ Stores data via
              │
              ▼
┌─────────────────────────────────────┐
│     database.py                      │
│   Database Interface Layer           │
├──────────────────────────────────────┤
│                                      │
│  • create_operation()               │
│  • update_operation()               │
│  • add_operation_detail()           │
│  • get_user_stats()                 │
│  • get_summary_report()             │
│                                      │
└─────────────┬──────────────────────┘
              │
              │ Reads/Writes to
              │
              ▼
┌─────────────────────────────────────┐
│    users_data.db                     │
│  SQLite Database                     │
└──────────────────────────────────────┘
              │
              │ Queried by
              │
    ┌─────────┴──────────┐
    │                    │
    ▼                    ▼
analytics.py      database_manager.py
(Reports)         (Maintenance)
────────────      ─────────────────
• Summary         • Backup
• Top users       • Restore
• User details    • Cleanup
• CSV export      • List users
```

## Module Dependencies

```
gather.py
├── os
├── shutil
├── send2trash
├── cleanup_folder (existing)
├── find (existing)
├── database ─────────┐
└── user_list        │
                     │
analytics.py         │
├── sqlite3 ◄────────┤
├── database ◄───────┤
└── csv              │
                     │
database_manager.py  │
├── sqlite3 ◄────────┤
├── shutil           │
└── datetime         │
                     │
database.py ─────────┘
├── sqlite3
├── datetime
└── typing
```

## Processing Flow

```
START
  │
  ├─► Load user_list.SEARCH_STRINGS
  │
  └─► For each username:
        │
        ├─► db.create_operation(user_id)
        │
        ├─► get_home_folder(username)
        │
        ├─► Search locations:
        │   ├─ downloads
        │   ├─ 2023_temp
        │   ├─ 2024_temp
        │   ├─ 2024_april
        │   ├─ 2024_sep
        │   └─ 2025_mar
        │
        ├─► Find orphaned files (not in home_folder)
        │
        └─► For each orphan file:
              │
              ├─► shutil.copy() to home_folder
              │
              ├─► send2trash() original
              │
              ├─► db.add_operation_detail()
              │
              └─► Track stats (size, rename, etc)
              
        ├─► db.update_operation() with final stats
        │
        └─► Print operation summary

  │
  ├─► db.get_summary_report()
  │
  ├─► Print overall summary
  │
  └─► cleanup_empty(downloads)

END
```

## Statistics Collection

```
Per Operation:
├─ operation_date (TIMESTAMP)
├─ files_found_count (INT)
├─ orphans_found_count (INT)
├─ files_moved_count (INT)
├─ total_bytes_moved (INT)
├─ status (success/error)
└─ error_message (if error)

Per File Movement:
├─ source_location (downloads, 2023_temp, etc)
├─ file_name (original name)
├─ file_size (bytes)
├─ was_renamed (boolean)
└─ destination (final path)

Aggregated Per User:
├─ total_operations
├─ total_files_moved
├─ total_files_found
├─ total_orphans_found
├─ total_bytes_moved
└─ last_operation_date
```

## Reporting Pipeline

```
                SQLite Database
                      │
        ┌─────────────┼─────────────┐
        │             │             │
        ▼             ▼             ▼
        
    analytics.py   examples.py   Custom Queries
    ────────────    ──────────    ─────────────
    │               │             │
    ├─ Summary      ├─ Examples   └─ Direct SQL
    ├─ Users        └─ Patterns   
    ├─ Top stats
    ├─ Recent ops
    ├─ Errors
    └─ CSV export
    
        │             │             │
        └─────────────┼─────────────┘
                      │
            ┌─────────┴─────────┐
            │                   │
            ▼                   ▼
        Console Output      CSV File
        ──────────────      ────────
        • Formatted         • Importable
        • Summary           • Archival
        • Real-time         • Analysis
```

## Key Features

### ✅ Data Persistence
- All operations recorded in database
- Historical data available
- Trends analyzable

### ✅ Comprehensive Tracking
- Per-file details
- Location tracking
- Rename detection
- Error recording

### ✅ Multiple Reports
- Summary statistics
- User-specific reports
- Top performers
- Error tracking
- CSV export

### ✅ Database Management
- Automatic backup
- Restore capability
- Data cleanup
- Info queries

### ✅ Easy Maintenance
- Simple user list
- Separated concerns
- Well-documented
- Example code

## Scaling Characteristics

```
Users:          0 → 100+ supported
                └─ Database scales easily

Operations:     Unlimited
                └─ Historical data kept indefinitely

Storage:        Minimal overhead
                └─ SQLite very efficient

Query Speed:    O(1) to O(n log n)
                └─ Fast even with large datasets

Memory Usage:   Constant
                └─ Streaming operations
```
