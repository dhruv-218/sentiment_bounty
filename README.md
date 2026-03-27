# 🤖 Customer Sentiment Analysis Bot

A Python-based sentiment analysis bot that classifies customer feedback into sentiment categories (positive, negative, neutral) and automatically flags urgent complaints for immediate attention.

**Now powered by Google Cloud Natural Language API for enhanced accuracy!**

## Features

✨ **Dual Sentiment Analysis Engines**
- **Google Cloud NLP API**: Advanced, highly accurate sentiment analysis (API-based)
- **TextBlob**: Free, offline sentiment analysis (fallback option)
- Automatically switches between analyzers
- Provides polarity scores and confidence metrics

🚨 **Urgent Complaint Detection**
- Automatically flags urgent complaints based on:
  - Urgent keywords (critical, emergency, broken, refund, etc.)
  - Strong negative sentiment with magnitude weighting
  - Sentiment intensity and confidence
- Assigns urgency levels (critical, high, medium, low)
- Enhanced accuracy with Google NLP's magnitude scores

📊 **Analytics & Reporting**
- Batch processing of multiple feedbacks
- Summary statistics and sentiment distribution
- Prioritized list of urgent complaints
- Export results to JSON format

## Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Setup

1. **Clone or download this repository**

2. **Install dependencies**
```bash
pip install -r requirements.txt
3. **API Configuration**
The Google API key is already configured in [config.py](config.py). The bot uses Google Cloud Natural Language API by default for enhanced accuracy, with TextBlob as a fallback option.

```

The bot will automatically download required NLTK data on first run.

## Usage

### Option 1: Run the Demo

See the bot in action with sample data:

```bash
python sentiment_bot.py
```

This will analyze sample customer feedback and display:
- Individual sentiment analysis for each feedback
- Summary statistics
- Prioritized urgent complaints

### Option 2: Interactive CLI

Use the interactive command-line interface:

```bash
python interactive_cli.py
```

Features:
- Analyze single feedback interactively
- Analyze multiple feedbacks in batch
- View urgent complaints filtered by severity
- View summary statistics
- Export results to JSON
- Clear history

### Option 3: Use as a Library

Import and use in your own Python code:

```pythonwith Google NLP (default)
bot = SentimentBot(urgency_threshold=3.0, analyzer='google')

# Or use TextBlob for offline analysis
# bot = SentimentBot(urgency_threshold=3.0, analyzer='textblob'

# Initialize the bot
bot = SentimentBot(urgency_threshold=3.0)

# Analyze single feedback
result = bot.analyze_feedback(
    feedback="The product broke after one day. Need refund ASAP!",
    customer_id="CUST123"
)

# Print formatted results
bot.print_analysis(result)

# Analyze multiple feedbacks
feedbacks = [
    {'text': 'Great service!', 'customer_id': 'A001'},
    {'text': 'Terrible experience', 'customer_id': 'A002'}
]
results = bot.analyze_batch(feedbacks)

# Get urgent complaints
urgent = bot.get_urgent_complaints(min_urgency_level='medium')

# Get summary statistics
summary = bot.get_sentiment_summary()

# Export to JSON
bot.export_results('results.json')
```

### Option 4: Run Examples

See various usage examples:

