import mlflow
import os

mlflow_uri = "http://mlflow:5000"
print(f"Testing MLflow at: {mlflow_uri}")

mlflow.set_tracking_uri(mlflow_uri)
mlflow.set_experiment("test_from_prefect")

with mlflow.start_run(run_name="simple_test"):
    mlflow.log_param("test", "value")
    mlflow.log_metric("accuracy", 0.95)
    print("✅ Successfully logged to MLflow")
    print(f"   Run ID: {mlflow.active_run().info.run_id}")

print("\nCheck MLflow UI at http://localhost:5000")
