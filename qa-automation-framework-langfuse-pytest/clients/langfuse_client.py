import logging

import requests

logger = logging.getLogger(__name__)

class LangfuseClient:
    def __init__(self, public_key, secret_key, langfuse_url):
        self.public_key = public_key
        self.secret_key = secret_key
        self.langfuse_url = langfuse_url


    def _get(self, path, **kwargs): 
        url = f"{self.langfuse_url}{path}"
        logger.info(f"Making GET request to {url} with params: {kwargs.get('params', {})}")
        response = requests.get(url, **kwargs)
        return response
    
    def get_health_status(self):
        return self._get("/api/public/health")