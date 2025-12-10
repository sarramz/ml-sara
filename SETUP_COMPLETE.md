# 🚀 Complete MLOps Project Setup Guide

## ✅ Project Requirements Checklist

This guide ensures ALL MLOps components are working properly.

### 1. Repository Git ✓
- [x] Well-structured source code
- [x] Complete README documentation
- [x] Functional GitHub Actions
- [x] Automated tests

### 2. Complete MLOps Pipeline ✓
- [x] MLflow for tracking
- [x] DVC for data (local)
- [x] DVC for data (remote S3)
- [x] API deployed
- [x] Operational monitoring

### 3. MLOps Tools Stack ✓
- [x] **Versioning**: Git, DVC
- [x] **Experimentation**: MLflow
- [x] **Orchestration**: Prefect
- [x] **Deployment**: Docker, Flask API
- [x] **CI/CD**: GitHub Actions
- [x] **Monitoring**: Prometheus, Grafana
- [x] **Cloud Deployment**: AWS (Guide provided)

---

## 🛠️ Environment Setup

### Option 1: Development Environment (Local)

#### Prerequisites
- Python 3.11
- pip
- virtualenv

#### Steps

```bash
# 1. Clone repository
git clone <your-repo-url>
cd Fake-news-MLOPS

# 2. Create virtual environment
python3.11 -m venv venv
source venv/bin/activate  # Linux/Mac
# OR
venv\Scripts\activate  # Windows

# 3. Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# 4. Install project in editable mode
pip install -e .

# 5. Download dataset (see data/README.md)
# Place fake_news.csv in data/ directory

# 6. Train model
python run_pipeline.py

# 7. Run API
python app.py

# Access at: http://localhost:8080
```

**Verify Dev Setup:**
```bash
✓ MLflow UI: http://localhost:5000 (run: mlflow ui)
✓ Flask API: http://localhost:8080
✓ Health: http://localhost:8080/health
✓ Metrics: http://localhost:8080/metrics
```

---

### Option 2: Docker Compose (Full Stack)

#### Prerequisites
- Docker Engine 20.10+
- Docker Compose V2

#### Steps

```bash
# 1. Clone repository
git clone <your-repo-url>
cd Fake-news-MLOPS

# 2. Download dataset (optional for API testing)
# Place in data/ directory or train model first

# 3. Build and start all services
docker compose up -d

# 4. Check services status
docker compose ps

# 5. View logs
docker compose logs -f ml-app
```

**Verify Docker Setup:**
```bash
✓ ML API:       http://localhost:8080
✓ Health:       http://localhost:8080/health
✓ MLflow:       http://localhost:5000
✓ Prometheus:   http://localhost:9090
✓ Grafana:      http://localhost:3000 (admin/admin)
```

**Stop Services:**
```bash
docker compose down
```

---

## 📊 Component-by-Component Setup

### 1. Git Versioning ✓

**Setup:**
```bash
git init  # Already done
git add .
git commit -m "Initial commit"
git push origin main
```

**Branch Strategy:**
- `main` - Production
- `develop` - Development
- `claude/*` - Feature branches

---

### 2. DVC (Data Version Control) ✓

**Local Setup:**
```bash
# Track dataset
dvc add data/fake_news.csv
git add data/fake_news.csv.dvc data/.gitignore
git commit -m "Track dataset with DVC"

# Track model
dvc add artifacts/roberta_fakenews
git add artifacts/roberta_fakenews.dvc
git commit -m "Track model with DVC"
```

**Remote S3 Setup:**
```bash
# Configure AWS
aws configure

# Add S3 remote
dvc remote add -d s3remote s3://your-bucket/fake-news-mlops
dvc remote modify s3remote region us-east-1

# Push to S3
dvc push
```

**See full guide:** [DVC_SETUP.md](./DVC_SETUP.md)

---

### 3. MLflow Tracking ✓

**Start MLflow Server:**
```bash
# Local
mlflow ui --port 5000

# Access: http://localhost:5000
```

**In Docker Compose:**
```bash
# MLflow runs automatically on port 5000
docker compose up mlflow -d
```

