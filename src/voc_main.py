"""
WNS VoxAI - OTA & Corporate Travel Customer Feedback Analyzer
Main CLI/API Interface

Usage:
  python voc_main.py single "customer message text" [source_id]
  python voc_main.py bulk <file_path> [mode] [message_column]
  python voc_main.py shared <file_path_or_url> [mode] [message_column]
"""

import sys
import json
import argparse
from pathlib import Path
from typing import Optional, Dict, Any

# Import our modules
from single_message_analyzer import SingleMessageAnalyzer
from bulk_processor import BulkProcessor
from shared_drive_processor import SharedDriveProcessor


class WNSVoxAICLI:
    """Main CLI interface for WNS VoxAI"""
    
    def __init__(self):
        self.single_analyzer = SingleMessageAnalyzer()
        self.bulk_processor = BulkProcessor()
        self.shared_processor = SharedDriveProcessor()
    
    def run(self, args: list = None) -> str:
        """Main entry point for CLI"""
        if args is None:
            args = sys.argv[1:]
        
        if not args:
            return self._show_help()
        
        command = args[0].lower()
        
        try:
            if command == "single":
                return self._handle_single_message(args[1:])
            
            elif command == "bulk":
                return self._handle_bulk_processing(args[1:])
            
            elif command == "shared":
                return self._handle_shared_processing(args[1:])
            
            elif command in ["help", "-h", "--help"]:
                return self._show_help()
            
            elif command == "version":
                return self._show_version()
            
            else:
                return json.dumps({
                    "error": f"Unknown command: {command}",
                    "help": "Use 'help' command for usage information"
                })
                
        except Exception as e:
            return json.dumps({
                "error": f"Execution error: {str(e)}",
                "command": command
            })
    
    def _handle_single_message(self, args: list) -> str:
        """Handle single message analysis"""
        if not args:
            return json.dumps({
                "error": "Message text required for single mode",
                "usage": "voc_main.py single 'customer message text' [source_id]"
            })
        
        message = args[0]
        source_id = args[1] if len(args) > 1 else None
        
        return self.single_analyzer.analyze(message, source_id)
    
    def _handle_bulk_processing(self, args: list) -> str:
        """Handle bulk file processing"""
        if not args:
            return json.dumps({
                "error": "File path required for bulk mode",
                "usage": "voc_main.py bulk <file_path> [mode] [message_column]"
            })
        
        file_path = args[0]
        mode = args[1] if len(args) > 1 else "json_array"
        message_column = args[2] if len(args) > 2 else "message"
        
        # Validate mode
        valid_modes = ["json_array", "json_files", "csv_flat"]
        if mode not in valid_modes:
            return json.dumps({
                "error": f"Invalid mode: {mode}",
                "valid_modes": valid_modes
            })
        
        result = self.bulk_processor.process_file(file_path, mode, message_column)
        return json.dumps(result, indent=2)
    
    def _handle_shared_processing(self, args: list) -> str:
        """Handle shared drive/cloud processing"""
        if not args:
            return json.dumps({
                "error": "File path or URL required for shared mode",
                "usage": "voc_main.py shared <file_path_or_url> [mode] [message_column]"
            })
        
        file_path = args[0]
        mode = args[1] if len(args) > 1 else "json_array"
        message_column = args[2] if len(args) > 2 else "message"
        
        # Validate mode
        valid_modes = ["json_array", "json_files", "csv_flat"]
        if mode not in valid_modes:
            return json.dumps({
                "error": f"Invalid mode: {mode}",
                "valid_modes": valid_modes
            })
        
        result = self.shared_processor.process_shared_file(file_path, mode, message_column)
        return json.dumps(result, indent=2)
    
    def _show_help(self) -> str:
        """Show help information"""
        help_text = {
            "title": "OTA & Corporate Travel VOC Analyzer",
            "version": "1.2",
            "description": "Analyze customer feedback and return structured JSON",
            "usage": {
                "single_message": {
                    "command": "python voc_main.py single 'customer message text' [source_id]",
                    "description": "Analyze a single customer message",
                    "example": "python voc_main.py single 'The hotel was terrible and the staff was rude'"
                },
                "bulk_processing": {
                    "command": "python voc_main.py bulk <file_path> [mode] [message_column]",
                    "description": "Process a bulk file (CSV, XLSX, JSON)",
                    "modes": ["json_array", "json_files", "csv_flat"],
                    "example": "python voc_main.py bulk feedback.csv json_array message"
                },
                "shared_drive": {
                    "command": "python voc_main.py shared <file_path_or_url> [mode] [message_column]",
                    "description": "Process file from shared drive or cloud storage",
                    "supported": ["UNC paths", "HTTP/HTTPS URLs", "Google Drive", "SharePoint"],
                    "example": "python voc_main.py shared \\\\server\\share\\feedback.csv csv_flat"
                }
            },
            "output_modes": {
                "json_array": "Single JSON file with array of all results",
                "json_files": "Zipped folder containing individual JSON files",
                "csv_flat": "Flattened CSV file (Power BI ready)"
            },
            "supported_formats": ["CSV", "XLSX", "XLS", "JSON"],
            "other_commands": {
                "help": "Show this help message",
                "version": "Show version information"
            }
        }
        
        return json.dumps(help_text, indent=2)
    
    def _show_version(self) -> str:
        """Show version information"""
        version_info = {
            "name": "OTA & Corporate Travel VOC Analyzer",
            "version": "1.2",
            "description": "Customer feedback analysis tool for OTA and corporate travel",
            "features": [
                "Sentiment analysis",
                "Intent detection", 
                "Entity extraction",
                "Risk assessment",
                "Bulk processing",
                "Shared drive integration",
                "Multiple output formats"
            ],
            "supported_aspects": [
                "Service", "Pricing & Fees", "Payments & Refunds", "Usability & UX",
                "Fulfillment & Operations", "Policy & Fare Rules", "Communications",
                "Loyalty & Vouchers", "Security & Trust", "Car Rental", "Hotel",
                "Flight", "Packages"
            ]
        }
        
        return json.dumps(version_info, indent=2)


def main():
    """Main entry point"""
    cli = WNSVoxAICLI()
    result = cli.run()
    print(result)


if __name__ == "__main__":
    main()