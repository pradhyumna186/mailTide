"""
Database operations for storing and retrieving email data.
"""
import sqlite3
import json
from typing import List, Dict, Any, Optional
from datetime import datetime
from models import Email, CategorizedEmail, EmailCategory, EmailStats

class DatabaseManager:
    """Manages database operations for email data."""
    
    def __init__(self, db_path: str = "mailtide.db"):
        """Initialize database manager."""
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize database tables."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create emails table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS emails (
                id TEXT PRIMARY KEY,
                subject TEXT,
                sender TEXT,
                date TEXT,
                body TEXT,
                thread_id TEXT,
                labels TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create categorized_emails table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS categorized_emails (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email_id TEXT,
                category TEXT,
                confidence REAL,
                is_automated BOOLEAN,
                unsubscribe_link TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (email_id) REFERENCES emails (id)
            )
        ''')
        
        # Create categories table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE,
                description TEXT,
                keywords TEXT,
                sender_patterns TEXT,
                count INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create analysis_sessions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS analysis_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_name TEXT,
                total_emails INTEGER,
                unique_emails INTEGER,
                duplicate_count INTEGER,
                duplicate_percentage REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def save_email(self, email: Email) -> bool:
        """Save an email to the database."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT OR REPLACE INTO emails 
                (id, subject, sender, date, body, thread_id, labels)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                email.id,
                email.subject,
                email.sender,
                email.date,
                email.body,
                email.thread_id,
                json.dumps(email.labels) if email.labels else None
            ))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error saving email: {e}")
            return False
    
    def save_categorized_email(self, categorized_email: CategorizedEmail) -> bool:
        """Save a categorized email to the database."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT OR REPLACE INTO categorized_emails 
                (email_id, category, confidence, is_automated, unsubscribe_link)
                VALUES (?, ?, ?, ?, ?)
            ''', (
                categorized_email.email.id,
                categorized_email.category,
                categorized_email.confidence,
                categorized_email.is_automated,
                categorized_email.unsubscribe_link
            ))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error saving categorized email: {e}")
            return False
    
    def save_categories(self, categories: List[EmailCategory]) -> bool:
        """Save categories to the database."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            for category in categories:
                cursor.execute('''
                    INSERT OR REPLACE INTO categories 
                    (name, description, keywords, sender_patterns, count)
                    VALUES (?, ?, ?, ?, ?)
                ''', (
                    category.name,
                    category.description,
                    json.dumps(category.keywords),
                    json.dumps(category.sender_patterns),
                    category.count
                ))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error saving categories: {e}")
            return False
    
    def get_emails(self, limit: int = 100) -> List[Email]:
        """Retrieve emails from the database."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, subject, sender, date, body, thread_id, labels
                FROM emails
                ORDER BY created_at DESC
                LIMIT ?
            ''', (limit,))
            
            rows = cursor.fetchall()
            emails = []
            
            for row in rows:
                email = Email(
                    id=row[0],
                    subject=row[1],
                    sender=row[2],
                    date=row[3],
                    body=row[4],
                    thread_id=row[5],
                    labels=json.loads(row[6]) if row[6] else []
                )
                emails.append(email)
            
            conn.close()
            return emails
        except Exception as e:
            print(f"Error retrieving emails: {e}")
            return []
    
    def get_categorized_emails(self, limit: int = 100) -> List[CategorizedEmail]:
        """Retrieve categorized emails from the database."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT e.id, e.subject, e.sender, e.date, e.body, e.thread_id, e.labels,
                       ce.category, ce.confidence, ce.is_automated, ce.unsubscribe_link
                FROM emails e
                JOIN categorized_emails ce ON e.id = ce.email_id
                ORDER BY ce.created_at DESC
                LIMIT ?
            ''', (limit,))
            
            rows = cursor.fetchall()
            categorized_emails = []
            
            for row in rows:
                email = Email(
                    id=row[0],
                    subject=row[1],
                    sender=row[2],
                    date=row[3],
                    body=row[4],
                    thread_id=row[5],
                    labels=json.loads(row[6]) if row[6] else []
                )
                
                categorized_email = CategorizedEmail(
                    email=email,
                    category=row[7],
                    confidence=row[8],
                    is_automated=bool(row[9]),
                    unsubscribe_link=row[10]
                )
                categorized_emails.append(categorized_email)
            
            conn.close()
            return categorized_emails
        except Exception as e:
            print(f"Error retrieving categorized emails: {e}")
            return []
    
    def get_category_stats(self) -> List[EmailCategory]:
        """Get category statistics from the database."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT name, description, keywords, sender_patterns, count
                FROM categories
                WHERE count > 0
                ORDER BY count DESC
            ''')
            
            rows = cursor.fetchall()
            categories = []
            
            for row in rows:
                category = EmailCategory(
                    name=row[0],
                    description=row[1],
                    keywords=json.loads(row[2]),
                    sender_patterns=json.loads(row[3]),
                    count=row[4]
                )
                categories.append(category)
            
            conn.close()
            return categories
        except Exception as e:
            print(f"Error retrieving category stats: {e}")
            return []
    
    def get_email_stats(self) -> EmailStats:
        """Get overall email statistics."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Total emails
            cursor.execute('SELECT COUNT(*) FROM emails')
            total_emails = cursor.fetchone()[0]
            
            # Unique emails (by subject and sender)
            cursor.execute('''
                SELECT COUNT(DISTINCT subject || '|' || sender) 
                FROM emails
            ''')
            unique_emails = cursor.fetchone()[0]
            
            # Duplicate count
            duplicate_count = total_emails - unique_emails
            
            # Calculate percentage
            duplicate_percentage = (duplicate_count / total_emails * 100) if total_emails > 0 else 0
            
            conn.close()
            
            return EmailStats(
                total_emails=total_emails,
                unique_emails=unique_emails,
                duplicate_count=duplicate_count,
                duplicate_percentage=duplicate_percentage
            )
        except Exception as e:
            print(f"Error retrieving email stats: {e}")
            return EmailStats(0, 0, 0, 0.0)
    
    def clear_database(self):
        """Clear all data from the database."""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM categorized_emails')
            cursor.execute('DELETE FROM emails')
            cursor.execute('DELETE FROM categories')
            cursor.execute('DELETE FROM analysis_sessions')
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error clearing database: {e}")
            return False
