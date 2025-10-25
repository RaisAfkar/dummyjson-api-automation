class CartSchema:

    def cart_product_schema(self):
        return {
            "type" : "object",
            "properties": {
                "id" : {"type" : "integer"},
                "title" : {"type" : "string"},
                "price" : {"type" : "number"},
                "quantity" : {"type" : "integer"},
                "total" : {"type" : "number"},
                "discountPercentage" : {"type" : "number"},
                "discountedPrice" : {"type" : "integer"},
                "thumbnail" : {"type" : "string", "format": "uri"} 
            },
            "required" : [
                "id", "title", "price", "quantity",
                "total", "discountPercentage", "thumbnail"
              ]
        }
    
    def add_cart_product_schema(self):
        return {
            "type" : "object",
            "properties" : {
                "id" : {"type" : "integer"},
                "products" : {
                    "type" : "array",
                    "items" : self.cart_product_schema(),
                    "minItems" : 1
                },
                "total" : {"type" : "number"},
                "discountedTotal" : {"type" : "number"},
                "userId" : {"type" : "integer"},
                "totalProducts": {"type" : "integer"},
                "totalQuantity": {"type" : "integer"}
            },
            "required" : [
                "id", "products", "total", "discountedTotal",
                "userId", "totalProducts", "totalQuantity"
            ]
        }
    
    
    def cart_schema(self):
        return {
            "type" : "object",
            "properties" : {
                "carts" : {
                    "type" : "array",
                    "items" : {
                        "type" : "object",
                        "properties" : {
                            "id" : {"type" : "integer"},
                            "products" : {
                                "type" : "array",
                                "items" : self.cart_product_schema()
                            },
                            "total" : {"type" : "number"},
                            "discountedTotal" : {"type" : "number"},
                            "userId" : {"type" : "integer"},
                            "totalProducts": {"type" : "integer"},
                            "totalQuantity": {"type" : "integer"}
                        },
                        "required" : [
                            "id", "products", "total", "discountedTotal",
                            "userId", "totalProducts", "totalQuantity"
                        ]
                    }
                },
                "total": {"type" : "integer"},
                "skip": {"type" : "integer"},
                "limit": {"type" : "integer"}
            },
            "required" : ["carts","total","skip","limit"]
        }
    
    def cart_delete_schema(self):
        return {
            "type" : "object",
            "properties" : {
                "id" : {"type" : "integer"},
                "products" : {
                    "type" : "array",
                    "items" : self.cart_product_schema(),
                },
                "total": {"type" : "number"},
                "discountedTotal":{"type" : "number"},
                "userId": {"type" : "integer"},
                "totalProducts": {"type" : "integer"},
                "totalQuantity": {"type" : "integer"},
                "isDeleted": {"type" : "boolean"},
                "deletedOn": {"type" : "string", "format" : "datetime"}
            },
            "required" : [
                "id","products","total","discountedTotal","userId","totalProducts",
                "totalQuantity", "isDeleted", "deletedOn"
            ]
        }