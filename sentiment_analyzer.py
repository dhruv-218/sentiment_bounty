"""
Sentiment Analysis Module
Classifies customer feedback into sentiment categories using TextBlob.
"""

from textblob import TextBlob
import nltk
from typing import Dict, Tuple


class SentimentAnalyzer:
    """Analyzes sentiment of customer feedback."""
    
    def __init__(self):
        """Initialize the sentiment analyzer."""
        try:
            # Download required NLTK data
            nltk.download('brown', quiet=True)
            nltk.download('punkt', quiet=True)
        except Exception as e:
            print(f"Warning: Could not download NLTK data: {e}")
    
    def analyze(self, text: str) -> Dict[str, any]:
        """
        Analyze sentiment of the given text.
        
        Args:
            text: Customer feedback text to analyze
            
        Returns:
            Dictionary containing sentiment category, polarity, and subjectivity
        """
        if not text or not text.strip():
            return {
                'sentiment': 'neutral',
                'polarity': 0.0,
                'subjectivity': 0.0,
                'confidence': 'low'
            }
        
        # Create TextBlob object
        blob = TextBlob(text)
        
        # Get polarity (-1 to 1) and subjectivity (0 to 1)
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        
        # Classify sentiment based on polarity
        sentiment = self._classify_sentiment(polarity)
        confidence = self._calculate_confidence(polarity, subjectivity)
        
        return {
            'sentiment': sentiment,
            'polarity': round(polarity, 3),
            'subjectivity': round(subjectivity, 3),
            'confidence': confidence
        }
    
    def _classify_sentiment(self, polarity: float) -> str:
        """
        Classify sentiment based on polarity score.
        
        Args:
            polarity: Polarity score from -1 (negative) to 1 (positive)
            
        Returns:
            Sentiment category: 'positive', 'negative', or 'neutral'
        """
        if polarity > 0.1:
            return 'positive'
        elif polarity < -0.1:
            return 'negative'
        else:
            return 'neutral'
    
    def _calculate_confidence(self, polarity: float, subjectivity: float) -> str:
        """
        Calculate confidence level of the sentiment analysis.
        
        Args:
            polarity: Polarity score
            subjectivity: Subjectivity score
            
        Returns:
            Confidence level: 'high', 'medium', or 'low'
        """
        # Higher absolute polarity and higher subjectivity indicate stronger sentiment
        intensity = abs(polarity) * subjectivity
        
        if intensity > 0.5:
            return 'high'
        elif intensity > 0.2:
            return 'medium'
        else:
            return 'low'
    
    def batch_analyze(self, texts: list) -> list:
        """
        Analyze sentiment for multiple texts.
        
        Args:
            texts: List of customer feedback texts
            
        Returns:
            List of sentiment analysis results
        """
        return [self.analyze(text) for text in texts]
