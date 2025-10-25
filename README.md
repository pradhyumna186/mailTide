# mailTide

A modern email analysis tool that helps you clean up your Gmail inbox by identifying and categorizing routine emails, duplicates, and automated messages.

## Features

- **Email Categorization**: Automatically sorts emails into 12+ categories (banking, newsletters, e-commerce, etc.)
- **Duplicate Detection**: Finds duplicate and near-duplicate emails using multiple algorithms
- **Unsubscribe Intelligence**: Detects unsubscribe links and suggests cleanup actions
- **Analytics Dashboard**: Beautiful React dashboard with charts and statistics
- **Gmail Integration**: Secure OAuth2 authentication with Gmail API

## Tech Stack

**Backend:**
- Python 3.8+
- FastAPI (REST API)
- SQLite (database)
- Gmail API (email fetching)

**Frontend:**
- React 18 with TypeScript
- Material-UI (components)
- Recharts (data visualization)
- Axios (API calls)

## Quick Start

### 1. Setup Gmail Credentials

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable Gmail API
4. Create OAuth 2.0 credentials
5. Download `credentials.json` and replace the placeholder file

### 2. Install Dependencies

```bash
# Backend dependencies
pip install -r requirements.txt

# Frontend dependencies
cd frontend
npm install
```

### 3. Run the Application

**Terminal 1 - Backend:**
```bash
cd app
python api.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm start
```

### 4. Access the App

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## Usage

1. **Connect Gmail**: Click "Analyze Emails" to authenticate with Gmail
2. **View Categories**: See how your emails are categorized
3. **Check Analytics**: Review duplicate rates and email statistics
4. **Find Duplicates**: Identify similar emails for cleanup
5. **Unsubscribe**: Use detected unsubscribe links to clean up

## Project Structure

```
mailTide/
├── app/                    # Backend Python code
│   ├── main.py            # Main application entry
│   ├── api.py             # FastAPI REST API
│   ├── gmail_service.py   # Gmail API integration
│   ├── email_fetcher.py   # Email fetching logic
│   ├── email_categorizer.py # Email categorization
│   ├── duplicate_detector.py # Duplicate detection
│   ├── database.py        # Database operations
│   └── models.py          # Data models
├── frontend/              # React frontend
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── services/      # API services
│   │   └── App.tsx        # Main app component
│   └── package.json
├── credentials.json       # Gmail OAuth credentials
├── token.json            # Auto-generated auth token
├── mailtide.db          # SQLite database
└── requirements.txt      # Python dependencies
```

## API Endpoints

- `POST /analyze-emails` - Analyze and categorize emails
- `GET /categorized-emails` - Get categorized emails
- `GET /category-stats` - Get category statistics
- `GET /email-stats` - Get overall email statistics
- `GET /duplicates` - Find duplicate emails
- `DELETE /clear-data` - Clear all data

## Email Categories

The app automatically categorizes emails into:

- **Banking & Finance** - Account statements, payments
- **Newsletters & Subscriptions** - News digests, blog posts
- **E-commerce & Shopping** - Orders, sales, promotions
- **Social Media & Communication** - Platform notifications
- **Travel & Transportation** - Bookings, reservations
- **Health & Fitness** - Gym, medical, wellness
- **Entertainment & Media** - Streaming, music, movies
- **Professional & Career** - Job alerts, networking
- **Technology & Software** - App updates, subscriptions
- **Utilities & Services** - Bills, service notifications
- **Personal & Lifestyle** - Appointments, personal care
- **Unknown** - Unclassified emails

## Development

### Adding New Categories

Edit `app/email_categorizer.py` to add new email categories:

```python
EmailCategory(
    name="New Category",
    description="Description of the category",
    keywords=["keyword1", "keyword2"],
    sender_patterns=["domain1", "domain2"]
)
```

### Customizing Detection

Modify the similarity threshold in `app/duplicate_detector.py`:

```python
self.similarity_threshold = 0.8  # Adjust as needed
```

## Security

- Gmail credentials are stored locally
- OAuth2 tokens are auto-generated and stored securely
- No email content is sent to external services
- All processing happens locally

## Troubleshooting

**Gmail Authentication Issues:**
- Ensure `credentials.json` is properly configured
- Check that Gmail API is enabled in Google Cloud Console
- Verify OAuth2 redirect URIs are set correctly

**Database Issues:**
- Delete `mailtide.db` to reset the database
- Check file permissions in the app directory

**Frontend Issues:**
- Clear browser cache and cookies
- Check that backend is running on port 8000
- Verify CORS settings in `app/api.py`

## License

MIT License - feel free to use and modify!