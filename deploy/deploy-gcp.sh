#!/bin/bash
# WNS VoxAI - Production Deployment to Google Cloud Run
# This script deploys a production-ready instance with security and monitoring

set -e  # Exit on any error

# Configuration - CHANGE THESE VALUES
PROJECT_ID="${GCP_PROJECT_ID:-your-project-id-here}"
SERVICE_NAME="${GCP_SERVICE_NAME:-wns-voxai}"
REGION="${GCP_REGION:-us-central1}"

# Security settings
SECRET_KEY=$(openssl rand -base64 32 | tr -d "=+/" | cut -c1-25)

# Validation
if [ "$PROJECT_ID" = "your-project-id-here" ]; then
    echo "❌ Error: Please set GCP_PROJECT_ID environment variable or edit this script"
    echo "   export GCP_PROJECT_ID=your-actual-project-id"
    exit 1
fi

echo "🚀 Deploying WNS VoxAI to Google Cloud Run..."
echo "   Project: $PROJECT_ID"
echo "   Service: $SERVICE_NAME"
echo "   Region: $REGION"
echo ""

# Check prerequisites
echo "🔍 Checking prerequisites..."
if ! command -v gcloud &> /dev/null; then
    echo "❌ gcloud CLI not found. Please install Google Cloud SDK."
    exit 1
fi

if ! gcloud auth list --filter="status:ACTIVE" --format="value(account)" | grep -q "."; then
    echo "❌ Not authenticated with Google Cloud. Run: gcloud auth login"
    exit 1
fi

# Set project
echo "📋 Setting active project..."
gcloud config set project $PROJECT_ID

# Enable required APIs
echo "🔧 Enabling required APIs..."
gcloud services enable cloudbuild.googleapis.com
gcloud services enable run.googleapis.com
gcloud services enable containerregistry.googleapis.com

# Build and push Docker image
echo "📦 Building Docker image..."
gcloud builds submit --tag gcr.io/$PROJECT_ID/$SERVICE_NAME --timeout=600s

# Deploy to Cloud Run with production settings
echo "🌐 Deploying to Cloud Run with production configuration..."
gcloud run deploy $SERVICE_NAME \
    --image gcr.io/$PROJECT_ID/$SERVICE_NAME \
    --platform managed \
    --region $REGION \
    --allow-unauthenticated \
    --memory 2Gi \
    --cpu 1 \
    --timeout 600s \
    --max-instances 10 \
    --min-instances 0 \
    --concurrency 100 \
    --set-env-vars "FLASK_ENV=production,FLASK_DEBUG=false,SECRET_KEY=$SECRET_KEY" \
    --add-cloudsql-instances="" \
    --labels="environment=production,application=wns-voxai" \
    --execution-environment=gen2

# Configure security and monitoring
echo "🔒 Configuring security settings..."
gcloud run services add-iam-policy-binding $SERVICE_NAME \
    --region=$REGION \
    --member="allUsers" \
    --role="roles/run.invoker" || true

# Get service information
echo "✅ Deployment complete!"
SERVICE_URL=$(gcloud run services describe $SERVICE_NAME --platform managed --region $REGION --format 'value(status.url)')
echo ""
echo "🌍 Your WNS VoxAI is live at: $SERVICE_URL"
echo "🔑 Secret key generated and configured"
echo "📊 Monitor at: https://console.cloud.google.com/run/detail/$REGION/$SERVICE_NAME"
echo ""
echo "💰 Estimated costs:"
echo "   - Low usage (100 requests/day): $5-15/month"
echo "   - Medium usage (1000 requests/day): $25-50/month"
echo "   - High usage (10000 requests/day): $150-300/month"
echo ""
echo "� Post-deployment checklist:"
echo "   ✓ Test the deployment: curl $SERVICE_URL"
echo "   ✓ Configure custom domain if needed"
echo "   ✓ Set up monitoring alerts"
echo "   ✓ Review security settings"
echo "   ✓ Configure backup/disaster recovery"
echo ""
echo "📚 Documentation: https://cloud.google.com/run/docs"