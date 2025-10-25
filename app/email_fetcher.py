"""
Email fetcher for retrieving emails from Gmail.
"""
from typing import List, Dict, Any
from gmail_service import GmailService
from models import Email

class EmailFetcher:
    """Class for fetching emails from Gmail."""
    
    def __init__(self, gmail_service: GmailService):
        """Initialize the email fetcher."""
        self.gmail_service = gmail_service
        self.service = gmail_service.authenticate()
    
    def fetch_emails(self, query: str = '', max_results: int = 10) -> List[Email]:
        """
        Fetch emails from Gmail.
        
        Args:
            query: Gmail search query
            max_results: Maximum number of emails to fetch
            
        Returns:
            List of Email objects
        """
        try:
            results = self.service.users().messages().list(
                userId='me', 
                q=query, 
                maxResults=max_results
            ).execute()
            
            messages = results.get('messages', [])
            emails = []
            
            for message in messages:
                email_data = self._get_message_details(message['id'])
                if email_data:
                    emails.append(email_data)
            
            return emails
            
        except Exception as e:
            print(f"Error fetching emails: {e}")
            return []
    
    def _get_message_details(self, message_id: str) -> Email:
        """Get detailed information about a specific message."""
        try:
            message = self.service.users().messages().get(
                userId='me', 
                id=message_id
            ).execute()
            
            headers = message['payload'].get('headers', [])
            subject = self._get_header_value(headers, 'Subject')
            sender = self._get_header_value(headers, 'From')
            date = self._get_header_value(headers, 'Date')
            
            return Email(
                id=message_id,
                subject=subject,
                sender=sender,
                date=date,
                body=self._extract_body(message['payload'])
            )
            
        except Exception as e:
            print(f"Error getting message details: {e}")
            return None
    
    def _get_header_value(self, headers: List[Dict], name: str) -> str:
        """Extract header value by name."""
        for header in headers:
            if header['name'] == name:
                return header['value']
        return ''
    
    def _extract_body(self, payload: Dict) -> str:
        """Extract email body from payload."""
        body = ""
        if 'parts' in payload:
            for part in payload['parts']:
                if part['mimeType'] == 'text/plain':
                    data = part['body'].get('data', '')
                    if data:
                        import base64
                        body = base64.urlsafe_b64decode(data).decode('utf-8')
                        break
        else:
            if payload['mimeType'] == 'text/plain':
                data = payload['body'].get('data', '')
                if data:
                    import base64
                    body = base64.urlsafe_b64decode(data).decode('utf-8')
        
        return body
