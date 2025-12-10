# DVC Setup Guide - Data Version Control

## ✅ S3 Remote Already Configured!

This project is already configured with DVC remote storage on AWS S3.

**Bucket:** `s3://dvc-remote-fake-news-sarra/dvc-storage`
**Region:** `us-east-1`

---

## 🚀 Quick Start

### 1. Verify DVC Configuration

```bash
# Check DVC remote
cat .dvc/config

# Should show:
# [core]
#     remote = s3remote
# ['remote "s3remote"']
#     url = s3://dvc-remote-fake-news-sarra/dvc-storage
#     region = us-east-1
```

### 2. Configure AWS Credentials

**Option A: Using .env file (Recommended)**

Create `.env` file in project root:
```bash
AWS_ACCESS_KEY_ID=your_access_key
AWS_SECRET_ACCESS_KEY=your_secret_key
AWS_SESSION_TOKEN=your_session_token  # If using temporary credentials
AWS_DEFAULT_REGION=us-east-1
```

**Option B: Using AWS CLI**
```bash
aws configure
# Enter: Access Key ID, Secret Access Key, Region (us-east-1)
```

**Option C: Using ~/.aws/credentials**
```bash
[default]
aws_access_key_id=your_access_key
aws_secret_access_key=your_secret_key
aws_session_token=your_session_token  # Optional
```

---

## 📦 Track Data with DVC

### Track Dataset

```bash
# 1. Download dataset to data/fake_news.csv

# 2. Track with DVC
dvc add data/fake_news.csv

# 3. Commit .dvc file to git
git add data/fake_news.csv.dvc data/.gitignore
git commit -m "Track fake news dataset with DVC"

# 4. Push to S3
dvc push

# ✅ Dataset is now in S3!
```

### Track Model Artifacts

```bash
# 1. Train your model
python run_pipeline.py

# 2. Track model with DVC
dvc add artifacts/roberta_fakenews

# 3. Commit to git
git add artifacts/roberta_fakenews.dvc artifacts/.gitignore
git commit -m "Track trained RoBERTa model"

# 4. Push to S3
dvc push

# ✅ Model is now in S3!
```

---

## 🔄 Team Workflow

### For Team Members (Pull Data)

```bash
# 1. Clone repository
git clone <your-repo-url>
cd Fake-news-MLOPS

# 2. Install DVC
pip install dvc[s3]

# 3. Configure AWS credentials (see above)

# 4. Pull data from S3
dvc pull

# ✅ Now you have:
# - data/fake_news.csv
# - artifacts/roberta_fakenews/
```

### After Training New Model

```bash
# 1. Train model
python run_pipeline.py --epochs 3

# 2. Update DVC tracking
dvc add artifacts/roberta_fakenews

# 3. Commit changes
git add artifacts/roberta_fakenews.dvc
git commit -m "Update model - improved F1 to 96%"

# 4. Push to S3
dvc push

# 5. Push to GitHub
git push

# ✅ Team can now: git pull && dvc pull
```

---

## 📊 DVC Pipeline

Run the complete pipeline defined in `dvc.yaml`:

```bash
# Run entire pipeline
dvc repro

# This will:
# 1. Ingest data (if needed)
# 2. Train model
# 3. Save metrics
```

View pipeline status:
```bash
dvc status
dvc dag  # Show pipeline graph
```

---

## 🛠️ Common Commands

```bash
# Check status
dvc status

# Pull data from S3
dvc pull

# Push data to S3
dvc push

# Add file to tracking
dvc add <file>

# Remove from tracking
dvc remove <file>.dvc

# List remotes
dvc remote list

# Show metrics
dvc metrics show

# Compare experiments
dvc metrics diff
```

---

## 🔐 Security Best Practices

1. **Never commit AWS credentials to Git**
   - Use `.env` file (already in `.gitignore`)
   - Or use `~/.aws/credentials`
   - Or use IAM roles (for EC2/ECS)

2. **S3 Bucket Access**
   - Ensure proper IAM permissions
   - Bucket policy should allow your AWS account
   - Use private bucket (not public)

3. **Credential Rotation**
   - Rotate credentials regularly
   - Use temporary credentials (session tokens) when possible

---

## 🐛 Troubleshooting

### Issue: "Permission denied" when pushing to S3

**Solution:**
```bash
# 1. Verify AWS credentials
aws s3 ls s3://dvc-remote-fake-news-sarra/

# 2. If fails, reconfigure
aws configure
```

### Issue: "Remote 's3remote' not found"

**Solution:**
```bash
# Add remote manually
dvc remote add -d s3remote s3://dvc-remote-fake-news-sarra/dvc-storage
dvc remote modify s3remote region us-east-1
```

### Issue: "DVC cache is locked"

**Solution:**
```bash
rm -rf .dvc/tmp/lock
```

---

## ✅ Verification

Test your DVC + S3 setup:

```bash
# 1. Create test file
echo "test" > test.txt

# 2. Track with DVC
dvc add test.txt

# 3. Push to S3
dvc push

# 4. Remove local file
rm test.txt

# 5. Pull from S3
dvc pull

# 6. Verify file is back
cat test.txt  # Should show "test"

# 7. Cleanup
dvc remove test.txt.dvc
git checkout .dvc/.gitignore
rm test.txt test.txt.dvc
```

---

## 📚 Resources

- [DVC Documentation](https://dvc.org/doc)
- [DVC with S3](https://dvc.org/doc/user-guide/data-management/remote-storage/amazon-s3)
- [DVC Tutorial](https://dvc.org/doc/start)

---

## 📋 Current Configuration

```yaml
Remote: s3remote (default)
URL: s3://dvc-remote-fake-news-sarra/dvc-storage
Region: us-east-1
Status: ✅ Configured
```

**Next steps:**
1. Configure AWS credentials
2. Track your data: `dvc add data/fake_news.csv`
3. Push to S3: `dvc push`
4. Share with team: `git push`
