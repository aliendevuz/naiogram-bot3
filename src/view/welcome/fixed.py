# Welcome page view for hahaha

from naiogram.core import Text

_welcome = "Welcome to our bot!"





class WelcomeActivity:
    def __init__(self):
        self.layout = {
            "text": Text(_welcome, key="welcome.welcome")
        }

        self.state = {
            "language": "uz"
        }
