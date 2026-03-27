"""
Customer Sentiment Analysis Bot
Main application for analyzing customer feedback and flagging urgent complaints.
"""

import json
from datetime import datetime
from typing import List, Dict, Optional
from sentiment_analyzer import SentimentAnalyzer
from google_sentiment_analyzer import GoogleSentimentAnalyzer
from urgent_detector import UrgentComplaintDetector
from config import DEFAULT_ANALYZER, URGENCY_THRESHOLD


class SentimentBot:
    """Main bot for analyzing customer feedback sentiment and detecting urgent complaints."""
    
    def __init__(self, urgency_threshold: float = None, analyzer: str = None):
        """
        Initialize the sentiment bot.
        
        Args:
            urgency_threshold: Minimum urgency score to flag as urgent
            analyzer: Sentiment analyzer to use ('textblob' or 'google')
        """
        self.analyzer_type = analyzer or DEFAULT_ANALYZER
        
        # Initialize the appropriate sentiment analyzer
        if self.analyzer_type == 'google':
            self.sentiment_analyzer = GoogleSentimentAnalyzer()
            print("✓ Using Google Cloud Natural Language API (enhanced accuracy)")
        else:
            self.sentiment_analyzer = SentimentAnalyzer()
            print("✓ Using TextBlob analyzer (free, offline)")
        
        threshold = urgency_threshold if urgency_threshold is not None else URGENCY_THRESHOLD
        self.urgent_detector = UrgentComplaintDetector(threshold)
        self.feedback_history = []
    
    def analyze_feedback(self, feedback: str, customer_id: Optional[str] = None,
                        metadata: Optional[Dict] = None) -> Dict:
        """
        Analyze a single piece of customer feedback.
        
        Args:
            feedback: Customer feedback text
            customer_id: Optional customer identifier
            metadata: Optional metadata (e.g., timestamp, channel, etc.)
            
        Returns:
            Complete analysis results
        """
        # Perform sentiment analysis
        sentiment_result = self.sentiment_analyzer.analyze(feedback)
        
        # Detect if urgent
        urgency_result = self.urgent_detector.detect(feedback, sentiment_result)
        
        # Compile results
        analysis = {
            'feedback': feedback,
            'customer_id': customer_id,
            'timestamp': datetime.now().isoformat(),
            'sentiment': sentiment_result,
            'urgency': urgency_result,
            'metadata': metadata or {}
        }
        
        # Store in history
        self.feedback_history.append(analysis)
        
        return analysis
    
    def analyze_batch(self, feedbacks: List[Dict]) -> List[Dict]:
        """
        Analyze multiple customer feedbacks.
        
        Args:
            feedbacks: List of feedback dictionaries with 'text' and optional 'customer_id'
            
        Returns:
            List of analysis results
        """
        results = []
        for item in feedbacks:
            feedback_text = item.get('text', item.get('feedback', ''))
            customer_id = item.get('customer_id')
            metadata = item.get('metadata', {})
            
            result = self.analyze_feedback(feedback_text, customer_id, metadata)
            results.append(result)
        
        return results
    
    def get_urgent_complaints(self, min_urgency_level: str = 'medium') -> List[Dict]:
        """
        Get all urgent complaints from history.
        
        Args:
            min_urgency_level: Minimum urgency level to include
            
        Returns:
            List of urgent complaints
        """
        urgency_levels = ['none', 'low', 'medium', 'high', 'critical']
        min_level_index = urgency_levels.index(min_urgency_level)
        
        urgent = []
        for analysis in self.feedback_history:
            urgency_level = analysis['urgency']['urgency_level']
            if urgency_levels.index(urgency_level) >= min_level_index:
                urgent.append(analysis)
        
        # Sort by urgency score (highest first)
        urgent.sort(key=lambda x: x['urgency']['urgency_score'], reverse=True)
        
        return urgent
    
    def get_sentiment_summary(self) -> Dict:
        """
        Get summary statistics of all analyzed feedback.
        
        Returns:
            Summary statistics
        """
        if not self.feedback_history:
            return {
                'total_feedback': 0,
                'sentiment_distribution': {},
                'urgent_count': 0,
                'average_polarity': 0.0
            }
        
        sentiments = {'positive': 0, 'negative': 0, 'neutral': 0}
        urgent_count = 0
        total_polarity = 0.0
        
        for analysis in self.feedback_history:
            sentiment = analysis['sentiment']['sentiment']
            sentiments[sentiment] = sentiments.get(sentiment, 0) + 1
            
            if analysis['urgency']['is_urgent']:
                urgent_count += 1
            
            total_polarity += analysis['sentiment']['polarity']
        
        total = len(self.feedback_history)
        
        return {
            'total_feedback': total,
            'sentiment_distribution': {
                'positive': sentiments['positive'],
                'negative': sentiments['negative'],
                'neutral': sentiments['neutral'],
                'positive_percentage': round((sentiments['positive'] / total) * 100, 2),
                'negative_percentage': round((sentiments['negative'] / total) * 100, 2),
                'neutral_percentage': round((sentiments['neutral'] / total) * 100, 2)
            },
            'urgent_count': urgent_count,
            'urgent_percentage': round((urgent_count / total) * 100, 2),
            'average_polarity': round(total_polarity / total, 3)
        }
    
    def print_analysis(self, analysis: Dict, detailed: bool = True):
        """
        Print analysis results in a formatted way.
        
        Args:
            analysis: Analysis results
            detailed: Whether to print detailed information
        """
        print("\n" + "="*60)
        provider = sentiment.get('provider', 'textblob')
        print(f"\n📊 SENTIMENT: {sentiment['sentiment'].upper()} [via {provider}]")
        if detailed:
            print(f"   Polarity: {sentiment['polarity']} (-1=negative, 1=positive)")
            if 'magnitude' in sentiment:
                print(f"   Magnitude: {sentiment['magnitude']} (emotional strength)")
            elif 'subjectivity' in sentiment:
            # Feedback info
        print(f"\nFeedback: \"{analysis['feedback']}\"")
        if analysis.get('customer_id'):
            print(f"Customer ID: {analysis['customer_id']}")
        print(f"Timestamp: {analysis['timestamp']}")
        
        # Sentiment results
        sentiment = analysis['sentiment']
        print(f"\n📊 SENTIMENT: {sentiment['sentiment'].upper()}")
        if detailed:
            print(f"   Polarity: {sentiment['polarity']} (-1=negative, 1=positive)")
            print(f"   Subjectivity: {sentiment['subjectivity']} (0=objective, 1=subjective)")
            print(f"   Confidence: {sentiment['confidence']}")
        
        # Urgency results
        urgency = analysis['urgency']
        if urgency['is_urgent']:
            print(f"\n🚨 URGENT COMPLAINT FLAGGED!")
            print(f"   Urgency Level: {urgency['urgency_level'].upper()}")
            print(f"   Urgency Score: {urgency['urgency_score']}/5.0")
            
            if detailed and urgency['reasons']:
                print(f"   Reasons:")
                for reason in urgency['reasons']:
                    print(f"      - {reason}")
        else:
            print(f"\n✓ Not flagged as urgent")
            if detailed:
                print(f"   Urgency Score: {urgency['urgency_score']}/5.0")
        
        print("="*60 + "\n")
    
    def export_results(self, filename: str = 'analysis_results.json'):
        """
        Export all analysis results to a JSON file.
        
        Args:
            filename: Output filename
        """
        with open(fi with Google API (will fallback to TextBlob if API fails)
    bot = SentimentBot(urgency_threshold=3.0, analyzer='google' f, indent=2)
        
        print(f"✓ Results exported to {filename}")
    
    def clear_history(self):
        """Clear all stored feedback history."""
        self.feedback_history = []


def main():
    """Demo the sentiment analysis bot."""
    print("🤖 Customer Sentiment Analysis Bot")
    print("="*60)
    
    # Initialize bot
    bot = SentimentBot(urgency_threshold=3.0)
    
    # Sample feedback
    sample_feedbacks = [
        {
            'text': 'I love this product! It works perfectly and exceeded my expectations.',
            'customer_id': 'CUST001'
        },
        {
            'text': 'The service is okay, nothing special but it gets the job done.',
            'customer_id': 'CUST002'
        },
        {
            'text': 'This is TERRIBLE! The app keeps crashing and I lost all my data. I need an immediate refund!',
            'customer_id': 'CUST003'
        },
        {
            'text': 'URGENT: Critical bug causing system failure. This is completely unacceptable!',
            'customer_id': 'CUST004'
        },
        {
            'text': 'Not working at all. Very disappointed and frustrated. Please fix this ASAP!',
            'customer_id': 'CUST005'
        }
    ]
    
    print("\nAnalyzing customer feedback...\n")
    
    # Analyze all feedback
    results = bot.analyze_batch(sample_feedbacks)
    
    # Print each analysis
    for result in results:
        bot.print_analysis(result, detailed=True)
    
    # Print summary
    print("\n" + "="*60)
    print("SUMMARY STATISTICS")
    print("="*60)
    summary = bot.get_sentiment_summary()
    print(f"\nTotal Feedback Analyzed: {summary['total_feedback']}")
    print(f"\nSentiment Distribution:")
    dist = summary['sentiment_distribution']
    print(f"  Positive: {dist['positive']} ({dist['positive_percentage']}%)")
    print(f"  Negative: {dist['negative']} ({dist['negative_percentage']}%)")
    print(f"  Neutral: {dist['neutral']} ({dist['neutral_percentage']}%)")
    print(f"\nUrgent Complaints: {summary['urgent_count']} ({summary['urgent_percentage']}%)")
    print(f"Average Polarity: {summary['average_polarity']}")
    
    # Show urgent complaints
    print("\n" + "="*60)
    print("URGENT COMPLAINTS (Prioritized)")
    print("="*60)
    urgent = bot.get_urgent_complaints(min_urgency_level='medium')
    if urgent:
        for i, complaint in enumerate(urgent, 1):
            print(f"\n#{i} [{complaint['urgency']['urgency_level'].upper()}] "
                  f"Customer {complaint['customer_id']}")
            print(f"   \"{complaint['feedback'][:80]}...\"" if len(complaint['feedback']) > 80 
                  else f"   \"{complaint['feedback']}\"")
            print(f"   Urgency Score: {complaint['urgency']['urgency_score']}")
    else:
        print("\nNo urgent complaints found.")
    
    print("\n" + "="*60 + "\n")


if __name__ == '__main__':
    main()
