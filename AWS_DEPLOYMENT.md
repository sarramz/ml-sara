# ☁️ AWS Deployment Guide

Complete guide for deploying the Fake News Detection MLOps project to AWS.

---

## 📋 Table of Contents

1. [Prerequisites](#prerequisites)
2. [S3 Setup for DVC](#s3-setup-for-dvc)
3. [EC2 Deployment](#ec2-deployment)
4. [ECS Deployment (Docker)](#ecs-deployment-docker)
5. [CloudWatch Monitoring](#cloudwatch-monitoring)
6. [CI/CD with GitHub Actions](#cicd-with-github-actions)
7. [Cost Optimization](#cost-optimization)

---

## Prerequisites

### AWS Account Setup

1. **Create AWS Account**
   - Sign up at [aws.amazon.com](https://aws.amazon.com)
   - Set up billing alerts

2. **Install AWS CLI**
   ```bash
   # Linux/Mac
   curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
   unzip awscliv2.zip
   sudo ./aws/install

   # Verify
   aws --version
   ```

3. **Configure AWS Credentials**
   ```bash
   aws configure
   # AWS Access Key ID: <your-key>
   # AWS Secret Access Key: <your-secret>
   # Default region: us-east-1
   # Default output format: json
   ```

4. **Create IAM User (Recommended)**
   ```bash
   # Create user with programmatic access
   aws iam create-user --user-name mlops-deployer

   # Attach policies
   aws iam attach-user-policy --user-name mlops-deployer \
     --policy-arn arn:aws:iam::aws:policy/AmazonS3FullAccess
   aws iam attach-user-policy --user-name mlops-deployer \
     --policy-arn arn:aws:iam::aws:policy/AmazonEC2ContainerRegistryFullAccess
   aws iam attach-user-policy --user-name mlops-deployer \
     --policy-arn arn:aws:iam::aws:policy/AmazonECS_FullAccess
   ```

---

## 🪣 S3 Setup for DVC

### 1. Create S3 Bucket

```bash
# Create bucket
aws s3 mb s3://fake-news-mlops-data --region us-east-1

# Enable versioning (recommended)
aws s3api put-bucket-versioning \
  --bucket fake-news-mlops-data \
  --versioning-configuration Status=Enabled

# Set lifecycle policy (optional - save costs)
cat > lifecycle.json << 'EOF'
{
  "Rules": [
    {
      "Id": "DeleteOldVersions",
      "Status": "Enabled",
      "NoncurrentVersionExpiration": {
        "NoncurrentDays": 90
      }
    }
  ]
}
EOF

aws s3api put-bucket-lifecycle-configuration \
  --bucket fake-news-mlops-data \
  --lifecycle-configuration file://lifecycle.json
```

### 2. Configure DVC with S3

```bash
# Add S3 remote to DVC
dvc remote add -d s3remote s3://fake-news-mlops-data/dvc-storage
dvc remote modify s3remote region us-east-1

# Test connection
dvc push

# Verify in S3
aws s3 ls s3://fake-news-mlops-data/dvc-storage/ --recursive
```

### 3. Setup Bucket Policy (Optional)

```bash
cat > bucket-policy.json << 'EOF'
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "AWS": "arn:aws:iam::YOUR_ACCOUNT_ID:user/mlops-deployer"
      },
      "Action": [
        "s3:GetObject",
        "s3:PutObject",
        "s3:DeleteObject",
        "s3:ListBucket"
      ],
      "Resource": [
        "arn:aws:s3:::fake-news-mlops-data/*",
        "arn:aws:s3:::fake-news-mlops-data"
      ]
    }
  ]
}
EOF

aws s3api put-bucket-policy \
  --bucket fake-news-mlops-data \
  --policy file://bucket-policy.json
```

---

## 🖥️ EC2 Deployment

### Option 1: Manual EC2 Setup

#### 1. Launch EC2 Instance

```bash
# Create key pair
aws ec2 create-key-pair \
  --key-name mlops-key \
  --query 'KeyMaterial' \
  --output text > mlops-key.pem

chmod 400 mlops-key.pem

# Create security group
aws ec2 create-security-group \
  --group-name mlops-sg \
  --description "Security group for MLOps application" \
  --vpc-id <your-vpc-id>

# Allow SSH (port 22)
aws ec2 authorize-security-group-ingress \
  --group-id <sg-id> \
  --protocol tcp \
  --port 22 \
  --cidr 0.0.0.0/0

# Allow HTTP (port 8080)
aws ec2 authorize-security-group-ingress \
  --group-id <sg-id> \
  --protocol tcp \
  --port 8080 \
  --cidr 0.0.0.0/0

# Allow MLflow (port 5000)
aws ec2 authorize-security-group-ingress \
  --group-id <sg-id> \
  --protocol tcp \
  --port 5000 \
  --cidr 0.0.0.0/0

# Launch instance
aws ec2 run-instances \
  --image-id ami-0c55b159cbfafe1f0 \  # Ubuntu 22.04 (check latest AMI)
  --instance-type t3.xlarge \  # Adjust based on needs
  --key-name mlops-key \
  --security-group-ids <sg-id> \
  --instance-initiated-shutdown-behavior terminate \
  --tag-specifications 'ResourceType=instance,Tags=[{Key=Name,Value=mlops-app}]'
```

#### 2. Connect and Setup

```bash
# Connect to EC2
ssh -i mlops-key.pem ubuntu@<ec2-public-ip>

# On EC2 instance:

# Update system
sudo apt update && sudo apt upgrade -y

# Install Python 3.11
sudo apt install -y python3.11 python3.11-venv python3-pip

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker ubuntu

# Install Docker Compose
sudo apt install -y docker-compose-plugin

# Clone repository
git clone <your-repo-url>
cd Fake-news-MLOPS

# Setup environment
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Configure AWS (for DVC)
aws configure

# Pull data from DVC
dvc pull

# Run with Docker Compose
docker compose up -d

# Or run manually
python app.py
```

#### 3. Setup as System Service

```bash
# Create systemd service
sudo tee /etc/systemd/system/mlops-api.service << 'EOF'
[Unit]
Description=MLOps Fake News Detection API
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/home/ubuntu/Fake-news-MLOPS
Environment="PATH=/home/ubuntu/Fake-news-MLOPS/venv/bin"
ExecStart=/home/ubuntu/Fake-news-MLOPS/venv/bin/gunicorn --bind 0.0.0.0:8080 --workers 4 app:app
Restart=always

[Install]
WantedBy=multi-user.target
EOF

# Start service
sudo systemctl daemon-reload
sudo systemctl enable mlops-api
sudo systemctl start mlops-api

# Check status
sudo systemctl status mlops-api
```

---

### Option 2: EC2 with User Data (Automated)

```bash
# Create user-data.sh
cat > user-data.sh << 'EOF'
#!/bin/bash
set -e

# Update system
apt update && apt upgrade -y

# Install dependencies
apt install -y python3.11 python3.11-venv python3-pip git

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh

# Clone and setup
cd /home/ubuntu
git clone https://github.com/YOUR_USERNAME/Fake-news-MLOPS.git
cd Fake-news-MLOPS

# Setup environment
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Start with Docker
docker compose up -d

# Setup monitoring
cat > /etc/cron.daily/update-mlops << 'CRON'
#!/bin/bash
cd /home/ubuntu/Fake-news-MLOPS
git pull
docker compose restart ml-app
CRON

chmod +x /etc/cron.daily/update-mlops
EOF

# Launch with user data
aws ec2 run-instances \
  --image-id ami-0c55b159cbfafe1f0 \
  --instance-type t3.xlarge \
  --key-name mlops-key \
  --security-group-ids <sg-id> \
  --user-data file://user-data.sh \
  --tag-specifications 'ResourceType=instance,Tags=[{Key=Name,Value=mlops-app-auto}]'
```

---

## 🐳 ECS Deployment (Docker)

### 1. Push Image to ECR

```bash
# Create ECR repository
aws ecr create-repository --repository-name fake-news-detection

# Get login token
aws ecr get-login-password --region us-east-1 | \
  docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com

# Build image
docker build -t fake-news-detection .

# Tag image
docker tag fake-news-detection:latest \
  <account-id>.dkr.ecr.us-east-1.amazonaws.com/fake-news-detection:latest

# Push to ECR
docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/fake-news-detection:latest
```

### 2. Create ECS Cluster

```bash
# Create cluster
aws ecs create-cluster --cluster-name mlops-cluster

# Create task definition
cat > task-definition.json << 'EOF'
{
  "family": "fake-news-detection",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "1024",
  "memory": "2048",
  "containerDefinitions": [
    {
      "name": "ml-app",
      "image": "<account-id>.dkr.ecr.us-east-1.amazonaws.com/fake-news-detection:latest",
      "portMappings": [
        {
          "containerPort": 8080,
          "protocol": "tcp"
        }
      ],
      "environment": [
        {
          "name": "MLFLOW_TRACKING_URI",
          "value": "http://mlflow:5000"
        }
      ],
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/fake-news-detection",
          "awslogs-region": "us-east-1",
          "awslogs-stream-prefix": "ecs"
        }
      }
    }
  ]
}
EOF

# Register task definition
aws ecs register-task-definition --cli-input-json file://task-definition.json
```

### 3. Create ECS Service

```bash
# Create service
aws ecs create-service \
  --cluster mlops-cluster \
  --service-name ml-app-service \
  --task-definition fake-news-detection \
  --desired-count 2 \
  --launch-type FARGATE \
  --network-configuration "awsvpcConfiguration={subnets=[subnet-xxx],securityGroups=[sg-xxx],assignPublicIp=ENABLED}"
```

### 4. Setup Application Load Balancer

```bash
# Create load balancer
aws elbv2 create-load-balancer \
  --name mlops-alb \
  --subnets subnet-xxx subnet-yyy \
  --security-groups sg-xxx

# Create target group
aws elbv2 create-target-group \
  --name mlops-targets \
  --protocol HTTP \
  --port 8080 \
  --vpc-id vpc-xxx \
  --target-type ip \
  --health-check-path /health

# Create listener
aws elbv2 create-listener \
  --load-balancer-arn <lb-arn> \
  --protocol HTTP \
  --port 80 \
  --default-actions Type=forward,TargetGroupArn=<tg-arn>
```

---

## 📊 CloudWatch Monitoring

### 1. Setup CloudWatch Logs

```bash
# Create log group
aws logs create-log-group --log-group-name /aws/mlops/fake-news-detection

# Create log stream
aws logs create-log-stream \
  --log-group-name /aws/mlops/fake-news-detection \
  --log-stream-name application
```

### 2. Setup CloudWatch Alarms

```bash
# CPU alarm
aws cloudwatch put-metric-alarm \
  --alarm-name mlops-high-cpu \
  --alarm-description "Alert when CPU exceeds 80%" \
  --metric-name CPUUtilization \
  --namespace AWS/EC2 \
  --statistic Average \
  --period 300 \
  --threshold 80 \
  --comparison-operator GreaterThanThreshold \
  --evaluation-periods 2

# Memory alarm
aws cloudwatch put-metric-alarm \
  --alarm-name mlops-high-memory \
  --alarm-description "Alert when memory exceeds 80%" \
  --metric-name MemoryUtilization \
  --namespace System/Linux \
  --statistic Average \
  --period 300 \
  --threshold 80 \
  --comparison-operator GreaterThanThreshold \
  --evaluation-periods 2
```

### 3. Custom Metrics from Application

```python
# In your Python code
import boto3

cloudwatch = boto3.client('cloudwatch')

# Log custom metric
cloudwatch.put_metric_data(
    Namespace='MLOps/FakeNews',
    MetricData=[
        {
            'MetricName': 'PredictionCount',
            'Value': 1,
            'Unit': 'Count'
        },
        {
            'MetricName': 'ModelConfidence',
            'Value': 0.95,
            'Unit': 'None'
        }
    ]
)
```

---

## 🔄 CI/CD with GitHub Actions

### 1. Setup GitHub Secrets

In GitHub: **Settings → Secrets → Actions**, add:

```
AWS_ACCESS_KEY_ID=<your-key>
AWS_SECRET_ACCESS_KEY=<your-secret>
AWS_REGION=us-east-1
ECR_REPOSITORY=fake-news-detection
ECS_CLUSTER=mlops-cluster
ECS_SERVICE=ml-app-service
```

### 2. Update GitHub Actions Workflow

Add to `.github/workflows/mlops-pipeline.yml`:

```yaml
  deploy-aws:
    runs-on: ubuntu-latest
    needs: integration-test
    if: github.ref == 'refs/heads/main'
    steps:
      - uses: actions/checkout@v3

      - name: Configure AWS credentials
        uses: aws-actions/configure-aws-credentials@v2
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-region: ${{ secrets.AWS_REGION }}

      - name: Login to Amazon ECR
        id: login-ecr
        uses: aws-actions/amazon-ecr-login@v1

      - name: Build and push Docker image
        env:
          ECR_REGISTRY: ${{ steps.login-ecr.outputs.registry }}
          ECR_REPOSITORY: ${{ secrets.ECR_REPOSITORY }}
          IMAGE_TAG: ${{ github.sha }}
        run: |
          docker build -t $ECR_REGISTRY/$ECR_REPOSITORY:$IMAGE_TAG .
          docker push $ECR_REGISTRY/$ECR_REPOSITORY:$IMAGE_TAG
          docker tag $ECR_REGISTRY/$ECR_REPOSITORY:$IMAGE_TAG $ECR_REGISTRY/$ECR_REPOSITORY:latest
          docker push $ECR_REGISTRY/$ECR_REPOSITORY:latest

      - name: Update ECS service
        env:
          ECS_CLUSTER: ${{ secrets.ECS_CLUSTER }}
          ECS_SERVICE: ${{ secrets.ECS_SERVICE }}
        run: |
          aws ecs update-service \
            --cluster $ECS_CLUSTER \
            --service $ECS_SERVICE \
            --force-new-deployment
```

---

## 💰 Cost Optimization

### 1. Right-Sizing Instances

| Workload | Instance Type | Monthly Cost (approx) |
|----------|---------------|----------------------|
| Development | t3.medium | $30 |
| Production (Small) | t3.xlarge | $120 |
| Production (Medium) | t3.2xlarge | $240 |
| Training (GPU) | g4dn.xlarge | $390 |

### 2. Use Spot Instances

```bash
# Save up to 90% for non-critical workloads
aws ec2 request-spot-instances \
  --spot-price "0.05" \
  --instance-count 1 \
  --type "one-time" \
  --launch-specification file://spot-spec.json
```

### 3. S3 Lifecycle Policies

```bash
# Archive old data to Glacier after 90 days
# Delete after 1 year
```

### 4. Auto-Scaling

```bash
# Scale based on CPU usage
aws autoscaling create-auto-scaling-group \
  --auto-scaling-group-name mlops-asg \
  --min-size 1 \
  --max-size 10 \
  --desired-capacity 2 \
  --target-group-arns <tg-arn>
```

---

## 🔒 Security Best Practices

1. **Use IAM Roles** (not access keys) for EC2/ECS
2. **Enable VPC** for network isolation
3. **Use Secrets Manager** for sensitive data
4. **Enable CloudTrail** for audit logs
5. **Regular security updates**
6. **HTTPS only** (use ACM certificates)

---

## 📋 Deployment Checklist

- [ ] AWS account created and configured
- [ ] S3 bucket created for DVC
- [ ] DVC remote configured and tested
- [ ] EC2 or ECS cluster deployed
- [ ] Security groups configured
- [ ] Application running and accessible
- [ ] CloudWatch monitoring setup
- [ ] GitHub Actions secrets configured
- [ ] CI/CD pipeline tested
- [ ] Backup strategy in place
- [ ] Cost alerts configured
- [ ] Documentation updated

---

## 🆘 Troubleshooting

### Issue: Cannot connect to EC2

**Solution:**
```bash
# Check security group allows SSH (port 22)
# Verify key permissions: chmod 400 mlops-key.pem
# Check instance is running
```

### Issue: ECS task fails to start

**Solution:**
```bash
# Check CloudWatch logs
aws logs tail /ecs/fake-news-detection --follow

# Verify ECR image exists
aws ecr describe-images --repository-name fake-news-detection
```

### Issue: High AWS costs

**Solution:**
```bash
# Stop unused instances
# Use smaller instance types
# Enable auto-scaling
# Check S3 storage costs
# Review CloudWatch logs retention
```

---

## 📚 Additional Resources

- [AWS EC2 Documentation](https://docs.aws.amazon.com/ec2/)
- [AWS ECS Documentation](https://docs.aws.amazon.com/ecs/)
- [AWS S3 Documentation](https://docs.aws.amazon.com/s3/)
- [DVC with S3](https://dvc.org/doc/user-guide/data-management/remote-storage/amazon-s3)

---

**✅ Your MLOps project is now ready for AWS deployment!**
