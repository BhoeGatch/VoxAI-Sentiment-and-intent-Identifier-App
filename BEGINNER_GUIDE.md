# 🚀 Beginner's Guide to WNS VoxAI

## What is this tool?
WNS VoxAI is a customer feedback analyzer that reads customer messages and tells you:
- Is the customer happy, sad, or neutral? (Sentiment)
- What are they complaining about? (Reasons)
- What do they want you to do? (Intents)
- How risky is this situation? (Risk scores)

## Step-by-Step Instructions

### Step 1: Install Dependencies
First, you need to install the required Python packages:

```bash
# Open PowerShell in the VOC-Analyzer folder and run:
pip install -r requirements.txt
```

### Step 2: Test with a Single Message

**Option A: Using the batch file (easiest)**
```bash
# Double-click run_voc.bat or run this in PowerShell:
.\run_voc.bat single "The hotel room was dirty and the staff was rude!"
```

**Option B: Using Python directly**
```bash
python src/voc_main.py single "The hotel room was dirty and the staff was rude!"
```

### Step 3: Test with a File

I've created sample files for you to test with. Try these:

**Test with the sample CSV:**
```bash
.\run_voc.bat bulk sample_data/test_feedback.csv json_array message
```

**Test with different output formats:**
```bash
# Get a single JSON file with all results
.\run_voc.bat bulk sample_data/test_feedback.csv json_array message

# Get individual JSON files in a zip
.\run_voc.bat bulk sample_data/test_feedback.csv json_files message

# Get a flattened CSV for Excel/Power BI
.\run_voc.bat bulk sample_data/test_feedback.csv csv_flat message
```

### Step 4: Understanding the Output

The tool creates files in the `output/` folder. Here's what each output mode gives you:

- **json_array**: One JSON file with all feedback analyzed
- **json_files**: A zip file with separate JSON files for each feedback
- **csv_flat**: A CSV file you can open in Excel or import to Power BI

### Step 5: Working with Your Own Data

**For CSV files:**
- Make sure you have a column called "message" with the customer feedback
- If your column has a different name, specify it: `.\run_voc.bat bulk myfile.csv json_array feedback_text`

**For Excel files:**
- Save as .xlsx format
- Same rules apply for column names

## Common Commands Cheat Sheet

```bash
# Analyze one message
.\run_voc.bat single "Your customer message here"

# Process a CSV file
.\run_voc.bat bulk your_file.csv json_array message

# Process from a shared drive
.\run_voc.bat shared "\\server\share\feedback.csv" csv_flat message

# Get help
.\run_voc.bat help

# Check version
.\run_voc.bat version
```

## Troubleshooting

**"Python is not installed"**
- Install Python from python.org
- Make sure to check "Add Python to PATH" during installation

**"pandas not found" or similar errors**
- Run: `pip install -r requirements.txt`

**"File not found"**
- Make sure your file path is correct
- Use quotes around paths with spaces: `"C:\My Files\feedback.csv"`

**Output files location**
- All results are saved in the `output/` folder
- Files are named with timestamps so they don't overwrite each other

## Need Help?
- Run `.\run_voc.bat help` to see all available options
- Check the `output/` folder for your results
- Look at the sample files in `sample_data/` for examples