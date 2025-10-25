class ProductSchema:

    def single_product_schema(self):
        return {
            "type" : "object",
            "properties" : {
                "id" : {"type" : "integer"},
                "title": {"type" : "string"},
                "description": {"type" : "string"},
                "category": {"type" : "string"},
                "price": {"type" : "number"},
                "discountPercentage": {"type" : "number"},
                "rating": {"type" : "number"},
                "stock": {"type" : "number"},
                "tags" : {
                    "type" : "array",
                    "items" : {"type" : "string"}
                },
                "sku": {"type" : "string"},
                "weight": {"type" : "integer"},
                "dimensions": {
                    "type" : "object",
                    "properties" : {
                        "width": {"type" : "number"},
                        "height": {"type" : "number"},
                        "depth": {"type" : "number"}
                    },
                    "required" : ["width","height","depth"]
                },
                "warrantyInformation": {"type" : "string"},
                "shippingInformation": {"type" : "string"},
                "availabilityStatus": {"type" : "string"},
                "reviews" : {
                    "type" : "array",
                    "items" : {
                        "type" : "object",
                        "properties" : {
                            "rating": {"type" : "integer"},
                            "comment": {"type" : "string"},
                            "date": {"type" : "string", "format" : "datetime"},
                            "reviewerName": {"type" : "string"},
                            "reviewerEmail": {"type" : "string", "format" : "email"}
                        },
                        "required" : ["rating","comment","date","reviewerName","reviewerEmail"]
                    } 
                },
                "returnPolicy": {"type" : "string"},
                "minimumOrderQuantity": {"type" : "integer"},
                "meta": {
                    "type" : "object",
                    "properties" : {
                        "createdAt": {"type" : "string", "format" : "datetime"},
                        "updatedAt": {"type" : "string", "format" : "datetime"},
                        "barcode": {"type" : "string"},
                        "qrCode": {"type" : "string", "format" : "uri"}
                    },
                    "required" : ["createdAt","updatedAt","barcode","qrCode"]
                },
                "images": {
                    "type" : "array",
                    "items" : {"type" : "string", "format" : "uri"}
                },
                "thumbnail": {"type" : "string", "format" : "uri"}
            },
            "required" : [
                "id", "title", "description", "category", "price", "discountPercentage",
                "rating", "stock", "tags", "sku", "weight", "dimensions",
                "warrantyInformation", "shippingInformation", "availabilityStatus",
                "reviews", "returnPolicy", "minimumOrderQuantity", "meta",
                "images", "thumbnail"
            ]
        }
    
    def array_product_schema(self):
        return {
            "type" : "object",
            "properties" : {
                "products" : {
                    "type" : "array",
                    "items" : self.single_product_schema(),
                    "minItem" : 1
                },
                "total": {"type" : "integer"},
                "skip": {"type" : "integer"},
                "limit": {"type" : "integer"}
            },
            "required" : [
                "products", "total", "skip", "limit"
            ]
        }
    
    def delete_product_schema(self):
        return {
            "type" : "object",
            "properties" : {
                "id" : {"type" : "integer"},
                "title": {"type" : "string"},
                "description": {"type" : "string"},
                "category": {"type" : "string"},
                "price": {"type" : "number"},
                "discountPercentage": {"type" : "number"},
                "rating": {"type" : "number"},
                "stock": {"type" : "number"},
                "tags" : {
                    "type" : "array",
                    "items" : {"type" : "string"}
                },
                "sku": {"type" : "string"},
                "weight": {"type" : "integer"},
                "dimensions": {
                    "type" : "object",
                    "properties" : {
                        "width": {"type" : "number"},
                        "height": {"type" : "number"},
                        "depth": {"type" : "number"}
                    },
                    "required" : ["width","height","depth"]
                },
                "warrantyInformation": {"type" : "string"},
                "shippingInformation": {"type" : "string"},
                "availabilityStatus": {"type" : "string"},
                "reviews" : {
                    "type" : "array",
                    "items" : {
                        "type" : "object",
                        "properties" : {
                            "rating": {"type" : "integer"},
                            "comment": {"type" : "string"},
                            "date": {"type" : "string", "format" : "datetime"},
                            "reviewerName": {"type" : "string"},
                            "reviewerEmail": {"type" : "string", "format" : "email"}
                        },
                        "required" : ["rating","comment","date","reviewerName","reviewerEmail"]
                    } 
                },
                "returnPolicy": {"type" : "string"},
                "minimumOrderQuantity": {"type" : "integer"},
                "meta": {
                    "type" : "object",
                    "properties" : {
                        "createdAt": {"type" : "string", "format" : "datetime"},
                        "updatedAt": {"type" : "string", "format" : "datetime"},
                        "barcode": {"type" : "string"},
                        "qrCode": {"type" : "string", "format" : "uri"}
                    },
                    "required" : ["createdAt","updatedAt","barcode","qrCode"]
                },
                "images": {
                    "type" : "array",
                    "items" : {"type" : "string", "format" : "uri"}
                },
                "thumbnail": {"type" : "string", "format" : "uri"},
                "isDeleted" : {"type" : "boolean"},
                "deletedOn" : {"type" : "string", "format" : "datetime"}
            },
            "required" : [
                "id", "title", "description", "category", "price", "discountPercentage",
                "rating", "stock", "tags", "sku", "weight", "dimensions",
                "warrantyInformation", "shippingInformation", "availabilityStatus",
                "reviews", "returnPolicy", "minimumOrderQuantity", "meta",
                "images", "thumbnail","isDeleted", "deletedOn"
            ]
        }
    
    def update_product_schema(self):
        return {
            "type" : "object",
            "properties" : {
                "id": {"type" : "integer"},
                "title": {"type" : "string"},
                "price": {"type" : "number"},
                "discountPercentage": {"type" : "number"},
                "stock": {"type" : "integer"},
                "rating": {"type" : "number"},
                "images": {
                    "type" : "array",
                    "items" : {"type" : "string", "format" : "uri"}
                },
                "thumbnail": {"type" : "string", "format" : "uri"},
                "description": {"type" : "string"},
                "brand": {"type" : "string"},
                "category": {"type" : "string"}
            },
            "required" : [
                "id", "title", "price", "discountPercentage", "stock",
                "rating","images","thumbnail", "description", "brand", "category"
            ]
        }