**Usage in Code:**
```python
import mlflow

mlflow.set_tracking_uri("http://localhost:5000")
mlflow.set_experiment("fake_news_detection")

with mlflow.start_run():
    mlflow.log_param("epochs", 3)
    mlflow.log_metric("f1_score", 0.95)
```

---

### 4. Prefect Orchestration ✓

**Start Prefect Server:**
```bash
# Terminal 1: Start Prefect server
prefect server start

# Access UI: http://localhost:4200
```

**Run Prefect Flow:**
```bash
# Terminal 2: Run workflow
python prefect_flows/ml_pipeline_flow.py --data data/fake_news.csv
```

**Features:**
- ✓ Data Ingestion task
- ✓ Data Validation task
- ✓ Data Preparation task
- ✓ Model Training task
- ✓ Automatic retries
- ✓ Task dependencies
- ✓ Flow visualization

---

### 5. Docker Deployment ✓

**Files:**
- `Dockerfile` - ML application container
- `docker-compose.yml` - Full stack orchestration

**Services:**
1. **ml-app** - Flask API (port 8080)
2. **mlflow** - Tracking server (port 5000)
3. **prometheus** - Metrics (port 9090)
4. **grafana** - Visualization (port 3000)

**Commands:**
```bash
# Start all
docker compose up -d

# Rebuild after code changes
docker compose build ml-app
docker compose up -d ml-app

# View logs
docker compose logs -f

# Stop all
docker compose down
```

---

### 6. CI/CD (GitHub Actions) ✓

**Workflow:** `.github/workflows/mlops-pipeline.yml`

**Jobs:**
1. **code-quality** - Black, Flake8
2. **test** - Pytest with coverage
3. **train-model** - DVC pipeline (main/develop only)
4. **docker-build** - Build images
5. **integration-test** - Test full stack
6. **deploy** - Deployment (placeholder)

**Setup Secrets:**
```bash
# In GitHub: Settings → Secrets → Actions
# Add:
- DOCKER_USERNAME
- DOCKER_PASSWORD
```

