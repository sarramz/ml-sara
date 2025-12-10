# MLflow Troubleshooting Guide

This guide helps you resolve common MLflow connectivity issues and understand the SQLAlchemy database errors.

---

## 🔍 Common Error: SQLAlchemy Connection Failed

### **Symptom:**
```
sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) unable to open database file
```
or
```
Connection._handle_dbapi_exception_noconnection
sqlalchemy.engine.base.Connection
```

### **Root Cause:**
The training script (`run_pipeline.py`) tries to connect to MLflow tracking server at `http://localhost:5000`, but:
1. **MLflow server is not running**, OR
2. **MLflow server hasn't fully initialized yet**, OR
3. **Database file permissions issue**

---

## ✅ Solution: Start MLflow Server First

### **Development Mode:**

**Step 1: Start MLflow Server**
```bash
# Option A: Using the provided script (Recommended)
bash scripts/start_mlflow.sh

# Option B: Manual start
mlflow server \
    --host 0.0.0.0 \
    --port 5000 \
    --backend-store-uri sqlite:///mlruns/mlflow.db \
    --default-artifact-root ./mlartifacts
```

**Step 2: Verify MLflow is Running**
Open a browser and go to: http://localhost:5000

You should see the MLflow UI.

**Step 3: Run Training (in a new terminal)**
```bash
# Activate your virtual environment
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows

# Run the training pipeline
python run_pipeline.py
```

---

### **Docker Compose Mode:**

**Step 1: Start All Services**
```bash
docker compose up -d
```

**Step 2: Wait for MLflow to Initialize**
```bash
# Check if MLflow is healthy
docker compose ps

# Or check MLflow logs
docker compose logs mlflow
```

Wait until you see:
```
[INFO] Listening at: http://0.0.0.0:5000
```

**Step 3: Run Training Inside Container**
```bash
# Option A: Execute training in ml-app container
docker compose exec ml-app python run_pipeline.py

# Option B: Run from host (if volumes are mounted)
docker compose exec ml-app bash
python run_pipeline.py
```

---

## 🔄 The Fix: Automatic Retry Logic

**Good News!** The training script now includes automatic retry and graceful fallback:

### **What Changed:**

1. **Connection Check with Retries:**
   - Tries to connect to MLflow 3 times with 2-second delays
   - Checks the `/health` endpoint before starting training

2. **Graceful Fallback:**
   - If MLflow is unavailable, training **continues without MLflow logging**
   - Model is still saved locally to `artifacts/roberta_fakenews/`
   - You can still use the model for predictions

3. **Clear Messaging:**
   ```
   📊 MLflow tracking: DISABLED (server not accessible)
      💡 Training will continue without MLflow logging
      💡 To enable MLflow, start the server: bash scripts/start_mlflow.sh
   ```

### **Code Changes:**
- `scripts/start_mlflow.sh`: Now uses `mlflow server` with proper database backend
- `src/components/model_trainer.py`: Added connection retry logic and graceful degradation

---

## 🧪 Testing the Fix

### **Test 1: Training WITHOUT MLflow (Should Work)**
```bash
# Don't start MLflow - just run training
python run_pipeline.py --sample 1000

# Expected output:
# ⚠️  MLflow tracking: DISABLED (server not accessible)
# 💡 Training will continue without MLflow logging
# ✅ Training completed!
# Model saved to: artifacts/roberta_fakenews/
```

### **Test 2: Training WITH MLflow (Should Work)**
```bash
# Terminal 1: Start MLflow
bash scripts/start_mlflow.sh

# Terminal 2: Run training
python run_pipeline.py --sample 1000

# Expected output:
# ✓ MLflow server connected: http://localhost:5000
# 📊 MLflow tracking: ENABLED
# ✅ Training completed!
# MLflow Run: abc123def456...
```

---

## 📊 MLflow Best Practices

### **Development Workflow:**
```bash
# 1. Start MLflow server (keep it running)
bash scripts/start_mlflow.sh &

# 2. Train multiple models
python run_pipeline.py --epochs 3 --batch-size 8
python run_pipeline.py --epochs 5 --batch-size 16

# 3. Compare experiments in MLflow UI
# Open: http://localhost:5000
```

