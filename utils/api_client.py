import requests, allure, json
from config.config import BASE_URL

class APIClient:

    def __init__(self):
        self.base_url = BASE_URL
        self.session = requests.Session()
        self.token = None
        self.refresh_callback = None

    def set_token(self, token):
        self.token = token
        self.session.headers.update({"Authorization": f"Bearer {token}"})

    def set_refresh_callback(self, callback):
        self.refresh_callback = callback

    def request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}{endpoint}"
        self.attach_request_info(method, url, kwargs)
        response = self.session.request(method, url, **kwargs)

        if response.status_code == 401 and self.refresh_callback:
            new_token = self.refresh_callback()
            self.set_token(new_token)
            response = self.session.request(method, url, **kwargs)
        
        self.attach_response_info(response)

        return response

    def get(self, endpoint, params=None):
        return self.request("GET", endpoint, params=params)

    def post(self, endpoint, data=None, json=None):
        return self.request("POST", endpoint, data=data, json=json)

    def put(self, endpoint, data=None, json=None):
        return self.request("PUT", endpoint, data=data, json=json)

    def delete(self, endpoint, data=None, json=None):
        return self.request("DELETE", endpoint, data=data, json=json)
    
    def attach_request_info(self, method, url, kwargs):
        with allure.step(f"[REQUEST] {method} {url}"):
            allure.attach(url, name="Request URL", attachment_type=allure.attachment_type.TEXT)
            allure.attach(method, name="Request Method", attachment_type=allure.attachment_type.TEXT)

            if "headers" in kwargs:
                allure.attach(json.dumps(kwargs["headers"], indent=2), name="Request Headers", attachment_type=allure.attachment_type.JSON)
            
            elif "params" in kwargs:
                allure.attach(json.dumps(kwargs["params"], indent=2), name="Request Query Params", attachment_type=allure.attachment_type.JSON)

            elif "json" in kwargs:
                allure.attach(json.dumps(kwargs["json"], indent=2), name="Request JSON Body", attachment_type=allure.attachment_type.JSON)

            elif "data" in kwargs:
                allure.attach(str(kwargs["data"]), name="Request Form Data", attachment_type=allure.attachment_type.TEXT)
    
    def attach_response_info(self, response):
        with allure.step(f"[RESPONSE] Status {response.status_code}"):
            allure.attach(str(response.status_code), name="Response Status Code", attachment_type=allure.attachment_type.TEXT)
            try:
                allure.attach(
                    json.dumps(response.json(), indent=2),
                    name="Response JSON Body",
                    attachment_type=allure.attachment_type.JSON
                )
            except Exception:
                allure.attach(response.text, name="Response Text Body", attachment_type=allure.attachment_type.TEXT)


