import logging

import requests


logger = logging.getLogger(__name__)


class ApiClient:
    def __init__(self, env_url, timeout):
        self.env_url = env_url
        self.timeout = timeout
        self.exchanges = []  # recorded request/response per call, used for failure reporting

    def _send(self, method, path, params=None, headers=None, json=None):
        url = f"{self.env_url}/{path}"
        record = {"method": method, "url": url, "params": params, "request_body": json}
        logger.info("%s %s params=%s", method, url, params)

        try:
            response = requests.request(
                method, url, timeout=self.timeout, params=params, headers=headers, json=json
            )
        except requests.exceptions.RequestException as exc:
            record["error"] = str(exc)
            self.exchanges.append(record)
            logger.error("%s %s -> %s", method, url, exc)
            raise

        record["status_code"] = response.status_code
        record["response_body"] = response.text
        self.exchanges.append(record)
        logger.info("%s %s -> %s", method, url, response.status_code)
        return response

    def get(self, path, params=None, headers=None):
        return self._send("GET", path, params=params, headers=headers)

    def post(self, path, json=None, params=None, headers=None):
        return self._send("POST", path, params=params, headers=headers, json=json)
