# 📊 Understanding VOC Analyzer Scores & Metrics

## 🎯 What Do All These Numbers Mean?

When you see the CSV output, there are lots of columns with scores and numbers. Here's exactly what each one means and how it's calculated:

---

## 😊😐😠 **Sentiment Scoring**

### `sentiment_score` (0.0 to 1.0)
**What it means**: How strong the customer's emotion is
- **0.0** = Completely neutral (no emotion)
- **0.5** = Moderate emotion
- **1.0** = Very strong emotion (very happy OR very angry)

**How it's calculated**:
- App counts positive words ("excellent", "great", "love")
- App counts negative words ("terrible", "awful", "hate") 
- Score = strength of emotion (doesn't tell you if positive/negative)
- Look at `sentiment` column to see if it's "positive" or "negative"

**Example**:
- "The hotel was okay" → sentiment_score = 0.2 (weak emotion)
- "The hotel was TERRIBLE!" → sentiment_score = 1.0 (strong emotion)

### `confidence` (0.0 to 1.0)
**What it means**: How sure the app is about its sentiment analysis
- **0.3** = Not very confident (maybe neutral message)
- **0.6** = Moderately confident 
- **0.9** = Very confident (lots of clear emotion words)

**How it's calculated**:
- More emotion words = higher confidence
- Mixed signals (both positive and negative) = lower confidence

---

## ⚠️ **Risk Scoring** (All 0.0 to 1.0)

### `risk_escalation_risk`
**What it means**: Will this customer complain to management?
- **0.0-0.3** = Low risk (unlikely to escalate)
- **0.4-0.7** = Medium risk (might escalate)
- **0.8-1.0** = High risk (likely wants manager/supervisor)

**Triggers**: Words like "manager", "supervisor", "escalate", "complaint", "unacceptable"

### `risk_churn_risk` 
**What it means**: Will this customer stop using your service?
- **0.0-0.2** = Low risk (likely to stay)
- **0.3-0.6** = Medium risk (might leave)
- **0.7-1.0** = High risk (probably switching to competitor)

**Triggers**: "never again", "switching", "competitor", "last time", "done with"

### `risk_regulatory_risk`
**What it means**: Will this customer report you to authorities?
- **0.0-0.1** = Low risk 
- **0.2-0.4** = Medium risk
- **0.5-1.0** = High risk (might file complaints with regulators)

**Triggers**: "fraud", "scam", "illegal", "report", "authorities", "better business bureau"

### `risk_chargeback_risk`
**What it means**: Will this customer dispute the payment with their bank?
- **0.0-0.2** = Low risk
- **0.3-0.5** = Medium risk  
- **0.6-1.0** = High risk (likely to do chargeback)

**Triggers**: "chargeback", "dispute", "credit card", "bank", "unauthorized"

---

## 💡 **Intent Scoring**

### `intent_1_certainty`, `intent_2_certainty` (0.0 to 1.0)
**What it means**: How confident the app is that the customer wants this action
- **0.1-0.3** = Might want this (weak signals)
- **0.4-0.6** = Probably wants this (moderate signals)
- **0.7-1.0** = Definitely wants this (strong signals)

**Common Intents**:
- **refund**: "money back", "refund", "reimburse"
- **escalate_complaint**: "manager", "supervisor", "escalate"
- **cancel**: "cancel", "cancellation"
- **technical_support**: "website", "app", "login", "error"

---

## 🎯 **Reason Severity**

### `reason_1_severity`, `reason_2_severity`, `reason_3_severity`
**What it means**: How serious is each problem the customer mentioned?
- **"low"** = Minor annoyance (easy to fix)
- **"medium"** = Noticeable problem (needs attention)
- **"high"** = Major issue (urgent action needed)

**How it's determined**:
- **HIGH**: Words like "terrible", "awful", "worst", "hate", "disgusted", "unacceptable", "fraud"
- **MEDIUM**: Words like "bad", "poor", "frustrated", "disappointed", "problem", "issue"
- **LOW**: Everything else or mild complaints

---

## 📈 **How to Use These Scores**

### **Priority Matrix**
```
High Priority: risk_escalation_risk > 0.7 OR risk_churn_risk > 0.6
Medium Priority: sentiment_score > 0.7 AND sentiment = "negative"
Low Priority: confidence < 0.4 OR sentiment = "neutral"
```

### **Action Guidelines**
- **Escalation Risk > 0.8**: Contact customer immediately, offer manager call
- **Churn Risk > 0.7**: Retention team should intervene with special offers
- **Regulatory Risk > 0.5**: Legal/compliance team should review
- **Chargeback Risk > 0.6**: Proactive refund consideration

### **Excel Formulas You Can Use**
```excel
# Create urgency score
=IF(risk_escalation_risk>0.7,"URGENT",IF(risk_churn_risk>0.6,"HIGH","NORMAL"))

# Sentiment strength
=IF(sentiment_score>0.7,"STRONG",IF(sentiment_score>0.3,"MODERATE","WEAK"))

# Overall risk
=MAX(risk_escalation_risk,risk_churn_risk,risk_regulatory_risk,risk_chargeback_risk)
```

---

## 🔍 **Real Examples**

### Example 1: Angry Customer
**Message**: "This is unacceptable! I want to speak to your manager immediately!"
- `sentiment_score`: 1.0 (very strong emotion)
- `confidence`: 0.8 (very sure it's negative)
- `risk_escalation_risk`: 0.9 (definitely wants manager)
- `reason_1_severity`: "high" (used word "unacceptable")

### Example 2: Mild Complaint  
**Message**: "The room was okay but the wifi was a bit slow"
- `sentiment_score`: 0.3 (mild emotion)
- `confidence`: 0.5 (moderate confidence)
- `risk_escalation_risk`: 0.0 (no escalation words)
- `reason_1_severity`: "low" (mild complaint)

### Example 3: Happy Customer
**Message**: "Excellent service! Will definitely book again!"
- `sentiment_score`: 1.0 (very strong positive emotion)
- `confidence`: 0.8 (very confident)
- `risk_churn_risk`: 0.0 (wants to book again)
- `intent_1_certainty`: 0.8 (strong signal for "rebook")

---

## 🎉 **Pro Tips**

1. **Sort by highest risk scores first** - these need immediate attention
2. **Filter by high severity reasons** - these are your biggest problems  
3. **Look for patterns** - if many customers have same reason, it's systemic
4. **Use confidence scores** - low confidence might need manual review
5. **Create alerts** - any escalation_risk > 0.8 should trigger immediate response

This scoring system helps you **prioritize which customers to contact first** and **what kind of response they need**! 🚀