import requests
from utils.logger import Logger

class APIClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()
        self.logger = Logger(__name__)
    
    def get(self, endpoint, params=None, headers=None):
        url = f"{self.base_url}{endpoint}"
        self.logger.info(f"GET request to: {url}")
        try:
            response = self.session.get(url, params=params, headers=headers)
            self.logger.info(f"Response status: {response.status_code}")
            return response
        except requests.exceptions.RequestException as e:
            self.logger.error(f"GET request failed: {str(e)}")
            raise
    
    def post(self, endpoint, data=None, json=None, headers=None):
        url = f"{self.base_url}{endpoint}"
        self.logger.info(f"POST request to: {url}")
        try:
            response = self.session.post(url, data=data, json=json, headers=headers)
            self.logger.info(f"Response status: {response.status_code}")
            return response
        except requests.exceptions.RequestException as e:
            self.logger.error(f"POST request failed: {str(e)}")
            raise
    
    def put(self, endpoint, data=None, json=None, headers=None):
        url = f"{self.base_url}{endpoint}"
        self.logger.info(f"PUT request to: {url}")
        try:
            response = self.session.put(url, data=data, json=json, headers=headers)
            self.logger.info(f"Response status: {response.status_code}")
            return response
        except requests.exceptions.RequestException as e:
            self.logger.error(f"PUT request failed: {str(e)}")
            raise
    
    def delete(self, endpoint, headers=None):
        url = f"{self.base_url}{endpoint}"
        self.logger.info(f"DELETE request to: {url}")
        try:
            response = self.session.delete(url, headers=headers)
            self.logger.info(f"Response status: {response.status_code}")
            return response
        except requests.exceptions.RequestException as e:
            self.logger.error(f"DELETE request failed: {str(e)}")
            raise
    
    def set_auth_token(self, token):
        self.session.headers.update({"Authorization": f"Bearer {token}"})