# 📊 **Scoring Examples - See How It Works!**

Based on the live examples we just ran, here's exactly how the scoring works:

---

## 🔥 **Example 1: ANGRY Customer**
**Message**: "This is absolutely unacceptable! I demand to speak to your manager right now!"

| Metric | Score | Why This Score? |
|--------|-------|----------------|
| **sentiment** | negative | Contains "unacceptable" (strong negative word) |
| **sentiment_score** | 1.0 | Very strong emotional language |
| **confidence** | 0.5 | Clear negative words detected |
| **escalation_risk** | 0.4 | Contains "manager" (escalation trigger) |
| **churn_risk** | 0.3 | Negative sentiment increases churn risk |
| **reason_1_severity** | high | "unacceptable" = high severity word |
| **intent_1** | escalate_complaint | "manager" detected |
| **intent_1_certainty** | 0.3 | Clear escalation signal |

**🚨 Action Needed**: High priority - contact immediately!

---

## 😐 **Example 2: MILD Complaint**  
**Message**: "The room was okay but the wifi was a bit slow"

| Metric | Score | Why This Score? |
|--------|-------|----------------|
| **sentiment** | neutral | "okay" and "bit slow" are mild |
| **sentiment_score** | 0.0 | No strong emotional words |
| **confidence** | 0.3 | Mixed signals (okay vs slow) |
| **escalation_risk** | 0.0 | No escalation words |
| **churn_risk** | 0.0 | No strong negative emotions |
| **reason_1_severity** | low | "bit slow" is mild complaint |
| **intents** | [] | No clear action requested |

**✅ Action Needed**: Low priority - standard follow-up

---

## 😊 **Example 3: HAPPY Customer**
**Message**: "Excellent service! Amazing staff and will definitely book again!"

| Metric | Score | Why This Score? |
|--------|-------|----------------|
| **sentiment** | positive | "Excellent", "Amazing" are positive |
| **sentiment_score** | 1.0 | Very strong positive words |
| **confidence** | 0.6 | Clear positive indicators |
| **escalation_risk** | 0.0 | No negative words |
| **churn_risk** | 0.0 | Wants to "book again" |
| **reason_1_severity** | low | Even positive mentions are "low" severity |
| **intent_1** | rebook | "book again" detected |
| **intent_1_certainty** | 0.3 | Clear rebooking signal |

**🎉 Action Needed**: Follow up for testimonial/review!

---

## 🎯 **Key Patterns You'll See**

### **Sentiment Score vs Sentiment Type**
- **sentiment_score** = How STRONG the emotion is (0-1)
- **sentiment** = WHETHER it's positive/negative/neutral
- You can have: sentiment_score=1.0 with sentiment="positive" OR "negative"

### **Confidence Patterns**
- **High confidence (0.7-0.9)**: Lots of clear emotion words
- **Medium confidence (0.4-0.6)**: Some emotion words
- **Low confidence (0.1-0.3)**: Neutral or mixed signals

### **Risk Score Triggers**
- **Escalation**: "manager", "supervisor", "escalate", "complaint"
- **Churn**: "never again", "switching", "competitor", "last time"  
- **Regulatory**: "fraud", "scam", "report", "authorities"
- **Chargeback**: "dispute", "chargeback", "unauthorized"

### **Severity Logic**
- **HIGH**: "terrible", "awful", "worst", "unacceptable", "disgusted"
- **MEDIUM**: "bad", "poor", "frustrated", "disappointed", "problem"
- **LOW**: Everything else (including positive mentions!)

### **Intent Detection**
- **refund**: "money back", "refund", "reimburse"
- **cancel**: "cancel", "cancellation"  
- **escalate_complaint**: "manager", "supervisor"
- **rebook**: "book again", "next time"
- **technical_support**: "website", "app", "login", "error"

---

## 📈 **How to Use This in Excel**

### **Create Priority Columns**
```excel
# Urgency Level
=IF(risk_escalation_risk>0.7,"URGENT",IF(risk_churn_risk>0.5,"HIGH","NORMAL"))

# Sentiment Strength  
=IF(sentiment_score>0.7,"STRONG",IF(sentiment_score>0.3,"MODERATE","WEAK"))

# Overall Risk
=MAX(risk_escalation_risk,risk_churn_risk,risk_regulatory_risk,risk_chargeback_risk)

# Action Required
=IF(risk_escalation_risk>0.7,"CALL CUSTOMER",IF(sentiment="negative","EMAIL FOLLOW-UP","STANDARD"))
```

### **Filtering Tips**
1. **Sort by escalation_risk DESC** - Handle angry customers first
2. **Filter sentiment="negative" AND sentiment_score>0.7** - Strong complaints
3. **Filter intent_1="refund"** - Customers wanting money back
4. **Filter reason_1_severity="high"** - Serious problems

---

## 🏆 **Pro Tips**

1. **Focus on Risk Scores First**: These predict future problems
2. **High Sentiment Score + Negative = Priority**: Very angry customers
3. **Low Confidence Scores**: Might need human review
4. **Severity vs Sentiment**: Even positive feedback can mention problems (low severity)
5. **Intent Certainty**: >0.5 means customer clearly wants this action

**The scoring system helps you automatically prioritize which customers need immediate attention!** 🚀