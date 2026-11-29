

import os
from pathlib import Path 
import pytest
import yaml
from dotenv import load_dotenv
from clients.langfuse_client  import LangfuseClient


load_dotenv()   

def pytest_addoption(parser):
    parser.addoption(
        "--env", action="store",default="qa", choices = ["qa", "staging", "production"],help="Environment to run tests against (e.g., qa, staging, production)"
    )
    # parser.addoption(
    #     "--count", action="store", default=1, help="Number of times to run each test"
    # )


def pytest_configure(config):
    env = config.getoption("--env")
    config_path = Path(__file__).parent / "config" / f"{env}.yaml"

    if not config_path.exists():
        pytest.exit(f"Config file not found: {config_path}", returncode=1)

    with open(config_path, "r") as f:
        config.env_config_data = yaml.safe_load(f)


@pytest.fixture(scope="session")
def env_config(request):
    return request.config.env_config_data

@pytest.fixture(scope="session")
def langfuse_client(env_config):
    public_key = os.environ["LANGFUSE_PUBLIC_KEY"]
    secret_key = os.environ["LANGFUSE_SECRET_KEY"]
    langfuse_url = env_config["langfuse_url"]

    return LangfuseClient(public_key=public_key, secret_key=secret_key, langfuse_url=langfuse_url)