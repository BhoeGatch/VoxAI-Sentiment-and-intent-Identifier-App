"""
Simple test script to verify VOC Analyzer functionality
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from voc_analyzer import VOCAnalyzer
from single_message_analyzer import SingleMessageAnalyzer
import json


def test_single_message():
    """Test single message analysis"""
    print("Testing Single Message Analysis...")
    
    test_messages = [
        "The hotel was terrible and the staff was incredibly rude. I want a full refund!",
        "Great experience with Delta Airlines. The flight was on time and service was excellent.",
        "My booking confirmation never arrived and I can't reach customer service. PNR ABC123.",
        "The rental car was dirty and had mechanical issues. Need compensation for this terrible experience."
    ]
    
    analyzer = SingleMessageAnalyzer()
    
    for i, message in enumerate(test_messages, 1):
        print(f"\n--- Test Message {i} ---")
        print(f"Input: {message}")
        
        result = analyzer.analyze(message, f"test_{i}")
        result_dict = json.loads(result)
        
        print(f"Sentiment: {result_dict['sentiment']} (Score: {result_dict['sentiment_score']})")
        print(f"Confidence: {result_dict['confidence']}")
        print(f"Reasons: {len(result_dict['reasons'])}")
        print(f"Intents: {len(result_dict['intents'])}")
        print(f"Notes: {result_dict['notes']}")
        
        if result_dict['reasons']:
            print("Top Reason:", result_dict['reasons'][0]['aspect'], "-", result_dict['reasons'][0]['reason_text'])
        
        if result_dict['intents']:
            print("Top Intent:", result_dict['intents'][0]['intent'], f"({result_dict['intents'][0]['certainty']})")


def main():
    """Run tests"""
    print("VOC Analyzer Test Suite")
    print("=" * 50)
    
    try:
        test_single_message()
        print("\n" + "=" * 50)
        print("All tests completed successfully!")
        
    except Exception as e:
        print(f"\nTest failed with error: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())