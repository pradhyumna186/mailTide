"""
Data models for the mailTide application.
"""
from dataclasses import dataclass
from typing import Optional
from datetime import datetime

@dataclass
class Email:
    """Email data model."""
    id: str
    subject: str
    sender: str
    date: str
    body: str
    thread_id: Optional[str] = None
    labels: Optional[list] = None
    
    def __post_init__(self):
        """Post-initialization processing."""
        if self.labels is None:
            self.labels = []

@dataclass
class DuplicatePair:
    """Duplicate email pair data model."""
    email1: Email
    email2: Email
    similarity_score: float
    detection_method: str
    
    def __str__(self):
        """String representation of duplicate pair."""
        return f"Duplicate: {self.email1.subject} <-> {self.email2.subject} (Score: {self.similarity_score:.2f})"

@dataclass
class EmailStats:
    """Email statistics data model."""
    total_emails: int
    unique_emails: int
    duplicate_count: int
    duplicate_percentage: float
    
    def __str__(self):
        """String representation of email stats."""
        return f"Total: {self.total_emails}, Unique: {self.unique_emails}, Duplicates: {self.duplicate_count} ({self.duplicate_percentage:.1f}%)"

@dataclass
class EmailCategory:
    """Email category data model."""
    name: str
    description: str
    keywords: list
    sender_patterns: list
    count: int = 0
    
    def __str__(self):
        """String representation of email category."""
        return f"{self.name}: {self.count} emails"

@dataclass
class CategorizedEmail:
    """Categorized email data model."""
    email: Email
    category: str
    confidence: float
    is_automated: bool
    unsubscribe_link: Optional[str] = None
