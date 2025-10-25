class UserSchema:

    def add_user_schema(self):
        return {
            "type": "object",
            "properties": {
                "id": {"type": "integer"},
                "firstName": {"type": "string"},
                "lastName": {"type": "string"},
                "maidenName": {"type": "string"},
                "age": {"type": "integer"},
                "gender": {"type": "string", "enum": ["male", "female", "other"]},
                "email": {"type": "string", "format": "email"},
                "phone": {"type": "string"},
                "username": {"type": "string", "minLength": 3},
                "password": {"type": "string", "minLength": 6},
                "birthDate": {"type": "string", "format": "datetime"},
                "image": {"type": "string", "format": "uri"},
                "bloodGroup": {"type": "string"},
                "height": {"type": "number"},
                "weight": {"type": "number"},
                "eyeColor": {"type": "string"},
                "hair": {
                    "type": "object",
                    "properties": {
                        "color": {"type": "string"},
                        "type": {"type": "string"}
                    },
                    "required": ["color", "type"]
                },
                "ip": {"type": "string", "format": "ipv4"},
                "address": {
                    "type": "object",
                    "properties": {
                        "address": {"type": "string"},
                        "city": {"type": "string"},
                        "state": {"type": "string"},
                        "stateCode": {"type": "string"},
                        "postalCode": {"type": "string"},
                        "coordinates": {
                            "type": "object",
                            "properties": {
                                "lat": {"type": "number"},
                                "lng": {"type": "number"}
                            },
                            "required": ["lat", "lng"]
                        },
                        "country": {"type": "string"}
                    },
                    "required": [
                        "address", "city", "state",
                        "stateCode", "postalCode", "coordinates", "country"
                    ]
                },
                "macAddress": {"type": "string"},
                "university": {"type": "string"},
                "bank": {
                    "type": "object",
                    "properties": {
                        "cardExpire": {"type": "string"},
                        "cardNumber": {"type": "string"},
                        "cardType": {"type": "string"},
                        "currency": {"type": "string"},
                        "iban": {"type": "string"}
                    },
                    "required": ["cardExpire", "cardNumber", "cardType", "currency", "iban"]
                },
                "company": {
                    "type": "object",
                    "properties": {
                        "department": {"type": "string"},
                        "name": {"type": "string"},
                        "title": {"type": "string"},
                        "address": {
                            "type": "object",
                            "properties": {
                                "address": {"type": "string"},
                                "city": {"type": "string"},
                                "state": {"type": "string"},
                                "stateCode": {"type": "string"},
                                "postalCode": {"type": "string"},
                                "coordinates": {
                                    "type": "object",
                                    "properties": {
                                        "lat": {"type": "number"},
                                        "lng": {"type": "number"}
                                    },
                                    "required": ["lat", "lng"]
                                },
                                "country": {"type": "string"}
                            },
                            "required": [
                                "address", "city", "state",
                                "stateCode", "postalCode", "coordinates", "country"
                            ]
                        }
                    },
                    "required": ["department", "name", "title", "address"]
                },
                "ein": {"type": "string"},
                "ssn": {"type": "string"},
                "userAgent": {"type": "string", "minLength": 10, "pattern": "^Mozilla/.*"},
                "crypto": {
                    "type": "object",
                    "properties": {
                        "coin": {"type": "string"},
                        "wallet": {"type": "string"},
                        "network": {"type": "string"}
                    },
                    "required": ["coin", "wallet", "network"]
                },
                "role": {"type": "string"}
            },
            "required": [
                "id", "firstName", "lastName", "email", "username",
                "password", "address", "company", "crypto", "role"
            ]
        }
    
    def add_array_user_schema(self):
        return {
            "type" : "object",
            "properties" : {
                "users" : {
                    "type" : "array",
                    "items" : self.add_user_schema()
                },
                "total": {"type" : "integer"},
                "skip": {"type" : "integer"},
                "limit": {"type" : "integer"}
            },
            "required" : ["users","total","skip","limit"]
        }
    
    def delete_user_schema(self):
        return {
            "type": "object",
            "properties": {
                "id": {"type": "integer"},
                "firstName": {"type": "string"},
                "lastName": {"type": "string"},
                "maidenName": {"type": "string"},
                "age": {"type": "integer"},
                "gender": {"type": "string", "enum": ["male", "female", "other"]},
                "email": {"type": "string", "format": "email"},
                "phone": {"type": "string"},
                "username": {"type": "string", "minLength": 3},
                "password": {"type": "string", "minLength": 6},
                "birthDate": {"type": "string", "format": "datetime"},
                "image": {"type": "string", "format": "uri"},
                "bloodGroup": {"type": "string"},
                "height": {"type": "number"},
                "weight": {"type": "number"},
                "eyeColor": {"type": "string"},
                "hair": {
                    "type": "object",
                    "properties": {
                        "color": {"type": "string"},
                        "type": {"type": "string"}
                    },
                    "required": ["color", "type"]
                },
                "ip": {"type": "string", "format": "ipv4"},
                "address": {
                    "type": "object",
                    "properties": {
                        "address": {"type": "string"},
                        "city": {"type": "string"},
                        "state": {"type": "string"},
                        "stateCode": {"type": "string"},
                        "postalCode": {"type": "string"},
                        "coordinates": {
                            "type": "object",
                            "properties": {
                                "lat": {"type": "number"},
                                "lng": {"type": "number"}
                            },
                            "required": ["lat", "lng"]
                        },
                        "country": {"type": "string"}
                    },
                    "required": [
                        "address", "city", "state",
                        "stateCode", "postalCode", "coordinates", "country"
                    ]
                },
                "macAddress": {"type": "string"},
                "university": {"type": "string"},
                "bank": {
                    "type": "object",
                    "properties": {
                        "cardExpire": {"type": "string"},
                        "cardNumber": {"type": "string"},
                        "cardType": {"type": "string"},
                        "currency": {"type": "string"},
                        "iban": {"type": "string"}
                    },
                    "required": ["cardExpire", "cardNumber", "cardType", "currency", "iban"]
                },
                "company": {
                    "type": "object",
                    "properties": {
                        "department": {"type": "string"},
                        "name": {"type": "string"},
                        "title": {"type": "string"},
                        "address": {
                            "type": "object",
                            "properties": {
                                "address": {"type": "string"},
                                "city": {"type": "string"},
                                "state": {"type": "string"},
                                "stateCode": {"type": "string"},
                                "postalCode": {"type": "string"},
                                "coordinates": {
                                    "type": "object",
                                    "properties": {
                                        "lat": {"type": "number"},
                                        "lng": {"type": "number"}
                                    },
                                    "required": ["lat", "lng"]
                                },
                                "country": {"type": "string"}
                            },
                            "required": [
                                "address", "city", "state",
                                "stateCode", "postalCode", "coordinates", "country"
                            ]
                        }
                    },
                    "required": ["department", "name", "title", "address"]
                },
                "ein": {"type": "string"},
                "ssn": {"type": "string"},
                "userAgent": {"type": "string", "minLength": 10, "pattern": "^Mozilla/.*"},
                "crypto": {
                    "type": "object",
                    "properties": {
                        "coin": {"type": "string"},
                        "wallet": {"type": "string"},
                        "network": {"type": "string"}
                    },
                    "required": ["coin", "wallet", "network"]
                },
                "role": {"type": "string"},
                "isDeleted": {"type": "boolean"},
                "deletedOn": {"type": "string", "format" : "datetime"}
            },
            "required": [
                "id", "firstName", "lastName", "email", "username",
                "password", "address", "company", "crypto", "role",
                "isDeleted", "deletedOn"
            ]
        }