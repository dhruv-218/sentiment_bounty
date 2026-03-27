"""
Google Cloud Natural Language API Sentiment Analyzer
Uses Google's advanced NLP for more accurate sentiment analysis.
"""

import requests
from typing import Dict
from config import GOOGLE_API_KEY


class GoogleSentimentAnalyzer:
    """Analyzes sentiment using Google Cloud Natural Language API."""
    
    def __init__(self, api_key: str = None):
        """
        Initialize the Google sentiment analyzer.
        
        Args:
            api_key: Google Cloud API key (uses config default if not provided)
        """
        self.api_key = api_key or GOOGLE_API_KEY
        self.endpoint = "https://language.googleapis.com/v1/documents:analyzeSentiment"
    
    def analyze(self, text: str) -> Dict[str, any]:
        """
        Analyze sentiment of the given text using Google NLP API.
        
        Args:
            text: Customer feedback text to analyze
            
        Returns:
            Dictionary containing sentiment category, score, and magnitude
        """
        if not text or not text.strip():
            return {
                'sentiment': 'neutral',
                'polarity': 0.0,
                'magnitude': 0.0,
                'confidence': 'low',
                'provider': 'google'
            }
        
        try:
            # Prepare request
            payload = {
                "document": {
                    "type": "PLAIN_TEXT",
                    "content": text
                },
                "encodingType": "UTF8"
            }
            
            # Make API request
            url = f"{self.endpoint}?key={self.api_key}"
            response = requests.post(url, json=payload, timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                return self._process_response(result)
            else:
                print(f"⚠️  Google API error ({response.status_code}): {response.text}")
                return self._fallback_response()
                
        except Exception as e:
            print(f"⚠️  Google API request failed: {e}")
            return self._fallback_response()
    
    def _process_response(self, result: Dict) -> Dict:
        """
        Process Google API response.
        
        Args:
            result: API response JSON
            
        Returns:
            Processed sentiment data
        """
        document_sentiment = result.get('documentSentiment', {})
        
        # Google score ranges from -1.0 (negative) to 1.0 (positive)
        score = document_sentiment.get('score', 0.0)
        
        # Magnitude indicates strength of emotion (0.0 to infinity, typically 0-10)
        magnitude = document_sentiment.get('magnitude', 0.0)
        
        # Classify sentiment
        sentiment = self._classify_sentiment(score)
        
        # Calculate confidence based on magnitude
        confidence = self._calculate_confidence(magnitude)
        
        return {
            'sentiment': sentiment,
            'polarity': round(score, 3),
            'magnitude': round(magnitude, 3),
            'confidence': confidence,
            'provider': 'google'
        }
    
    def _classify_sentiment(self, score: float) -> str:
        """
        Classify sentiment based on Google's score.
        
        Args:
            score: Score from -1 (negative) to 1 (positive)
            
        Returns:
            Sentiment category
        """
        if score > 0.25:
            return 'positive'
        elif score < -0.25:
            return 'negative'
        else:
            return 'neutral'
    
    def _calculate_confidence(self, magnitude: float) -> str:
        """
        Calculate confidence based on magnitude.
        
        Args:
            magnitude: Emotional strength indicator
            
        Returns:
            Confidence level
        """
        if magnitude > 3.0:
            return 'high'
        elif magnitude > 1.0:
            return 'medium'
        else:
            return 'low'
    
    def _fallback_response(self) -> Dict:
        """Return a fallback response when API fails."""
        return {
            'sentiment': 'neutral',
            'polarity': 0.0,
            'magnitude': 0.0,
            'confidence': 'low',
            'provider': 'google',
            'error': True
        }
    
    def batch_analyze(self, texts: list) -> list:
        """
        Analyze sentiment for multiple texts.
        
        Args:
            texts: List of customer feedback texts
            
        Returns:
            List of sentiment analysis results
        """
        return [self.analyze(text) for text in texts]
