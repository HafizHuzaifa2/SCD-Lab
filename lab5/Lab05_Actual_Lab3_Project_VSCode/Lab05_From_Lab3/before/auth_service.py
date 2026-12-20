class AuthService:
    def __init__(self, user_id):
        self.user_id = user_id
        self.token = None

    def generateToken(self):
        self.token = "sample_token"
        print("Token generated")
        return self.token

    def validateToken(self, token):
        if token == self.token:
            print("Token is valid")
            return True

        print("Token is invalid")
        return False

    def logout(self):
        self.token = None
        print("Logged out")


auth = AuthService(1)
token = auth.generateToken()
auth.validateToken(token)
auth.logout()