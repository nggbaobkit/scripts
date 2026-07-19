import sqlite3
from datetime import datetime
from typing import List, Dict, Optional, Tuple
import os

class UserDatabase:
    """Manages user and operation data using SQLite."""
    
    def __init__(self, db_path: str = "users_data.db"):
        self.db_path = db_path
        self.init_db()
    
    def init_db(self):
        """Initialize the database schema."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Users table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    home_folder_path TEXT,
                    added_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    notes TEXT
                )
            ''')
            
            # Add home_folder_path column if it doesn't exist (for existing databases)
            cursor.execute("PRAGMA table_info(users)")
            columns = [column[1] for column in cursor.fetchall()]
            if 'home_folder_path' not in columns:
                cursor.execute('ALTER TABLE users ADD COLUMN home_folder_path TEXT')
            
            # ...existing code...
            
            # Operations table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS operations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    operation_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    files_moved_count INTEGER DEFAULT 0,
                    files_found_count INTEGER DEFAULT 0,
                    orphans_found_count INTEGER DEFAULT 0,
                    total_bytes_moved INTEGER DEFAULT 0,
                    status TEXT DEFAULT 'pending',
                    error_message TEXT,
                    FOREIGN KEY (user_id) REFERENCES users (id)
                )
            ''')
            
            # Operations detail table (for granular tracking)
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS operation_details (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    operation_id INTEGER NOT NULL,
                    source_location TEXT,
                    file_name TEXT,
                    file_size INTEGER,
                    was_renamed BOOLEAN DEFAULT 0,
                    destination TEXT,
                    FOREIGN KEY (operation_id) REFERENCES operations (id)
                )
            ''')
            
            conn.commit()
    
    def add_user(self, username: str, notes: str = "") -> int:
        """Add a new user to the database. Returns user_id."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            try:
                cursor.execute(
                    'INSERT INTO users (username, notes) VALUES (?, ?)',
                    (username, notes)
                )
                conn.commit()
                return cursor.lastrowid
            except sqlite3.IntegrityError:
                # User already exists, return existing id
                cursor.execute('SELECT id FROM users WHERE username = ?', (username,))
                return cursor.fetchone()[0]
    
    def update_user_home_folder(self, username: str, home_folder_path: str) -> None:
        """Update the home folder path for a user."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                'UPDATE users SET home_folder_path = ? WHERE username = ?',
                (home_folder_path, username)
            )
            conn.commit()
    
    def add_users_batch(self, usernames: List[str]) -> None:
        """Add multiple users at once."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            for username in usernames:
                try:
                    cursor.execute(
                        'INSERT INTO users (username) VALUES (?)',
                        (username,)
                    )
                except sqlite3.IntegrityError:
                    pass  # User already exists
            conn.commit()
    
    def get_user_id(self, username: str) -> Optional[int]:
        """Get user ID by username."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT id FROM users WHERE username = ?', (username,))
            result = cursor.fetchone()
            return result[0] if result else None
    
    def create_operation(self, user_id: int) -> int:
        """Create a new operation record. Returns operation_id."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO operations (user_id) VALUES (?)',
                (user_id,)
            )
            conn.commit()
            return cursor.lastrowid
    
    def update_operation(self, operation_id: int, **kwargs) -> None:
        """Update operation record with statistics."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Build dynamic update query
            allowed_fields = {
                'files_moved_count', 'files_found_count', 'orphans_found_count',
                'total_bytes_moved', 'status', 'error_message'
            }
            fields_to_update = {k: v for k, v in kwargs.items() if k in allowed_fields}
            
            if fields_to_update:
                set_clause = ', '.join(f"{k} = ?" for k in fields_to_update.keys())
                values = list(fields_to_update.values()) + [operation_id]
                
                cursor.execute(
                    f'UPDATE operations SET {set_clause} WHERE id = ?',
                    values
                )
                conn.commit()
    
    def add_operation_detail(self, operation_id: int, source_location: str,
                           file_name: str, file_size: int, was_renamed: bool,
                           destination: str) -> None:
        """Add detailed information about a moved file."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO operation_details
                (operation_id, source_location, file_name, file_size, was_renamed, destination)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (operation_id, source_location, file_name, file_size, was_renamed, destination))
            conn.commit()
    
    def get_user_stats(self, username: str) -> Dict:
        """Get statistics for a specific user."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Get user
            cursor.execute('SELECT id, added_date FROM users WHERE username = ?', (username,))
            user_result = cursor.fetchone()
            if not user_result:
                return None
            
            user_id, added_date = user_result
            
            # Get aggregated stats
            cursor.execute('''
                SELECT
                    COUNT(*) as total_operations,
                    SUM(files_moved_count) as total_files_moved,
                    SUM(files_found_count) as total_files_found,
                    SUM(orphans_found_count) as total_orphans,
                    SUM(total_bytes_moved) as total_bytes_moved,
                    MAX(operation_date) as last_operation_date
                FROM operations
                WHERE user_id = ?
            ''', (user_id,))
            
            stats = cursor.fetchone()
            
            return {
                'username': username,
                'added_date': added_date,
                'total_operations': stats[0] or 0,
                'total_files_moved': stats[1] or 0,
                'total_files_found': stats[2] or 0,
                'total_orphans': stats[3] or 0,
                'total_bytes_moved': stats[4] or 0,
                'last_operation_date': stats[5]
            }
    
    def get_all_users(self) -> List[Tuple[int, str]]:
        """Get all users from the database."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT id, username FROM users ORDER BY username')
            return cursor.fetchall()
    
    def get_all_users_detailed(self) -> List[Dict]:
        """Get all users with detailed information."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT 
                    u.id,
                    u.username,
                    u.home_folder_path,
                    u.added_date,
                    COUNT(o.id) as total_operations,
                    COALESCE(SUM(o.files_moved_count), 0) as total_files_moved,
                    COALESCE(SUM(o.total_bytes_moved), 0) as total_bytes_moved,
                    MAX(o.operation_date) as last_operation_date
                FROM users u
                LEFT JOIN operations o ON u.id = o.user_id
                GROUP BY u.id
                ORDER BY u.username
            ''')
            
            columns = ['id', 'username', 'home_folder_path', 'added_date', 
                      'total_operations', 'total_files_moved', 'total_bytes_moved', 
                      'last_operation_date']
            
            results = []
            for row in cursor.fetchall():
                results.append(dict(zip(columns, row)))
            
            return results
    
    def export_users_to_list(self) -> List[str]:
        """Export all usernames as a simple list."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT username FROM users ORDER BY username')
            return [row[0] for row in cursor.fetchall()]
    
    def get_summary_report(self) -> Dict:
        """Get overall summary statistics."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT
                    COUNT(DISTINCT user_id) as total_users,
                    COUNT(*) as total_operations,
                    SUM(files_moved_count) as total_files_moved,
                    SUM(total_bytes_moved) as total_bytes_moved,
                    AVG(files_moved_count) as avg_files_per_operation
                FROM operations
            ''')
            
            stats = cursor.fetchone()
            
            return {
                'total_users': stats[0] or 0,
                'total_operations': stats[1] or 0,
                'total_files_moved': stats[2] or 0,
                'total_bytes_moved': stats[3] or 0,
                'avg_files_per_operation': stats[4] or 0
            }
