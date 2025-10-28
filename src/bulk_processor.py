"""
Bulk File Processing Module
Handles batch processing of customer feedback files
"""

import json
import pandas as pd
import zipfile
import os
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any, Optional, Union
from voc_analyzer import VOCAnalyzer


class BulkProcessor:
    """Handles bulk processing of customer feedback files"""
    
    def __init__(self, output_dir: str = "output"):
        self.analyzer = VOCAnalyzer()
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
    
    def process_file(self, file_path: str, mode: str = "json_array", 
                    message_column: str = "message") -> Dict[str, Any]:
        """
        Process a bulk file and return results
        
        Args:
            file_path: Path to input file (CSV, XLSX, or JSON)
            mode: Output mode ('json_array', 'json_files', 'csv_flat')
            message_column: Column name containing customer messages
            
        Returns:
            Dictionary with processing results and output path
        """
        try:
            # Load data
            data = self._load_file(file_path, message_column)
            
            # Process all messages
            results = []
            for idx, row in enumerate(data):
                message = row.get(message_column, "")
                
                # Convert message to string and handle NaN/float values
                if pd.isna(message) or message is None:
                    message = ""
                else:
                    message = str(message)
                
                # Skip empty messages
                if not message or message.strip() == "" or message.lower() in ["nan", "none"]:
                    continue
                    
                source_id = row.get("source_id", f"bulk_{idx}")
                
                # Analyze message
                analysis_result = self.analyzer.analyze_message(message, source_id)
                result_dict = self.analyzer.to_dict(analysis_result)
                
                # Add original row data
                result_dict["original_data"] = row
                results.append(result_dict)
            
            # Generate output based on mode
            output_info = self._generate_output(results, mode, file_path)
            
            return {
                "status": "success",
                "processed_count": len(results),
                "output_mode": mode,
                "output_path": output_info["path"],
                "output_size": output_info.get("size", 0),
                "timestamp": datetime.utcnow().isoformat() + "Z"
            }
            
        except Exception as e:
            return {
                "status": "error",
                "error": str(e),
                "processed_count": 0,
                "timestamp": datetime.utcnow().isoformat() + "Z"
            }
    
    def _load_file(self, file_path: str, message_column: str) -> List[Dict[str, Any]]:
        """Load data from various file formats"""
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        if file_path.suffix.lower() == '.csv':
            df = pd.read_csv(file_path)
            return df.to_dict('records')
        
        elif file_path.suffix.lower() in ['.xlsx', '.xls']:
            df = pd.read_excel(file_path)
            return df.to_dict('records')
        
        elif file_path.suffix.lower() == '.json':
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Handle different JSON structures
            if isinstance(data, list):
                return data
            elif isinstance(data, dict):
                # Assume it's a single record
                return [data]
            else:
                raise ValueError("JSON file must contain an array or object")
        
        else:
            raise ValueError(f"Unsupported file format: {file_path.suffix}")
    
    def _generate_output(self, results: List[Dict], mode: str, 
                        original_file_path: str) -> Dict[str, Any]:
        """Generate output in the specified format"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        base_filename = Path(original_file_path).stem
        
        if mode == "json_array":
            return self._create_json_array(results, base_filename, timestamp)
        
        elif mode == "json_files":
            return self._create_json_files(results, base_filename, timestamp)
        
        elif mode == "csv_flat":
            return self._create_csv_flat(results, base_filename, timestamp)
        
        else:
            raise ValueError(f"Unsupported output mode: {mode}")
    
    def _create_json_array(self, results: List[Dict], base_filename: str, 
                          timestamp: str) -> Dict[str, Any]:
        """Create a single JSON file with all results"""
        output_file = self.output_dir / f"{base_filename}_analyzed_{timestamp}.json"
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        return {
            "path": str(output_file),
            "size": output_file.stat().st_size
        }
    
    def _create_json_files(self, results: List[Dict], base_filename: str, 
                          timestamp: str) -> Dict[str, Any]:
        """Create individual JSON files and zip them"""
        temp_dir = self.output_dir / f"{base_filename}_temp_{timestamp}"
        temp_dir.mkdir(exist_ok=True)
        
        # Create individual JSON files
        for idx, result in enumerate(results):
            source_id = result.get('source_id', f'record_{idx}')
            json_file = temp_dir / f"{source_id}.json"
            
            with open(json_file, 'w', encoding='utf-8') as f:
                json.dump(result, f, indent=2, ensure_ascii=False)
        
        # Create zip file
        zip_file = self.output_dir / f"{base_filename}_analyzed_{timestamp}.zip"
        
        with zipfile.ZipFile(zip_file, 'w', zipfile.ZIP_DEFLATED) as zf:
            for json_file in temp_dir.glob("*.json"):
                zf.write(json_file, json_file.name)
        
        # Clean up temp directory
        for file in temp_dir.glob("*.json"):
            file.unlink()
        temp_dir.rmdir()
        
        return {
            "path": str(zip_file),
            "size": zip_file.stat().st_size,
            "file_count": len(results)
        }
    
    def _create_csv_flat(self, results: List[Dict], base_filename: str, 
                        timestamp: str) -> Dict[str, Any]:
        """Create a flattened CSV file for Power BI"""
        output_file = self.output_dir / f"{base_filename}_analyzed_{timestamp}.csv"
        
        flattened_data = []
        
        for result in results:
            # Start with basic fields
            flat_record = {
                'version': result.get('version'),
                'source_id': result.get('source_id'),
                'timestamp_utc': result.get('timestamp_utc'),
                'sentiment': result.get('sentiment'),
                'sentiment_score': result.get('sentiment_score'),
                'confidence': result.get('confidence'),
                'language': result.get('language'),
                'notes': result.get('notes')
            }
            
            # Flatten entities
            entities = result.get('entities', {})
            for key, value in entities.items():
                if isinstance(value, list):
                    flat_record[f'entity_{key}'] = '|'.join(map(str, value)) if value else None
                else:
                    flat_record[f'entity_{key}'] = value
            
            # Flatten risks
            risks = result.get('risks', {})
            for key, value in risks.items():
                flat_record[f'risk_{key}'] = value
            
            # Handle reasons (take top 3)
            reasons = result.get('reasons', [])[:3]
            for i, reason in enumerate(reasons):
                flat_record[f'reason_{i+1}_aspect'] = reason.get('aspect')
                flat_record[f'reason_{i+1}_code'] = reason.get('reason_code')
                flat_record[f'reason_{i+1}_text'] = reason.get('reason_text')
                flat_record[f'reason_{i+1}_severity'] = reason.get('severity')
                flat_record[f'reason_{i+1}_evidence'] = '|'.join(reason.get('evidence', []))
            
            # Handle intents (take top 3)
            intents = result.get('intents', [])[:3]
            for i, intent in enumerate(intents):
                flat_record[f'intent_{i+1}_name'] = intent.get('intent')
                flat_record[f'intent_{i+1}_certainty'] = intent.get('certainty')
                flat_record[f'intent_{i+1}_evidence'] = '|'.join(intent.get('evidence', []))
            
            # Add original data fields
            original_data = result.get('original_data', {})
            for key, value in original_data.items():
                if key not in flat_record:  # Avoid conflicts
                    flat_record[f'original_{key}'] = value
            
            flattened_data.append(flat_record)
        
        # Create DataFrame and save to CSV
        df = pd.DataFrame(flattened_data)
        df.to_csv(output_file, index=False, encoding='utf-8')
        
        return {
            "path": str(output_file),
            "size": output_file.stat().st_size,
            "columns": len(df.columns),
            "rows": len(df)
        }
    
    def process_from_command_line(self) -> str:
        """Process file from command line arguments"""
        import sys
        
        if len(sys.argv) < 2:
            return json.dumps({
                "error": "Usage: python bulk_processor.py <file_path> [mode] [message_column]"
            })
        
        file_path = sys.argv[1]
        mode = sys.argv[2] if len(sys.argv) > 2 else "json_array"
        message_column = sys.argv[3] if len(sys.argv) > 3 else "message"
        
        result = self.process_file(file_path, mode, message_column)
        return json.dumps(result, indent=2)


def main():
    """Main entry point for bulk processing"""
    processor = BulkProcessor()
    result = processor.process_from_command_line()
    print(result)


if __name__ == "__main__":
    main()