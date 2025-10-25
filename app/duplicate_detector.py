"""
Duplicate email detector using various algorithms.
"""
from typing import List, Set, Tuple
from models import Email
import hashlib
from difflib import SequenceMatcher

class DuplicateDetector:
    """Class for detecting duplicate emails."""
    
    def __init__(self):
        """Initialize the duplicate detector."""
        self.similarity_threshold = 0.8
    
    def find_duplicates(self, emails: List[Email]) -> List[Tuple[Email, Email, float]]:
        """
        Find duplicate emails using multiple detection methods.
        
        Args:
            emails: List of Email objects to check for duplicates
            
        Returns:
            List of tuples containing duplicate pairs and similarity score
        """
        duplicates = []
        
        # Method 1: Exact hash comparison
        hash_duplicates = self._find_hash_duplicates(emails)
        duplicates.extend(hash_duplicates)
        
        # Method 2: Content similarity
        content_duplicates = self._find_content_duplicates(emails)
        duplicates.extend(content_duplicates)
        
        # Method 3: Subject similarity
        subject_duplicates = self._find_subject_duplicates(emails)
        duplicates.extend(subject_duplicates)
        
        # Remove duplicates and return
        return list(set(duplicates))
    
    def _find_hash_duplicates(self, emails: List[Email]) -> List[Tuple[Email, Email, float]]:
        """Find duplicates using content hash comparison."""
        duplicates = []
        email_hashes = {}
        
        for email in emails:
            content_hash = self._calculate_content_hash(email)
            
            if content_hash in email_hashes:
                duplicates.append((email_hashes[content_hash], email, 1.0))
            else:
                email_hashes[content_hash] = email
        
        return duplicates
    
    def _find_content_duplicates(self, emails: List[Email]) -> List[Tuple[Email, Email, float]]:
        """Find duplicates using content similarity."""
        duplicates = []
        
        for i in range(len(emails)):
            for j in range(i + 1, len(emails)):
                similarity = self._calculate_similarity(
                    emails[i].body, 
                    emails[j].body
                )
                
                if similarity >= self.similarity_threshold:
                    duplicates.append((emails[i], emails[j], similarity))
        
        return duplicates
    
    def _find_subject_duplicates(self, emails: List[Email]) -> List[Tuple[Email, Email, float]]:
        """Find duplicates using subject similarity."""
        duplicates = []
        
        for i in range(len(emails)):
            for j in range(i + 1, len(emails)):
                similarity = self._calculate_similarity(
                    emails[i].subject, 
                    emails[j].subject
                )
                
                if similarity >= self.similarity_threshold:
                    duplicates.append((emails[i], emails[j], similarity))
        
        return duplicates
    
    def _calculate_content_hash(self, email: Email) -> str:
        """Calculate hash of email content."""
        content = f"{email.subject}{email.body}{email.sender}"
        return hashlib.md5(content.encode()).hexdigest()
    
    def _calculate_similarity(self, text1: str, text2: str) -> float:
        """Calculate similarity between two text strings."""
        return SequenceMatcher(None, text1.lower(), text2.lower()).ratio()
    
    def set_similarity_threshold(self, threshold: float):
        """Set the similarity threshold for duplicate detection."""
        self.similarity_threshold = threshold
