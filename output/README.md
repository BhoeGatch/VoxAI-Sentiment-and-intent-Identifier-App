# WNS VoxAI Output Directory

This directory contains processed analysis results and example outputs.

## 📁 Directory Purpose

When you run WNS VoxAI analysis, the results are automatically saved here with timestamps:
- `message_analysis_YYYYMMDD_HHMMSS.json` - Single message results
- `filename_analyzed_YYYYMMDD_HHMMSS.csv` - Bulk processing results
- `filename_analyzed_YYYYMMDD_HHMMSS.zip` - Individual JSON files (when requested)

## 📊 Included Documentation

### Cost Analysis Reports
- **[COMPLETE_COST_BREAKDOWN.md](COMPLETE_COST_BREAKDOWN.md)** - Comprehensive cloud deployment costs
- **[EXECUTIVE_SUMMARY.md](EXECUTIVE_SUMMARY.md)** - Executive summary of costs and recommendations  
- **[VOC_Cloud_Cost_Analysis.md](VOC_Cloud_Cost_Analysis.md)** - Detailed GCP vs Azure cost comparison

### Analysis Tools
- **[generate_cost_analysis.py](generate_cost_analysis.py)** - Script to generate Excel cost analysis workbooks

## 🔄 File Management

### Automatic Cleanup
- Files older than 30 days are automatically cleaned up (configurable)
- Temporary processing files are removed after successful completion
- Failed processing attempts are logged and cleaned up

### File Formats
- **CSV**: Excel and Power BI ready format with all metrics
- **JSON**: Structured data for API integration and custom processing
- **ZIP**: Individual JSON files for each analyzed record

## 🚫 Version Control Note

**This directory is excluded from version control** via `.gitignore` to prevent:
- Large processed data files from bloating the repository
- Potential inclusion of sensitive customer data
- Temporary files from cluttering the codebase

Only documentation files (`.md`) and utility scripts (`.py`) are included in version control.

## 📈 Sample Outputs

For examples of what outputs look like, see:
- [SCORING_EXAMPLES.md](../docs/SCORING_EXAMPLES.md) - Real analysis examples
- [YOUR_DATA_EXPLAINED.md](../docs/YOUR_DATA_EXPLAINED.md) - Output format explanations

---

*This directory is automatically managed by WNS VoxAI. You can safely delete old files to free up space.*