from utils.api_client import APIClient

class ProductService(APIClient):

    def get_all_product(self):
        return self.get("/products")
    
    def add_product(self, data):
        return self.post("/products/add", json=data)
    
    def get_search_product(self, query):
        params = {
            "q" : query
        }
        return self.get("/products/search", params=params)
    
    def get_sort_product(self, field, order):
        params = {
            "sortBy" : field,
            "order" : order
        }
        return self.get("/products", params=params)
    
    def get_all_product_category(self):
        return self.get("/products/categories")
    
    def update_product(self, product_id, title, price, stock):
        data = {
            "title" : title,
            "price" : price,
            "stock" : stock
        }
        return self.put(f"/products/{product_id}", json=data)
    
    def delete_product(self, product_id):
        return self.delete(f"/products/{product_id}")
    
    def single_product(self, id_product):
        return self.get(f"/products/{id_product}")
