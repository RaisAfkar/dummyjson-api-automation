class AuthSchema:

    def login_schema(self):
        return {
            "type" : "object",
            "properties" : {
                "accessToken": {"type" : "string"},
                "refreshToken": {"type" : "string"},
                "id": {"type" : "integer"},
                "username": {"type" : "string"},
                "email": {"type" : "string", "format" : "email"},
                "firstName": {"type" : "string"},
                "lastName": {"type" : "string"},
                "gender": {"type" : "string"},
                "image": {"type" : "string", "format" : "uri"}
            },
            "required" : [
                "accessToken","refreshToken","id","username","email",
                "firstName","lastName","gender","image"
            ]
        }