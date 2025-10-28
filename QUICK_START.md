# 🎯 QUICK START - 5 Minutes to Your First Analysis!

## Step 1: Open PowerShell Here
1. Right-click in the VOC-Analyzer folder
2. Select "Open PowerShell window here" or "Open in Terminal"

## Step 2: Try These Commands (Copy & Paste!)

### Test a Single Message
```powershell
.\easy_voc.ps1 -Mode single -Input "The hotel room was dirty and staff was rude!"
```

### Test the Sample Data
```powershell
.\easy_voc.ps1 -Mode sample
```

### Analyze Your Own CSV File
```powershell
.\easy_voc.ps1 -Mode file -Input "your_file.csv"
```

## Step 3: Check Your Results
- Look in the `output/` folder
- Files are named with timestamps so nothing gets overwritten

## 📋 What Your CSV File Should Look Like

```csv
source_id,message
FEED001,"The hotel was terrible and I want a refund!"
FEED002,"Great service, very happy with my booking!"
FEED003,"Website keeps crashing, very frustrating!"
```

**Important:** Make sure your CSV has a column called "message" with the customer feedback.

## 🎯 Quick Examples to Copy-Paste

```powershell
# Negative feedback
.\easy_voc.ps1 -Mode single -Input "Worst customer service ever! I demand a manager!"

# Positive feedback  
.\easy_voc.ps1 -Mode single -Input "Amazing hotel experience! Will definitely book again!"

# Mixed feedback
.\easy_voc.ps1 -Mode single -Input "Hotel was nice but the wifi was terrible and expensive."

# Process sample file as Excel-friendly CSV
.\easy_voc.ps1 -Mode file -Input "sample_data/test_feedback.csv" -OutputType csv_flat
```

## 🎉 You're Ready!

That's it! The tool will:
- ✅ Tell you if customers are happy/sad/neutral
- ✅ Identify what they're complaining about
- ✅ Predict what they want you to do
- ✅ Score how risky the situation is
- ✅ Give you everything in easy-to-use formats

## Need Help?
```powershell
.\easy_voc.ps1  # Shows help
.\run_voc.bat help  # Shows detailed options
```