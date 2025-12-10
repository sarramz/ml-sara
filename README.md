# 🚀 Fake News Detection - Complete MLOps Project

**End-to-end MLOps pipeline with RoBERTa transformer for fake news detection**

[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/downloads/)
[![MLflow](https://img.shields.io/badge/MLflow-tracking-blue)](https://mlflow.org/)
[![Prefect](https://img.shields.io/badge/Prefect-orchestration-purple)](https://www.prefect.io/)
[![Docker](https://img.shields.io/badge/Docker-ready-blue)](https://www.docker.com/)
[![DVC](https://img.shields.io/badge/DVC-S3-orange)](https://dvc.org/)

---

## 📖 **Read This First**

👉 **[COMPLETE MLOPS GUIDE](./COMPLETE_MLOPS_GUIDE.md)** - Everything you need in one place!

This guide contains:
- ✅ Complete setup instructions (Dev & Docker)
- ✅ All MLOps tools explained
- ✅ Step-by-step workflows
- ✅ Troubleshooting
- ✅ Production deployment

### 🔧 **Troubleshooting Guides**

Having issues? Check these specific guides:

- 📊 **[MLflow Connection Issues](./MLFLOW_TROUBLESHOOTING.md)** - SQLAlchemy errors, connection failed
- 🔄 **[Prefect in Docker](./PREFECT_DOCKER_GUIDE.md)** - Running Prefect flows in containers
- 📦 **[DVC Setup](./DVC_SETUP.md)** - S3 configuration and data versioning
- 🔑 **[AWS Credentials](./CREDENTIALS_SETUP.md)** - Setting up AWS for DVC

---

## ⚡ Quick Start (2 Minutes)

### Option 1: Docker Compose (Recommended)

```bash
# Clone repository
git clone https://github.com/YoussefHamedd/Fake-news-MLOPS.git
cd Fake-news-MLOPS

# Start all services
docker compose up -d

# Access services:
# - ML API:     http://localhost:8080
# - MLflow:     http://localhost:5000
# - Prefect:    http://localhost:4200
# - Prometheus: http://localhost:9090
# - Grafana:    http://localhost:3000
```

### Option 2: Development Mode

```bash
# Setup environment
python3.11 -m venv venv
source venv/bin/activate  # Linux/Mac
# OR: venv\Scripts\activate  # Windows

# Install
pip install -r requirements.txt

# Train model
python run_pipeline.py

# Run API
python app.py
```

---

## 🎯 What This Project Does

**Fake News Detection** using state-of-the-art NLP with complete MLOps infrastructure:

- 🤖 **RoBERTa Model** - Pre-trained transformer for text classification
- 📊 **MLflow Tracking** - Track all experiments and models
- 📦 **DVC + S3** - Version datasets and models
- 🔄 **Prefect Orchestration** - Automated ML workflows
- 🌐 **Flask API** - REST API for predictions
- 📈 **Prometheus + Grafana** - Real-time monitoring
- 🐳 **Docker Compose** - Complete stack deployment
- ⚙️ **CI/CD** - GitHub Actions automation

**Performance:** Accuracy ~92-95%, F1 Score ~0.93-0.96

---

## 🛠️ Complete MLOps Stack

| Component | Tool | Purpose | Port |
|-----------|------|---------|------|
| API | Flask | Model serving | 8080 |
| Tracking | MLflow | Experiments | 5000 |
| Orchestration | Prefect | Workflows | 4200 |
| Metrics | Prometheus | Monitoring | 9090 |
| Dashboards | Grafana | Visualization | 3000 |
| Versioning | Git + DVC | Code & data | - |
| Storage | AWS S3 | Remote storage | - |
| CI/CD | GitHub Actions | Automation | - |

---

## 📊 Project Structure

```
Fake-news-MLOPS/
│
├── src/                          # Source code
│   ├── components/               # ML components
│   │   ├── data_ingestion.py   # Load data
│   │   ├── data_validation.py  # Validate quality
│   │   ├── data_preparation.py # Clean text
│   │   └── model_trainer.py    # Train RoBERTa
│   │
│   └── Pipelines/
│       └── predict_pipeline.py  # Inference
│
├── prefect_flows/               # Prefect workflows
│   └── ml_pipeline_flow.py     # Complete ML pipeline
│
├── tests/                       # Unit tests
│   ├── test_app.py
│   ├── test_model.py
│   └── test_utils.py
│
├── data/                        # Datasets
│   └── README.md               # Dataset instructions
│
├── artifacts/                   # Trained models
│   └── roberta_fakenews/       # RoBERTa model
│
├── monitoring/                  # Monitoring configs
│   ├── prometheus.yml
│   └── grafana/
│
├── .github/workflows/           # CI/CD
│   └── mlops-pipeline.yml
│
├── docker-compose.yml          # Full stack
├── Dockerfile                  # ML app container
├── requirements.txt            # Dependencies
├── dvc.yaml                    # DVC pipeline
├── app.py                      # Flask API
└── run_pipeline.py            # Training script
```

---

## 🚀 Complete Workflows

### Development Workflow

```bash
# 1. Setup
python3.11 -m venv venv && source venv/bin/activate
pip install -r requirements.txt

# 2. Download dataset (see data/README.md)
# Place in data/fake_news.csv

# 3. Train model
python run_pipeline.py --epochs 3

# 4. Run API
python app.py

# 5. Test
curl http://localhost:8080/health
```

### Docker Workflow

```bash
# Start all services
docker compose up -d

# Check status
docker compose ps

# View logs
docker compose logs -f

# Stop
docker compose down
```

### Prefect Workflow

**Docker Mode (Recommended):**
```bash
# Start all services
docker compose up -d

# Run pipeline with quick test
bash scripts/run_prefect_flow_docker.sh --sample 1000 --epochs 1

# Run full training
bash scripts/run_prefect_flow_docker.sh --epochs 3

# View UI: http://localhost:4200
```

**Development Mode:**
```bash
# Start Prefect server
prefect server start

# Run ML pipeline
python prefect_flows/ml_pipeline_flow.py --sample 1000 --epochs 1

# View UI: http://localhost:4200
```

📖 **Full Guide:** [PREFECT_DOCKER_GUIDE.md](./PREFECT_DOCKER_GUIDE.md)

### DVC + S3 Workflow

```bash
# Track data
dvc add data/fake_news.csv
git add data/fake_news.csv.dvc
git commit -m "Track dataset"

# Push to S3
dvc push

# Pull on another machine
dvc pull
```

---

## 📚 Documentation

### Main Documentation
- **[COMPLETE_MLOPS_GUIDE.md](./COMPLETE_MLOPS_GUIDE.md)** ⭐ - **START HERE!**

### Specialized Guides
- [AWS_DEPLOYMENT.md](./AWS_DEPLOYMENT.md) - Deploy to AWS (EC2, ECS, S3)
- [DVC_SETUP.md](./DVC_SETUP.md) - DVC + S3 data versioning
- [PREFECT_SETUP.md](./PREFECT_SETUP.md) - Prefect orchestration
- [CREDENTIALS_SETUP.md](./CREDENTIALS_SETUP.md) - AWS credentials
- [data/README.md](./data/README.md) - Dataset download

---

## 🔧 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Home page |
| `/health` | GET | Health check |
| `/info` | GET | Model information |
| `/metrics` | GET | Prometheus metrics |
| `/predict` | POST | Single prediction |
| `/predict_batch` | POST | Batch predictions |

### Example Prediction

```bash
curl -X POST http://localhost:8080/predict \
  -H 'Content-Type: application/json' \
  -d '{
    "title": "Breaking News: Major Discovery",
    "text": "Scientists have discovered a breakthrough in cancer research..."
  }'
```

**Response:**
```json
{
  "prediction": "Real News",
  "confidence": "94.23%",
  "probabilities": {
    "Real News": "94.23%",
    "Fake News": "5.77%"
  },
  "status": "success"
}
```

---

## 🐳 Docker Services

All services are included in `docker-compose.yml`:

```yaml
services:
  ml-app:      # Flask API (8080)
  mlflow:      # Experiment tracking (5000)
  prefect:     # Orchestration (4200)
  prometheus:  # Metrics (9090)
  grafana:     # Dashboards (3000)
```

**Start all:**
```bash
docker compose up -d
```

**Access:**
- ML API: http://localhost:8080
- MLflow UI: http://localhost:5000
- Prefect UI: http://localhost:4200
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000 (admin/admin)

---

## 🧪 Testing

```bash
# Run all tests
pytest tests/ -v

# With coverage
pytest tests/ -v --cov=src --cov-report=html

# View coverage
open htmlcov/index.html
```

---

## 📈 Monitoring

### Prometheus Metrics

- `fakenews_predictions_total` - Total predictions made
- `fakenews_prediction_duration_seconds` - Prediction latency
- `fakenews_model_confidence` - Model confidence scores
- `fakenews_api_requests_total` - API request count
- `fakenews_errors_total` - Error count

### Grafana Dashboards

1. Login to http://localhost:3000 (admin/admin)
2. View pre-configured dashboard
3. Monitor:
   - API performance
   - Model metrics
   - System resources

---

## 🔄 CI/CD Pipeline

GitHub Actions workflow runs on every push:

1. **Code Quality** - Black, Flake8
2. **Tests** - Pytest with coverage
3. **Model Training** - DVC pipeline (main/develop)
4. **Docker Build** - Build images
5. **Integration Tests** - Test full stack
6. **Deploy** - Deploy to production

**Workflow:** `.github/workflows/mlops-pipeline.yml`

---

## ☁️ Deployment

### Local Development
```bash
python app.py
```

### Docker Compose
```bash
docker compose up -d
```

### AWS EC2
See [AWS_DEPLOYMENT.md](./AWS_DEPLOYMENT.md)

### AWS ECS
See [AWS_DEPLOYMENT.md](./AWS_DEPLOYMENT.md)

---

## 🛡️ Requirements Met

This project fulfills all MLOps requirements:

✅ **1. Repository Git**
- Well-structured code
- Complete documentation
- Functional GitHub Actions
- Automated tests

✅ **2. Complete MLOps Pipeline**
- MLflow for tracking
- DVC for data (local + S3: `s3://dvc-remote-fake-news-sarra`)
- API deployed (Flask)
- Monitoring operational (Prometheus + Grafana)

✅ **3. MLOps Tools Stack**
- **Versioning:** Git, DVC
- **Experimentation:** MLflow
- **Orchestration:** Prefect
- **Deployment:** Docker, Flask API
- **CI/CD:** GitHub Actions
- **Monitoring:** Prometheus, Grafana
- **Cloud:** AWS S3, EC2, ECS

---

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing`)
5. Open Pull Request

---

## 📄 License

This project is for educational purposes.

---

## 🙏 Acknowledgments

- **Instructor:** Sonia Gharsalli
- **Tools:** MLflow, Prefect, DVC, Prometheus, Grafana
- **Model:** RoBERTa (HuggingFace)

---

## 📞 Support

- **Documentation:** [COMPLETE_MLOPS_GUIDE.md](./COMPLETE_MLOPS_GUIDE.md)
- **Issues:** GitHub Issues
- **Guides:** See Documentation section above

---

## 🎯 Next Steps

1. **Read:** [COMPLETE_MLOPS_GUIDE.md](./COMPLETE_MLOPS_GUIDE.md)
2. **Run:** `docker compose up -d`
3. **Test:** `curl http://localhost:8080/health`
4. **Monitor:** Open http://localhost:4200 (Prefect)
5. **Track:** Open http://localhost:5000 (MLflow)
6. **Deploy:** Follow [AWS_DEPLOYMENT.md](./AWS_DEPLOYMENT.md)

---

**🎉 Complete MLOps pipeline ready to use!**

**All components working in both Development and Docker Compose modes.**
