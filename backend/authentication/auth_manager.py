"""Authentication manager with canonical sign-in and sign-out operations."""
from backend.authentication.auth_controller import AuthenticationController


class AuthenticationManager:
    def __init__(self):
        self.controller = AuthenticationController()

    def initialize(self):
        return self.controller.initialize()

    def authenticate(self, master_id):
        return self.controller.authenticate(master_id)

    def sign_in(self, master_id=None, username=None, password=None):
        return self.controller.sign_in(
            master_id=master_id, username=username, password=password
        )

    def sign_out(self, token=None, session_id=None):
        return self.controller.sign_out(token=token, session_id=session_id)

    def login(self, master_id=None, username=None, password=None):
        return self.sign_in(master_id=master_id, username=username, password=password)

    def logout(self, token=None, session_id=None):
        return self.sign_out(token=token, session_id=session_id)
