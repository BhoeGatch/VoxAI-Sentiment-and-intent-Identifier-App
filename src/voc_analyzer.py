"""
WNS VoxAI - OTA & Corporate Travel Customer Feedback Analyzer
Core analysis module for customer feedback processing
"""

import re
import json
import pandas as pd
from datetime import datetime
from typing import Dict, List, Any, Optional, Union
from dataclasses import dataclass, asdict
import hashlib


@dataclass
class VOCReason:
    aspect: str
    reason_code: str
    reason_text: str
    evidence: List[str]
    severity: str


@dataclass
class VOCIntent:
    intent: str
    certainty: float
    evidence: List[str]


@dataclass
class VOCEntities:
    pnr: Optional[str] = None
    customer_name: Optional[str] = None
    vendor: Optional[str] = None
    itin_components: List[str] = None
    dates: List[str] = None
    amounts: List[str] = None
    channels: List[str] = None
    location: Optional[str] = None
    loyalty_id: Optional[str] = None
    
    def __post_init__(self):
        if self.itin_components is None:
            self.itin_components = []
        if self.dates is None:
            self.dates = []
        if self.amounts is None:
            self.amounts = []
        if self.channels is None:
            self.channels = []


@dataclass
class VOCRisks:
    escalation_risk: float = 0.0
    churn_risk: float = 0.0
    regulatory_risk: float = 0.0
    chargeback_risk: float = 0.0


@dataclass
class VOCAnalysisResult:
    version: str = "1.2"
    source_id: Optional[str] = None
    timestamp_utc: Optional[str] = None
    sentiment: str = "neutral"
    sentiment_score: float = 0.0
    confidence: float = 0.0
    reasons: List[VOCReason] = None
    intents: List[VOCIntent] = None
    entities: VOCEntities = None
    risks: VOCRisks = None
    language: str = "en"
    notes: str = ""
    
    def __post_init__(self):
        if self.reasons is None:
            self.reasons = []
        if self.intents is None:
            self.intents = []
        if self.entities is None:
            self.entities = VOCEntities()
        if self.risks is None:
            self.risks = VOCRisks()