```bash

The bot offers two analysis engines:

#### Google Cloud Natural Language API (Default)
- **Score**: Ranges from -1 (negative) to 1 (positive)
- **Magnitude**: Emotional strength (0 to ∞, typically 0-10)
- **Classification**:
  - Positive: score > 0.25
  - Negative: score < -0.25
  - Neutral: -0.25 ≤ score ≤ 0.25
- **Advantages**: More accurate, context-aware, handles complex language

#### TextBlob (Fallback)
- **Polarity**: Ranges from -1 (negative) to 1 (positive)
- **Subjectivity**: Ranges from 0 (objective) to 1 (subjective)
- **Classification**:
  - Positive: polarity > 0.1
  - Negative: polarity < -0.1
   - Google API magnitude boost for strong emotions
  - Neutral: -0.1 ≤ polarity ≤ 0.1
- **Advantages**: Free, works offline, no API limitslanguage processing:
- **Polarity**: Ranges from -1 (negative) to 1 (positive)
- **Subjectivity**: Ranges from 0 (objective) to 1 (subjective)
- **Classification**:
  - Positive: polarity > 0.1
  - Negative: polarity < -0.1
  - Neutral: -0.1 ≤ polarity ≤ 0.1

### Urgent Complaint Detection
Urgency is calculated using a weighted score combining:

1. **Keyword Analysis (60% weight)**
   - Scans for urgent keywords (critical, emergency, broken, refund, etc.)
   - Each keyword has an assigned severity score (1-5)

2. **Sentiment Analysis (40% weight)**
   - Negative sentiment intens    # Main bot application
├── sentiment_analyzer.py         # TextBlob sentiment analysis
├── google_sentiment_analyzer.py  # Google NLP sentiment analysis
├── urgent_detector.py            # Urgent complaint detection
├── interactive_cli.py            # Interactive command-line interface
├── examples.py                   # Usage examples
├── config.py                     # API configuration
├── requirements.txt              # Python dependencies
├── .gitignore                   # Git ignore rules
└── README.md    .0): Can be handled in normal workflow
- **None** (<2.0): Not flagged as urgent

### Urgency Keywords
The bot recognizes these urgent keywords:
- **Critical Level**: emergency, cri, analyzer='google')`
Initialize the sentiment bot.
- `urgency_threshold`: Minimum score to flag as urgent (default: 3.0)
- `analyzer`: Sentiment analyzer to use - 'google' or 'textblob' (default: 'google'nted, complaint

## Project Structure

```
sentiment_bounty/
├── sentiment_bot.py          # Main bot application
├── sentiment_analyzer.py     # Sentiment analysis module
├── urgent_detector.py        # Urgent complaint detection
├── interactive_cli.py        # Interactive command-line interface
├── examples.py               # Usage examples
├── requirements.txt          # Python dependencies
├── .gitignore               # Git ignore rules
└── README.md                # This file
```

## API Reference

### SentimentBot Class

#### `__init__(urgency_threshold=3.0)`
Initialize the sentiment bot.
- `urgency_threshold`: Minimum score to flag as urgent (default: 3.0)

#### `analyze_feedback(feedback, customer_id=None, metadata=None)`
Analyze a single piece of feedback.
- Returns: Dictionary with sentiment and urgency analysis

#### `analyze_batch(feedbacks)`
Analyze multiple feedbacks at once.
- `feedbacks`: List of dicts with 'text' and optional 'customer_id'
- Returns: List of analysis results

#### `get_urgent_complaints(min_urgency_level='medium')`
Get all urgent complaints from history.
- Returns: List of urg [via google]
   Polarity: -0.8 (-1=negative, 1=positive)
   Magnitude: 4.2 (emotional strength
Get summary statistics of all analyzed feedback.
- Returns: Dictionary with sentiment distribution and statistics

#### `export_results(filename)`
Export all analysis results to JSON file.

## Example Output
8)
============================================================
```

## Configuration

You can customize the bot's behavior:

### Switch Between Analyzers
```python
# Use Google NLP (more accurate, requires API)
bot = SentimentBot(analyzer='google')

# Use TextBlob (free, offline)
bot = SentimentBot(analyzer='textblob')
```

### Change Default Analyzer
Edit [config.py](config.py) and change:
```python
DEFAULT_ANALYZER = 'google'  # or 'textblob'
```ng system failure!"
Customer ID: CUST004
Timestamp: 2026-02-20T10:30:45.123456

📊 SENTIMENT: NEGATIVE
   Polarity: -0.6 (-1=negative, 1=positive)
   Subjectivity: 0.9 (0=objective, 1=subjective)
   Confidence: high

🚨Google API requires internet connection and has usage quotas
- TextBlob may not detect sarcasm or complex linguistic patterns
- Works best with English text
- API key should be kept secure in production environments
      - Contains urgent keywords: urgent, critical, bug
      - Strong negative sentiment (polarity: -0.6)
============================================================
```

## Configuration

You can customize the bot's behavior:

### Adjust Urgency Threshold
```python
# More sensitive (flags more as urgent)
bot = SentimentBot(urgency_threshold=2.5)

# Less sensitive (only flags highly urgent)
bot = SentimentBot(urgency_threshold=4.0)
```

### Modify Urgent Keywords
Edit the `URGENT_KEYWORDS` dictionary in `urgent_detector.py` to add or modify keywords and their severity scores.

## Use Cases

- **Customer Support**: Automatically prioritize urgent complaints
- **Product Feedback**: Track sentiment trends and identify critical issues
- **Social Media Monitoring**: Analyze customer feedback from social platforms
- **Review Analysis**: Process product/service reviews at scale
- **Quality Assurance**: Flag negative feedback requiring immediate attention

## Limitations

- Requires internet connection for initial NLTK data download
- Sentiment analysis accuracy depends on text quality and context
- May not detect sarcasm or complex linguistic patterns
- Works best with English text

## Contributing

Feel free to enhance this bot by:
- Adding more sophisticated NLP models
- Supporting multiple languages
- Implementing machine learning classification
- Adding database integration
- Creating a web interface

## License

This project is open source and available for personal and commercial use.

## Support

For issues or questions, please review the code documentation and examples provided.

---

Built with ❤️ using Python, TextBlob, and NLTK
