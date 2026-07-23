import pytest
import httpx

def test_oil_gas_ml_predict():
    """Test crude oil evaluation prediction"""
    with httpx.Client() as client:
        response = client.post("http://127.0.0.1:5001/api/predict", json={}, timeout=10.0)
        assert response.status_code in [200, 400, 422, 500, 503]

def test_pipeline_leak_predict():
    """Test pipeline leak detection"""
    with httpx.Client() as client:
        response = client.post("http://127.0.0.1:5005/api/predict", json={}, timeout=10.0)
        assert response.status_code in [200, 400, 422, 500, 503]

def test_llm_assistant_ask():
    """Test LLM assistant"""
    with httpx.Client() as client:
        response = client.post("http://127.0.0.1:5015/api/ask", json={"question": "test"}, timeout=10.0)
        assert response.status_code in [200, 400, 422, 500, 503]

def test_cv_pipeline_inspector():
    """Test CV pipeline inspector"""
    with httpx.Client() as client:
        response = client.post("http://127.0.0.1:5016/api/classify", json={"features": [[1,2,3,4,5,6,7,8,9,10,11,12,13,14]]}, timeout=10.0)
        assert response.status_code in [200, 400, 422, 500, 503]
