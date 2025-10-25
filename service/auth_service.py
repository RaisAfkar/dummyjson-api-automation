from utils.api_client import APIClient

class AuthService(APIClient):

    def __init__(self):
        super().__init__()
        self.refresh_token_value = None

    def login(self, username, password):
        data = {"username": username, "password": password}
        response = self.post("/auth/login", json=data)

        if response.status_code == 200 and response.json()["accessToken"] == True:
            res_json = response.json()
            access_token = res_json.get("accessToken")
            refresh_token = res_json.get("refreshToken")

            if access_token:
                self.set_token(access_token)
            if refresh_token:
                self.refresh_token_value = refresh_token

            self.set_refresh_callback(self.refresh_token)
        else:
            pass

        return response

    def refresh_token(self):
        if not self.refresh_token_value:
            print("No refresh token available. Please login again.")
            return None

        response = self.post("/auth/refresh", json={"refreshToken": self.refresh_token_value})
        if response.status_code == 200:
            new_token = response.json().get("accessToken")
            if new_token:
                self.set_token(new_token)
                return new_token
        else:
            print("Failed to refresh token:", response.text)
            return None

    def get_user_info(self):
        return self.get("/auth/me")
