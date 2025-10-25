from utils.api_client import APIClient

class CartService(APIClient):

    def add_new_cart(self, data):
        return self.post("/carts/add", json=data)
    
    def get_cart_by_user_id(self, userId):
        return self.get(f"/carts/user/{userId}")
    
    def get_all_carts(self, limit, skip):
        params = {
            "limit" : limit,
            "skip" : skip
        }
        return self.get("/carts", params=params)
    
    def update_cart(self, cart_id, data):
        return self.put(f"/carts/{cart_id}", json=data)
    
    def get_cart_by_cart_id(self, cartId):
        return self.get(f"/carts/{cartId}")
    
    def delete_cart(self, cart_id):
        return self.delete(f"/carts/{cart_id}")