### **Docker Workflow:**
```bash
# 1. Start full stack
docker compose up -d

# 2. Wait for services to be healthy
docker compose ps

# 3. Run training
docker compose exec ml-app python run_pipeline.py

# 4. View experiments
# MLflow UI: http://localhost:5000
# API: http://localhost:8080
# Prometheus: http://localhost:9090
# Grafana: http://localhost:3000
```

---

## 🐛 Debugging Tips

### **Check MLflow Health:**
```bash
# Development mode
curl http://localhost:5000/health

# Docker mode
curl http://localhost:5000/health
# or
docker compose exec mlflow curl http://localhost:5000/health
```

### **Check MLflow Logs:**
```bash
# Docker mode
docker compose logs mlflow

# Look for:
# ✓ "Listening at: http://0.0.0.0:5000" (good)
# ✗ "Error" or "Exception" (problem)
```

### **Verify Database File:**
```bash
# Development mode
ls -la mlruns/mlflow.db

# Docker mode
docker compose exec mlflow ls -la /mlflow/mlruns/mlflow.db
```

### **Port Conflicts:**
```bash
# Check if port 5000 is already in use
lsof -i :5000  # Mac/Linux
netstat -ano | findstr :5000  # Windows

# If occupied, stop the conflicting service or change MLflow port
```

---

## 🔧 Advanced Configuration

### **Change MLflow Port:**

**Option 1: Development Mode**
```bash
# In scripts/start_mlflow.sh, change --port 5000 to --port 5001
mlflow server --host 0.0.0.0 --port 5001 ...

# Then run training with custom URI
python run_pipeline.py --mlflow-uri http://localhost:5001
```

**Option 2: Docker Mode**
```yaml
# In docker-compose.yml, change ports:
mlflow:
  ports:
    - "5001:5000"  # host:container
```

### **Use PostgreSQL Instead of SQLite:**

For production deployments, use PostgreSQL:

```bash
# docker-compose.yml
mlflow:
  command: >
    mlflow server
    --host 0.0.0.0
    --port 5000
    --backend-store-uri postgresql://user:pass@postgres:5432/mlflow
    --default-artifact-root s3://my-bucket/mlflow-artifacts
  depends_on:
    - postgres
```

---

## 📋 Checklist: Verify Your Setup

Before training, ensure:

- [ ] MLflow server is running (http://localhost:5000 accessible)
- [ ] Port 5000 is not blocked by firewall
- [ ] `mlruns/` directory exists with proper permissions
- [ ] Virtual environment is activated (dev mode)
- [ ] All Docker services are healthy (docker mode)
- [ ] Training script has latest updates with retry logic

---

## 🎯 Summary

### **Problem:**
SQLAlchemy error when MLflow server isn't running or accessible

### **Solution:**
1. **Always start MLflow first:** `bash scripts/start_mlflow.sh`
2. **Or use Docker Compose:** `docker compose up -d`
3. **New retry logic:** Training continues even if MLflow is unavailable

### **Result:**
- ✅ Training works with or without MLflow
- ✅ Automatic connection retry (3 attempts)
- ✅ Clear error messages
- ✅ Model always saved locally

---

## 📞 Still Having Issues?

1. **Check logs:**
   - Training logs: `logs/` directory
   - MLflow logs: `docker compose logs mlflow`

2. **Verify Python environment:**
   ```bash
   python --version  # Should be 3.11+
   pip show mlflow   # Should be installed
   ```

3. **Clean restart:**
   ```bash
   # Docker mode
   docker compose down -v
   docker compose up -d

   # Dev mode
   rm -rf mlruns/ mlartifacts/
   bash scripts/start_mlflow.sh
   ```

4. **Check the complete guide:** [COMPLETE_MLOPS_GUIDE.md](./COMPLETE_MLOPS_GUIDE.md)

---

**Last Updated:** 2025-12-08
**Related Files:**
- `scripts/start_mlflow.sh` - MLflow server startup script
- `src/components/model_trainer.py` - Training with MLflow integration
- `run_pipeline.py` - Main training pipeline
- `docker-compose.yml` - MLflow service configuration
