# User Skip Logic - Documentation

## What Changed

Modified `main.py` to skip processing users that exist in the database but are no longer in `user_list.py`.

## How It Works

### Before
Every user in `user_list.py` would be processed, regardless of whether they were previously removed.

### After
When `main.py` runs:
1. Loads all users from `user_list.py` 
2. Creates a set of current users for fast lookup
3. **For each user in the list:**
   - If user is in `user_list.py` → Process normally
   - If user is NOT in `user_list.py` → **SKIP** with message

## Example Scenario

### Scenario: Remove a user from processing

**Step 1: Edit `user_list.py`**
```python
SEARCH_STRINGS = [
    "user1",
    "user2",
    # "user3",  # ← Commented out to skip
    "user4",
]
```

**Step 2: Run `main.py`**
```
Processing: user1...
Home folder: /Volumes/T7 Shield/T7-All/user1
...

Processing: user2...
[SKIPPED] User not in current user list

Processing: user3...
...
```

**What happens:**
- ✅ `user1` is processed normally
- ⏭️ `user2` is skipped (not in current list)
- ✅ `user3` is processed normally

## Database Impact

- ✅ User's existing data remains in database (not deleted)
- ✅ No new operations recorded for skipped users
- ✅ Historical data preserved for future analysis

## Use Cases

### 1. Temporary Pause
Skip processing a user without losing their history:
```python
# Temporarily skip this user
# "problem_user",
```

### 2. Clean Maintenance
Remove users you no longer want to track:
```python
# Removed - user no longer needed
# "old_user1",
# "old_user2",
```

### 3. Selective Processing
Process only specific users:
```python
SEARCH_STRINGS = [
    "user1",
    "user2",
    # Only these two will be processed
    # All others skipped
]
```

## Implementation Details

```python
# Convert to set for O(1) lookup performance
current_users_set = set(SEARCH_STRINGS)

for search_string in SEARCH_STRINGS:
    # Skip if not in current list
    if search_string not in current_users_set:
        print(f"  [SKIPPED] User not in current user list\n")
        continue
    
    # Process user normally...
```

## Console Output

When a user is skipped, you'll see:
```
Processing: username...
  [SKIPPED] User not in current user list

```

## Notes

- The skip check happens BEFORE database operations
- Very efficient - uses set lookup (O(1) time)
- Skipped users are not deleted from database
- You can still manually delete users with: `python database_manager.py delete-user "username"`
- To resume processing a skipped user, just add them back to `user_list.py`

## Comparison with Deletion

| Action | Data in DB | Future Processing |
|--------|-----------|-------------------|
| **Skip** (remove from list) | Preserved | Re-add to list to resume |
| **Delete** (database_manager) | Removed | Must add as new user |

## Troubleshooting

**Q: I removed a user but it's still being processed**
A: Make sure you saved the `user_list.py` file. The skip check uses the loaded list from file.

**Q: Why skip instead of delete?**
A: Skipping preserves historical data while deletion removes everything. Choose based on your needs.

**Q: Can I see which users were skipped?**
A: Yes, check the console output for `[SKIPPED]` messages, or look at `user_list.py` comments.
