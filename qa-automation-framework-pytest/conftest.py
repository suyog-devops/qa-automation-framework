import json
from pathlib import Path

import allure
import pytest
import yaml

from clients.api_client.rest_client import ApiClient


CONFIG_DIR = Path(__file__).parent / "config"
REQUIRED_KEYS = ("env_url", "timeout")


def pytest_addoption(parser):
    parser.addoption(
        "--env",
        action="store",
        default="qa",
        choices=["qa", "stage", "prod"],
        help="Environment to run tests against (qa, stage, prod)",
    )


# Session scoped fixture to load and validate the <env>.yaml config file.
@pytest.fixture(scope="session")
def env_config(request):
    env = request.config.getoption("--env")
    config_file = CONFIG_DIR / f"{env}.yaml"

    if not config_file.exists():
        pytest.fail(
            f"Config file not found for env '{env}': {config_file}",
            pytrace=False,
        )

    with open(config_file, "r") as file:
        config = yaml.safe_load(file)

    if config is None:
        pytest.fail(f"Config file is empty: {config_file}", pytrace=False)

    missing = [key for key in REQUIRED_KEYS if key not in config]
    if missing:
        pytest.fail(
            f"Config '{config_file}' is missing required keys: {', '.join(missing)}",
            pytrace=False,
        )

    return config


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Stash each phase's report on the test item (item.rep_setup / rep_call / rep_teardown)
    # so fixtures can tell whether the test failed.
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)


@pytest.fixture
def api_client(env_config, request):
    client = ApiClient(env_config['env_url'], env_config['timeout'])
    yield client

    # After the test runs, publish request/response to Allure only if it failed or errored.
    report = getattr(request.node, "rep_call", None)
    if report is not None and report.failed:
        for i, exchange in enumerate(client.exchanges, start=1):
            allure.attach(
                json.dumps(exchange, indent=2, default=str),
                name=f"Exchange {i}: {exchange['method']} {exchange['url']}",
                attachment_type=allure.attachment_type.JSON,
            )
