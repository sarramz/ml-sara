# 🚀 Complete MLOps Project Guide - Fake News Detection

**Complete end-to-end MLOps pipeline with all tools integrated**

---

## 📋 Table of Contents

1. [Project Overview](#project-overview)
2. [MLOps Stack](#mlops-stack)
3. [Quick Start (5 Minutes)](#quick-start-5-minutes)
4. [Development Setup (Detailed)](#development-setup-detailed)
5. [Docker Compose Setup (Full Stack)](#docker-compose-setup-full-stack)
6. [Complete Workflow](#complete-workflow)
7. [DVC + S3 Setup](#dvc--s3-setup)
8. [Prefect Orchestration](#prefect-orchestration)
9. [Monitoring](#monitoring)
10. [CI/CD Pipeline](#cicd-pipeline)
11. [AWS Deployment](#aws-deployment)
12. [Troubleshooting](#troubleshooting)

---

## 📊 Project Overview

**Fake News Detection** using RoBERTa transformer model with complete MLOps infrastructure:

- **Model:** RoBERTa-base for binary text classification
- **Dataset:** Fake news articles (real vs fake)
- **API:** Flask REST API with health checks
- **Infrastructure:** Complete MLOps stack with Docker

---

## 🛠️ MLOps Stack

### All Components

| Component | Tool | Purpose | Port | Status |
|-----------|------|---------|------|--------|
| **Versioning** | Git | Code versioning | - | ✅ |
| **Data Versioning** | DVC | Dataset/model versioning | - | ✅ |
| **Experiment Tracking** | MLflow | Track experiments | 5000 | ✅ |
| **Orchestration** | Prefect | Workflow automation | 4200 | ✅ |
| **API** | Flask | Model serving | 8080 | ✅ |
| **Metrics** | Prometheus | Collect metrics | 9090 | ✅ |
| **Visualization** | Grafana | Monitor dashboards | 3000 | ✅ |
| **CI/CD** | GitHub Actions | Automation | - | ✅ |
| **Containers** | Docker Compose | Deployment | - | ✅ |
| **Cloud Storage** | AWS S3 | DVC remote | - | ✅ |

---

## ⚡ Quick Start (5 Minutes)

### Option 1: Docker Compose (Recommended)

```bash
# 1. Clone repository
git clone <your-repo-url>
cd Fake-news-MLOPS

# 2. Start all services
docker compose up -d

# 3. Access services
# - API:        http://localhost:8080
# - MLflow:     http://localhost:5000
# - Prefect:    http://localhost:4200
# - Prometheus: http://localhost:9090
# - Grafana:    http://localhost:3000 (admin/admin)

# 4. Test API
curl http://localhost:8080/health
```

### Option 2: Development Mode

```bash
# 1. Setup virtual environment
python3.11 -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Train model (if needed)
python run_pipeline.py

# 4. Run API
python app.py
```

---

## 💻 Development Setup (Detailed)

### Prerequisites

- **Python:** 3.11+
- **Git:** Latest version
- **pip:** Latest version
- **Virtual environment:** venv or conda

### Step-by-Step Setup

#### 1. Clone Repository

```bash
git clone https://github.com/YoussefHamedd/Fake-news-MLOPS.git
cd Fake-news-MLOPS
```

#### 2. Create Virtual Environment

```bash
# Create venv
python3.11 -m venv venv

# Activate (Linux/Mac)
source venv/bin/activate

# Activate (Windows PowerShell)
venv\Scripts\Activate.ps1

# Activate (Windows CMD)
venv\Scripts\activate.bat
```

#### 3. Install Dependencies

```bash
# Upgrade pip
pip install --upgrade pip

# Install all requirements
pip install -r requirements.txt

# Install project in editable mode
pip install -e .
```

**Dependencies Installed:**
- Machine Learning: pandas, numpy, scikit-learn, torch, transformers
- MLOps: mlflow, dvc, dvc[s3], prefect
- API: flask, gunicorn
- Monitoring: prometheus-client
- Testing: pytest, pytest-cov
- Code Quality: black, flake8

#### 4. Download Dataset

See [data/README.md](./data/README.md) for dataset download instructions.

**Quick test dataset:**
```python
import pandas as pd

data = {
    'title': ['Real news', 'Fake news'] * 500,
    'text': ['Real content...', 'Fake content...'] * 500,
    'label': [0, 1] * 500
}
pd.DataFrame(data).to_csv('data/fake_news.csv', index=False)
```

#### 5. Train Model

```bash
# Quick training (sample data)
python run_pipeline.py --sample 1000 --epochs 1

# Full training
python run_pipeline.py --epochs 3
```

**Training creates:**
- `artifacts/roberta_fakenews/` - Trained model
- `artifacts/train.csv` - Training data
- `artifacts/test.csv` - Test data
- `mlruns/` - MLflow experiments

#### 6. Run API

```bash
# Development mode
python app.py

# Production mode with gunicorn
gunicorn --bind 0.0.0.0:8080 --workers 4 app:app
```

**API Endpoints:**
- `GET /` - Home page
- `POST /predict` - Single prediction
- `POST /predict_batch` - Batch predictions
- `GET /health` - Health check
- `GET /info` - Model information
- `GET /metrics` - Prometheus metrics

#### 7. Test API

```bash
# Health check
curl http://localhost:8080/health

# Prediction
curl -X POST http://localhost:8080/predict \
  -H 'Content-Type: application/json' \
  -d '{
    "title": "Breaking News",
    "text": "Scientists discover new cancer treatment that could save millions..."
  }'
```

#### 8. Start MLflow UI

```bash
# Start MLflow server
mlflow ui --port 5000

# Access: http://localhost:5000
```

#### 9. Start Prefect Server

```bash
# Start Prefect server
prefect server start

# Access: http://localhost:4200
```

#### 10. Run Tests

```bash
# All tests
pytest tests/ -v

# With coverage
pytest tests/ -v --cov=src --cov-report=html

# View coverage
open htmlcov/index.html
```

---

## 🐳 Docker Compose Setup (Full Stack)

### All Services

Docker Compose runs **5 services**:

1. **ml-app** - Flask API (port 8080)
2. **mlflow** - Experiment tracking (port 5000)
3. **prefect** - Orchestration (port 4200)
4. **prometheus** - Metrics (port 9090)
5. **grafana** - Visualization (port 3000)

### Start All Services

```bash
# Start all services in background
docker compose up -d

# Start with build
docker compose up -d --build

# View logs
docker compose logs -f

# View specific service logs
docker compose logs -f ml-app
docker compose logs -f prefect
```

### Check Service Status

```bash
# List running services
docker compose ps

# Should show all 5 services as "healthy"
```

### Access Services

| Service | URL | Credentials |
|---------|-----|-------------|
| **ML API** | http://localhost:8080 | - |
| **MLflow** | http://localhost:5000 | - |
| **Prefect** | http://localhost:4200 | - |
| **Prometheus** | http://localhost:9090 | - |
| **Grafana** | http://localhost:3000 | admin/admin |

### Test Services

```bash
# Test ML API
curl http://localhost:8080/health

# Test MLflow
curl http://localhost:5000/health

# Test Prefect
curl http://localhost:4200/api/health

# Test Prometheus
curl http://localhost:9090/-/healthy

# Test Grafana
curl http://localhost:3000/api/health
```

### Make Prediction via Docker

```bash
curl -X POST http://localhost:8080/predict \
  -H 'Content-Type: application/json' \
  -d '{
    "title": "Breaking News: Major Discovery",
    "text": "Scientists have made a groundbreaking discovery in renewable energy..."
  }'
```

### Stop Services

```bash
# Stop all services
docker compose down

# Stop and remove volumes
docker compose down -v

# Stop specific service
docker compose stop ml-app
```

### Rebuild After Code Changes

```bash
# Rebuild ML app
docker compose build ml-app

# Restart ML app
docker compose up -d ml-app
```

---

## 🔄 Complete Workflow

### End-to-End ML Pipeline

#### 1. Data Preparation

```bash
# Download dataset (see data/README.md)
# Place in data/fake_news.csv

# Track with DVC
dvc add data/fake_news.csv
git add data/fake_news.csv.dvc
git commit -m "Track dataset with DVC"
dvc push  # Push to S3
```

#### 2. Model Training

**Option A: Direct Training**
```bash
python run_pipeline.py --data data/fake_news.csv --epochs 3
```

**Option B: With Prefect Orchestration**
```bash
# Start Prefect server
prefect server start

# Run Prefect flow
python prefect_flows/ml_pipeline_flow.py --data data/fake_news.csv --epochs 3
```

**Option C: With DVC Pipeline**
```bash
dvc repro
```

#### 3. Track with MLflow

Training automatically logs to MLflow:
- Parameters (model, epochs, batch_size)
- Metrics (accuracy, f1, precision, recall)
- Model artifacts

View experiments:
```bash
mlflow ui --port 5000
# Open: http://localhost:5000
```

#### 4. Version Model with DVC

```bash
# Track trained model
dvc add artifacts/roberta_fakenews

# Commit
git add artifacts/roberta_fakenews.dvc
git commit -m "Add trained model v1.0"

# Push to S3
dvc push
```

#### 5. Deploy API

**Development:**
```bash
python app.py
```

**Docker:**
```bash
docker compose up -d ml-app
```

**Production:**
```bash
gunicorn --bind 0.0.0.0:8080 --workers 4 app:app
```

#### 6. Monitor

- **Prometheus:** http://localhost:9090
  - Metrics: predictions_total, prediction_duration, model_confidence

- **Grafana:** http://localhost:3000
  - Login: admin/admin
  - View dashboards for API performance and model metrics

---

## 📦 DVC + S3 Setup

### Prerequisites

- AWS Account
- S3 Bucket: `s3://dvc-remote-fake-news-sarra`
- AWS Credentials

### Configure AWS Credentials

**Method 1: .env file**
```bash
cp .env.example .env
# Edit .env with your credentials
```

.env content:
```env
AWS_ACCESS_KEY_ID=your_key
AWS_SECRET_ACCESS_KEY=your_secret
AWS_SESSION_TOKEN=your_token  # If temporary
AWS_DEFAULT_REGION=us-east-1
```

**Method 2: AWS CLI**
```bash
aws configure
```

**Method 3: ~/.aws/credentials**
```bash
[default]
aws_access_key_id=your_key
aws_secret_access_key=your_secret
```

### DVC Configuration (Already Done)

```bash
# Verify configuration
cat .dvc/config

# Should show:
# [core]
#     remote = s3remote
# ['remote "s3remote"']
#     url = s3://dvc-remote-fake-news-sarra/dvc-storage
#     region = us-east-1
```

### Use DVC with S3

```bash
# Track data
dvc add data/fake_news.csv

# Push to S3
dvc push

# Pull from S3 (on another machine)
git clone <repo>
dvc pull

# Track model
dvc add artifacts/roberta_fakenews
dvc push
```

---

## 🎯 Prefect Orchestration

### Prefect in Docker Compose

Prefect server runs automatically when you start Docker Compose:

```bash
docker compose up -d

# Prefect UI: http://localhost:4200
```

### Run Prefect Flow

The ML pipeline flow includes 4 tasks:
1. Data Ingestion
2. Data Validation
3. Data Preparation
4. Model Training

```bash
# Make sure Prefect server is running
# If in Docker: already running
# If local: prefect server start

# Run the flow
python prefect_flows/ml_pipeline_flow.py --data data/fake_news.csv
```

### Prefect Features

- ✅ Automatic retries on failure
- ✅ Task dependencies
- ✅ Beautiful UI for monitoring
- ✅ Flow visualization
- ✅ Run history
- ✅ Logs and outputs

### View Prefect Dashboard

1. Open http://localhost:4200
2. Click "Flow Runs" to see executions
3. Click on a run to see:
   - Task status
   - Logs
   - Duration
   - Results

---

## 📊 Monitoring

### Prometheus

**Access:** http://localhost:9090

**Custom Metrics:**
- `fakenews_predictions_total` - Total predictions
- `fakenews_prediction_duration_seconds` - Prediction time
- `fakenews_model_confidence` - Model confidence
- `fakenews_api_requests_total` - API requests
- `fakenews_errors_total` - Error count

**Query Examples:**
```promql
# Prediction rate
rate(fakenews_predictions_total[5m])

# Average prediction time
avg(fakenews_prediction_duration_seconds)

# Error rate
rate(fakenews_errors_total[5m])
```

### Grafana

**Access:** http://localhost:3000
**Login:** admin / admin

**Dashboards:**
- API Performance
- Model Metrics
- System Resources

**Setup:**
1. Login to Grafana
2. Go to Dashboards
3. View "Fake News Detection Dashboard"
4. Customize as needed

---

## 🔄 CI/CD Pipeline

### GitHub Actions Workflow

**File:** `.github/workflows/mlops-pipeline.yml`

**Jobs:**
1. **code-quality** - Black formatting, Flake8 linting
2. **test** - Pytest with coverage
3. **train-model** - DVC pipeline (main/develop only)
4. **docker-build** - Build Docker images
5. **integration-test** - Test with Docker Compose
6. **deploy** - Deploy to production (placeholder)

**Triggers:**
- Push to: `main`, `develop`, `claude/*`
- Pull requests to: `main`, `develop`

### Setup GitHub Secrets

Go to: **Settings → Secrets → Actions**

Add:
```
DOCKER_USERNAME=your_dockerhub_username
DOCKER_PASSWORD=your_dockerhub_password
```

### Workflow Status

Tests now **properly fail** when they should (error suppression removed).

---

## ☁️ AWS Deployment

### EC2 Deployment

See [AWS_DEPLOYMENT.md](./AWS_DEPLOYMENT.md) for complete guide.

**Quick EC2 Setup:**
```bash
# SSH to EC2
ssh -i key.pem ubuntu@ec2-ip

# Clone repo
git clone <repo>
cd Fake-news-MLOPS

# Setup
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Configure AWS for DVC
aws configure

# Pull data
dvc pull

# Run with Docker
docker compose up -d
```

### ECS Deployment

See [AWS_DEPLOYMENT.md](./AWS_DEPLOYMENT.md) for ECS setup with:
- ECR for Docker images
- ECS Fargate for containers
- Application Load Balancer
- CloudWatch monitoring

---

## 🐛 Troubleshooting

### Common Issues

#### 1. Model not found

**Error:** `Model not loaded. Please train a model first.`

**Solution:**
```bash
python run_pipeline.py
```

#### 2. Docker Compose services not starting

**Solution:**
```bash
# Check logs
docker compose logs

# Rebuild
docker compose down
docker compose up -d --build
```

#### 3. DVC push fails

**Error:** `Permission denied`

**Solution:**
```bash
# Check AWS credentials
aws s3 ls s3://dvc-remote-fake-news-sarra/

# Reconfigure if needed
aws configure
```

#### 4. Prefect flow fails

**Solution:**
```bash
# Check Prefect server is running
curl http://localhost:4200/api/health

# View logs in Prefect UI
# http://localhost:4200
```

#### 5. Port already in use

**Solution:**
```bash
# Find process using port
lsof -i :8080

# Kill process
kill -9 <PID>
```

### Health Checks

```bash
# Check all services
curl http://localhost:8080/health  # ML API
curl http://localhost:5000/health  # MLflow
curl http://localhost:4200/api/health  # Prefect
curl http://localhost:9090/-/healthy  # Prometheus
curl http://localhost:3000/api/health  # Grafana
```

---

## 📚 Additional Resources

- **Project Documentation:**
  - [README.md](./README.md) - Project overview
  - [AWS_DEPLOYMENT.md](./AWS_DEPLOYMENT.md) - AWS deployment
  - [DVC_SETUP.md](./DVC_SETUP.md) - DVC details
  - [PREFECT_SETUP.md](./PREFECT_SETUP.md) - Prefect details
  - [CREDENTIALS_SETUP.md](./CREDENTIALS_SETUP.md) - AWS setup
  - [data/README.md](./data/README.md) - Dataset info

- **External Resources:**
  - [MLflow Documentation](https://mlflow.org/docs/latest/index.html)
  - [DVC Documentation](https://dvc.org/doc)
  - [Prefect Documentation](https://docs.prefect.io/)
  - [Prometheus Documentation](https://prometheus.io/docs/)
  - [Docker Compose Documentation](https://docs.docker.com/compose/)

---

## ✅ Verification Checklist

Complete this checklist to verify everything is working:

### Development Mode
- [ ] Python 3.11+ installed
- [ ] Virtual environment created and activated
- [ ] All dependencies installed (`pip list`)
- [ ] Dataset downloaded to `data/fake_news.csv`
- [ ] Model trained successfully
- [ ] API running on port 8080
- [ ] Health check returns 200: `curl http://localhost:8080/health`
- [ ] Prediction works: Test with curl
- [ ] Tests pass: `pytest tests/ -v`

### Docker Compose Mode
- [ ] Docker and Docker Compose installed
- [ ] All 5 services start: `docker compose ps`
- [ ] ML API healthy: `curl http://localhost:8080/health`
- [ ] MLflow accessible: http://localhost:5000
- [ ] Prefect accessible: http://localhost:4200
- [ ] Prometheus accessible: http://localhost:9090
- [ ] Grafana accessible: http://localhost:3000
- [ ] Prediction via Docker works

### DVC + S3
- [ ] AWS credentials configured
- [ ] DVC remote configured: `cat .dvc/config`
- [ ] Can list S3 bucket: `aws s3 ls s3://dvc-remote-fake-news-sarra/`
- [ ] DVC push works: `dvc push`
- [ ] DVC pull works: `dvc pull`

### Prefect
- [ ] Prefect server running
- [ ] Prefect UI accessible: http://localhost:4200
- [ ] ML pipeline flow executes successfully
- [ ] Flow runs visible in UI
- [ ] Task logs available

### Monitoring
- [ ] Prometheus collecting metrics
- [ ] Grafana dashboard visible
- [ ] Custom metrics appear in Prometheus
- [ ] API requests tracked

### CI/CD
- [ ] GitHub Actions workflow passing
- [ ] Tests run on push
- [ ] Docker build succeeds
- [ ] Integration tests pass

---

## 🎉 You're All Set!

Your complete MLOps pipeline is ready with:

✅ **5 Services Running in Docker**
- ML API (Flask)
- MLflow (Experiment tracking)
- Prefect (Orchestration)  ← **NEW!**
- Prometheus (Metrics)
- Grafana (Dashboards)

✅ **Full MLOps Stack**
- Git + DVC versioning
- MLflow experiment tracking
- Prefect workflow orchestration
- Docker deployment
- CI/CD with GitHub Actions
- Prometheus + Grafana monitoring
- AWS S3 integration

✅ **Both Modes Working**
- Development mode (local Python)
- Docker Compose mode (all services)

**Start using:** `docker compose up -d`

**Access everything from your browser!** 🚀
