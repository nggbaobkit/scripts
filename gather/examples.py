"""
Example queries and usage patterns for the refactored system.
Copy and adapt these examples for your own analysis.
"""

import sqlite3
from database import UserDatabase
from analytics import AnalyticsReporter

# ============================================================================
# EXAMPLE 1: Basic Database Queries
# ============================================================================

def example_basic_queries():
    """Basic database query examples."""
    
    with sqlite3.connect("users_data.db") as conn:
        cursor = conn.cursor()
        
        # Get all users
        cursor.execute("SELECT username FROM users ORDER BY username")
        users = cursor.fetchall()
        print(f"Total users: {len(users)}")
        
        # Get total files moved across all users
        cursor.execute("SELECT SUM(files_moved_count) FROM operations")
        total_files = cursor.fetchone()[0] or 0
        print(f"Total files moved: {total_files}")
        
        # Get average operation time
        cursor.execute("""
            SELECT 
                COUNT(*) as total_ops,
                AVG(files_moved_count) as avg_files_per_op,
                SUM(total_bytes_moved) as total_bytes
            FROM operations
            WHERE status = 'success'
        """)
        stats = cursor.fetchone()
        print(f"Operations: {stats[0]}, Avg files: {stats[1]:.2f}, Total bytes: {stats[2]}")


# ============================================================================
# EXAMPLE 2: Using the Database Class
# ============================================================================

def example_database_class():
    """Using the UserDatabase class."""
    
    db = UserDatabase()
    
    # Get all users
    all_users = db.get_all_users()
    print(f"Users in database: {len(all_users)}")
    
    # Get stats for a specific user
    stats = db.get_user_stats("john_doe")
    if stats:
        print(f"\nStats for john_doe:")
        print(f"  Files moved: {stats['total_files_moved']}")
        print(f"  Operations: {stats['total_operations']}")
        print(f"  Last operation: {stats['last_operation_date']}")
    
    # Get overall summary
    summary = db.get_summary_report()
    print(f"\nOverall summary:")
    print(f"  Total users: {summary['total_users']}")
    print(f"  Total operations: {summary['total_operations']}")
    print(f"  Files moved: {summary['total_files_moved']}")


# ============================================================================
# EXAMPLE 3: Using Analytics Reporter
# ============================================================================

def example_analytics():
    """Using the AnalyticsReporter class."""
    
    reporter = AnalyticsReporter()
    
    # Print full summary
    reporter.print_summary()
    
    # Print specific user
    reporter.print_user_details("john_doe")
    
    # Export to CSV
    reporter.export_csv("my_report.csv")
    
    # Get top users
    top_10 = reporter.top_users_by_files_moved(10)
    print("Top 10 users by files moved:")
    for i, (username, files) in enumerate(top_10, 1):
        print(f"  {i}. {username}: {files} files")


# ============================================================================
# EXAMPLE 4: Advanced SQL Queries
# ============================================================================

def example_advanced_queries():
    """Advanced SQL query examples."""
    
    with sqlite3.connect("users_data.db") as conn:
        cursor = conn.cursor()
        
        # Users with no operations yet
        print("Users with no operations:")
        cursor.execute("""
            SELECT u.username
            FROM users u
            LEFT JOIN operations o ON u.id = o.user_id
            WHERE o.id IS NULL
            ORDER BY u.username
        """)
        for row in cursor.fetchall():
            print(f"  - {row[0]}")
        
        # Files moved by location
        print("\nFiles moved by source location:")
        cursor.execute("""
            SELECT source_location, COUNT(*) as count, SUM(file_size) as total_size
            FROM operation_details
            GROUP BY source_location
            ORDER BY count DESC
        """)
        for location, count, size in cursor.fetchall():
            print(f"  {location}: {count} files ({size:,} bytes)")
        
        # Operations with errors
        print("\nOperations with errors:")
        cursor.execute("""
            SELECT u.username, o.operation_date, o.error_message
            FROM operations o
            JOIN users u ON o.user_id = u.id
            WHERE o.status = 'error'
            ORDER BY o.operation_date DESC
        """)
        for username, date, error in cursor.fetchall():
            print(f"  {username} ({date}): {error}")
        
        # Most renamed files
        print("\nUsers with most renamed files:")
        cursor.execute("""
            SELECT u.username, COUNT(*) as renamed_count
            FROM operation_details od
            JOIN operations o ON od.operation_id = o.id
            JOIN users u ON o.user_id = u.id
            WHERE od.was_renamed = 1
            GROUP BY u.id
            ORDER BY renamed_count DESC
            LIMIT 10
        """)
        for username, count in cursor.fetchall():
            print(f"  {username}: {count} files renamed")


# ============================================================================
# EXAMPLE 5: Analysis and Insights
# ============================================================================

