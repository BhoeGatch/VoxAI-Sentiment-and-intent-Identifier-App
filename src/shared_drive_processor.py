"""
Shared Drive Integration Module
Handles file access from shared drives and cloud storage
"""

import os
import json
import requests
import tempfile
import shutil
from pathlib import Path
from typing import Optional, Dict, Any, Union
from urllib.parse import urlparse
import re


class SharedDriveConnector:
    """Handles connections to various shared drive systems"""
    
    def __init__(self, temp_dir: Optional[str] = None):
        self.temp_dir = Path(temp_dir) if temp_dir else Path(tempfile.gettempdir()) / "voc_analyzer"
        self.temp_dir.mkdir(exist_ok=True)
    
    def access_file(self, file_path: str) -> Dict[str, Any]:
        """
        Access file from various sources (UNC path, HTTP URL, etc.)
        
        Args:
            file_path: Path or URL to the file
            
        Returns:
            Dictionary with local file path and metadata
        """
        try:
            if self._is_unc_path(file_path):
                return self._access_unc_path(file_path)
            
            elif self._is_http_url(file_path):
                return self._access_http_url(file_path)
            
            elif self._is_google_drive_url(file_path):
                return self._access_google_drive(file_path)
            
            elif self._is_sharepoint_url(file_path):
                return self._access_sharepoint(file_path)
            
            elif os.path.exists(file_path):
                return self._access_local_file(file_path)
            
            else:
                raise ValueError(f"Unsupported file path or URL: {file_path}")
                
        except Exception as e:
            return {
                "status": "error",
                "error": str(e),
                "local_path": None
            }
    
    def _is_unc_path(self, path: str) -> bool:
        """Check if path is a UNC path (Windows network share)"""
        return path.startswith(r"\\") or path.startswith("//")
    
    def _is_http_url(self, path: str) -> bool:
        """Check if path is an HTTP/HTTPS URL"""
        return path.startswith(("http://", "https://"))
    
    def _is_google_drive_url(self, path: str) -> bool:
        """Check if path is a Google Drive URL"""
        return "drive.google.com" in path or "docs.google.com" in path
    
    def _is_sharepoint_url(self, path: str) -> bool:
        """Check if path is a SharePoint URL"""
        return "sharepoint.com" in path or ".sharepoint." in path
    
    def _access_unc_path(self, unc_path: str) -> Dict[str, Any]:
        """Access file from UNC network path"""
        try:
            if not os.path.exists(unc_path):
                raise FileNotFoundError(f"UNC path not accessible: {unc_path}")
            
            # For UNC paths, we can work directly or copy to temp
            file_info = os.stat(unc_path)
            
            return {
                "status": "success",
                "local_path": unc_path,  # Use directly
                "original_path": unc_path,
                "file_size": file_info.st_size,
                "access_method": "unc_direct"
            }
            
        except Exception as e:
            raise Exception(f"Failed to access UNC path {unc_path}: {str(e)}")
    
    def _access_http_url(self, url: str) -> Dict[str, Any]:
        """Download file from HTTP/HTTPS URL"""
        try:
            # Download the file
            response = requests.get(url, stream=True, timeout=30)
            response.raise_for_status()
            
            # Determine file extension from URL or Content-Type
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            
            if not filename or '.' not in filename:
                content_type = response.headers.get('content-type', '')
                if 'csv' in content_type:
                    filename = "downloaded_file.csv"
                elif 'excel' in content_type or 'spreadsheet' in content_type:
                    filename = "downloaded_file.xlsx"
                elif 'json' in content_type:
                    filename = "downloaded_file.json"
                else:
                    filename = "downloaded_file.txt"
            
            # Save to temp directory
            local_path = self.temp_dir / filename
            
            with open(local_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            return {
                "status": "success",
                "local_path": str(local_path),
                "original_path": url,
                "file_size": local_path.stat().st_size,
                "access_method": "http_download"
            }
            
        except Exception as e:
            raise Exception(f"Failed to download from URL {url}: {str(e)}")
    
    def _access_google_drive(self, url: str) -> Dict[str, Any]:
        """Access file from Google Drive"""
        try:
            # Extract file ID from various Google Drive URL formats
            file_id = self._extract_google_drive_id(url)
            
            if not file_id:
                raise ValueError("Could not extract Google Drive file ID from URL")
            
            # Convert to direct download URL
            download_url = f"https://drive.google.com/uc?id={file_id}&export=download"
            
            # Use HTTP download method
            return self._access_http_url(download_url)
            
        except Exception as e:
            raise Exception(f"Failed to access Google Drive file {url}: {str(e)}")
    
    def _extract_google_drive_id(self, url: str) -> Optional[str]:
        """Extract file ID from Google Drive URL"""
        patterns = [
            r'/file/d/([a-zA-Z0-9-_]+)',
            r'id=([a-zA-Z0-9-_]+)',
            r'/d/([a-zA-Z0-9-_]+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        
        return None
    
    def _access_sharepoint(self, url: str) -> Dict[str, Any]:
        """Access file from SharePoint (basic implementation)"""
        try:
            # For SharePoint, we'll try to convert to a direct download URL
            # This is a simplified approach - production would need proper authentication
            
            if "?download=1" not in url:
                # Try to add download parameter
                separator = "&" if "?" in url else "?"
                download_url = f"{url}{separator}download=1"
            else:
                download_url = url
            
            return self._access_http_url(download_url)
            
        except Exception as e:
            # Fallback: try original URL
            try:
                return self._access_http_url(url)
            except:
                raise Exception(f"Failed to access SharePoint file {url}: {str(e)}")
    
    def _access_local_file(self, file_path: str) -> Dict[str, Any]:
        """Access local file"""
        try:
            file_info = os.stat(file_path)
            
            return {
                "status": "success",
                "local_path": file_path,
                "original_path": file_path,
                "file_size": file_info.st_size,
                "access_method": "local_direct"
            }
            
        except Exception as e:
            raise Exception(f"Failed to access local file {file_path}: {str(e)}")
    
    def cleanup_temp_files(self):
        """Clean up temporary downloaded files"""
        try:
            if self.temp_dir.exists():
                for file in self.temp_dir.glob("*"):
                    if file.is_file():
                        file.unlink()
        except Exception as e:
            print(f"Warning: Could not clean up temp files: {e}")


class SharedDriveProcessor:
    """Combines shared drive access with bulk processing"""
    
    def __init__(self, output_dir: str = "output"):
        self.connector = SharedDriveConnector()
        # Import here to avoid circular imports
        from bulk_processor import BulkProcessor
        self.processor = BulkProcessor(output_dir)
    
    def process_shared_file(self, file_path: str, mode: str = "json_array", 
                           message_column: str = "message") -> Dict[str, Any]:
        """
        Process a file from shared drive/cloud storage
        
        Args:
            file_path: Path or URL to the file
            mode: Output mode ('json_array', 'json_files', 'csv_flat')
            message_column: Column name containing customer messages
            
        Returns:
            Dictionary with processing results
        """
        try:
            # Access the file
            access_result = self.connector.access_file(file_path)
            
            if access_result["status"] != "success":
                return {
                    "status": "error",
                    "error": f"Failed to access file: {access_result.get('error', 'Unknown error')}",
                    "original_path": file_path
                }
            
            local_path = access_result["local_path"]
            
            # Process the file
            process_result = self.processor.process_file(local_path, mode, message_column)
            
            # Add access information to result
            process_result["original_path"] = file_path
            process_result["access_method"] = access_result.get("access_method")
            process_result["file_size"] = access_result.get("file_size")
            
            return process_result
            
        except Exception as e:
            return {
                "status": "error",
                "error": str(e),
                "original_path": file_path,
                "processed_count": 0
            }
        
        finally:
            # Clean up temp files
            self.connector.cleanup_temp_files()
    
    def process_from_command_line(self) -> str:
        """Process shared file from command line arguments"""
        import sys
        
        if len(sys.argv) < 2:
            return json.dumps({
                "error": "Usage: python shared_drive_processor.py <file_path_or_url> [mode] [message_column]"
            })
        
        file_path = sys.argv[1]
        mode = sys.argv[2] if len(sys.argv) > 2 else "json_array"
        message_column = sys.argv[3] if len(sys.argv) > 3 else "message"
        
        result = self.process_shared_file(file_path, mode, message_column)
        return json.dumps(result, indent=2)


def main():
    """Main entry point for shared drive processing"""
    processor = SharedDriveProcessor()
    result = processor.process_from_command_line()
    print(result)


if __name__ == "__main__":
    main()