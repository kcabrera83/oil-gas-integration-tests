import pytest
import httpx

SERVICES = {
    "oil-gas-ml": 5001,
    "oil-well-forecast": 5002,
    "equipment-predictive-maintenance": 5003,
    "drilling-optimization": 5004,
    "pipeline-leak-detection": 5005,
    "reservoir-history-matching": 5006,
    "artificial-lift-optimization": 5007,
    "well-log-classifier": 5008,
    "chemical-treatment-optimization": 5009,
    "h2s-corrosion-prediction": 5010,
    "flare-gas-recovery": 5011,
    "well-test-interpretation": 5012,
    "seismic-interpretation": 5013,
    "production-optimization": 5014,
    "llm-oil-gas-assistant": 5015,
    "cv-pipeline-inspector": 5016,
    "nlp-well-report-analyzer": 5017,
    "deep-anomaly-detector": 5018,
    "rl-production-optimizer": 5019,
}

@pytest.mark.parametrize("service,port", SERVICES.items())
def test_service_health(service, port):
    """Test that each service is running and healthy"""
    with httpx.Client() as client:
        response = client.get(f"http://127.0.0.1:{port}/api/health", timeout=5.0)
        assert response.status_code == 200
        data = response.json()
        assert "status" in data

@pytest.mark.parametrize("service,port", SERVICES.items())
def test_service_swagger_docs(service, port):
    """Test that Swagger docs are available"""
    with httpx.Client() as client:
        response = client.get(f"http://127.0.0.1:{port}/docs", timeout=5.0)
        assert response.status_code == 200

@pytest.mark.parametrize("service,port", SERVICES.items())
def test_service_prometheus_metrics(service, port):
    """Test that Prometheus metrics are available"""
    with httpx.Client() as client:
        response = client.get(f"http://127.0.0.1:{port}/metrics", timeout=5.0)
        assert response.status_code == 200