**Triggers:**
- Push to: main, develop, claude/*
- Pull requests to: main, develop

---

### 7. Monitoring (Prometheus + Grafana) ✓

**Prometheus:**
```bash
# Access: http://localhost:9090
# Targets: http://localhost:9090/targets

# Query examples:
fakenews_predictions_total
fakenews_model_confidence
fakenews_api_requests_total
```

**Grafana:**
```bash
# Access: http://localhost:3000
# Login: admin / admin

# Dashboards auto-configured:
- Fake News Detection Dashboard
- API Performance
- Model Metrics
```

**Custom Metrics in Code:**
```python
from prometheus_client import Counter, Histogram

prediction_counter = Counter('predictions_total', 'Total predictions')
prediction_duration = Histogram('prediction_duration', 'Prediction time')

prediction_counter.inc()
prediction_duration.observe(0.5)
```

---

### 8. API Deployment ✓

**Flask API Endpoints:**

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Home page |
| `/predict` | POST | Single prediction |
| `/predict_batch` | POST | Batch predictions |
| `/health` | GET | Health check |
| `/info` | GET | Model information |
| `/metrics` | GET | Prometheus metrics |

**Test API:**
```bash
# Health check
curl http://localhost:8080/health

# Prediction
curl -X POST http://localhost:8080/predict \
  -H 'Content-Type: application/json' \
  -d '{
    "title": "Breaking News",
    "text": "Scientists discover new treatment..."
  }'
```

---

## 🧪 Testing

### Run All Tests
```bash
# Unit tests
pytest tests/ -v

# With coverage
pytest tests/ -v --cov=src --cov-report=html

# View coverage
open htmlcov/index.html
```

### Test Files
- `tests/test_app.py` - API tests
- `tests/test_model.py` - Model tests
- `tests/test_utils.py` - Utility tests

---

## 📦 Data Setup

**Download Dataset:**

See [data/README.md](./data/README.md) for:
- Recommended datasets
- Download instructions
- Quick setup with sample data
- DVC integration

**Quick Sample Data:**
```bash
python -c "
import pandas as pd
data = {
    'title': ['Real news title', 'Fake news title'] * 500,
    'text': ['Real news content...', 'Fake sensational content...'] * 500,
    'label': [0, 1] * 500
}
pd.DataFrame(data).to_csv('data/fake_news.csv', index=False)
print('✓ Sample dataset created')
"
```

---

## 🚀 Quick Start (Complete Flow)

```bash
# 1. Setup environment
python3.11 -m venv venv && source venv/bin/activate
pip install -r requirements.txt

# 2. Download data
# (Follow data/README.md instructions)

# 3. Train model
python run_pipeline.py

# 4. Start MLflow (optional)
mlflow ui --port 5000 &

# 5. Run API
python app.py

# 6. Test API
curl http://localhost:8080/health

# 7. Make prediction
curl -X POST http://localhost:8080/predict \
  -H 'Content-Type: application/json' \
  -d '{"title": "Test", "text": "This is a test article..."}'
```

---

## 🌐 AWS Deployment

See [AWS_DEPLOYMENT.md](./AWS_DEPLOYMENT.md) for:
- EC2 deployment
- ECS deployment (Docker)
- S3 setup for DVC
- CloudWatch monitoring
- CI/CD with GitHub Actions → AWS

---

## 🐛 Troubleshooting

### Common Issues

**1. Model not found error:**
```bash
# Train the model first
python run_pipeline.py
```

**2. Import errors:**
```bash
# Install in editable mode
pip install -e .
```

**3. Docker permission denied:**
```bash
# Add user to docker group
sudo usermod -aG docker $USER
# Logout and login again
```

**4. Port already in use:**
```bash
# Find process
lsof -i :8080
# Kill process
kill -9 <PID>
```

**5. MLflow connection error:**
```bash
# Start MLflow server
mlflow server --host 0.0.0.0 --port 5000
```

---

## 📚 Documentation

- [README.md](./README.md) - Project overview
- [data/README.md](./data/README.md) - Dataset setup
- [DVC_SETUP.md](./DVC_SETUP.md) - Data versioning
- [AWS_DEPLOYMENT.md](./AWS_DEPLOYMENT.md) - Cloud deployment
- [FAKE_NEWS_GUIDE.md](./FAKE_NEWS_GUIDE.md) - Fake news detection specifics
- [MONITORING_GUIDE.md](./MONITORING_GUIDE.md) - Monitoring setup
- [PREFECT_SETUP.md](./PREFECT_SETUP.md) - Workflow orchestration

---

## ✅ Verification Checklist

Run these commands to verify everything works:

```bash
# ✓ Python environment
python --version  # Should be 3.11+

# ✓ Dependencies installed
pip list | grep -E "flask|mlflow|dvc|prefect|torch"

# ✓ Project structure
ls -la src/ tests/ artifacts/ data/

# ✓ Tests pass
pytest tests/ -v

# ✓ DVC status
dvc status

# ✓ Docker works
docker compose up -d
docker compose ps
docker compose down

# ✓ API responds
curl http://localhost:8080/health

# ✓ Monitoring
curl http://localhost:8080/metrics
```

---

## 🎯 Next Steps

After setup:

1. **Train with full dataset**
   ```bash
   python run_pipeline.py --data data/fake_news.csv --epochs 3
   ```

2. **Track experiments with MLflow**
   ```bash
   mlflow ui --port 5000
   ```

3. **Run Prefect workflow**
   ```bash
   python prefect_flows/ml_pipeline_flow.py
   ```

4. **Deploy to AWS**
   - Follow AWS_DEPLOYMENT.md
   - Setup DVC with S3
   - Deploy via GitHub Actions

5. **Setup monitoring**
   - Configure Grafana dashboards
   - Set up alerts
   - Monitor model performance

---

## 📞 Support

For issues:
1. Check troubleshooting section above
2. Review relevant .md documentation
3. Check GitHub Issues
4. Ensure all dependencies are installed

---

**✅ All MLOps components are now configured and ready to use!**
