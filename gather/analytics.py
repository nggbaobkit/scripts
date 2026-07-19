"""
Analytics and reporting tools for user and operation data.
Provides various reports and statistics from the database.
"""

from database import UserDatabase
from datetime import datetime, timedelta
import sqlite3
import os


class AnalyticsReporter:
    """Generate various reports from the database."""
    
    def __init__(self, db_path: str = None):
        if db_path is None:
            # Use database in gather folder
            db_path = os.path.join(os.path.dirname(__file__), "users_data.db")
        self.db = UserDatabase(db_path)
    
    def top_users_by_files_moved(self, limit: int = 10) -> list:
        """Get top users by number of files moved."""
        with sqlite3.connect(self.db.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT u.username, SUM(o.files_moved_count) as total_files
                FROM users u
                JOIN operations o ON u.id = o.user_id
                GROUP BY u.id
                ORDER BY total_files DESC
                LIMIT ?
            ''', (limit,))
            return cursor.fetchall()
    
    def top_users_by_bytes(self, limit: int = 10) -> list:
        """Get top users by total bytes moved."""
        with sqlite3.connect(self.db.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT u.username, SUM(o.total_bytes_moved) as total_bytes
                FROM users u
                JOIN operations o ON u.id = o.user_id
                GROUP BY u.id
                ORDER BY total_bytes DESC
                LIMIT ?
            ''', (limit,))
            return cursor.fetchall()
    
    def recent_operations(self, limit: int = 20) -> list:
        """Get most recent operations."""
        with sqlite3.connect(self.db.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT u.username, o.operation_date, o.files_moved_count, 
                       o.total_bytes_moved, o.status
                FROM users u
                JOIN operations o ON u.id = o.user_id
                ORDER BY o.operation_date DESC
                LIMIT ?
            ''', (limit,))
            return cursor.fetchall()
    
    def users_with_errors(self) -> list:
        """Get users that had errors during operations."""
        with sqlite3.connect(self.db.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT DISTINCT u.username, COUNT(*) as error_count,
                       MAX(o.operation_date) as last_error
                FROM users u
                JOIN operations o ON u.id = o.user_id
                WHERE o.status = 'error'
                GROUP BY u.id
                ORDER BY error_count DESC
            ''')
            return cursor.fetchall()
    
    def format_bytes(self, bytes_count: int) -> str:
        """Format bytes to human-readable format."""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if bytes_count < 1024:
                return f"{bytes_count:.2f} {unit}"
            bytes_count /= 1024
        return f"{bytes_count:.2f} PB"
    
    def print_summary(self):
        """Print a comprehensive summary report."""
        print("\n" + "="*70)
        print("USER AND OPERATION SUMMARY REPORT")
        print("="*70 + "\n")
        
        # Overall stats
        summary = self.db.get_summary_report()
        print("OVERALL STATISTICS:")
        print(f"  Total Users: {summary['total_users']}")
        print(f"  Total Operations: {summary['total_operations']}")
        print(f"  Total Files Moved: {summary['total_files_moved']}")
        print(f"  Total Data Moved: {self.format_bytes(summary['total_bytes_moved'])}")
        print(f"  Avg Files per Operation: {summary['avg_files_per_operation']:.2f}\n")
        
        # Top users by files
        print("TOP 10 USERS BY FILES MOVED:")
        top_files = self.top_users_by_files_moved(10)
        for i, (username, files) in enumerate(top_files, 1):
            print(f"  {i:2d}. {username:30s} - {files:5d} files")
        print()
        
        # Top users by bytes
        print("TOP 10 USERS BY DATA MOVED:")
        top_bytes = self.top_users_by_bytes(10)
        for i, (username, bytes_count) in enumerate(top_bytes, 1):
            print(f"  {i:2d}. {username:30s} - {self.format_bytes(bytes_count)}")
        print()
        
        # Recent operations
        print("RECENT OPERATIONS (Last 10):")
        recent = self.recent_operations(10)
        for username, op_date, files, bytes_count, status in recent:
            status_symbol = "✓" if status == "success" else "✗"
            print(f"  {status_symbol} {username:30s} | {op_date:19s} | {files:3d} files | {self.format_bytes(bytes_count)}")
        print()
        
        # Error report
        errors = self.users_with_errors()
        if errors:
            print("USERS WITH ERRORS:")
            for username, error_count, last_error in errors:
                print(f"  {username:30s} - {error_count:2d} errors (last: {last_error})")
        else:
            print("NO ERRORS RECORDED")
        
        print("\n" + "="*70 + "\n")
    
    def print_user_details(self, username: str):
        """Print detailed statistics for a specific user."""
        stats = self.db.get_user_stats(username)
        
        if not stats:
            print(f"User '{username}' not found in database.")
            return
        
        print("\n" + "="*70)
        print(f"USER DETAILS: {username}")
        print("="*70 + "\n")
        
        print(f"Added Date:        {stats['added_date']}")
        print(f"Total Operations:  {stats['total_operations']}")
        print(f"Total Files Moved: {stats['total_files_moved']}")
        print(f"Total Files Found: {stats['total_files_found']}")
        print(f"Total Orphans:     {stats['total_orphans']}")
        print(f"Total Data Moved:  {self.format_bytes(stats['total_bytes_moved'])}")
        if stats['last_operation_date']:
            print(f"Last Operation:    {stats['last_operation_date']}")
        
        print("\n" + "="*70 + "\n")
    
    def export_csv(self, output_file: str = "report.csv"):
        """Export all user statistics to CSV."""
        import csv
        
        all_users = self.db.get_all_users()
        
        with open(output_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([
                'Username', 'Added Date', 'Total Operations', 
                'Total Files Moved', 'Total Data Moved (Bytes)', 
                'Last Operation Date'
            ])
            
            for user_id, username in all_users:
                stats = self.db.get_user_stats(username)
                if stats:
                    writer.writerow([
                        username,
                        stats['added_date'],
                        stats['total_operations'],
                        stats['total_files_moved'],
                        stats['total_bytes_moved'],
                        stats['last_operation_date'] or 'Never'
                    ])
        
        print(f"Report exported to {output_file}")


if __name__ == "__main__":
    import sys
    
    reporter = AnalyticsReporter()
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "--user" and len(sys.argv) > 2:
            reporter.print_user_details(sys.argv[2])
        elif sys.argv[1] == "--export":
            output_file = sys.argv[2] if len(sys.argv) > 2 else "report.csv"
            reporter.export_csv(output_file)
        else:
            print("Usage:")
            print("  python analytics.py                    # Print summary report")
            print("  python analytics.py --user <username>  # Print user details")
            print("  python analytics.py --export [file]    # Export to CSV")
    else:
        reporter.print_summary()
