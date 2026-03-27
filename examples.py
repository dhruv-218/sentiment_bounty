"""
Example script showing different ways to use the Sentiment Analysis Bot.
"""

from sentiment_bot import SentimentBot


def example_single_feedback():
    """Example: Analyze a single piece of feedback."""
    print("="*60)
    print("EXAMPLE 1: Single Feedback Analysis")
    print("="*60)
    
    bot = SentimentBot()
    
    feedback = "The customer support team was amazing! They resolved my issue in minutes."
    result = bot.analyze_feedback(feedback, customer_id="CUST123")
    
    bot.print_analysis(result)


def example_batch_analysis():
    """Example: Analyze multiple feedbacks at once."""
    print("="*60)
    print("EXAMPLE 2: Batch Analysis")
    print("="*60)
    
    bot = SentimentBot()
    
    feedbacks = [
        {'text': 'Great product, highly recommend!', 'customer_id': 'A001'},
        {'text': 'Worst experience ever. Need refund immediately!', 'customer_id': 'A002'},
        {'text': 'It works fine but could be better.', 'customer_id': 'A003'},
    ]
    
    results = bot.analyze_batch(feedbacks)
    
    for result in results:
        bot.print_analysis(result, detailed=False)


def example_urgent_filtering():
    """Example: Filter and prioritize urgent complaints."""
    print("="*60)
    print("EXAMPLE 3: Filter Urgent Complaints")
    print("="*60)
    
    bot = SentimentBot(urgency_threshold=2.5)
    
    # Simulate receiving various feedback
    feedbacks = [
        {'text': 'Love it!', 'customer_id': 'B001'},
        {'text': 'CRITICAL ERROR! System crashed!!', 'customer_id': 'B002'},
        {'text': 'Not bad', 'customer_id': 'B003'},
        {'text': 'Terrible service, very angry!!!', 'customer_id': 'B004'},
        {'text': 'Works as expected', 'customer_id': 'B005'},
    ]
    
    bot.analyze_batch(feedbacks)
    
    # Get only urgent complaints
    urgent = bot.get_urgent_complaints(min_urgency_level='medium')
    
    print(f"\nFound {len(urgent)} urgent complaints:\n")
    for complaint in urgent:
        print(f"[{complaint['urgency']['urgency_level'].upper()}] "
              f"{complaint['customer_id']}: {complaint['feedback']}")


def example_summary_stats():
    """Example: Get summary statistics."""
    print("="*60)
    print("EXAMPLE 4: Summary Statistics")
    print("="*60)
    
    bot = SentimentBot()
    
    feedbacks = [
        {'text': 'Excellent!'},
        {'text': 'Horrible, broken, not working!'},
        {'text': 'Pretty good'},
        {'text': 'Satisfied with the purchase'},
        {'text': 'Awful experience'},
        {'text': 'It\'s okay'},
        {'text': 'Best product ever!'},
        {'text': 'Disappointed and frustrated'},
    ]
    
    bot.analyze_batch(feedbacks)
    summary = bot.get_sentiment_summary()
    
    print(f"\nTotal Feedback: {summary['total_feedback']}")
    print(f"\nSentiment Breakdown:")
    print(f"  Positive: {summary['sentiment_distribution']['positive_percentage']}%")
    print(f"  Negative: {summary['sentiment_distribution']['negative_percentage']}%")
    print(f"  Neutral: {summary['sentiment_distribution']['neutral_percentage']}%")
    print(f"\nUrgent: {summary['urgent_percentage']}%")
    print(f"Average Polarity: {summary['average_polarity']}\n")


def example_custom_usage():
    """Example: Custom usage with metadata."""
    print("="*60)
    print("EXAMPLE 5: Custom Usage with Metadata")
    print("="*60)
    
    bot = SentimentBot()
    
    # Analyze feedback with custom metadata
    result = bot.analyze_feedback(
        feedback="Product arrived damaged. Need replacement ASAP!",
        customer_id="VIP789",
        metadata={
            'channel': 'email',
            'order_id': 'ORD-12345',
            'product': 'Widget Pro',
            'customer_tier': 'Premium'
        }
    )
    
    print(f"\nFeedback: {result['feedback']}")
    print(f"Sentiment: {result['sentiment']['sentiment']}")
    print(f"Urgent: {result['urgency']['is_urgent']}")
    print(f"Metadata: {result['metadata']}")
    print()


if __name__ == '__main__':
    # Run all examples
    example_single_feedback()
    print("\n")
    
    example_batch_analysis()
    print("\n")
    
    example_urgent_filtering()
    print("\n")
    
    example_summary_stats()
    print("\n")
    
    example_custom_usage()
