# WNS VoxAI Utility Scripts

This directory contains command-line utility scripts for convenient access to WNS VoxAI functionality.

## 🛠️ Available Scripts

### Cross-Platform Scripts

#### `run_voc.sh` (Linux/macOS)
Main command-line interface for Unix systems.

```bash
# Single message analysis
./scripts/run_voc.sh single "Customer feedback message here"

# Bulk file processing  
./scripts/run_voc.sh bulk data/feedback.csv json_array message
```

### Windows Scripts

#### `run_voc.bat` (Windows Command Prompt)
Main command-line interface for Windows CMD.

```cmd
REM Single message analysis
scripts\run_voc.bat single "Customer feedback message here"

REM Bulk file processing
scripts\run_voc.bat bulk data\feedback.csv json_array message
```

#### `easy_voc.ps1` (PowerShell)
Simplified PowerShell interface with helpful prompts.

```powershell
# Single message analysis
.\scripts\easy_voc.ps1 -Mode single -InputData "Customer feedback here"

# File processing
.\scripts\easy_voc.ps1 -Mode file -InputData "data\feedback.csv"

# Show help and examples
.\scripts\easy_voc.ps1
```

#### `easy_voc.bat` (Windows Batch - Simple)
Basic Windows batch wrapper for common tasks.

```cmd
REM Run with interactive prompts
scripts\easy_voc.bat
```

## 🚀 Quick Usage

### For Developers
Use the main `run_voc.*` scripts for automation and scripting.

### For Business Users  
Use the `easy_voc.*` scripts for guided, interactive analysis.

### For Web Interface
Start the web application directly:
```bash
python web_app.py
```

## 📋 Prerequisites

- Python 3.8+ installed
- Dependencies installed: `pip install -r requirements.txt`
- Scripts should be run from the project root directory

## 🔧 Script Features

- **Input Validation**: Automatic file format detection
- **Error Handling**: Clear error messages and guidance
- **Cross-Platform**: Works on Windows, Linux, and macOS
- **Flexible Output**: JSON, CSV, or individual file formats
- **Help System**: Built-in examples and usage information

## 📚 Examples

See the main [README.md](../README.md) and [documentation](../docs/) for detailed usage examples and tutorials.

---

*These scripts provide convenient command-line access to the full WNS VoxAI functionality.*