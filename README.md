# Oil & Gas ML/AI Integration Tests

Integration tests for 19 Oil & Gas ML/AI services.

## Services Tested

| Service | Port |
|---------|------|
| oil-gas-ml | 5001 |
| oil-well-forecast | 5002 |
| equipment-predictive-maintenance | 5003 |
| drilling-optimization | 5004 |
| pipeline-leak-detection | 5005 |
| reservoir-history-matching | 5006 |
| artificial-lift-optimization | 5007 |
| well-log-classifier | 5008 |
| chemical-treatment-optimization | 5009 |
| h2s-corrosion-prediction | 5010 |
| flare-gas-recovery | 5011 |
| well-test-interpretation | 5012 |
| seismic-interpretation | 5013 |
| production-optimization | 5014 |
| llm-oil-gas-assistant | 5015 |
| cv-pipeline-inspector | 5016 |
| nlp-well-report-analyzer | 5017 |
| deep-anomaly-detector | 5018 |
| rl-production-optimizer | 5019 |

## Setup

```bash
pip install -r requirements.txt
```

## Running Tests

```bash
# Run all tests
pytest

# Run with HTML report
pytest --html=report.html

# Run specific test file
pytest tests/test_all_services.py

# Run specific test
pytest tests/test_all_services.py::test_service_health
```

## Test Structure

- `tests/test_all_services.py` - Health checks for all 19 services
- `tests/test_api_endpoints.py` - API endpoint validation
- `tests/test_cross_service.py` - Cross-service data flow tests
- `conftest.py` - Shared fixtures