def example_insights():
    """Generate insights from the data."""
    
    with sqlite3.connect("users_data.db") as conn:
        cursor = conn.cursor()
        
        # Success rate
        cursor.execute("""
            SELECT 
                status,
                COUNT(*) as count,
                ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER(), 2) as percentage
            FROM operations
            GROUP BY status
        """)
        print("Operation success rate:")
        for status, count, percentage in cursor.fetchall():
            print(f"  {status}: {count} ({percentage}%)")
        
        # Average files per user
        cursor.execute("""
            SELECT 
                ROUND(AVG(files_per_user), 2) as avg_files
            FROM (
                SELECT SUM(files_moved_count) as files_per_user
                FROM operations
                GROUP BY user_id
            )
        """)
        avg = cursor.fetchone()[0]
        print(f"\nAverage files per user: {avg}")
        
        # Most recently active users
        print("\nMost recently active users:")
        cursor.execute("""
            SELECT u.username, MAX(o.operation_date) as last_operation, COUNT(*) as op_count
            FROM users u
            JOIN operations o ON u.id = o.user_id
            GROUP BY u.id
            ORDER BY last_operation DESC
            LIMIT 5
        """)
        for username, date, count in cursor.fetchall():
            print(f"  {username}: {date} ({count} operations)")


# ============================================================================
# EXAMPLE 6: Custom Reports
# ============================================================================

def example_custom_report():
    """Create a custom report."""
    
    with sqlite3.connect("users_data.db") as conn:
        cursor = conn.cursor()
        
        # Get all data
        cursor.execute("""
            SELECT 
                u.username,
                COUNT(o.id) as total_operations,
                SUM(o.files_moved_count) as total_files,
                SUM(o.total_bytes_moved) as total_bytes,
                SUM(CASE WHEN o.status = 'error' THEN 1 ELSE 0 END) as errors,
                MAX(o.operation_date) as last_operation
            FROM users u
            LEFT JOIN operations o ON u.id = o.user_id
            GROUP BY u.id
            ORDER BY total_files DESC NULLS LAST
        """)
        
        print("\n" + "="*100)
        print("CUSTOM REPORT: User Activity Summary")
        print("="*100)
        print(f"{'Username':<30} {'Operations':>12} {'Files':>10} {'Bytes':>15} {'Errors':>8} {'Last Op':<20}")
        print("-"*100)
        
        for username, ops, files, bytes_moved, errors, last_op in cursor.fetchall():
            ops = ops or 0
            files = files or 0
            bytes_moved = bytes_moved or 0
            errors = errors or 0
            last_op = last_op or "Never"
            
            # Format bytes
            if bytes_moved > 1024*1024*1024:
                bytes_str = f"{bytes_moved/(1024*1024*1024):.2f} GB"
            elif bytes_moved > 1024*1024:
                bytes_str = f"{bytes_moved/(1024*1024):.2f} MB"
            else:
                bytes_str = f"{bytes_moved/(1024):.2f} KB"
            
            print(f"{username:<30} {ops:>12} {files:>10} {bytes_str:>15} {errors:>8} {last_op:<20}")
        
        print("="*100 + "\n")


# ============================================================================
# EXAMPLE 7: Data Export
# ============================================================================

def example_export():
    """Export data in various formats."""
    
    import csv
    import json
    from datetime import datetime
    
    db = UserDatabase()
    reporter = AnalyticsReporter()
    
    # CSV Export (already built-in)
    reporter.export_csv(f"report_{datetime.now().strftime('%Y%m%d')}.csv")
    
    # JSON Export (custom)
    all_users = db.get_all_users()
    data = {
        'exported_at': datetime.now().isoformat(),
        'users': []
    }
    
    for user_id, username in all_users:
        stats = db.get_user_stats(username)
        if stats:
            data['users'].append({
                'username': username,
                'added_date': stats['added_date'],
                'total_operations': stats['total_operations'],
                'total_files_moved': stats['total_files_moved'],
                'total_bytes_moved': stats['total_bytes_moved']
            })
    
    with open('users_export.json', 'w') as f:
        json.dump(data, f, indent=2)
    
    print("Exported data to:")
    print("  - report_*.csv")
    print("  - users_export.json")


# ============================================================================
# Run Examples
# ============================================================================

if __name__ == "__main__":
    print("Example 1: Basic Queries")
    print("-" * 60)
    example_basic_queries()
    
    print("\n\nExample 2: Database Class")
    print("-" * 60)
    example_database_class()
    
    print("\n\nExample 3: Analytics")
    print("-" * 60)
    # example_analytics()  # Uncomment to run
    
    print("\n\nExample 4: Advanced Queries")
    print("-" * 60)
    example_advanced_queries()
    
    print("\n\nExample 5: Insights")
    print("-" * 60)
    example_insights()
    
    print("\n\nExample 6: Custom Report")
    print("-" * 60)
    example_custom_report()
    
    # print("\n\nExample 7: Export")
    # print("-" * 60)
    # example_export()
