"""
Single Message Analysis Interface
Handles individual customer message analysis
"""

import json
import sys
from typing import Optional
from voc_analyzer import VOCAnalyzer


class SingleMessageAnalyzer:
    """Interface for analyzing single customer messages"""
    
    def __init__(self):
        self.analyzer = VOCAnalyzer()
    
    def analyze(self, message: str, source_id: Optional[str] = None) -> str:
        """
        Analyze a single customer message and return JSON
        
        Args:
            message: Customer message text
            source_id: Optional source identifier
            
        Returns:
            JSON string with analysis results
        """
        try:
            # Perform analysis
            result = self.analyzer.analyze_message(message, source_id)
            
            # Convert to JSON
            return self.analyzer.to_json(result)
            
        except Exception as e:
            # Return error in JSON format
            error_result = {
                "version": "1.2",
                "source_id": source_id,
                "error": str(e),
                "timestamp_utc": None,
                "sentiment": "neutral",
                "sentiment_score": 0.0,
                "confidence": 0.0,
                "reasons": [],
                "intents": [],
                "entities": {
                    "pnr": None,
                    "customer_name": None,
                    "vendor": None,
                    "itin_components": [],
                    "dates": [],
                    "amounts": [],
                    "channels": [],
                    "location": None,
                    "loyalty_id": None
                },
                "risks": {
                    "escalation_risk": 0.0,
                    "churn_risk": 0.0,
                    "regulatory_risk": 0.0,
                    "chargeback_risk": 0.0
                },
                "language": "en",
                "notes": f"Analysis failed: {str(e)}"
            }
            return json.dumps(error_result, indent=2)
    
    def analyze_from_input(self) -> str:
        """Analyze message from command line input"""
        if len(sys.argv) < 2:
            return json.dumps({
                "error": "No message provided. Usage: python single_message_analyzer.py 'customer message'"
            })
        
        message = sys.argv[1]
        source_id = sys.argv[2] if len(sys.argv) > 2 else None
        
        return self.analyze(message, source_id)


def main():
    """Main entry point for single message analysis"""
    analyzer = SingleMessageAnalyzer()
    result = analyzer.analyze_from_input()
    print(result)


if __name__ == "__main__":
    main()