# Prefect in Docker - Quick Guide

This guide explains how to run Prefect orchestration in Docker Compose mode.

---

## 🔧 What Was Fixed

### **Problem:**
Prefect container was refusing to run because:
1. ❌ Missing project dependencies (torch, transformers, etc.)
2. ❌ Wrong MLflow URI for Docker networking (`localhost` vs `mlflow`)
3. ❌ No easy way to execute flows inside container

### **Solution:**
1. ✅ Prefect now uses same Docker image as ml-app (all dependencies included)
2. ✅ MLflow URI automatically set to `http://mlflow:5000` in Docker
3. ✅ Added helper script: `scripts/run_prefect_flow_docker.sh`

---

## 🚀 Quick Start

### **Step 1: Start Docker Compose**
```bash
docker compose up -d
```

This starts all 5 services:
- MLflow (port 5000)
- ML App (port 8080)
- **Prefect (port 4200)** ⭐
- Prometheus (port 9090)
- Grafana (port 3000)

### **Step 2: Wait for Services to be Ready**
```bash
# Check status
docker compose ps

# All services should show "healthy" or "running"
```

### **Step 3: Run Prefect Flow**

**Option A: Using the helper script (Recommended)**
```bash
# Quick test (1000 samples, 1 epoch) - ~5-10 minutes
bash scripts/run_prefect_flow_docker.sh

# Custom parameters
bash scripts/run_prefect_flow_docker.sh --sample 2000 --epochs 2 --batch-size 16

# Full training
bash scripts/run_prefect_flow_docker.sh --epochs 3
```

**Option B: Direct Docker exec**
```bash
# Quick test
docker compose exec prefect python /app/prefect_flows/ml_pipeline_flow.py --sample 1000 --epochs 1

# Full training
docker compose exec prefect python /app/prefect_flows/ml_pipeline_flow.py --epochs 3
```

### **Step 4: View Results**
- **Prefect UI**: http://localhost:4200 - Flow runs and task details
- **MLflow UI**: http://localhost:5000 - Experiment tracking
- **ML API**: http://localhost:8080 - Model predictions

---

## 📊 Understanding the Setup

### **docker-compose.yml Changes:**

```yaml
prefect:
  build:
    context: .
    dockerfile: Dockerfile  # ✅ Uses same image as ml-app
  environment:
    - MLFLOW_TRACKING_URI=http://mlflow:5000  # ✅ Docker network
  volumes:
    - ./prefect_flows:/app/prefect_flows  # ✅ Flow code mounted
    - ./src:/app/src                      # ✅ Source code mounted
    - ./data:/app/data                    # ✅ Data directory mounted
```

### **Environment Variables:**

The Prefect container automatically uses:
- `MLFLOW_TRACKING_URI=http://mlflow:5000` (Docker service name)
- `PYTHONUNBUFFERED=1` (Immediate log output)

In dev mode, it defaults to `http://localhost:5000`

---

## 🎯 Available Parameters

```bash
bash scripts/run_prefect_flow_docker.sh [OPTIONS]

Options:
  --data PATH           Path to dataset (default: data/fake_news.csv)
  --sample SIZE         Sample size for testing (default: None = full dataset)
  --model NAME          Model: roberta-base or roberta-large
  --epochs N            Number of training epochs (default: 3)
  --batch-size N        Training batch size (default: 8)
  --lr FLOAT            Learning rate (default: 2e-5)
```

**Examples:**

```bash
# Quick test - 1000 samples, 1 epoch (~5 min)
bash scripts/run_prefect_flow_docker.sh --sample 1000 --epochs 1

# Medium training - 5000 samples, 2 epochs (~20 min)
bash scripts/run_prefect_flow_docker.sh --sample 5000 --epochs 2 --batch-size 16

# Full training - all data, 3 epochs (~1-2 hours)
bash scripts/run_prefect_flow_docker.sh --epochs 3

# Large model - roberta-large (~4-6 hours)
bash scripts/run_prefect_flow_docker.sh --model roberta-large --epochs 3
```

---

## 📋 The Complete ML Pipeline

When you run the Prefect flow, it orchestrates these tasks:

```
1. 📊 Data Ingestion
   ├─ Load fake_news.csv
   ├─ Sample if requested
   └─ Split train/test (80/20)

2. ✅ Data Validation
   ├─ Check required columns exist
   ├─ Validate label values (0/1)
   └─ Ensure minimum sample count

3. 🧹 Data Preparation
   ├─ Clean text (remove URLs, special chars)
   ├─ Combine title + text
   └─ Save prepared datasets

4. 🤖 Model Training
   ├─ Load RoBERTa model
   ├─ Train with PyTorch
   ├─ Evaluate on test set
   └─ Log to MLflow

✅ Final: Model saved + F1 Score
```

Each task includes:
- ✅ Automatic retries on failure
- ✅ Timeout protection
- ✅ Detailed logging
- ✅ Error handling

---

## 🐛 Troubleshooting

