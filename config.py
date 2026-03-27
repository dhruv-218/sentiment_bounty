"""
Configuration file for the Sentiment Analysis Bot
"""

# Google Cloud Natural Language API Key
GOOGLE_API_KEY = "AIzaSyDsootOdzZXvRELa6ajZF47q4zDzfDwc6g"

# Default sentiment analyzer to use
# Options: 'textblob' (free, offline) or 'google' (API-based, more accurate)
DEFAULT_ANALYZER = 'google'

# Urgency detection threshold
URGENCY_THRESHOLD = 3.0

# Export settings
DEFAULT_EXPORT_FILENAME = 'analysis_results.json'
