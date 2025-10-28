"""
Flask Web Application wrapper for WNS VoxAI
Simple web interface to make the tool accessible via browser
"""

from flask import Flask, request, jsonify, render_template_string, send_file
import os
import json
import tempfile
import pandas as pd
from datetime import datetime
from werkzeug.utils import secure_filename
import sys

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from voc_analyzer import VOCAnalyzer
from bulk_processor import BulkProcessor

app = Flask(__name__)

# Production-ready configuration
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'temp_uploads'
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-key-please-change-in-production')

# Security headers
@app.after_request
def after_request(response):
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    return response

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize analyzers
analyzer = VOCAnalyzer()
bulk_processor = BulkProcessor()

# HTML template for the web interface
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>WNS VoxAI - Customer Feedback Analysis</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body { 
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            line-height: 1.6; color: #333; background: #f8f9fa;
        }
        .container { max-width: 1200px; margin: 0 auto; padding: 20px; }
        .header { 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white; padding: 2rem; border-radius: 10px; margin-bottom: 2rem;
            text-align: center; position: relative; overflow: hidden;
        }
        .header::before {
            content: '';
            position: absolute;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: radial-gradient(circle, rgba(255,255,255,0.1) 1px, transparent 1px);
            background-size: 50px 50px;
            animation: moveBackground 20s linear infinite;
        }
        @keyframes moveBackground {
            0% { transform: translate(0, 0); }
            100% { transform: translate(50px, 50px); }
        }
        .logo-container {
            display: flex;
            align-items: center;
            justify-content: center;
            margin-bottom: 1rem;
            position: relative;
            z-index: 1;
        }
        .voxai-logo {
            width: 120px;
            height: 120px;
            animation: float 3s ease-in-out infinite;
        }
        @keyframes float {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-10px); }
        }
        .header h1 { 
            font-size: 2.5rem; 
            margin-bottom: 0.5rem; 
            position: relative; 
            z-index: 1;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
        }
        .header p { 
            font-size: 1.1rem; 
            opacity: 0.9; 
            position: relative; 
            z-index: 1;
        }
        
        .section { 
            background: white; padding: 2rem; border-radius: 10px; 
            margin-bottom: 2rem; box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        .section h2 { 
            color: #495057; 
            margin-bottom: 1rem; 
            display: flex; 
            align-items: center; 
            font-size: 1.5rem;
        }
        .section h2 .icon {
            width: 32px;
            height: 32px;
            margin-right: 12px;
            flex-shrink: 0;
        }
        
        .form-group { margin-bottom: 1.5rem; }
        label { display: block; margin-bottom: 0.5rem; font-weight: 600; color: #495057; }
        textarea, input[type="file"] { 
            width: 100%; padding: 12px; border: 2px solid #e9ecef; 
            border-radius: 6px; font-size: 1rem; transition: border-color 0.3s;
        }
        textarea:focus, input[type="file"]:focus { 
            outline: none; border-color: #667eea; 
        }
        textarea { height: 120px; resize: vertical; }
        
        .btn { 
            background: #667eea; color: white; padding: 12px 24px; 
            border: none; border-radius: 6px; cursor: pointer; 
            font-size: 1rem; font-weight: 600; transition: all 0.3s;
            margin-right: 10px; margin-bottom: 10px;
        }
        .btn:hover { background: #5a67d8; transform: translateY(-1px); }
        .btn:disabled { background: #6c757d; cursor: not-allowed; transform: none; }
        
        .result { 
            background: #f8f9fa; border: 2px solid #e9ecef; 
            border-radius: 8px; padding: 1.5rem; margin-top: 1.5rem;
        }
        .result h3 { color: #495057; margin-bottom: 1rem; }
        
        .metric { 
            display: inline-block; background: white; padding: 10px 15px; 
            margin: 5px; border-radius: 6px; border-left: 4px solid #667eea;
        }
        .metric strong { color: #495057; }
        
        .positive { border-left-color: #28a745; }
        .negative { border-left-color: #dc3545; }
        .neutral { border-left-color: #6c757d; }
        .mixed { border-left-color: #ffc107; }
        
        .risk-high { background: #f8d7da; border-left-color: #dc3545; }
        .risk-medium { background: #fff3cd; border-left-color: #ffc107; }
        .risk-low { background: #d4edda; border-left-color: #28a745; }
        
        .loading { text-align: center; padding: 2rem; }
        .spinner { 
            border: 4px solid #f3f3f3; border-top: 4px solid #667eea; 
            border-radius: 50%; width: 40px; height: 40px; 
            animation: spin 1s linear infinite; margin: 0 auto 1rem;
        }
        @keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
        
        .file-info { 
            background: #e7f3ff; padding: 15px; border-radius: 6px; 
            margin-top: 10px; border-left: 4px solid #007bff;
        }
        .example { 
            background: #f8f9fa; padding: 15px; border-radius: 6px; 
            margin-top: 10px; border-left: 4px solid #28a745;
        }
        .example strong { color: #495057; }
        
        @media (max-width: 768px) {
            .container { padding: 10px; }
            .header { padding: 1.5rem; }
            .header h1 { font-size: 2rem; }
            .section { padding: 1.5rem; }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <div class="logo-container">
                <svg class="voxai-logo" viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">
                    <!-- Background circle with gradient -->
                    <defs>
                        <linearGradient id="logoGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                            <stop offset="0%" style="stop-color:#ffffff;stop-opacity:0.3" />
                            <stop offset="100%" style="stop-color:#ffffff;stop-opacity:0.1" />
                        </linearGradient>
                        <filter id="glow">
                            <feGaussianBlur stdDeviation="3" result="coloredBlur"/>
                            <feMerge>
                                <feMergeNode in="coloredBlur"/>
                                <feMergeNode in="SourceGraphic"/>
                            </feMerge>
                        </filter>
                    </defs>
                    
                    <!-- Outer ring -->
                    <circle cx="100" cy="100" r="90" fill="none" stroke="url(#logoGrad)" stroke-width="3" opacity="0.6"/>
                    
                    <!-- Sound wave visualization -->
                    <path d="M 60 100 Q 70 80, 80 100 T 100 100" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.8" filter="url(#glow)">
                        <animate attributeName="d" 
                            values="M 60 100 Q 70 80, 80 100 T 100 100;
                                    M 60 100 Q 70 120, 80 100 T 100 100;
                                    M 60 100 Q 70 80, 80 100 T 100 100"
                            dur="2s" repeatCount="indefinite"/>
                    </path>
                    <path d="M 100 100 Q 110 85, 120 100 T 140 100" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.8" filter="url(#glow)">
                        <animate attributeName="d" 
                            values="M 100 100 Q 110 85, 120 100 T 140 100;
                                    M 100 100 Q 110 115, 120 100 T 140 100;
                                    M 100 100 Q 110 85, 120 100 T 140 100"
                            dur="2s" repeatCount="indefinite" begin="0.3s"/>
                    </path>
                    
                    <!-- Central "V" with AI brain -->
                    <path d="M 70 60 L 100 120 L 130 60" stroke="#ffffff" stroke-width="8" fill="none" stroke-linecap="round" filter="url(#glow)"/>
                    
                    <!-- Neural network nodes -->
                    <circle cx="85" cy="75" r="4" fill="#ffffff" opacity="0.9">
                        <animate attributeName="opacity" values="0.5;1;0.5" dur="1.5s" repeatCount="indefinite"/>
                    </circle>
                    <circle cx="100" cy="85" r="5" fill="#ffffff" opacity="0.9">
                        <animate attributeName="opacity" values="0.5;1;0.5" dur="1.5s" repeatCount="indefinite" begin="0.5s"/>
                    </circle>
                    <circle cx="115" cy="75" r="4" fill="#ffffff" opacity="0.9">
                        <animate attributeName="opacity" values="0.5;1;0.5" dur="1.5s" repeatCount="indefinite" begin="1s"/>
                    </circle>
                    
                    <!-- Bottom text curve -->
                    <path id="textPath" d="M 50 140 Q 100 150, 150 140" fill="none"/>
                    <text font-size="16" fill="#ffffff" font-weight="bold" opacity="0.8">
                        <textPath href="#textPath" startOffset="50%" text-anchor="middle">
                            AI POWERED
                        </textPath>
                    </text>
                </svg>
            </div>
            <h1>WNS VoxAI</h1>
            <p>Analyze customer feedback and get actionable insights instantly</p>
        </div>
        
        <!-- Single Message Analysis -->
        <div class="section">
            <h2>
                <svg class="icon" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
                    <!-- Message bubble with sparkle -->
                    <defs>
                        <linearGradient id="msgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                            <stop offset="0%" style="stop-color:#667eea"/>
                            <stop offset="100%" style="stop-color:#764ba2"/>
                        </linearGradient>
                    </defs>
                    <path d="M 20 25 Q 20 15, 30 15 L 70 15 Q 80 15, 80 25 L 80 55 Q 80 65, 70 65 L 45 65 L 30 80 L 30 65 Q 20 65, 20 55 Z" 
                          fill="url(#msgGrad)" opacity="0.9"/>
                    <circle cx="40" cy="40" r="3" fill="white"/>
                    <circle cx="50" cy="40" r="3" fill="white"/>
                    <circle cx="60" cy="40" r="3" fill="white"/>
                    <!-- Sparkle -->
                    <path d="M 75 25 L 77 30 L 82 28 L 78 32 L 80 37 L 75 33 L 70 37 L 72 32 L 68 28 L 73 30 Z" fill="#ffc107" opacity="0.8">
                        <animateTransform attributeName="transform" type="rotate" from="0 75 30" to="360 75 30" dur="4s" repeatCount="indefinite"/>
                    </path>
                </svg>
                Single Message Analysis
            </h2>
            <form id="singleForm">
                <div class="form-group">
                    <label for="message">Customer Message:</label>
                    <textarea id="message" name="message" placeholder="Enter customer feedback here..." required></textarea>
                </div>
                <button type="submit" class="btn">Analyze Message</button>
                <button type="button" class="btn" onclick="loadExample()">Load Example</button>
            </form>
            
            <div class="example">
                <strong>
                    <svg style="width: 20px; height: 20px; vertical-align: middle; margin-right: 5px;" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
                        <circle cx="50" cy="50" r="35" fill="#ffc107" opacity="0.9"/>
                        <path d="M 50 30 L 50 55 L 50 60" stroke="#fff" stroke-width="6" stroke-linecap="round"/>
                        <circle cx="50" cy="72" r="4" fill="#fff"/>
                        <circle cx="50" cy="50" r="40" fill="none" stroke="#ffc107" stroke-width="2" opacity="0.5">
                            <animate attributeName="r" values="40;45;40" dur="2s" repeatCount="indefinite"/>
                            <animate attributeName="opacity" values="0.5;0;0.5" dur="2s" repeatCount="indefinite"/>
                        </circle>
                    </svg>
                    Try these examples:
                </strong><br>
                "The hotel room was dirty and staff was rude! I want a full refund!"<br>
                "Excellent service! Will definitely book again!"<br>
                "Website keeps crashing when I try to make a booking"
            </div>
            
            <div id="singleResult"></div>
        </div>
        
        <!-- Bulk File Analysis -->
        <div class="section">
            <h2>
                <svg class="icon" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
                    <!-- Stacked files with data flow -->
                    <defs>
                        <linearGradient id="fileGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                            <stop offset="0%" style="stop-color:#28a745"/>
                            <stop offset="100%" style="stop-color:#20c997"/>
                        </linearGradient>
                    </defs>
                    <!-- Back file -->
                    <rect x="35" y="25" width="40" height="50" rx="3" fill="#94d3a2" opacity="0.6"/>
                    <!-- Middle file -->
                    <rect x="30" y="30" width="40" height="50" rx="3" fill="#5cb85c" opacity="0.7"/>
                    <!-- Front file -->
                    <rect x="25" y="35" width="40" height="50" rx="3" fill="url(#fileGrad)"/>
                    <!-- File lines -->
                    <line x1="32" y1="45" x2="55" y2="45" stroke="white" stroke-width="2" opacity="0.8"/>
                    <line x1="32" y1="52" x2="58" y2="52" stroke="white" stroke-width="2" opacity="0.8"/>
                    <line x1="32" y1="59" x2="50" y2="59" stroke="white" stroke-width="2" opacity="0.8"/>
                    <!-- Data particles flowing -->
                    <circle cx="70" cy="45" r="2" fill="#667eea">
                        <animate attributeName="cx" values="70;85;70" dur="2s" repeatCount="indefinite"/>
                        <animate attributeName="opacity" values="0;1;0" dur="2s" repeatCount="indefinite"/>
                    </circle>
                    <circle cx="70" cy="55" r="2" fill="#764ba2">
                        <animate attributeName="cx" values="70;85;70" dur="2s" repeatCount="indefinite" begin="0.5s"/>
                        <animate attributeName="opacity" values="0;1;0" dur="2s" repeatCount="indefinite" begin="0.5s"/>
                    </circle>
                    <circle cx="70" cy="65" r="2" fill="#667eea">
                        <animate attributeName="cx" values="70;85;70" dur="2s" repeatCount="indefinite" begin="1s"/>
                        <animate attributeName="opacity" values="0;1;0" dur="2s" repeatCount="indefinite" begin="1s"/>
                    </circle>
                </svg>
                Bulk File Analysis
            </h2>
            <form id="bulkForm" enctype="multipart/form-data">
                <div class="form-group">
                    <label for="file">Upload CSV/Excel File:</label>
                    <input type="file" id="file" name="file" accept=".csv,.xlsx,.xls" required>
                </div>
                <div class="form-group">
                    <label for="messageColumn">Message Column Name:</label>
                    <input type="text" id="messageColumn" name="messageColumn" value="message" 
                           placeholder="Column name containing customer messages" style="width: 300px; height: auto;">
                </div>
                <div class="form-group">
                    <label for="outputMode">Output Format:</label>
                    <select id="outputMode" name="outputMode" style="width: 300px; height: 45px; padding: 10px; border: 2px solid #e9ecef; border-radius: 6px;">
                        <option value="csv_flat">CSV (Excel/PowerBI ready)</option>
                        <option value="json_array">JSON Array</option>
                        <option value="json_files">Individual JSON Files (Zipped)</option>
                    </select>
                </div>
                <button type="submit" class="btn">Process File</button>
            </form>
            
            <div class="file-info">
                <strong>
                    <svg style="width: 20px; height: 20px; vertical-align: middle; margin-right: 5px;" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
                        <rect x="25" y="20" width="50" height="60" rx="3" fill="#007bff" opacity="0.9"/>
                        <rect x="30" y="30" width="40" height="5" fill="white" opacity="0.9"/>
                        <rect x="30" y="40" width="35" height="3" fill="white" opacity="0.7"/>
                        <rect x="30" y="46" width="40" height="3" fill="white" opacity="0.7"/>
                        <rect x="30" y="52" width="30" height="3" fill="white" opacity="0.7"/>
                        <circle cx="75" cy="75" r="15" fill="#28a745"/>
                        <path d="M 68 75 L 72 80 L 82 68" stroke="white" stroke-width="3" fill="none" stroke-linecap="round"/>
                    </svg>
                    File Format:
                </strong><br>
                Your CSV should have a column with customer messages (default: "message")<br>
                <strong>Example:</strong> source_id,customer_name,message,date<br>
                Maximum file size: 16MB
            </div>
            
            <div id="bulkResult"></div>
        </div>
    </div>

    <script>
        // Single message analysis
        document.getElementById('singleForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const message = document.getElementById('message').value;
            const resultDiv = document.getElementById('singleResult');
            
            // Show loading
            resultDiv.innerHTML = '<div class="loading"><div class="spinner"></div>Analyzing message...</div>';
            
            try {
                const response = await fetch('/api/analyze', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ message: message })
                });
                
                const result = await response.json();
                
                if (response.ok) {
                    displaySingleResult(result);
                } else {
                    resultDiv.innerHTML = `<div class="result"><h3>❌ Error</h3><p>${result.error}</p></div>`;
                }
            } catch (error) {
                resultDiv.innerHTML = `<div class="result"><h3>❌ Error</h3><p>Failed to analyze message: ${error.message}</p></div>`;
            }
        });
        
        // Bulk file analysis
        document.getElementById('bulkForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const formData = new FormData();
            const fileInput = document.getElementById('file');
            const messageColumn = document.getElementById('messageColumn').value;
            const outputMode = document.getElementById('outputMode').value;
            
            if (!fileInput.files[0]) {
                alert('Please select a file');
                return;
            }
            
            formData.append('file', fileInput.files[0]);
            formData.append('messageColumn', messageColumn);
            formData.append('outputMode', outputMode);
            
            const resultDiv = document.getElementById('bulkResult');
            resultDiv.innerHTML = '<div class="loading"><div class="spinner"></div>Processing file...</div>';
            
            try {
                const response = await fetch('/api/bulk', {
                    method: 'POST',
                    body: formData
                });
                
                const result = await response.json();
                
                if (response.ok) {
                    displayBulkResult(result);
                } else {
                    resultDiv.innerHTML = `<div class="result"><h3>❌ Error</h3><p>${result.error}</p></div>`;
                }
            } catch (error) {
                resultDiv.innerHTML = `<div class="result"><h3>❌ Error</h3><p>Failed to process file: ${error.message}</p></div>`;
            }
        });
        
        function displaySingleResult(result) {
            const sentiment = result.sentiment;
            const sentimentClass = sentiment;
            
            let riskLevel = 'low';
            const maxRisk = Math.max(result.risks.escalation_risk, result.risks.churn_risk, 
                                   result.risks.regulatory_risk, result.risks.chargeback_risk);
            if (maxRisk > 0.7) riskLevel = 'high';
            else if (maxRisk > 0.3) riskLevel = 'medium';
            
            const topReason = result.reasons[0] || { aspect: 'None', reason_text: 'No specific issues detected' };
            const topIntent = result.intents[0] || { intent: 'general_feedback', certainty: 0 };
            
            document.getElementById('singleResult').innerHTML = `
                <div class="result">
                    <h3>📊 Analysis Results</h3>
                    
                    <div class="metric ${sentimentClass}">
                        <strong>Sentiment:</strong> ${sentiment.charAt(0).toUpperCase() + sentiment.slice(1)} 
                        (${(result.sentiment_score * 100).toFixed(0)}% intensity)
                    </div>
                    
                    <div class="metric">
                        <strong>Confidence:</strong> ${(result.confidence * 100).toFixed(0)}%
                    </div>
                    
                    <div class="metric risk-${riskLevel}">
                        <strong>Risk Level:</strong> ${riskLevel.charAt(0).toUpperCase() + riskLevel.slice(1)}
                    </div>
                    
                    <div class="metric">
                        <strong>Top Issue:</strong> ${topReason.aspect} - ${topReason.reason_text}
                    </div>
                    
                    <div class="metric">
                        <strong>Customer Intent:</strong> ${topIntent.intent.replace(/_/g, ' ')} 
                        (${(topIntent.certainty * 100).toFixed(0)}% confidence)
                    </div>
                    
                    <div style="margin-top: 1rem;">
                        <strong>🎯 Risk Breakdown:</strong><br>
                        Escalation: ${(result.risks.escalation_risk * 100).toFixed(0)}% | 
                        Churn: ${(result.risks.churn_risk * 100).toFixed(0)}% | 
                        Regulatory: ${(result.risks.regulatory_risk * 100).toFixed(0)}% | 
                        Chargeback: ${(result.risks.chargeback_risk * 100).toFixed(0)}%
                    </div>
                    
                    <div style="margin-top: 1rem;">
                        <strong>💡 Summary:</strong> ${result.notes}
                    </div>
                </div>
            `;
        }
        
        function displayBulkResult(result) {
            const resultDiv = document.getElementById('bulkResult');
            
            if (result.status === 'success') {
                resultDiv.innerHTML = `
                    <div class="result">
                        <h3>✅ File Processed Successfully</h3>
                        <div class="metric">
                            <strong>Records Processed:</strong> ${result.processed_count}
                        </div>
                        <div class="metric">
                            <strong>Output Format:</strong> ${result.output_mode}
                        </div>
                        <div class="metric">
                            <strong>File Size:</strong> ${(result.output_size / 1024).toFixed(1)} KB
                        </div>
                        <div style="margin-top: 1rem;">
                            <a href="/download/${encodeURIComponent(result.output_path.split('\\\\').pop() || result.output_path.split('/').pop())}" 
                               class="btn">📥 Download Results</a>
                        </div>
                        <div style="margin-top: 1rem; font-size: 0.9rem; color: #6c757d;">
                            <strong>Next Steps:</strong><br>
                            • Open the CSV in Excel to see detailed analysis<br>
                            • Sort by risk scores to prioritize urgent customers<br>
                            • Filter by sentiment to find patterns<br>
                        </div>
                    </div>
                `;
            } else {
                resultDiv.innerHTML = `
                    <div class="result">
                        <h3>❌ Processing Failed</h3>
                        <p>${result.error}</p>
                    </div>
                `;
            }
        }
        
        function loadExample() {
            const examples = [
                "The hotel room was absolutely terrible! The bed was dirty and the air conditioning didn't work. I demand a full refund!",
                "Excellent service from Delta Airlines. The flight was on time and the crew was very professional. Will definitely book again!",
                "My car rental reservation was cancelled at the last minute without any notification. Very disappointed with Hertz.",
                "The website keeps crashing when I try to make a booking. This is very frustrating and I'm losing time."
            ];
            
            const randomExample = examples[Math.floor(Math.random() * examples.length)];
            document.getElementById('message').value = randomExample;
        }
    </script>
</body>
</html>
'''


@app.route('/')
def index():
    """Main page with web interface"""
    return render_template_string(HTML_TEMPLATE)


@app.route('/api/analyze', methods=['POST'])
def analyze_single():
    """API endpoint for single message analysis"""
    try:
        data = request.get_json()
        message = data.get('message', '').strip()
        
        if not message:
            return jsonify({'error': 'Message is required'}), 400
        
        # Analyze the message
        result = analyzer.analyze_message(message)
        
        return jsonify(analyzer.to_dict(result))
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/bulk', methods=['POST'])
def analyze_bulk():
    """API endpoint for bulk file analysis"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        message_column = request.form.get('messageColumn', 'message')
        output_mode = request.form.get('outputMode', 'csv_flat')
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Save uploaded file temporarily
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        temp_filename = f"{timestamp}_{filename}"
        temp_path = os.path.join(app.config['UPLOAD_FOLDER'], temp_filename)
        
        file.save(temp_path)
        
        try:
            # Process the file
            result = bulk_processor.process_file(temp_path, output_mode, message_column)
            
            # Clean up temp file
            os.remove(temp_path)
            
            return jsonify(result)
            
        except Exception as e:
            # Clean up temp file on error
            if os.path.exists(temp_path):
                os.remove(temp_path)
            raise e
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/download/<filename>')
def download_file(filename):
    """Download processed results"""
    try:
        output_path = os.path.join('output', filename)
        if os.path.exists(output_path):
            return send_file(output_path, as_attachment=True)
        else:
            return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'version': '1.2',
        'timestamp': datetime.utcnow().isoformat()
    })


if __name__ == '__main__':
    # Create output directory if it doesn't exist
    os.makedirs('output', exist_ok=True)
    
    # Run the server (production-ready configuration)
    # Use environment variables for configuration
    debug_mode = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    host = os.environ.get('FLASK_HOST', '127.0.0.1')  # Changed from 0.0.0.0 for security
    port = int(os.environ.get('FLASK_PORT', '5000'))
    
    app.run(host=host, port=port, debug=debug_mode)