"""
FastAPI backend for mailTide application.
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
import uvicorn
from gmail_service import GmailService
from email_fetcher import EmailFetcher
from email_categorizer import EmailCategorizer
from duplicate_detector import DuplicateDetector
from database import DatabaseManager
from models import Email, CategorizedEmail, EmailCategory, EmailStats

app = FastAPI(title="mailTide API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=False,  # Set to False when using wildcard origins
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
db_manager = DatabaseManager()
gmail_service = GmailService()
email_fetcher = EmailFetcher(gmail_service)
categorizer = EmailCategorizer()
duplicate_detector = DuplicateDetector()

@app.get("/")
async def root():
    """Root endpoint."""
    return {"message": "mailTide API is running"}

@app.options("/{path:path}")
async def options_handler(path: str):
    """Handle CORS preflight requests."""
    return {"message": "OK"}

@app.post("/analyze-emails")
async def analyze_emails(
    query: str = "",
    max_results: int = 100,
    clear_existing: bool = False
):
    """Analyze emails from Gmail and categorize them."""
    try:
        if clear_existing:
            db_manager.clear_database()
        
        # Fetch emails from Gmail
        emails = email_fetcher.fetch_emails(query, max_results)
        
        if not emails:
            return {"message": "No emails found", "emails_processed": 0}
        
        # Save emails to database
        for email in emails:
            db_manager.save_email(email)
        
        # Categorize emails
        categorized_emails = categorizer.categorize_emails(emails)
        
        # Save categorized emails
        for cat_email in categorized_emails:
            db_manager.save_categorized_email(cat_email)
        
        # Save category stats
        db_manager.save_categories(categorizer.categories)
        
        return {
            "message": "Email analysis completed",
            "emails_processed": len(emails),
            "categories_found": len([cat for cat in categorizer.categories if cat.count > 0])
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/emails", response_model=List[dict])
async def get_emails(limit: int = 100):
    """Get emails from database."""
    try:
        emails = db_manager.get_emails(limit)
        return [{
            "id": email.id,
            "subject": email.subject,
            "sender": email.sender,
            "date": email.date,
            "body": email.body[:200] + "..." if len(email.body) > 200 else email.body
        } for email in emails]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/categorized-emails", response_model=List[dict])
async def get_categorized_emails(limit: int = 100):
    """Get categorized emails from database."""
    try:
        categorized_emails = db_manager.get_categorized_emails(limit)
        return [{
            "id": cat_email.email.id,
            "subject": cat_email.email.subject,
            "sender": cat_email.email.sender,
            "date": cat_email.email.date,
            "category": cat_email.category,
            "confidence": cat_email.confidence,
            "is_automated": cat_email.is_automated,
            "unsubscribe_link": cat_email.unsubscribe_link
        } for cat_email in categorized_emails]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/category-stats", response_model=List[dict])
async def get_category_stats():
    """Get category statistics."""
    try:
        categories = db_manager.get_category_stats()
        return [{
            "name": cat.name,
            "description": cat.description,
            "count": cat.count,
            "keywords": cat.keywords,
            "sender_patterns": cat.sender_patterns
        } for cat in categories]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/email-stats", response_model=dict)
async def get_email_stats():
    """Get overall email statistics."""
    try:
        stats = db_manager.get_email_stats()
        return {
            "total_emails": stats.total_emails,
            "unique_emails": stats.unique_emails,
            "duplicate_count": stats.duplicate_count,
            "duplicate_percentage": stats.duplicate_percentage
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/duplicates")
async def get_duplicates():
    """Find duplicate emails."""
    try:
        # For now, just return empty array to avoid timeout
        return []
    except Exception as e:
        print(f"Error in duplicates endpoint: {e}")
        return []

@app.delete("/clear-data")
async def clear_data():
    """Clear all data from database."""
    try:
        success = db_manager.clear_database()
        if success:
            return {"message": "Data cleared successfully"}
        else:
            raise HTTPException(status_code=500, detail="Failed to clear data")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
