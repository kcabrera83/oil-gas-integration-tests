import pytest
import httpx

@pytest.fixture
def api_client():
    """Shared HTTP client for all tests"""
    with httpx.Client() as client:
        yield client

@pytest.fixture
def service_ports():
    """Service port mapping"""
    return {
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
