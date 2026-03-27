"""
Urgent Complaint Detector Module
Flags urgent complaints based on keywords, sentiment, and severity.
"""

import re
from typing import Dict, List


class UrgentComplaintDetector:
    """Detects and flags urgent complaints from customer feedback."""
    
    # Keywords that indicate urgency or severity
    URGENT_KEYWORDS = {
        'critical': 5,
        'emergency': 5,
        'urgent': 5,
        'immediate': 5,
        'asap': 5,
        'broken': 4,
        'not working': 4,
        'failed': 4,
        'crash': 4,
        'error': 4,
        'bug': 3,
        'issue': 3,
        'problem': 3,
        'terrible': 4,
        'horrible': 4,
        'awful': 4,
        'worst': 4,
        'unusable': 4,
        'frustrated': 3,
        'angry': 3,
        'disappointed': 3,
        'refund': 4,
        'cancel': 4,
        'unacceptable': 4,
        'lawsuit': 5,
        'lawyer': 5,
        'legal': 5,
        'complaint': 3,
        'escalate': 4
    }
    
    def __init__(self, urgency_threshold: float = 3.0):
        """
        Initialize the urgent complaint detector.
        
        Args:
            urgency_threshold: Minimum urgency score to flag as urgent (default: 3.0)
        """
        self.urgency_threshold = urgency_threshold
    
    def detect(self, text: str, sentiment_data: Dict) -> Dict:
        """
        Detect if feedback is an urgent complaint.
        
        Args:
            text: Customer feedback text
            sentiment_data: Sentiment analysis results from SentimentAnalyzer
            
        Returns:
            Dictionary containing urgency information
        """
        if not text or not text.strip():
            return {
                'is_urgent': False,
                'urgency_score': 0.0,
                'urgency_level': 'none',
                'reasons': []
            }
        
        text_lower = text.lower()
        
        # Calculate urgency score
        keyword_score = self._calculate_keyword_score(text_lower)
        sentiment_score = self._calculate_sentiment_score(sentiment_data)
        
        # Combine scores (weighted average)
        urgency_score = (keyword_score * 0.6) + (sentiment_score * 0.4)
        
        # Determine if urgent
        is_urgent = urgency_score >= self.urgency_threshold
        
        # Determine urgency level
        urgency_level = self._determine_urgency_level(urgency_score)
        
        # Collect reasons
        reasons = self._collect_reasons(text_lower, sentiment_data, keyword_score, sentiment_score)
        
        return {
            'is_urgent': is_urgent,
            'urgency_score': round(urgency_score, 2),
            'urgency_level': urgency_level,
            'reasons': reasons
        }
    
    def _calculate_keyword_score(self, text: str) -> float:
        """
        Calculate urgency score based on keywords.
        
        Args:
            text: Lowercase feedback text
            
        Returns:
            Keyword-based urgency score
        """
        max_score = 0
        
        for keyword, score in self.URGENT_KEYWORDS.items():
            if keyword in text:
                max_score = max(max_score, score)
        
        return max_score
    
    def _calculate_sentiment_score(self, sentiment_data: Dict) -> float:
        """
        Calculate urgency score based on sentiment.
        
        Args:
            sentiment_data: Sentiment analysis results
            
        Returns:
            Sentiment-based urgency score
        """
        sentiment = sentiment_data.get('sentiment', 'neutral')
        polarity = sentiment_data.get('polarity', 0.0)
        confidence = sentiment_data.get('confidence', 'low')
        magnitude = sentiment_data.get('magnitude', None)
        
        # Negative sentiment with high confidence indicates urgency
        if sentiment == 'negative':
            base_score = abs(polarity) * 5  # Scale to 0-5
            
            # Boost score if using Google API with high magnitude
            if magnitude is not None and magnitude > 2.0:
                base_score = base_score * 1.3
            
            # Adjust based on confidence
            if confidence == 'high':
                return base_score * 1.2
            elif confidence == 'medium':
                return base_score
            else:
                return base_score * 0.8
        
        return 0.0
    
    def _determine_urgency_level(self, urgency_score: float) -> str:
        """
        Determine urgency level based on score.
        
        Args:
            urgency_score: Calculated urgency score
            
        Returns:
            Urgency level: 'critical', 'high', 'medium', 'low', or 'none'
        """
        if urgency_score >= 5.0:
            return 'critical'
        elif urgency_score >= 4.0:
            return 'high'
        elif urgency_score >= 3.0:
            return 'medium'
        elif urgency_score >= 2.0:
            return 'low'
        else:
            return 'none'
    
    def _collect_reasons(self, text: str, sentiment_data: Dict, 
                        keyword_score: float, sentiment_score: float) -> List[str]:
        """
        Collect reasons for urgency flag.
        
        Args:
            text: Lowercase feedback text
            sentiment_data: Sentiment analysis results
            keyword_score: Keyword-based urgency score
            sentiment_score: Sentiment-based urgency score
            
        Returns:
            List of reasons
        """
        reasons = []
        
        # Check for urgent keywords
        if keyword_score > 0:
            found_keywords = [kw for kw in self.URGENT_KEYWORDS.keys() if kw in text]
            if found_keywords:
                reasons.append(f"Contains urgent keywords: {', '.join(found_keywords[:3])}")
        
        # Check for strong negative sentiment
        if sentiment_score >= 2.0:
            sentiment = sentiment_data.get('sentiment')
            polarity = sentiment_data.get('polarity')
            reasons.append(f"Strong negative sentiment (polarity: {polarity})")
        
        # Check for multiple exclamation marks (indicates frustration)
        if text.count('!') >= 2:
            reasons.append("Multiple exclamation marks indicate frustration")
        
        # Check for all caps words (indicates shouting/anger)
        caps_words = re.findall(r'\b[A-Z]{3,}\b', text.upper())
        if len(caps_words) >= 2:
            reasons.append("Contains words in ALL CAPS")
        
        return reasons
