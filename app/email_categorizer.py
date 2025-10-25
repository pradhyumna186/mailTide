"""
Email categorizer for classifying emails into different categories.
"""
import re
from typing import List, Dict, Tuple, Optional
from models import Email, EmailCategory, CategorizedEmail

class EmailCategorizer:
    """Class for categorizing emails into different types."""
    
    def __init__(self):
        """Initialize the email categorizer with predefined categories."""
        self.categories = self._initialize_categories()
    
    def _initialize_categories(self) -> List[EmailCategory]:
        """Initialize predefined email categories."""
        return [
            EmailCategory(
                name="Banking & Finance",
                description="Bank statements, payment reminders, investment updates",
                keywords=["statement", "payment", "balance", "transaction", "account", "credit", "debit", "loan", "mortgage", "investment", "portfolio"],
                sender_patterns=["bank", "credit", "finance", "investment", "paypal", "stripe", "square"]
            ),
            EmailCategory(
                name="Newsletters & Subscriptions",
                description="News digests, blog posts, content subscriptions",
                keywords=["newsletter", "digest", "weekly", "daily", "blog", "post", "article", "update", "news"],
                sender_patterns=["newsletter", "blog", "medium", "substack", "news"]
            ),
            EmailCategory(
                name="E-commerce & Shopping",
                description="Order confirmations, sales, promotional offers",
                keywords=["order", "purchase", "shipping", "delivery", "sale", "discount", "promo", "cart", "checkout"],
                sender_patterns=["shop", "store", "amazon", "ebay", "etsy", "retail", "commerce"]
            ),
            EmailCategory(
                name="Social Media & Communication",
                description="Social platform notifications, messaging apps",
                keywords=["notification", "friend", "connection", "like", "comment", "share", "message", "chat"],
                sender_patterns=["facebook", "twitter", "linkedin", "instagram", "tiktok", "discord", "slack", "whatsapp"]
            ),
            EmailCategory(
                name="Travel & Transportation",
                description="Flight bookings, hotel reservations, ride shares",
                keywords=["flight", "booking", "reservation", "hotel", "travel", "trip", "ride", "uber", "lyft"],
                sender_patterns=["airline", "hotel", "booking", "travel", "uber", "lyft", "airbnb"]
            ),
            EmailCategory(
                name="Health & Fitness",
                description="Gym memberships, health apps, medical reminders",
                keywords=["fitness", "gym", "workout", "health", "medical", "appointment", "prescription", "wellness"],
                sender_patterns=["fitness", "gym", "health", "medical", "pharmacy", "wellness"]
            ),
            EmailCategory(
                name="Entertainment & Media",
                description="Streaming services, entertainment subscriptions",
                keywords=["streaming", "movie", "show", "music", "podcast", "entertainment", "netflix", "spotify"],
                sender_patterns=["netflix", "spotify", "youtube", "hulu", "disney", "entertainment", "media"]
            ),
            EmailCategory(
                name="Professional & Career",
                description="Job alerts, professional networking, career updates",
                keywords=["job", "career", "professional", "networking", "conference", "webinar", "resume", "linkedin"],
                sender_patterns=["job", "career", "professional", "linkedin", "indeed", "glassdoor"]
            ),
            EmailCategory(
                name="Technology & Software",
                description="Software updates, tech subscriptions, app notifications",
                keywords=["software", "update", "app", "subscription", "license", "tech", "cloud", "backup"],
                sender_patterns=["software", "tech", "app", "cloud", "microsoft", "google", "apple", "adobe"]
            ),
            EmailCategory(
                name="Utilities & Services",
                description="Bill reminders, service notifications, utilities",
                keywords=["bill", "payment", "service", "utility", "electric", "water", "gas", "internet", "phone"],
                sender_patterns=["utility", "service", "bill", "electric", "water", "gas", "internet", "phone"]
            ),
            EmailCategory(
                name="Personal & Lifestyle",
                description="Personal appointments, lifestyle services, home care",
                keywords=["appointment", "personal", "lifestyle", "home", "beauty", "spa", "cleaning", "maintenance"],
                sender_patterns=["personal", "lifestyle", "beauty", "spa", "home", "cleaning"]
            ),
            EmailCategory(
                name="Unknown",
                description="Emails that don't fit into other categories",
                keywords=[],
                sender_patterns=[]
            )
        ]
    
    def categorize_email(self, email: Email) -> CategorizedEmail:
        """
        Categorize a single email.
        
        Args:
            email: Email object to categorize
            
        Returns:
            CategorizedEmail object with category and confidence
        """
        best_category = "Unknown"
        best_confidence = 0.0
        is_automated = False
        unsubscribe_link = None
        
        # Extract unsubscribe link
        unsubscribe_link = self._extract_unsubscribe_link(email.body)
        
        # Check each category
        for category in self.categories:
            if category.name == "Unknown":
                continue
                
            confidence = self._calculate_category_confidence(email, category)
            
            if confidence > best_confidence:
                best_confidence = confidence
                best_category = category.name
        
        # Determine if email is automated
        is_automated = self._is_automated_email(email, best_category)
        
        # If confidence is too low, mark as Unknown
        if best_confidence < 0.3:
            best_category = "Unknown"
            best_confidence = 0.0
        
        return CategorizedEmail(
            email=email,
            category=best_category,
            confidence=best_confidence,
            is_automated=is_automated,
            unsubscribe_link=unsubscribe_link
        )
    
    def categorize_emails(self, emails: List[Email]) -> List[CategorizedEmail]:
        """
        Categorize a list of emails.
        
        Args:
            emails: List of Email objects to categorize
            
        Returns:
            List of CategorizedEmail objects
        """
        categorized_emails = []
        
        for email in emails:
            categorized_email = self.categorize_email(email)
            categorized_emails.append(categorized_email)
            
            # Update category count
            for category in self.categories:
                if category.name == categorized_email.category:
                    category.count += 1
                    break
        
        return categorized_emails
    
    def _calculate_category_confidence(self, email: Email, category: EmailCategory) -> float:
        """Calculate confidence score for a category."""
        confidence = 0.0
        
        # Check sender domain patterns
        sender_domain = email.sender.split('@')[-1].lower()
        for pattern in category.sender_patterns:
            if pattern.lower() in sender_domain:
                confidence += 0.4
                break
        
        # Check subject keywords
        subject_lower = email.subject.lower()
        keyword_matches = 0
        for keyword in category.keywords:
            if keyword.lower() in subject_lower:
                keyword_matches += 1
        
        if keyword_matches > 0:
            confidence += min(0.4, keyword_matches * 0.1)
        
        # Check body keywords
        body_lower = email.body.lower()
        body_keyword_matches = 0
        for keyword in category.keywords:
            if keyword.lower() in body_lower:
                body_keyword_matches += 1
        
        if body_keyword_matches > 0:
            confidence += min(0.2, body_keyword_matches * 0.05)
        
        return min(1.0, confidence)
    
    def _is_automated_email(self, email: Email, category: str) -> bool:
        """Determine if an email is automated."""
        automated_indicators = [
            "noreply", "no-reply", "donotreply", "automated", "system",
            "notification", "alert", "reminder", "confirmation"
        ]
        
        sender_lower = email.sender.lower()
        subject_lower = email.subject.lower()
        
        # Check sender
        for indicator in automated_indicators:
            if indicator in sender_lower:
                return True
        
        # Check subject
        for indicator in automated_indicators:
            if indicator in subject_lower:
                return True
        
        # Check for common automated email patterns
        automated_patterns = [
            r"your .+ is ready",
            r"confirm your .+",
            r"reminder: .+",
            r"don't forget",
            r"action required",
            r"update on your .+"
        ]
        
        for pattern in automated_patterns:
            if re.search(pattern, subject_lower):
                return True
        
        return False
    
    def _extract_unsubscribe_link(self, body: str) -> Optional[str]:
        """Extract unsubscribe link from email body."""
        # Common unsubscribe link patterns
        patterns = [
            r'href="([^"]*unsubscribe[^"]*)"',
            r'href="([^"]*opt-out[^"]*)"',
            r'href="([^"]*remove[^"]*)"',
            r'https?://[^\s]*unsubscribe[^\s]*',
            r'https?://[^\s]*opt-out[^\s]*'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, body, re.IGNORECASE)
            if match:
                return match.group(1) if match.groups() else match.group(0)
        
        return None
    
    def get_category_stats(self) -> List[EmailCategory]:
        """Get statistics for all categories."""
        return [cat for cat in self.categories if cat.count > 0]
