from utils.api_client import APIClient

class UserService(APIClient):

    def search_user(self, user_id):
        return self.get(f"/users/{user_id}")
    
    def get_all_user(self, limit, skip):
        params = {
            "limit" : limit,
            "skip" : skip
        }
        return self.get("/users", params=params)
    
    def add_new_users(self, payload):
        return self.post("/users/add", json=payload)
    
    def update_user(self, user_id, payload):
        return self.put(f"/users/{user_id}", json=payload)
    
    def delete_user(self, user_id):
        return self.delete(f"/users/{user_id}")
    