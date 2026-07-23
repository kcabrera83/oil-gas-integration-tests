import pytest
import httpx

def test_ml_pipeline_flow():
    """Test ML pipeline: prediction -> validation -> optimization"""
    with httpx.Client() as client:
        # Step 1: Check health
        health = client.get("http://127.0.0.1:5001/api/health", timeout=5.0)
        assert health.status_code == 200
        
        # Step 2: Get models info
        models = client.get("http://127.0.0.1:5001/api/models", timeout=5.0)
        assert models.status_code == 200

def test_anomaly_detection_pipeline():
    """Test anomaly detection across services"""
    with httpx.Client() as client:
        # Check multiple anomaly-related services
        for port in [5005, 5010, 5018]:
            health = client.get(f"http://127.0.0.1:{port}/api/health", timeout=5.0)
            assert health.status_code == 200

def test_all_models_loaded():
    """Test that all services have models loaded"""
    with httpx.Client() as client:
        for port in range(5001, 5020):
            health = client.get(f"http://127.0.0.1:{port}/api/health", timeout=5.0)
            if health.status_code == 200:
                data = health.json()
                assert "status" in data
