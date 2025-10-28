# WNS VoxAI - AI-Powered Customer Feedback Analysis Platform

<div align="center">

![WNS VoxAI Logo](https://img.shields.io/badge/WNS%20VoxAI-Customer%20Intelligence-blueviolet?style=for-the-badge)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg?style=for-the-badge)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-2.3.0+-green.svg?style=for-the-badge)](https://flask.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)
[![Production Ready](https://img.shields.io/badge/Production-Ready-brightgreen.svg?style=for-the-badge)]()

*Enterprise-grade customer feedback analysis for travel, hospitality, and service industries*

[🚀 Quick Start](#quick-start) • [📖 Documentation](#documentation) • [🌐 Web Interface](#web-interface) • [☁️ Cloud Deploy](#cloud-deployment) • [🔧 API Reference](#api-reference)

</div>

---

## 🌟 Overview

WNS VoxAI is a comprehensive, production-ready customer feedback analysis platform designed for Online Travel Agencies (OTA), Corporate Travel companies, and service organizations. Built with enterprise security and scalability in mind, it transforms unstructured customer feedback into actionable business insights.

### 🎯 Key Capabilities

- **🧠 AI-Powered Analysis**: Advanced sentiment analysis, intent detection, and entity extraction
- **🌐 Web Interface**: Beautiful, responsive web UI with real-time analysis
- **⚡ Bulk Processing**: Handle thousands of records with CSV, Excel, JSON support
- **🔗 Integration Ready**: REST API, shared drives, cloud storage support
- **📊 Business Intelligence**: Power BI ready outputs with comprehensive metrics
- **🔒 Enterprise Security**: PII masking, security headers, audit trails
- **☁️ Cloud Native**: Docker ready with GCP/Azure deployment scripts

## Features

- **Single Message Analysis**: Process individual customer messages
- **Bulk Processing**: Handle CSV, XLSX, and JSON files with thousands of records
- **Shared Drive Integration**: Access files from UNC paths, HTTP URLs, Google Drive, SharePoint
- **Multiple Output Formats**: JSON arrays, individual JSON files, or flattened CSV for Power BI
- **Comprehensive Taxonomy**: 13+ aspects with granular reason codes for OTA/travel industry
- **Risk Assessment**: Escalation, churn, regulatory, and chargeback risk scoring
- **PII Protection**: Automatic masking of emails and phone numbers

## 🚀 Quick Start

### Prerequisites
- **Python 3.8+** (3.9+ recommended for best performance)
- **pip** package manager
- **Git** (for cloning repository)

### Installation

#### Option 1: Clone from GitHub (Recommended)
```bash
# Clone the repository
git clone https://github.com/your-org/wns-voxai.git
cd wns-voxai

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

#### Option 2: Download ZIP
1. Download and extract the project ZIP
2. Navigate to the project directory
3. Install dependencies:
```bash
pip install -r requirements.txt
```

### 🌐 Web Interface (Recommended for New Users)

Start the web interface for an intuitive experience:

```bash
python web_app.py
```

Open your browser to **http://localhost:5000** and start analyzing feedback instantly!

### 🔧 Command Line Interface

For advanced users and automation:

## Usage

### Single Message Analysis
```bash
python src/voc_main.py single "The hotel was terrible and the staff was rude"
```

### Bulk File Processing
```bash
# Process CSV file, output as JSON array
python src/voc_main.py bulk data/feedback.csv json_array message

# Process Excel file, output as individual JSON files (zipped)
python src/voc_main.py bulk data/feedback.xlsx json_files feedback_text

# Process and output flattened CSV for Power BI
python src/voc_main.py bulk data/feedback.csv csv_flat message
```

### Shared Drive Integration
```bash
# Process from UNC path
python src/voc_main.py shared "\\SharedServer\VOC\feedback.csv" csv_flat

# Process from HTTP URL
python src/voc_main.py shared "https://example.com/feedback.csv" json_array

# Process from Google Drive
python src/voc_main.py shared "https://drive.google.com/file/d/FILE_ID/view" json_files
```

## Output Format

Each analyzed message returns a structured JSON with:

```json
{
  "version": "1.2",
  "source_id": "unique_id",
  "timestamp_utc": "2024-01-01T00:00:00Z",
  "sentiment": "negative",
  "sentiment_score": 0.8,
  "confidence": 0.75,
  "reasons": [
    {
      "aspect": "Service",
      "reason_code": "poor_customer_service",
      "reason_text": "Poor customer service quality",
      "evidence": ["staff was rude"],
      "severity": "high"
    }
  ],
  "intents": [
    {
      "intent": "escalate_complaint",
      "certainty": 0.7,
      "evidence": ["complaint escalation indicators"]
    }
  ],
  "entities": {
    "pnr": "ABC123",
    "vendor": "Marriott",
    "amounts": ["$299"],
    "dates": ["Jan 15, 2024"]
  },
  "risks": {
    "escalation_risk": 0.8,
    "churn_risk": 0.6,
    "regulatory_risk": 0.1,
    "chargeback_risk": 0.3
  },
  "language": "en",
  "notes": "Negative feedback re: Service - Intent: Escalate Complaint"
}
```

## Supported Aspects

- **Service**: Customer service quality, wait times, agent behavior
- **Pricing & Fees**: Hidden fees, price increases, billing errors
- **Payments & Refunds**: Payment processing, refund delays, disputes
- **Usability & UX**: Website/app issues, booking flow problems
- **Fulfillment & Operations**: Booking confirmation, itinerary errors
- **Policy & Fare Rules**: Policy clarity, restrictive rules
- **Communications**: Lack of updates, wrong information
- **Loyalty & Vouchers**: Points issues, voucher problems
- **Security & Trust**: Data privacy, fraud concerns
- **Car Rental**: Vehicle issues, pickup/drop-off problems
- **Hotel**: Room conditions, amenities, check-in issues
- **Flight**: Cancellations, delays, seat assignments
- **Packages**: Bundle mismatches, coordination issues

## Output Modes

1. **json_array**: Single JSON file with array of all results
2. **json_files**: Zipped folder containing individual JSON files
3. **csv_flat**: Flattened CSV file ready for Power BI import

## File Structure

```
VOC-Analyzer/
├── src/
│   ├── voc_analyzer.py          # Core analysis engine
│   ├── single_message_analyzer.py # Single message interface
│   ├── bulk_processor.py        # Bulk file processing
│   ├── shared_drive_processor.py # Shared drive integration
│   └── voc_main.py             # Main CLI interface
├── tests/                      # Test files
├── output/                     # Generated output files
├── config/                     # Configuration files
├── requirements.txt            # Python dependencies
└── README.md                  # This file
```

## API Integration

The modules can be imported and used programmatically:

```python
from src.voc_analyzer import VOCAnalyzer
from src.bulk_processor import BulkProcessor

# Single message analysis
analyzer = VOCAnalyzer()
result = analyzer.analyze_message("Customer feedback text")
json_output = analyzer.to_json(result)

# Bulk processing
processor = BulkProcessor()
result = processor.process_file("feedback.csv", "json_array", "message")
```

## ☁️ Cloud Deployment

### 🐳 Docker Deployment

```bash
# Build the container
docker build -t wns-voxai .

# Run locally
docker run -p 5000:5000 -e FLASK_ENV=production wns-voxai

# Run with persistent storage
docker run -p 5000:5000 -v $(pwd)/output:/app/output wns-voxai
```

### ☁️ Google Cloud Platform

```bash
# Deploy to Cloud Run
./deploy/deploy-gcp.sh

# Or use the batch script on Windows
./deploy/deploy-gcp.bat
```

### ☁️ Microsoft Azure

```bash
# Deploy to Azure Container Apps
./deploy/deploy-azure.sh
```

### 🔧 Production Configuration

1. **Copy environment template:**
```bash
cp config/production.env.template .env
```

2. **Set production variables:**
```bash
# Required for production
FLASK_ENV=production
FLASK_DEBUG=false
SECRET_KEY=your-secure-random-key-here

# Optional optimizations
FLASK_HOST=0.0.0.0  # For container deployment
WORKERS=4           # Based on CPU cores
TIMEOUT=600         # For large file processing
```

3. **Run with production settings:**
```bash
# Using environment variables
export FLASK_ENV=production
python web_app.py

# Using Gunicorn (recommended)
gunicorn -w 4 -t 600 --bind 0.0.0.0:5000 web_app:app
```

## 🔒 Security & Compliance

### Security Features
- ✅ **PII Protection**: Automatic masking of emails, phone numbers, and sensitive data
- ✅ **Security Headers**: XSS protection, content-type sniffing prevention
- ✅ **File Validation**: Secure file upload with type and size restrictions
- ✅ **Input Sanitization**: All user inputs are validated and sanitized
- ✅ **Environment Variables**: No hardcoded secrets or credentials

### Production Checklist
- [ ] Set `SECRET_KEY` environment variable
- [ ] Set `FLASK_ENV=production`
- [ ] Configure proper logging
- [ ] Set up HTTPS/SSL certificates
- [ ] Configure firewall rules
- [ ] Set up monitoring and alerting
- [ ] Regular security updates

## 📊 Requirements & Dependencies

### System Requirements
- **Python**: 3.8+ (3.11+ recommended)
- **Memory**: 2GB RAM minimum (4GB+ for large files)
- **Storage**: 1GB for application + space for processed files
- **Network**: Internet access for cloud deployment

### Python Dependencies
```
Flask>=2.3.0          # Web framework
pandas>=1.5.0         # Data processing
requests>=2.28.0      # HTTP requests
openpyxl>=3.0.10      # Excel file support
xlrd>=2.0.1           # Excel reading
python-dateutil>=2.8.2 # Date parsing
Werkzeug>=2.3.0       # WSGI utilities
gunicorn>=21.2.0      # Production WSGI server (optional)
```

## 📈 Performance & Scaling

### Performance Guidelines
- **Single Message**: < 100ms response time
- **Bulk Processing**: ~1000 messages per minute
- **File Size Limits**: 16MB upload limit (configurable)
- **Concurrent Users**: 100+ concurrent web users supported

### Scaling Options
1. **Horizontal Scaling**: Deploy multiple instances behind load balancer
2. **Vertical Scaling**: Increase CPU/RAM for faster processing
3. **Cloud Auto-Scaling**: Use GCP Cloud Run or Azure Container Apps
4. **Database Backend**: Add PostgreSQL/MySQL for large-scale operations

## 🔧 Troubleshooting

### Common Issues

**Problem**: Web app won't start
```bash
# Solution: Check Python version and dependencies
python --version  # Should be 3.8+
pip install -r requirements.txt
```

**Problem**: File upload fails
```bash
# Solution: Check file size and format
# Max size: 16MB, Formats: CSV, XLSX, XLS
```

**Problem**: Analysis seems slow
```bash
# Solution: Process smaller batches or increase resources
# For files >1000 rows, consider splitting into chunks
```

### Support
- 📖 **Documentation**: See `BEGINNER_GUIDE.md` for detailed tutorials
- 🚀 **Quick Start**: Run `QUICK_START.md` for step-by-step setup
- 🔧 **Technical Details**: Check `TECHNICAL_SPECIFICATIONS.md`
- 💡 **Examples**: Review `SCORING_EXAMPLES.md` for use cases

## 🏗️ Architecture & Design

WNS VoxAI follows enterprise architecture principles:

- **Modular Design**: Separate concerns for analysis, web UI, and bulk processing
- **Stateless Operation**: No session dependencies, perfect for cloud scaling
- **Secure by Default**: Security headers, input validation, PII protection
- **Standards Compliant**: Follows Python PEP guidelines and web standards
- **Documentation First**: Comprehensive docs for developers and end users

## 📝 Version History

### v2.0 (Current) - Production Release
- ✅ **Web Interface**: Beautiful, responsive UI with real-time analysis
- ✅ **Production Ready**: Security headers, environment variables, Docker support
- ✅ **Cloud Deployment**: GCP and Azure deployment scripts
- ✅ **Enhanced Security**: PII masking, input validation, secure file handling

### v1.2 - Enterprise Features
- ✅ **Shared Drive Integration**: UNC paths, HTTP URLs, cloud storage
- ✅ **Enhanced Taxonomy**: 13+ aspects with granular reason codes
- ✅ **Risk Assessment**: Escalation, churn, regulatory scoring

### v1.1 - Bulk Processing
- ✅ **Bulk Processing**: CSV, Excel, JSON support
- ✅ **Multiple Output Formats**: JSON arrays, individual files, CSV flat

### v1.0 - Initial Release
- ✅ **Single Message Analysis**: Core sentiment and intent detection

---

<div align="center">

**Made with ❤️ by WNS Global Services**

[Website](https://wns.com) • [Support](mailto:support@wns.com) • [Documentation](./BEGINNER_GUIDE.md)

</div>