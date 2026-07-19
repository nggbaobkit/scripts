"""
Database management utilities.
Provides tools for initializing, backing up, and maintaining the database.
"""

import sqlite3
import os
from datetime import datetime
import shutil


class DatabaseManager:
    """Tools for database management and maintenance."""
    
    def __init__(self, db_path: str = None):
        if db_path is None:
            # Use database in gather folder
            db_path = os.path.join(os.path.dirname(__file__), "users_data.db")
        self.db_path = db_path
    
    def backup_database(self, backup_dir: str = "backups"):
        """Create a backup of the current database."""
        if not os.path.exists(self.db_path):
            print(f"Database {self.db_path} not found.")
            return None
        
        os.makedirs(backup_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = os.path.join(backup_dir, f"users_data_backup_{timestamp}.db")
        
        shutil.copy2(self.db_path, backup_path)
        print(f"Database backed up to: {backup_path}")
        return backup_path
    
    def restore_database(self, backup_path: str):
        """Restore database from a backup."""
        if not os.path.exists(backup_path):
            print(f"Backup file {backup_path} not found.")
            return False
        
        # Create backup of current db before restoring
        if os.path.exists(self.db_path):
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            os.rename(self.db_path, f"{self.db_path}.pre_restore_{timestamp}")
            print(f"Current database backed up as: {self.db_path}.pre_restore_{timestamp}")
        
        shutil.copy2(backup_path, self.db_path)
        print(f"Database restored from: {backup_path}")
        return True
    
    def get_database_info(self) -> dict:
        """Get information about the database."""
        if not os.path.exists(self.db_path):
            return {"error": "Database not found"}
        
        file_size = os.path.getsize(self.db_path)
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Get counts
            cursor.execute("SELECT COUNT(*) FROM users")
            user_count = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM operations")
            operation_count = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM operation_details")
            detail_count = cursor.fetchone()[0]
            
            # Get database info
            cursor.execute("PRAGMA page_count")
            page_count = cursor.fetchone()[0]
            
            cursor.execute("PRAGMA page_size")
            page_size = cursor.fetchone()[0]
        
        return {
            "file_path": self.db_path,
            "file_size_bytes": file_size,
            "file_size_mb": round(file_size / (1024 * 1024), 2),
            "users_count": user_count,
            "operations_count": operation_count,
            "operation_details_count": detail_count,
            "page_count": page_count,
            "page_size": page_size,
            "created": datetime.fromtimestamp(os.path.getctime(self.db_path)),
            "modified": datetime.fromtimestamp(os.path.getmtime(self.db_path))
        }
    
    def print_database_info(self):
        """Print formatted database information."""
        info = self.get_database_info()
        
        if "error" in info:
            print(f"Error: {info['error']}")
            return
        
        print("\n" + "="*60)
        print("DATABASE INFORMATION")
        print("="*60)
        print(f"File Path:         {info['file_path']}")
        print(f"File Size:         {info['file_size_bytes']:,} bytes ({info['file_size_mb']} MB)")
        print(f"Users:             {info['users_count']}")
        print(f"Operations:        {info['operations_count']}")
        print(f"Operation Details: {info['operation_details_count']}")
        print(f"Page Count:        {info['page_count']}")
        print(f"Page Size:         {info['page_size']} bytes")
        print(f"Created:           {info['created']}")
        print(f"Modified:          {info['modified']}")
        print("="*60 + "\n")
    
    def delete_user_data(self, username: str, confirm: bool = False) -> bool:
        """Delete all data for a specific user."""
        if not confirm:
            print(f"WARNING: This will delete all data for user '{username}'")
            response = input("Type 'yes' to confirm: ")
            if response.lower() != 'yes':
                print("Operation cancelled.")
                return False
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Get user ID
            cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
            result = cursor.fetchone()
            
            if not result:
                print(f"[ERROR] User '{username}' not found in database.")
                return False
            
            user_id = result[0]
            
            # Get operation IDs
            cursor.execute("SELECT id FROM operations WHERE user_id = ?", (user_id,))
            operations = cursor.fetchall()
            
            # Delete operation details
            detail_count = 0
            for op_id in operations:
                cursor.execute("DELETE FROM operation_details WHERE operation_id = ?", (op_id[0],))
                detail_count += cursor.rowcount
            
            # Delete operations
            cursor.execute("DELETE FROM operations WHERE user_id = ?", (user_id,))
            op_count = cursor.rowcount
            
            # Delete user
            cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
            user_count = cursor.rowcount
            
            conn.commit()
            
            # Verify deletion
            cursor.execute("SELECT id FROM users WHERE id = ?", (user_id,))
            if cursor.fetchone():
                print(f"[ERROR] User still exists in database after deletion!")
                return False
        
        print(f"✓ Deleted user '{username}':")
        print(f"  - Details removed: {detail_count}")
        print(f"  - Operations removed: {op_count}")
        print(f"  - User record removed: {user_count}\n")
        return True
    
    def clean_old_operations(self, days: int = 30, confirm: bool = False) -> int:
        """Delete operations older than specified days."""
        if not confirm:
            print(f"WARNING: This will delete operations older than {days} days")
            response = input("Type 'yes' to confirm: ")
            if response.lower() != 'yes':
                print("Operation cancelled.")
                return 0
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Find old operations
            cursor.execute(f"""
                SELECT id FROM operations 
                WHERE operation_date < datetime('now', '-{days} days')
            """)
            old_ops = cursor.fetchall()
            
            # Delete operation details
            for op_id in old_ops:
                cursor.execute("DELETE FROM operation_details WHERE operation_id = ?", (op_id[0],))
            
            # Delete operations
            cursor.execute(f"""
                DELETE FROM operations 
                WHERE operation_date < datetime('now', '-{days} days')
            """)
            
            conn.commit()
        
        print(f"Deleted {len(old_ops)} operations older than {days} days")
        return len(old_ops)
    
    def list_all_users(self):
        """List all users in the database."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT u.username, COUNT(o.id) as operations, 
                       SUM(o.files_moved_count) as total_files,
                       MAX(o.operation_date) as last_op,
                       u.home_folder_path
                FROM users u
                LEFT JOIN operations o ON u.id = o.user_id
                GROUP BY u.id
                ORDER BY u.username
            """)
            
            results = cursor.fetchall()
        
        print("\n" + "="*130)
        print(f"{'Username':<40} {'Operations':>12} {'Files Moved':>12} {'Last Operation':<20} {'Home Folder Path':<40}")
        print("="*130)
        
        for username, ops, files, last_op, home_path in results:
            ops = ops or 0
            files = files or 0
            last_op = last_op or "Never"
            home_path = home_path or "Not set"
            print(f"{username:<40} {ops:>12} {files:>12} {last_op:<20} {home_path:<40}")
        
        print("="*130 + "\n")
    
    def list_users_detailed(self):
        """List all users with detailed information."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT u.username, u.home_folder_path, u.added_date,
                       COUNT(o.id) as total_operations,
                       COALESCE(SUM(o.files_moved_count), 0) as total_files_moved,
                       COALESCE(SUM(o.total_bytes_moved), 0) as total_bytes_moved,
                       MAX(o.operation_date) as last_operation_date
                FROM users u
                LEFT JOIN operations o ON u.id = o.user_id
                GROUP BY u.id
                ORDER BY u.username
            """)
            
            results = cursor.fetchall()
        
        print("\n" + "="*140)
        print("DETAILED USER INFORMATION")
        print("="*140)
        
        for username, home_path, added_date, ops, files, bytes_moved, last_op in results:
            print(f"\nUsername:           {username}")
            print(f"Home Folder:        {home_path if home_path else 'Not set'}")
            print(f"Added Date:         {added_date}")
            print(f"Total Operations:   {ops}")
            print(f"Total Files Moved:  {files}")
            print(f"Total Data Moved:   {self._format_bytes(bytes_moved)}")
            print(f"Last Operation:     {last_op if last_op else 'Never'}")
            print("-" * 140)
        
        print("="*140 + "\n")
    
    def _format_bytes(self, bytes_count: int) -> str:
        """Format bytes to human-readable format."""
        if bytes_count is None:
            return "0 B"
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if bytes_count < 1024:
                return f"{bytes_count:.2f} {unit}"
            bytes_count /= 1024
        return f"{bytes_count:.2f} PB"


