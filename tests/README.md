# Tests

This directory contains the test suite for the Aural Nexus Intelligence Platform v4.1.

## Running Tests

```bash
pip install pytest pytest-asyncio httpx
pytest tests/ -v
pytest tests/ -v --cov=app --cov-report=html
pytest tests/test_vision.py -v
```

## Test Coverage Focus

- ImageService
- VisionService
- MultimodalAgent
- API endpoints
- Security and validation
