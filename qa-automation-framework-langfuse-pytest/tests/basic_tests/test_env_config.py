import logging
import pytest

logger = logging.getLogger(__name__)

def test_env_config(env_config):
    assert env_config is not None, "Environment configuration should not be None"
    assert "env" in env_config, "Environment configuration should contain 'env' key"
    assert "langfuse_url" in env_config, "Environment configuration should contain 'langfuse_url' key"

    logger.info(f"Running tests against environment: {env_config['env']}")
    logger.info(f"Langfuse URL: {env_config['langfuse_url']}")