### **Issue: "Prefect container not running"**
```bash
# Check container status
docker compose ps

# If not running, start services
docker compose up -d

# Check Prefect logs
docker compose logs prefect
```

### **Issue: "Dataset not found"**
```bash
# Make sure dataset exists
ls data/fake_news.csv

# If missing, download it (see data/README.md)
# For testing, use --sample parameter:
bash scripts/run_prefect_flow_docker.sh --sample 1000 --epochs 1
```

### **Issue: "MLflow connection failed"**
```bash
# Check if MLflow is running
docker compose ps mlflow

# Restart MLflow if needed
docker compose restart mlflow

# Wait 10 seconds for initialization
sleep 10

# Try again
bash scripts/run_prefect_flow_docker.sh --sample 1000 --epochs 1
```

### **Issue: "Out of memory"**
```bash
# Reduce batch size
bash scripts/run_prefect_flow_docker.sh --sample 2000 --batch-size 4

# Or use smaller sample
bash scripts/run_prefect_flow_docker.sh --sample 500 --epochs 1
```

### **Issue: "Can't see Prefect UI"**
```bash
# Check if Prefect UI is accessible
curl http://localhost:4200/api/health

# Check Prefect logs
docker compose logs prefect

# Restart Prefect
docker compose restart prefect
```

---

## 🔍 Monitoring Your Flow

### **Prefect UI (http://localhost:4200):**
1. Click "Flow Runs" in sidebar
2. See your "Fake News Detection ML Pipeline" run
3. Click on the run to see:
   - Task execution timeline
   - Task logs
   - Task duration
   - Retry attempts
   - Final state (Success/Failed)

### **MLflow UI (http://localhost:5000):**
1. See experiment "fake_news_detection_prefect"
2. View logged metrics:
   - Accuracy
   - Precision
   - Recall
   - F1 Score
3. Compare multiple runs
4. View training parameters

---

## 🔄 Development Workflow

### **Typical Flow:**

```bash
# 1. Start services
docker compose up -d

# 2. Quick test to verify everything works
bash scripts/run_prefect_flow_docker.sh --sample 1000 --epochs 1

# 3. Check results in UIs
# - Prefect: http://localhost:4200
# - MLflow: http://localhost:5000

# 4. Run full training
bash scripts/run_prefect_flow_docker.sh --epochs 3

# 5. While training, monitor in real-time:
# - Watch Prefect UI for task progress
# - Watch MLflow UI for training metrics
# - Watch logs: docker compose logs -f prefect

# 6. After training, test predictions
curl -X POST http://localhost:8080/predict \
  -H 'Content-Type: application/json' \
  -d '{"title": "Breaking News", "text": "Scientists discover new treatment..."}'
```

---

## 🆚 Dev Mode vs Docker Mode

| Aspect | Dev Mode | Docker Mode |
|--------|----------|-------------|
| **Setup** | `pip install -r requirements.txt` | `docker compose up -d` |
| **MLflow URI** | `http://localhost:5000` | `http://mlflow:5000` |
| **Run Flow** | `python prefect_flows/ml_pipeline_flow.py` | `bash scripts/run_prefect_flow_docker.sh` |
| **Prefect UI** | `prefect server start` | Automatic (port 4200) |
| **Dependencies** | Manual installation | Pre-built in image |
| **Isolation** | Uses host Python | Containerized |
| **Best For** | Development, debugging | Production, reproducibility |

---

## 📝 Summary

### **What You Can Do Now:**

1. ✅ Run complete ML pipeline with one command
2. ✅ Monitor tasks in Prefect UI
3. ✅ Track experiments in MLflow UI
4. ✅ Automatic retries on failures
5. ✅ Works in isolated Docker environment
6. ✅ All dependencies pre-installed

### **Key Commands:**

```bash
# Start everything
docker compose up -d

# Run pipeline (quick test)
bash scripts/run_prefect_flow_docker.sh --sample 1000 --epochs 1

# Run pipeline (full training)
bash scripts/run_prefect_flow_docker.sh --epochs 3

# View UIs
# Prefect: http://localhost:4200
# MLflow: http://localhost:5000

# Stop everything
docker compose down
```

---

## 🎓 Next Steps

1. **Experiment with parameters**: Try different batch sizes, epochs, models
2. **Schedule periodic training**: Use Prefect deployments for automation
3. **Add data drift detection**: Monitor incoming data quality
4. **Integrate with CI/CD**: Trigger training on data updates
5. **Deploy to production**: Use AWS ECS or Kubernetes

See [COMPLETE_MLOPS_GUIDE.md](./COMPLETE_MLOPS_GUIDE.md) for the full MLOps workflow.

---

**Last Updated:** 2025-12-08
**Related Files:**
- `docker-compose.yml` - Service configuration
- `prefect_flows/ml_pipeline_flow.py` - Flow definition
- `scripts/run_prefect_flow_docker.sh` - Helper script
- `PREFECT_SETUP.md` - Dev mode setup