if __name__ == "__main__":
    import sys
    
    manager = DatabaseManager()
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "info":
            manager.print_database_info()
        
        elif command == "backup":
            backup_dir = sys.argv[2] if len(sys.argv) > 2 else "backups"
            manager.backup_database(backup_dir)
        
        elif command == "restore":
            if len(sys.argv) < 3:
                print("Usage: python database_manager.py restore <backup_path>")
                sys.exit(1)
            manager.restore_database(sys.argv[2])
        
        elif command == "delete-user":
            if len(sys.argv) < 3:
                print("Usage: python database_manager.py delete-user <username>")
                sys.exit(1)
            manager.delete_user_data(sys.argv[2])
        
        elif command == "clean-old":
            days = int(sys.argv[2]) if len(sys.argv) > 2 else 30
            manager.clean_old_operations(days)
        
        elif command == "list-users":
            manager.list_all_users()
        
        elif command == "list-users-detailed":
            manager.list_users_detailed()
        
        else:
            print("Unknown command:", command)
    
    else:
        print("Database Management Utility")
        print("\nUsage:")
        print("  python database_manager.py info                    # Show database info")
        print("  python database_manager.py backup [dir]            # Backup database")
        print("  python database_manager.py restore <backup_path>   # Restore from backup")
        print("  python database_manager.py list-users              # List all users with paths")
        print("  python database_manager.py list-users-detailed     # List users with detailed info")
        print("  python database_manager.py delete-user <username>  # Delete user data")
        print("  python database_manager.py clean-old [days]        # Clean old operations (default: 30 days)")
