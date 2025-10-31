import sqlite3
import os
from datetime import datetime

class TestResultsDB:
    def __init__(self, db_path="test_results.db"):
        self.db_path = db_path
        self._create_table()
    
    def _create_table(self):
        """Create test results table if it doesn't exist"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS test_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                test_name TEXT NOT NULL,
                status TEXT NOT NULL,
                browser TEXT NOT NULL,
                url TEXT NOT NULL,
                execution_time TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                error_message TEXT,
                screenshot_path TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def insert_result(self, test_name, status, browser, url, execution_time, error_message=None, screenshot_path=None):
        """Insert test result into database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO test_results 
            (test_name, status, browser, url, execution_time, error_message, screenshot_path)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (test_name, status, browser, url, execution_time, error_message, screenshot_path))
        
        conn.commit()
        conn.close()
    
    def get_results(self):
        """Get all test results"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM test_results ORDER BY timestamp DESC')
        results = cursor.fetchall()
        
        conn.close()
        return results