class VOCAnalyzer:
    """Main VOC Analysis Engine"""
    
    def __init__(self):
        self.aspect_taxonomy = self._load_aspect_taxonomy()
        self.intent_taxonomy = self._load_intent_taxonomy()
        self.sentiment_keywords = self._load_sentiment_keywords()
        self.entity_patterns = self._load_entity_patterns()
    
    def _load_aspect_taxonomy(self) -> Dict[str, Dict[str, str]]:
        """Load comprehensive OTA aspect taxonomy"""
        return {
            # Service Aspects
            "Service": {
                "poor_customer_service": "Poor customer service quality",
                "long_wait_times": "Long wait times for support",
                "unhelpful_agent": "Unhelpful or rude agent",
                "multiple_transfers": "Multiple transfers between agents",
                "no_callback": "No callback received as promised",
                "language_barrier": "Language or communication barrier",
                "after_hours_support": "Limited after-hours support",
                "chat_unavailable": "Chat support unavailable",
                "phone_issues": "Phone system or connection issues"
            },
            
            # Pricing & Fees
            "Pricing & Fees": {
                "hidden_fees": "Hidden or unexpected fees",
                "price_increase": "Price increase after booking",
                "overcharged": "Overcharged or billing error",
                "fee_transparency": "Lack of fee transparency",
                "exchange_fees": "High exchange or change fees",
                "cancellation_fees": "High cancellation fees",
                "service_fees": "Excessive service fees",
                "currency_conversion": "Currency conversion issues",
                "tax_discrepancy": "Tax calculation discrepancy"
            },
            
            # Payments & Refunds
            "Payments & Refunds": {
                "payment_failure": "Payment processing failure",
                "refund_delay": "Delayed refund processing",
                "partial_refund": "Partial refund received",
                "no_refund": "Refund denied or not received",
                "credit_card_issues": "Credit card processing issues",
                "payment_method_rejected": "Payment method rejected",
                "refund_method_issue": "Refund method different from payment",
                "dispute_resolution": "Payment dispute resolution needed",
                "voucher_issues": "Voucher redemption problems"
            },
            
            # Usability & UX
            "Usability & UX": {
                "website_errors": "Website errors or crashes",
                "mobile_app_issues": "Mobile app functionality issues",
                "booking_flow_problems": "Booking flow problems",
                "search_functionality": "Search functionality issues",
                "login_issues": "Login or account access issues",
                "slow_performance": "Slow website or app performance",
                "navigation_difficulty": "Difficult navigation or interface",
                "checkout_problems": "Checkout process problems",
                "password_reset": "Password reset issues"
            },
            
            # Fulfillment & Operations
            "Fulfillment & Operations": {
                "booking_not_confirmed": "Booking not confirmed by vendor",
                "itinerary_errors": "Itinerary errors or discrepancies",
                "no_confirmation": "No confirmation received",
                "wrong_booking_details": "Wrong booking details recorded",
                "duplicate_booking": "Duplicate booking created",
                "inventory_issues": "Inventory or availability issues",
                "vendor_coordination": "Poor vendor coordination",
                "last_minute_changes": "Last-minute changes by vendor",
                "operational_failure": "General operational failure"
            },
            
            # Policy & Fare Rules
            "Policy & Fare Rules": {
                "policy_not_explained": "Policy not clearly explained",
                "restrictive_rules": "Overly restrictive fare rules",
                "policy_change": "Policy change not communicated",
                "terms_conditions": "Terms and conditions disputes",
                "fare_rule_violation": "Fare rule interpretation issues",
                "cancellation_policy": "Cancellation policy disputes",
                "change_policy": "Change policy restrictions",
                "baggage_policy": "Baggage policy issues",
                "pet_policy": "Pet travel policy problems"
            },
            
            # Communications
            "Communications": {
                "no_communication": "Lack of communication or updates",
                "wrong_information": "Wrong or misleading information",
                "delayed_notification": "Delayed notifications",
                "communication_channel": "Communication channel issues",
                "language_support": "Language support problems",
                "notification_preferences": "Notification preference issues",
                "spam_communications": "Unwanted or spam communications",
                "unclear_messaging": "Unclear or confusing messaging",
                "missing_documentation": "Missing documentation"
            },
            
            # Loyalty & Vouchers
            "Loyalty & Vouchers": {
                "points_not_credited": "Loyalty points not credited",
                "voucher_invalid": "Voucher invalid or expired",
                "reward_redemption": "Reward redemption issues",
                "tier_benefits": "Tier benefits not applied",
                "voucher_restrictions": "Voucher usage restrictions",
                "loyalty_program_issues": "General loyalty program issues",
                "points_expiration": "Points expiration concerns",
                "status_match": "Status match problems",
                "credit_application": "Travel credit application issues"
            },
            
            # Security & Trust
            "Security & Trust": {
                "data_privacy": "Data privacy concerns",
                "fraud_concerns": "Fraud or security concerns",
                "identity_verification": "Identity verification issues",
                "account_security": "Account security problems",
                "payment_security": "Payment security concerns",
                "phishing_concerns": "Phishing or scam concerns",
                "data_breach": "Data breach notifications",
                "unauthorized_access": "Unauthorized account access",
                "trust_issues": "General trust issues"
            },
            
            # Car Rental Specific
            "Car Rental": {
                "vehicle_unavailable": "Requested vehicle unavailable",
                "vehicle_condition": "Poor vehicle condition",
                "upgrade_downgrade": "Unexpected upgrade or downgrade",
                "pickup_location": "Pickup location issues",
                "drop_off_issues": "Drop-off process problems",
                "insurance_confusion": "Insurance coverage confusion",
                "fuel_policy": "Fuel policy disputes",
                "damage_claims": "Damage claim disputes",
                "additional_driver": "Additional driver fee issues",
                "age_restrictions": "Age restriction problems",
                "cross_border": "Cross-border rental restrictions",
                "equipment_rental": "Equipment rental issues",
                "mileage_restrictions": "Mileage restriction problems"
            },
            
            # Hotel Specific
            "Hotel": {
                "room_unavailable": "Room type unavailable",
                "room_condition": "Poor room condition",
                "amenity_issues": "Amenity not available or poor",
                "check_in_problems": "Check-in process problems",
                "check_out_issues": "Check-out process issues",
                "housekeeping": "Housekeeping service issues",
                "noise_issues": "Noise or disturbance issues",
                "location_access": "Hotel location or access issues",
                "parking_issues": "Parking availability or fees",
                "wifi_problems": "WiFi connectivity problems",
                "breakfast_issues": "Breakfast service problems",
                "pool_spa": "Pool or spa facility issues",
                "concierge_service": "Concierge service problems"
            },
            
            # Flight Specific
            "Flight": {
                "flight_cancelled": "Flight cancellation",
                "flight_delayed": "Flight delays",
                "seat_assignment": "Seat assignment issues",
                "baggage_issues": "Baggage handling problems",
                "boarding_problems": "Boarding process issues",
                "in_flight_service": "In-flight service quality",
                "special_assistance": "Special assistance needs",
                "meal_service": "Meal service issues",
                "connecting_flights": "Connecting flight problems",
                "aircraft_change": "Aircraft or route changes",
                "overbooking": "Flight overbooking issues",
                "schedule_changes": "Schedule change impacts",
                "airline_policies": "Airline-specific policy issues"
            },
            
            # Package/Bundle Specific
            "Packages": {
                "component_mismatch": "Package component mismatch",
                "package_pricing": "Package pricing discrepancies",
                "customization_limits": "Package customization limits",
                "package_cancellation": "Package cancellation issues",
                "component_quality": "Poor quality of package components",
                "coordination_issues": "Poor coordination between package elements",
                "package_communication": "Package-specific communication issues",
                "upgrade_restrictions": "Package upgrade restrictions",
                "flexibility_issues": "Package flexibility limitations"
            }
        }
    
    def _load_intent_taxonomy(self) -> List[str]:
        """Load intent taxonomy"""
        return [
            "cancel",
            "rebook", 
            "change_itinerary",
            "refund",
            "status_update",
            "apply_voucher",
            "add_ancillary",
            "request_invoice",
            "technical_support",
            "escalate_complaint",
            "general_feedback",
            "seek_compensation",
            "price_match",
            "vendor_contact_request"
        ]
    
    def _load_sentiment_keywords(self) -> Dict[str, List[str]]:
        """Load sentiment analysis keywords"""
        return {
            "positive": [
                "excellent", "great", "amazing", "fantastic", "wonderful", "perfect",
                "love", "satisfied", "happy", "pleased", "impressed", "recommend",
                "smooth", "easy", "helpful", "professional", "quick", "efficient"
            ],
            "negative": [
                "terrible", "awful", "horrible", "worst", "hate", "disgusted",
                "frustrated", "angry", "disappointed", "unacceptable", "ridiculous",
                "pathetic", "useless", "broken", "failed", "nightmare", "disaster",
                "scam", "fraud", "misleading", "incompetent", "rude", "unhelpful"
            ],
            "mixed": [
                "but", "however", "although", "except", "unfortunately", "mixed",
                "partly", "somewhat", "decent", "okay", "average", "could be better"
            ]
        }
    
    def _load_entity_patterns(self) -> Dict[str, str]:
        """Load regex patterns for entity extraction"""
        return {
            "pnr": r"\b[A-Z0-9]{6}\b",
            "email": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b",
            "phone": r"\b(?:\+?1[-.\s]?)?\(?[0-9]{3}\)?[-.\s]?[0-9]{3}[-.\s]?[0-9]{4}\b",
            "amount": r"\$[0-9,]+\.?[0-9]*|[0-9,]+\.?[0-9]*\s*(?:USD|dollars?|EUR|euros?)",
            "date": r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2},?\s+\d{4}|\d{1,2}[/-]\d{1,2}[/-]\d{2,4}",
            "loyalty_id": r"\b(?:frequent\s+flyer|ff|loyalty|member)\s*#?\s*[A-Z0-9]{6,12}\b",
            "confirmation": r"\bconfirmation\s*#?\s*[A-Z0-9]{6,12}\b"
        }
    
    def analyze_message(self, message: str, source_id: Optional[str] = None) -> VOCAnalysisResult:
        """Analyze a single customer message"""
        
        # Initialize result
        result = VOCAnalysisResult()
        result.source_id = source_id or self._generate_source_id(message)
        result.timestamp_utc = datetime.utcnow().isoformat() + "Z"
        
        # Clean and normalize message
        clean_message = self._clean_message(message)
        
        # Language detection (simple heuristic)
        result.language = self._detect_language(clean_message)
        
        # Sentiment analysis
        sentiment_data = self._analyze_sentiment(clean_message)
        result.sentiment = sentiment_data["sentiment"]
        result.sentiment_score = sentiment_data["score"]
        result.confidence = sentiment_data["confidence"]
        
        # Aspect and reason extraction
        result.reasons = self._extract_reasons(clean_message)
        
        # Intent detection
        result.intents = self._detect_intents(clean_message)
        
        # Entity extraction
        result.entities = self._extract_entities(clean_message)
        
        # Risk assessment
        result.risks = self._assess_risks(clean_message, result.sentiment, result.reasons)
        
        # Generate summary notes
        result.notes = self._generate_notes(clean_message, result)
        
        return result
    
    def _generate_source_id(self, message: str) -> str:
        """Generate a unique source ID for the message"""
        return hashlib.md5(message.encode()).hexdigest()[:8]
    
    def _clean_message(self, message: str) -> str:
        """Clean and normalize the message text"""
        # Remove extra whitespace
        clean = re.sub(r'\s+', ' ', message.strip())
        
        # Mask PII
        clean = re.sub(self.entity_patterns["email"], "[EMAIL_MASKED]", clean)
        clean = re.sub(self.entity_patterns["phone"], "[PHONE_MASKED]", clean)
        
        return clean
    
    def _detect_language(self, message: str) -> str:
        """Simple language detection (defaulting to English)"""
        # This is a placeholder - in production, use a proper language detection library
        return "en"
    
    def _analyze_sentiment(self, message: str) -> Dict[str, Any]:
        """Analyze sentiment of the message"""
        message_lower = message.lower()
        
        pos_count = sum(1 for word in self.sentiment_keywords["positive"] if word in message_lower)
        neg_count = sum(1 for word in self.sentiment_keywords["negative"] if word in message_lower)
        mixed_indicators = sum(1 for word in self.sentiment_keywords["mixed"] if word in message_lower)
        
        # Calculate scores
        total_sentiment_words = pos_count + neg_count
        
        if total_sentiment_words == 0:
            return {"sentiment": "neutral", "score": 0.0, "confidence": 0.3}
        
        pos_ratio = pos_count / total_sentiment_words
        neg_ratio = neg_count / total_sentiment_words
        
        # Determine sentiment
        if mixed_indicators > 0 and abs(pos_ratio - neg_ratio) < 0.3:
            sentiment = "mixed"
            score = (pos_ratio - neg_ratio) * 0.5  # Dampened for mixed
        elif pos_ratio > neg_ratio:
            sentiment = "positive"
            score = pos_ratio - neg_ratio
        elif neg_ratio > pos_ratio:
            sentiment = "negative" 
            score = neg_ratio - pos_ratio
        else:
            sentiment = "neutral"
            score = 0.0
        
        # Confidence based on number of sentiment indicators
        confidence = min(0.9, 0.4 + (total_sentiment_words * 0.1))
        
        return {
            "sentiment": sentiment,
            "score": round(score, 2),
            "confidence": round(confidence, 2)
        }
    
    def _extract_reasons(self, message: str) -> List[VOCReason]:
        """Extract reasons based on aspect taxonomy"""
        reasons = []
        message_lower = message.lower()
        
        for aspect, codes in self.aspect_taxonomy.items():
            for code, description in codes.items():
                # Simple keyword matching - in production, use ML models
                keywords = code.replace("_", " ").split()
                
                if any(keyword in message_lower for keyword in keywords):
                    # Extract evidence (simple approach)
                    evidence = self._extract_evidence(message, keywords)
                    
                    # Determine severity based on sentiment words
                    severity = self._determine_severity(message_lower)
                    
                    reason = VOCReason(
                        aspect=aspect,
                        reason_code=code,
                        reason_text=description,
                        evidence=evidence,
                        severity=severity
                    )
                    reasons.append(reason)
        
        return reasons[:5]  # Limit to top 5 reasons
    
    def _extract_evidence(self, message: str, keywords: List[str]) -> List[str]:
        """Extract evidence quotes from message"""
        sentences = re.split(r'[.!?]', message)
        evidence = []
        
        for sentence in sentences:
            if any(keyword in sentence.lower() for keyword in keywords):
                evidence.append(sentence.strip()[:100])  # Limit length
                break
        
        return evidence
    
    def _determine_severity(self, message_lower: str) -> str:
        """Determine severity based on language intensity"""
        high_intensity = ["terrible", "awful", "worst", "hate", "disgusted", "unacceptable", "fraud", "scam"]
        medium_intensity = ["bad", "poor", "frustrated", "disappointed", "problem", "issue"]
        
        if any(word in message_lower for word in high_intensity):
            return "high"
        elif any(word in message_lower for word in medium_intensity):
            return "medium"
        else:
            return "low"
    
    def _detect_intents(self, message: str) -> List[VOCIntent]:
        """Detect customer intents"""
        intents = []
        message_lower = message.lower()
        
        intent_patterns = {
            "cancel": ["cancel", "cancellation", "cancel my booking"],
            "rebook": ["rebook", "book again", "new booking"],
            "change_itinerary": ["change", "modify", "update", "reschedule"],
            "refund": ["refund", "money back", "reimburse", "return payment"],
            "status_update": ["status", "update", "what happened", "where is"],
            "apply_voucher": ["voucher", "credit", "apply credit"],
            "add_ancillary": ["add", "upgrade", "extra", "additional"],
            "request_invoice": ["invoice", "receipt", "billing"],
            "technical_support": ["technical", "website", "app", "login"],
            "escalate_complaint": ["escalate", "manager", "supervisor", "complaint"],
            "general_feedback": ["feedback", "review", "opinion"],
            "seek_compensation": ["compensation", "compensate", "make up for"],
            "price_match": ["price match", "lower price", "cheaper"],
            "vendor_contact_request": ["contact", "reach", "speak with", "hotel", "airline"]
        }
        
        for intent, patterns in intent_patterns.items():
            matches = sum(1 for pattern in patterns if pattern in message_lower)
            if matches > 0:
                certainty = min(0.9, matches * 0.3)
                evidence = [f"Contains '{pattern}'" for pattern in patterns if pattern in message_lower][:2]
                
                intents.append(VOCIntent(
                    intent=intent,
                    certainty=round(certainty, 2),
                    evidence=evidence
                ))
        
        return sorted(intents, key=lambda x: x.certainty, reverse=True)[:3]
    
    def _extract_entities(self, message: str) -> VOCEntities:
        """Extract entities from the message"""
        entities = VOCEntities()
        
        # PNR extraction
        pnr_matches = re.findall(self.entity_patterns["pnr"], message)
        if pnr_matches:
            entities.pnr = pnr_matches[0]
        
        # Amount extraction
        amount_matches = re.findall(self.entity_patterns["amount"], message)
        entities.amounts = amount_matches[:3]  # Limit to 3
        
        # Date extraction
        date_matches = re.findall(self.entity_patterns["date"], message)
        entities.dates = date_matches[:3]  # Limit to 3
        
        # Loyalty ID extraction
        loyalty_matches = re.findall(self.entity_patterns["loyalty_id"], message, re.IGNORECASE)
        if loyalty_matches:
            entities.loyalty_id = loyalty_matches[0]
        
        # Vendor extraction (simple keyword matching)
        vendors = ["marriott", "hilton", "delta", "united", "american", "hertz", "avis", "enterprise"]
        for vendor in vendors:
            if vendor in message.lower():
                entities.vendor = vendor.title()
                break
        
        # Channel extraction
        channels = ["phone", "email", "chat", "website", "mobile app"]
        for channel in channels:
            if channel in message.lower():
                entities.channels.append(channel)
        
        return entities
    
    def _assess_risks(self, message: str, sentiment: str, reasons: List[VOCReason]) -> VOCRisks:
        """Assess various risk levels"""
        risks = VOCRisks()
        message_lower = message.lower()
        
        # Escalation risk
        escalation_keywords = ["manager", "supervisor", "escalate", "complaint", "unacceptable", "lawyer"]
        escalation_score = sum(0.2 for keyword in escalation_keywords if keyword in message_lower)
        risks.escalation_risk = min(1.0, escalation_score)
        
        # Churn risk
        churn_keywords = ["never again", "switching", "competitor", "last time", "done with"]
        churn_score = sum(0.25 for keyword in churn_keywords if keyword in message_lower)
        if sentiment == "negative":
            churn_score += 0.3
        risks.churn_risk = min(1.0, churn_score)
        
        # Regulatory risk
        regulatory_keywords = ["fraud", "scam", "illegal", "report", "authorities", "better business bureau"]
        regulatory_score = sum(0.3 for keyword in regulatory_keywords if keyword in message_lower)
        risks.regulatory_risk = min(1.0, regulatory_score)
        
        # Chargeback risk
        chargeback_keywords = ["chargeback", "dispute", "credit card", "bank", "unauthorized"]
        chargeback_score = sum(0.25 for keyword in chargeback_keywords if keyword in message_lower)
        if any(reason.aspect == "Payments & Refunds" for reason in reasons):
            chargeback_score += 0.2
        risks.chargeback_risk = min(1.0, chargeback_score)
        
        return risks
    
    def _generate_notes(self, message: str, result: VOCAnalysisResult) -> str:
        """Generate OTA-style summary notes"""
        sentiment_desc = result.sentiment.title()
        
        primary_aspects = [r.aspect for r in result.reasons[:2]]
        aspects_str = ", ".join(primary_aspects) if primary_aspects else "General"
        
        primary_intents = [i.intent.replace("_", " ").title() for i in result.intents[:2]]
        intents_str = ", ".join(primary_intents) if primary_intents else "Feedback"
        
        return f"{sentiment_desc} feedback re: {aspects_str} - Intent: {intents_str}"
    
    def to_dict(self, result: VOCAnalysisResult) -> Dict[str, Any]:
        """Convert VOC result to dictionary"""
        result_dict = asdict(result)
        
        # Clean up nested dataclasses
        result_dict["reasons"] = [asdict(reason) for reason in result.reasons]
        result_dict["intents"] = [asdict(intent) for intent in result.intents]
        result_dict["entities"] = asdict(result.entities)
        result_dict["risks"] = asdict(result.risks)
        
        return result_dict
    
    def to_json(self, result: VOCAnalysisResult) -> str:
        """Convert VOC result to JSON string"""
        return json.dumps(self.to_dict(result), indent=2)