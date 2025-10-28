# 📝 Complete Beginner Tutorial - VOC Analyzer

## What This Tool Does
Imagine you have hundreds of customer complaints and reviews. This tool reads them and tells you:
- **😊😐😠 How customers feel** (happy, neutral, or angry)
- **🎯 What they're complaining about** (hotel room, customer service, refunds, etc.)
- **💡 What they want you to do** (give refund, fix website, call them back)
- **⚠️ How urgent the situation is** (risk of losing customer or getting bad reviews)

## 🚀 Let's Start! (5 minutes)

### Step 1: Open PowerShell
1. Navigate to your VOC-Analyzer folder
2. Hold Shift + Right-click → "Open PowerShell window here"
3. You should see a blue window with text

### Step 2: Your First Analysis
Copy and paste this command (including the quotes):
```
easy_voc.bat single "The hotel room was dirty and staff was rude! I want a refund!"
```

**What you'll see:**
- `sentiment: "negative"` ← Customer is unhappy
- `sentiment_score: 1.0` ← Very negative (scale 0-1)
- `reasons` ← What went wrong (hotel room condition, service issues)
- `intents` ← What customer wants (refund)
- `risks` ← How serious this is

### Step 3: Try the Sample Data
```
easy_voc.bat sample
```

This processes 10 example customer reviews and creates:
- A detailed JSON file with all analysis
- A CSV file you can open in Excel

### Step 4: Check Your Results
1. Open the `output` folder
2. You'll see files like `test_feedback_analyzed_20251008_203024.csv`
3. Open the CSV in Excel to see a spreadsheet with all the analysis!

## 📊 Understanding the Results

### Sentiment (How customers feel)
- **positive**: Happy customers ("Great service!")
- **negative**: Unhappy customers ("Terrible experience!")  
- **mixed**: Both good and bad ("Hotel was nice but wifi was awful")
- **neutral**: No strong emotion ("I booked a room")

### Reasons (What went wrong/right)
The tool identifies specific issues like:
- **Service**: Rude staff, long wait times
- **Hotel**: Dirty rooms, broken AC, noise
- **Flight**: Delays, cancellations, overbooking
- **Payments & Refunds**: Billing errors, delayed refunds
- **Car Rental**: Vehicle problems, pickup issues

### Intents (What customers want)
- **refund**: Give money back
- **escalate_complaint**: They want to speak to a manager
- **rebook**: Make a new reservation
- **technical_support**: Fix website/app issues

### Risk Scores (How urgent - 0 to 1)
- **escalation_risk**: Will they complain to management?
- **churn_risk**: Will they stop using your service?
- **chargeback_risk**: Will they dispute the payment?

## 🗂️ Working With Your Own Data

### Prepare Your File
Create a CSV file with these columns:
```csv
source_id,message
CUST001,"The hotel was great but wifi was slow"
CUST002,"Flight cancelled, no notification, very angry!"
CUST003,"Booking process was smooth and easy"
```

**Important**: The column with customer feedback MUST be called "message"

### Process Your File
```
easy_voc.bat file "C:\path\to\your\feedback.csv"
```

## 📋 Output Formats

### For Excel Users (csv_flat)
```
easy_voc.bat file "your_file.csv"
```
Creates a spreadsheet with one row per customer and all analysis in columns.

### For Developers (json_array) 
```
run_voc.bat bulk your_file.csv json_array message
```
Creates one JSON file with all results.

### For Individual Processing (json_files)
```
run_voc.bat bulk your_file.csv json_files message
```
Creates separate JSON files for each customer (in a zip file).

## 🎯 Real Examples

### Happy Customer
```
easy_voc.bat single "Amazing hotel experience! Staff was friendly and room was perfect!"
```
**Result**: Sentiment = positive, Intent = general_feedback, Low risk scores

### Angry Customer  
```
easy_voc.bat single "Worst service ever! Website crashed, lost my booking, want full refund and speaking to manager!"
```
**Result**: Sentiment = negative, Intent = refund + escalate_complaint, High risk scores

### Technical Issue
```
easy_voc.bat single "Can't login to my account, website keeps saying error 500"
```
**Result**: Intent = technical_support, Aspect = Usability & UX

## 🔧 Common Issues & Solutions

**"Python is not installed"**
- Download Python from python.org
- During installation, check "Add Python to PATH"

**"pandas not found"**
- Run: `pip install -r requirements.txt`

**"File not found"**
- Make sure your file path is correct
- Use full path: `"C:\Users\YourName\Documents\feedback.csv"`
- For paths with spaces, always use quotes

**"No column named 'message'"**
- Your CSV needs a column called "message" with the customer feedback
- OR specify your column name: `run_voc.bat bulk file.csv json_array feedback_text`

## 🎉 You're Ready!

Start with:
1. `easy_voc.bat sample` ← Test with sample data
2. Create your own CSV with customer feedback
3. Run `easy_voc.bat file "your_feedback.csv"`
4. Open the CSV result in Excel
5. Analyze patterns in sentiment, reasons, and risks!

## 📞 Quick Reference Commands

```bash
# Test tool
easy_voc.bat sample

# Single message
easy_voc.bat single "customer message here"

# Your CSV file (creates Excel-friendly output)
easy_voc.bat file "path\to\your\file.csv"

# Help
easy_voc.bat help
run_voc.bat help
```

Happy analyzing! 🚀