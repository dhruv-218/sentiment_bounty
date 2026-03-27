"""
Interactive CLI for the Sentiment Analysis Bot
"""

from sentiment_bot import SentimentBot
from config import DEFAULT_ANALYZER


def print_menu():
    """Print the main menu."""
    print("\n" + "="*60)
    print("🤖 CUSTOMER SENTIMENT ANALYSIS BOT")
    print("="*60)
    print("\n1. Analyze single feedback")
    print("2. Analyze multiple feedbacks")
    print("3. View urgent complaints")
    print("4. View summary statistics")
    print("5. Export results to JSON")
    print("6. Clear history")
    print("7. Exit")
    print()


def analyze_single(bot):
    """Analyze a single feedback."""
    print("\n--- Analyze Single Feedback ---")
    feedback = input("Enter customer feedback: ").strip()
    
    if not feedback:
        print("❌ Feedback cannot be empty.")
        return
    
    customer_id = input("Enter customer ID (optional): ").strip() or None
    
    result = bot.analyze_feedback(feedback, customer_id)
    bot.print_analysis(result)


def analyze_multiple(bot):
    """Analyze multiple feedbacks."""
    print("\n--- Analyze Multiple Feedbacks ---")
    print("Enter feedbacks one per line. Type 'DONE' when finished.\n")
    
    feedbacks = []
    counter = 1
    
    while True:
        feedback = input(f"Feedback #{counter}: ").strip()
        
        if feedback.upper() == 'DONE':
            break
        
        if feedback:
            feedbacks.append({'text': feedback, 'customer_id': f'CUST{counter:03d}'})
            counter += 1
    
    if not feedbacks:
        print("❌ No feedbacks entered.")
        return
    
    print(f"\n✓ Analyzing {len(feedbacks)} feedbacks...\n")
    results = bot.analyze_batch(feedbacks)
    
    for result in results:
        bot.print_analysis(result, detailed=False)


def view_urgent(bot):
    """View urgent complaints."""
    print("\n--- Urgent Complaints ---")
    print("Minimum urgency level:")
    print("1. Low")
    print("2. Medium")
    print("3. High")
    print("4. Critical")
    
    choice = input("\nSelect level (default=2): ").strip() or "2"
    
    level_map = {'1': 'low', '2': 'medium', '3': 'high', '4': 'critical'}
    min_level = level_map.get(choice, 'medium')
    
    urgent = bot.get_urgent_complaints(min_urgency_level=min_level)
    
    if not urgent:
        print(f"\n✓ No urgent complaints found (level: {min_level}).")
        return
    
    print(f"\nFound {len(urgent)} urgent complaint(s):\n")
    
    for i, complaint in enumerate(urgent, 1):
        print(f"\n#{i} [{complaint['urgency']['urgency_level'].upper()}]")
        print(f"   Customer: {complaint.get('customer_id', 'N/A')}")
        print(f"   Feedback: \"{complaint['feedback']}\"")
        print(f"   Urgency Score: {complaint['urgency']['urgency_score']}/5.0")
        print(f"   Sentiment: {complaint['sentiment']['sentiment']}")


def view_summary(bot):
    """View summary statistics."""
    summary = bot.get_sentiment_summary()
    
    if summary['total_feedback'] == 0:
        print("\n❌ No feedback analyzed yet.")
        return
    
    print("\n" + "="*60)
    print("SUMMARY STATISTICS")
    print("="*60)
    
    print(f"\nTotal Feedback: {summary['total_feedback']}")
    
    dist = summary['sentiment_distribution']
    print(f"\nSentiment Distribution:")
    print(f"  ✓ Positive: {dist['positive']} ({dist['positive_percentage']}%)")
    print(f"  ✗ Negative: {dist['negative']} ({dist['negative_percentage']}%)")
    print(f"  ○ Neutral:  {dist['neutral']} ({dist['neutral_percentage']}%)")
    
    print(f"\nUrgent Complaints: {summary['urgent_count']} ({summary['urgent_percentage']}%)")
    print(f"Average Polarity: {summary['average_polarity']}")
    print()


def export_results(bot):
    """Export results to JSON."""
    if not bot.feedback_history:
        print("\n❌ No data to export.")
        return
    
    filename = input("\nEnter filename (default=analysis_results.json): ").strip()
    filename = filename or 'analysis_results.json'
    
    bot.export_results(filename)
    print(f"\n✓ Exported {len(bot.feedback_history)} results to {filename}")


def clear_history(bot):
    """Clear history."""
    if not bot.feedback_history:
        print("\n✓ History is already empty.")
        return
    
    confirm = input(f"\nAre you sure you want to clear {len(bot.feedback_history)} records? (yes/no): ")
    
    if confirm.lower() in ['yes', 'y']:
        bot.clear_history()
        print("\n✓ History cleared.")
    else:
        print("\n✓ Cancelled.")


def main():
    print("\n🤖 Welcome to the Customer Sentiment Analysis Bot!")
    print("This tool helps you analyze customer feedback and flag urgent complaints.")
    print("\nSelect sentiment analyzer:")
    print("1. Google Cloud NLP (API-based, more accurate)")
    print("2. TextBlob (free, offline)")
    
    choice = input(f"\nSelect analyzer (default={DEFAULT_ANALYZER}): ").strip()
    analyzer = 'google' if choice == '1' else 'textblob' if choice == '2' else DEFAULT_ANALYZER
    
    bot = SentimentBot(urgency_threshold=3.0, analyzer=analyzer
    print("This tool helps you analyze customer feedback and flag urgent complaints.")
    
    while True:
        print_menu()
        choice = input("Select an option (1-7): ").strip()
        
        if choice == '1':
            analyze_single(bot)
        elif choice == '2':
            analyze_multiple(bot)
        elif choice == '3':
            view_urgent(bot)
        elif choice == '4':
            view_summary(bot)
        elif choice == '5':
            export_results(bot)
        elif choice == '6':
            clear_history(bot)
        elif choice == '7':
            print("\n👋 Thank you for using the Sentiment Analysis Bot!")
            break
        else:
            print("\n❌ Invalid option. Please select 1-7.")


if __name__ == '__main__':
    main()
