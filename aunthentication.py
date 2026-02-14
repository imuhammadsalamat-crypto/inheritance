class Auth:
    def verify(self): return "Checking Username..."
class SecureAuth(Auth):
    def verify(self): 
        return f"{super().verify()} + Checking Password..."
class TwoFactorAuth(SecureAuth): 
    def verify(self):
        return f"{super().verify()} + Sending SMS OTP"
class SecuritySystem:
    def __init__(self):
        self.portal = TwoFactorAuth()
    def login_user(self):
        print(f"Login Progress: {self.portal.verify()}")
if __name__ == "__main__":
    SecuritySystem().login_user()