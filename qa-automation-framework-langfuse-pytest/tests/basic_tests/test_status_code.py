import logging

import pytest

logger = logging.getLogger(__name__)

def test_abc():
    assert True
    logger.info("Test 'test_abc' passed successfully.")

@pytest.mark.smoke
def test_get_health(langfuse_client):
    response = langfuse_client.get_health_status()
    assert response.status_code == 200, f"Expected status code 200, but got {response.status_code}"
    logger.info(f"Health check passed with status code: {response.status_code}")